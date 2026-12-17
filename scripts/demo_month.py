"""Seed a synthetic month in an isolated demo process only."""

import os
import secrets
from datetime import datetime, timedelta, timezone
from pathlib import Path

import access as auth
import crm
import workflow as w
from agent import Settings

if (
    __name__ != "__main__"
    or os.environ.get("LEADPILOT_DEMO") != "1"
    or Path.cwd().name != "workspace"
    or Path.cwd().parent.name != "runtime"
):
    raise SystemExit("Use python -m scripts.demo from the project root")
cases = Path("data/demo_month.txt").read_text(encoding="utf8").splitlines()
if Path("demo.db").exists():
    raise SystemExit("Demo already exists")
c = crm.db("demo.db")
auth.init(c)
admin = None
with Path("../Demo-logins.txt").open("x", encoding="utf8") as f:
    for name, role, alias in zip(
        ["Ritika Bose", "Karan Shah", "Anika Rao", "Arav Sen"],
        auth.ROLES,
        ["admin", "manager", "executive", "analyst"],
        strict=True,
    ):
        email = alias + "@example.com"
        password = secrets.token_urlsafe(24)
        temp = secrets.token_urlsafe(24) if admin else password
        auth.create(c, admin, name, email, role, temp)
        if admin:
            if not auth.change_password(
                c, auth.authenticate(c, email, temp), temp, password
            ):
                raise RuntimeError("Demo setup failed")
        else:
            admin = auth.authenticate(c, email, password)
        print(role, email, password, "", sep="\n", file=f)
auth.logout(c, admin)
clock = datetime.now(timezone.utc)


def stamp():
    global clock
    clock += timedelta(milliseconds=60)
    return clock.isoformat()


w.now = crm.now = auth.now = stamp
now = datetime.now(timezone.utc)
for j, line in enumerate(cases):
    name, company, city, kind, msg, *reply = line.split("|")
    source = "instagram" if j % 5 in (0, 1, 4) else "website"
    email = name.lower().replace(" ", ".") + "@example.com"
    owner = 3 if j % 3 == 0 or j in (42, 45, 47) else 2 if j % 3 == 1 else 1
    if j in (37, 41, 46):
        owner = None
    days = int(((len(cases) - 1 - j) / 47) ** 1.3 * 29)
    clock = (
        (now - timedelta(days=days)).replace(
            hour=5 + (j * 3) % 8, minute=(j * 17) % 60, second=j
        )
        if days
        else now - timedelta(minutes=25 * (len(cases) - j))
    )
    cfg = Settings(provider="fallback", prompt="v1")
    with c:
        c.execute("begin immediate")
        for k, body in enumerate([msg] + reply):
            if k:
                clock += timedelta(minutes=8 if days == 0 else 84)
                source = "website" if source == "instagram" else "instagram"
            event = crm.Event(
                source=source,
                event_id=f"samplemonth_{j}_{k}",
                name=name,
                company=company,
                location=city,
                email=email,
                username=company.lower().replace(" ", "").replace("&", "") + ".demo"
                if source == "instagram"
                else None,
                message=body,
                timestamp=clock,
            )
            d = w.process(c, event, cfg, None, kind == "error")
            i = d["id"]
            if not k and owner:
                employee = c.execute(
                    "select name from staff where id=?", (owner,)
                ).fetchone()[0]
                c.execute("insert into assignments values(?,?)", (i, owner))
                c.execute("update leads set owner=? where id=?", (employee, i))
                w.audit(c, i, "sample", "assignment", employee + " · simulated intake")
        if kind == "book" and d["status"] == w.PENDING:
            clock += timedelta(minutes=19)
            preference = (clock + timedelta(days=2 + j % 4)).strftime(
                "%d %b %Y"
            ) + f" · {10 + j % 7}:30 IST"
            w.operate(
                c,
                i,
                employee,
                w.BOOKED,
                "Preferred slot · simulation",
                ("Google Meet" if j % 2 else "Teams", preference),
            )
        if kind in ("closed", "resolved"):
            clock += timedelta(hours=5)
            w.operate(
                c,
                i,
                employee,
                "Closed",
                "Simulated review completed and referred to support."
                if kind == "resolved"
                else "Simulated discovery completed. Revisit next quarter.",
            )
print("Added", len(cases))

c.close()
