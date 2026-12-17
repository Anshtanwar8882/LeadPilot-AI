import json
import re
import sqlite3
import time
from datetime import timedelta
from pathlib import Path

from agent import extract, screen, settings
from crm import Event, datetime, db, get, match, now, timezone

QUALIFYING = "Qualifying"
REVIEW = "Handed Over"
OPT_OUT = "Opted-out"
PENDING = "Consultation Pending"
BOOKED = "Consultation Booked"
SENT = "Follow-up Sent"
AWAITING = "Awaiting Clarification"
states = {
    "New": [QUALIFYING],
    QUALIFYING: ["Scored"],
    "Scored": [PENDING, SENT, AWAITING, "Parked"],
    PENDING: [BOOKED, QUALIFYING],
    BOOKED: [],
    AWAITING: [QUALIFYING],
    SENT: [QUALIFYING],
    "Parked": [QUALIFYING],
    REVIEW: ["Closed"],
    "Closed": [REVIEW],
    OPT_OUT: [],
}


def allowed(old):
    return sorted(
        set(
            states[old]
            + (
                [REVIEW, OPT_OUT, "Closed"]
                if old not in (OPT_OUT, REVIEW, "Closed")
                else [OPT_OUT]
                if old != OPT_OUT
                else []
            )
        )
    )


def move(c, i, new, event):
    old = get(c, i)["status"]
    if new not in allowed(old):
        raise ValueError(f"Invalid transition {old} to {new}")
    c.execute("update leads set status=?,updated=? where id=?", (new, now(), i))
    audit(c, i, event, "status", old + " → " + new)


def mask(x):
    return re.sub(r"[\w.+-]+@[\w.-]+|(?:\+?\d[ ()-]*){9,}|@[\w.]+", "[masked]", x)


def audit(c, i, event, stage, detail):
    c.execute(
        "insert into history values(null,?,?,?,?,?)",
        (
            i,
            mask(event),
            now(),
            stage,
            mask(
                json.dumps(detail, ensure_ascii=False)
                if isinstance(detail, dict)
                else detail
            ),
        ),
    )


def failure(c, i, e, stage, reason, target=None):
    c.execute(
        "insert into errors values(null,?,?,?,?,?,?,0,?)",
        (
            i,
            e.event_id,
            stage,
            reason,
            2,
            now(),
            json.dumps([e.model_dump(), target], default=str),
        ),
    )


questions = {
    "service": "What would you like us to build?",
    "budget": "What approximate budget have you approved?",
    "timeline": "When do you need it?",
    "decision": "Will you approve the project?",
}


def score(p, s, risk=None, failed=False):
    missing = [
        k
        for k in questions
        if p.get(k) is None or k == "budget" and not p.get("confirmed")
    ]
    contact = any(p.get(k) for k in ("email", "phone", "username"))
    eligible = bool(p.get("requirement")) and p.get("intent") != "excluded"
    signals = dict(
        need=30 if eligible else 0,
        budget=25
        if p.get("confirmed")
        and p.get("currency") == "INR"
        and p.get("budget", 0) >= s.minimum
        else 0,
        timing=20 if p.get("urgent") else 0,
        authority=15 if p.get("decision") else 0,
        contact=10 if contact else 0,
    )
    if not eligible:
        signals = dict.fromkeys(signals, 0)
    total = sum(signals.values())
    label = "Hot" if total >= s.hot else "Warm" if total >= s.warm else "Cold"
    confidence = (
        0.98
        if p.get("intent") == "excluded"
        else round(0.96 - 0.09 * len(missing), 2)
        if eligible and contact
        else 0.35
    )
    if failed:
        confidence = min(0.4, confidence)
    action = (
        "opt_out"
        if risk == "opt-out"
        else "review"
        if risk or confidence < s.threshold or not contact
        else {"Hot": "consultation", "Warm": "followup", "Cold": "park"}[label]
    )
    reason = (
        ", ".join(f"{k} +{v}" for k, v in signals.items() if v)
        or "No verified eligible requirement"
    )
    return dict(
        score=total,
        label=label,
        signals=signals,
        confidence=confidence,
        missing=missing,
        action=action,
        reason=reason,
        risk=risk,
        rubric="1",
        policy=s.model_dump(),
    )


