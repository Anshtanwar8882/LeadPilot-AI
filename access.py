"""Server-side account, session and lead access policies."""

import hashlib
import re
import secrets
import time
from contextlib import contextmanager
from pathlib import Path

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from crm import get, now, rows

ADMIN, MANAGER, EXEC, ANALYST = "Admin", "Sales Manager", "Sales Executive", "Analyst"
ROLES = (ADMIN, MANAGER, EXEC, ANALYST)
PAGES = {
    ADMIN: range(11),
    MANAGER: range(9),
    EXEC: (0, 1, 2, 3, 4, 5, 6),
    ANALYST: (0, 3, 4, 7),
}
PERMISSIONS = {
    "users": (ADMIN,),
    "settings": (ADMIN,),
    "retry": (ADMIN,),
    "assign": (ADMIN, MANAGER),
    "export": (ADMIN, MANAGER),
    "leads": (ADMIN, MANAGER, EXEC),
    "simulate": (ADMIN, MANAGER, EXEC),
    "errors": (ADMIN, MANAGER),
    "evaluation": (ADMIN, MANAGER, ANALYST),
}
IDLE = 1800
MAX_AGE = 28800
ph = PasswordHasher()
dummy = ph.hash(secrets.token_urlsafe(32))


def init(c):
    c.executescript("""
 create table if not exists staff(id integer primary key,email text unique not null,name text not null,role text not null,password text not null,active integer default 1,reset integer default 0);
 create table if not exists sessions(key text primary key,staff integer references staff(id),created real,seen real);
 create table if not exists attempts(identity text,at real);
 create index if not exists attempt_time on attempts(at);
 create table if not exists staff_log(id integer primary key,actor integer,action text,subject text,at text);
 create table if not exists assignments(lead integer primary key references leads(id),staff integer references staff(id));
 create index if not exists by_staff on assignments(staff);
 create table if not exists integration(id integer primary key,key text);
 """)


@contextmanager
def write(c):
    with c:
        c.execute("begin immediate")
        yield


def log(c, actor, action, subject=""):
    c.execute(
        "insert into staff_log values(null,?,?,?,?)",
        (actor, action, str(subject), now()),
    )


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def hash_password(pw):
    if not 15 <= len(pw) <= 256 or not pw.strip():
        raise ValueError("Use a passphrase of 15–256 characters.")
    return ph.hash(pw)


def verify(encoded, pw):
    try:
        return ph.verify(encoded, pw)
    except VerifyMismatchError:
        return False


def create(c, token, name, email, role, password):
    email = email.strip().lower()
    if (
        not re.fullmatch(r"[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}", email)
        or len(email) > 160
    ):
        raise ValueError("Enter a valid work email.")
    if not 1 <= len(name.strip()) <= 65 or role not in ROLES:
        raise ValueError("Check employee name and role.")
    with write(c):
        if token is None:
            if role != ADMIN or c.execute("select 1 from staff").fetchone():
                raise PermissionError("Initial setup is closed.")
            actor = None
        else:
            actor = require(c, token, "users")["id"]
        if c.execute("select 1 from staff where email=?", (email,)).fetchone():
            raise ValueError("Email already registered.")
        uid = c.execute(
            "insert into staff(name,email,role,password,reset) values(?,?,?,?,?)",
            (
                name.strip(),
                email,
                role,
                hash_password(password),
                int(actor is not None),
            ),
        ).lastrowid
        log(c, actor or uid, "Created " + role, uid)
        return uid


def authenticate(c, email, password):
    email = email.strip().lower()[:161]
    t = time.time()
    key = digest(email)
    with write(c):
        c.execute("delete from attempts where at<?", (t - 900,))
        c.execute(
            "delete from sessions where seen<=? or created<=?", (t - IDLE, t - MAX_AGE)
        )
        if (
            c.execute(
                "select count(*) from attempts where identity=?", (key,)
            ).fetchone()[0]
            >= 5
            or c.execute("select count(*) from attempts").fetchone()[0] >= 100
        ):
            return None
        account = c.execute("select * from staff where email=?", (email,)).fetchone()
        if (
            not verify(account["password"] if account else dummy, password[:257])
            or not account
            or not account["active"]
        ):
            c.execute("insert into attempts values(?,?)", (key, t))
            log(c, account["id"] if account else None, "Failed login")
            return None
        c.execute("delete from attempts where identity=?", (key,))
        token = secrets.token_urlsafe(32)
        c.execute(
            "insert into sessions values(?,?,?,?)", (digest(token), account["id"], t, t)
        )
        log(c, account["id"], "Signed in")
        return token


def session(c, token, touch=False):
    if not token:
        return None
    t = time.time()
    r = c.execute(
        "select id,email,name,role,reset from staff join sessions on staff.id=sessions.staff where key=? and active=1 and seen>? and created>?",
        (digest(token), t - IDLE, t - MAX_AGE),
    ).fetchone()
    if r and touch:
        with c:
            c.execute("update sessions set seen=? where key=?", (t, digest(token)))
    return dict(r) if r else None


def require(c, token, permission=None):
    user = session(c, token)
    if (
        not user
        or user["reset"]
        or (permission and user["role"] not in PERMISSIONS[permission])
    ):
        raise PermissionError("Access denied or session expired.")
    return user


def authorize_page(c, token, idx):
    u = require(c, token)
    if idx not in PAGES[u["role"]]:
        raise PermissionError("This section is restricted.")
    return u


def logout(c, token):
    with write(c):
        u = session(c, token)
        if u:
            log(c, u["id"], "Signed out")
        c.execute("delete from sessions where key=?", (digest(token),))


def change_password(c, token, old, new):
    with write(c):
        u = session(c, token)
        if not u:
            raise PermissionError("Sign in again.")
        uid = u["id"]
        if not verify(
            c.execute("select password from staff where id=?", (uid,)).fetchone()[0],
            old,
        ):
            log(c, uid, "Password verification failed")
            c.execute("delete from sessions where key=?", (digest(token),))
            return False
        if old == new:
            raise ValueError("Choose a different password.")
        c.execute(
            "update staff set password=?,reset=0 where id=?", (hash_password(new), uid)
        )
        c.execute("delete from sessions where staff=?", (uid,))
        log(c, uid, "Changed password")
        return True


def update(c, token, uid, role, active, password=""):
    with write(c):
        actor = require(c, token, "users")["id"]
        if actor == uid or role not in ROLES:
            raise ValueError("You cannot edit your own access.")
        if not c.execute("select 1 from staff where id=?", (uid,)).fetchone():
            raise ValueError("Unknown account.")
        if password:
            c.execute(
                "update staff set password=?,reset=1 where id=?",
                (hash_password(password), uid),
            )
            log(c, actor, "Reset password", uid)
        c.execute(
            "update staff set role=?,active=? where id=?", (role, int(active), uid)
        )
        c.execute("delete from sessions where staff=?", (uid,))
        if not active or role == ANALYST:
            c.execute(
                "update leads set owner='Unassigned' where id in (select lead from assignments where staff=?)",
                (uid,),
            )
            c.execute("delete from assignments where staff=?", (uid,))
        log(c, actor, ("Enabled " if active else "Disabled ") + role, uid)


def check_lead(c, u, i):
    if (
        u["role"] == EXEC
        and not c.execute(
            "select 1 from assignments where staff=? and lead=?", (u["id"], i)
        ).fetchone()
    ):
        raise PermissionError("This lead is outside your assignments.")


def visible(c, token):
    u = require(c, token, "leads")
    q = "select id from leads"
    args = ()
    if u["role"] == EXEC:
        q += " join assignments on leads.id=assignments.lead where assignments.staff=?"
        args = (u["id"],)
    return [get(c, r[0]) for r in c.execute(q + " order by updated desc", args)]


def submit(c, token, e, target=None):
    from agent import settings
    from workflow import process

    with write(c):
        u = require(c, token, "simulate")
        if target is not None:
            check_lead(c, u, target)
        if u["role"] == EXEC:
            for k in e.keys():
                for r in c.execute("select lead from identities where key=?", (k,)):
                    check_lead(c, u, r[0])
            for r in c.execute("select lead from events where id=?", (e.event_id,)):
                check_lead(c, u, r[0])
        d = process(c, e, settings(), target, False)
        if (
            u["role"] == EXEC
            and not c.execute(
                "select 1 from assignments where lead=?", (d["id"],)
            ).fetchone()
        ):
            c.execute("insert into assignments values(?,?)", (d["id"], u["id"]))
            c.execute("update leads set owner=? where id=?", (u["name"], d["id"]))
        log(c, u["id"], "Reply" if target else "Simulated enquiry", d["id"])
        return get(c, d["id"])


def edit(c, token, i, status, note="", booking=None, assignee="keep"):
    from workflow import operate

    with write(c):
        u = require(c, token, "leads")
        check_lead(c, u, i)
        owner = get(c, i)["owner"]
        if assignee != "keep":
            require(c, token, "assign")
            if assignee is None:
                owner = "Unassigned"
                c.execute("delete from assignments where lead=?", (i,))
            else:
                employee = c.execute(
                    "select name from staff where id=? and active=1 and role!=?",
                    (assignee, ANALYST),
                ).fetchone()
                if not employee:
                    raise ValueError("Choose an active sales employee.")
                owner = employee[0]
                c.execute(
                    "insert or replace into assignments values(?,?)", (i, assignee)
                )
            log(c, u["id"], f"Assigned to {assignee or 'nobody'}", i)
        operate(c, i, owner, status, note, booking)
        log(c, u["id"], "Updated · " + status, i)


def activity(c, token):
    u = require(c, token, "leads")
    if u["role"] == EXEC:
        return rows(
            c,
            "select at,action,subject from staff_log where actor=? order by id desc",
            u["id"],
        )
    return rows(
        c,
        "select l.at,s.name,s.email,l.action,l.subject from staff_log l left join staff s on s.id=l.actor order by l.id desc",
    )


def save_settings(c, token, cfg):
    with write(c):
        u = require(c, token, "settings")
        Path("settings.json").write_text(cfg.model_dump_json())
        log(c, u["id"], "Updated settings")


def rotate(c, token):
    with write(c):
        u = require(c, token, "users")
        key = secrets.token_urlsafe(32)
        c.execute("insert or replace into integration values(1,?)", (digest(key),))
        log(c, u["id"], "Rotated webhook key")
        return key


def valid_key(c, key):
    row = c.execute("select key from integration where id=1").fetchone()
    return bool(key and row and secrets.compare_digest(row[0], digest(key)))