def deliver(body, simulate):
    if simulate:
        raise TimeoutError()


def send(c, i, e, kind, body, s, simulate=False, reply=True):
    key = e.event_id + "." + kind
    if c.execute("select 1 from actions where id=?", (key,)).fetchone():
        return False
    if get(c, i)["status"] in (REVIEW, OPT_OUT, "Closed", BOOKED):
        return False

    def count(k, hours):
        since = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
        return c.execute(
            "select count(*) from actions where lead=? and kind like ? and at>=?",
            (i, k, since),
        ).fetchone()[0]

    if (
        (not reply and count("%", s.hours))
        or (kind == "followup" and count(kind, 168) >= s.followups)
        or (kind == "clarify" and count(kind, 99999) >= s.clarifications)
        or (kind == "consultation" and count(kind, 99999))
    ):
        audit(c, i, e.event_id, "blocked", "Message limit")
        return False
    for n in range(2):
        try:
            deliver(body, simulate)
            break
        except (TimeoutError, ConnectionError) as ex:
            if n:
                failure(c, i, e, "delivery", type(ex).__name__)
                return False
            time.sleep(0.1)
    c.execute("insert into actions values(?,?,?,?,?)", (key, i, kind, body, now()))
    audit(c, i, e.event_id, "simulated " + kind, body)
    return True


def process(c, e, s, target, simulate, retry=False):
    event = e.event_id
    prior = c.execute("select lead from events where id=?", (event,)).fetchone()
    if prior and not retry:
        return dict(get(c, prior[0]), replay=True)
    i = prior[0] if prior else match(c, e, target)
    d = get(c, i)
    p = d["profile"]

    def log(stage, x):
        audit(c, i, event, stage, x)

    log(
        "input",
        dict(
            source=e.source,
            message=e.message,
            provider=s.provider,
            model=s.model,
            prompt=s.prompt,
        ),
    )
    risk = screen(e.message)
    if d["status"] == OPT_OUT:
        return get(c, i)
    if d["status"] in (REVIEW, BOOKED, "Closed") and not risk:
        return get(c, i)
    if d["status"] == "Closed" and risk != "opt-out":
        # Closed sales remain closed while new complaints still require a reviewer.
        c.execute("insert or replace into reviews values(?,?,null)", (i, risk))
        move(c, i, REVIEW, event)
        return get(c, i)
    if d["status"] == REVIEW and risk != "opt-out":
        return get(c, i)
    provider = "screened"
    if not risk:
        move(c, i, QUALIFYING, event)
        data, provider = extract(
            e.message, s, log, lambda stage, x: failure(c, i, e, stage, x)
        )
        for k, v in data.items():
            if k == "evidence":
                p[k] = {**p.get(k, {}), **{a: b for a, b in v.items() if b}}
            elif k == "confirmed" and not data["budget"]:
                continue
            elif v is not None and v != "unknown":
                p[k] = v

        move(c, i, "Scored", event)
    p.update(
        e.model_dump(
            exclude_none=True, exclude={"event_id", "message", "timestamp", "source"}
        )
    )
    p["sources"] = sorted(set(p.get("sources", []) + [e.source]))
    r = score(p, s, risk, provider == "fallback" and s.provider != "fallback")
    r.update(provider=provider, model=s.model, prompt=s.prompt)
    c.execute(
        "update leads set profile=?,result=?,updated=? where id=?",
        (json.dumps(p), json.dumps(r), now(), i),
    )
    log("qualification", {"evidence": p.get("evidence"), "provider": provider})
    log("decision", r)
    a = r["action"]
    if a == "opt_out":
        move(c, i, OPT_OUT, event)
        c.execute("update reviews set resolution='Opted out' where lead=?", (i,))
    elif a == "review":
        move(c, i, REVIEW, event)
        c.execute(
            "insert or replace into reviews values(?,?,null)",
            (i, risk or "Low confidence or missing contact"),
        )
    elif a == "park":
        move(c, i, "Parked", event)
    else:
        if a == "consultation":
            body = "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review."
            next_state = PENDING
        else:
            body = f"Thanks for your {p['service']} enquiry. "
            asked = c.execute(
                "select count(*) from actions where lead=? and kind='followup'", (i,)
            ).fetchone()[0]
            if r["missing"] and asked < s.clarifications:
                body += " ".join(questions[k] for k in r["missing"][:2])
                next_state = AWAITING
            else:
                body += "Would you like to discuss next steps?"
                next_state = SENT
        if not send(c, i, e, a, body, s, simulate):
            next_state = (
                PENDING if a == "consultation" and d["status"] == PENDING else "Parked"
            )
        move(c, i, next_state, event)
    return get(c, i)


def ingest(e, path=None, s=None, target=None, simulate=False):
    for n in range(2):
        try:
            c = db(path)
            try:
                with c:
                    c.execute("begin immediate")
                    return process(c, e, s or settings(), target, simulate)
            finally:
                c.close()
        except sqlite3.OperationalError:
            if n:
                from uuid import uuid4

                Path(f"write-{uuid4().hex}.queue").write_text(
                    json.dumps([e.model_dump(mode="json"), target, now()]),
                    encoding="utf8",
                )
                raise
            time.sleep(0.15)


def recover_spool(c):
    for file in Path.cwd().glob("write-*.queue"):
        try:
            payload, target, at = json.loads(file.read_text(encoding="utf8"))
        except (OSError, ValueError):
            continue
        with c:
            c.execute("begin immediate")
            if not c.execute(
                "select 1 from errors where event=? and stage='CRM'",
                (payload["event_id"],),
            ).fetchone():
                c.execute(
                    "insert into errors values(null,?,?, 'CRM','OperationalError',2,?,0,?)",
                    (target, payload["event_id"], at, json.dumps([payload, target])),
                )
        file.unlink(missing_ok=True)


def retry_error(c, key, s=None, *, token=None):
    with c:
        c.execute("begin immediate")
        if token is not None:
            import access

            actor = access.require(c, token, "retry")
            access.log(c, actor["id"], "Retry error", key)
        row = c.execute(
            "select * from errors where id=? and resolved=0", (key,)
        ).fetchone()
        if not row:
            return
        payload, target = json.loads(row["payload"])
        i = row["lead"]
        last = c.execute(
            "select id from events where lead=? order by rowid desc", (i,)
        ).fetchone()
        if row["stage"] == "CRM":
            process(c, Event(**payload), s or settings(), target, False)
            c.execute("update errors set resolved=1 where id=?", (key,))
            return
        if i and last[0] != row["event"]:
            raise ValueError("A newer event supersedes this failure")
        if i and get(c, i)["status"] == REVIEW and row["stage"] == "model":
            # Keep review locked; retry extraction for the operator only.
            def log(k, x):
                audit(c, i, row["event"], k, x)

            cfg = s or settings()
            log("retry", cfg.model_dump())
            _, provider = extract(payload["message"], cfg, log, lambda *a: None)
            if provider == "fallback":
                raise ValueError("Model still unavailable")
        elif row["stage"] == "delivery":
            state = get(c, i)
            if state["status"] != "Parked":
                raise ValueError("Lead no longer eligible for retry")
            process(c, Event(**payload), s or settings(), target, False, True)
        else:
            raise ValueError("Case already closed or suppressed")
        c.execute("update errors set resolved=1 where id=?", (key,))


def operate(c, i, owner, status, note="", booking=None):
    from contextlib import nullcontext

    own = not c.in_transaction
    with c if own else nullcontext():
        if own:
            c.execute("begin immediate")
        d = get(c, i)
        if status != d["status"]:
            if status not in ("Closed", REVIEW, OPT_OUT, BOOKED):
                raise ValueError("Workflow-only state")
            if status == BOOKED:
                if (
                    not booking
                    or booking[0] not in ("Teams", "Google Meet")
                    or not booking[1].strip()
                ):
                    raise ValueError("Provide platform and proposed time")
                c.execute("insert into bookings values(?,?,?,?)", (i, *booking, now()))
            move(c, i, status, "operator")
            if status == REVIEW:
                c.execute(
                    "insert or replace into reviews values(?,'Manual escalation',null)",
                    (i,),
                )
            if d["status"] == REVIEW:
                c.execute(
                    "update reviews set resolution=? where lead=?", (note or status, i)
                )
        c.execute("update leads set owner=?,updated=? where id=?", (owner, now(), i))
        audit(c, i, "operator", "operator", owner + " " + note)
