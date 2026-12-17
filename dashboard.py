import json
import uuid
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

import panels as ui
import workspace
from agent import Settings, settings
from crm import Event, db, get, rows
from workflow import BOOKED, OPT_OUT, REVIEW, allowed, ingest, operate, retry_error

st.set_page_config(page_title="LeadPilot AI", page_icon="✈", layout="wide")
workspace.theme()
st.html("<style>" + Path("sections.css").read_text(encoding="utf8") + "</style>")
pages = [
    "Overview",
    "Lead simulator",
    "Lead management",
    "AI analysis",
    "Sales pipeline",
    "Human review",
    "Activity & audit",
    "Evaluation lab",
    "Error queue",
    "Settings",
]
page = workspace.nav(pages)
c = db()
s = settings()
leads = [get(c, r[0]) for r in c.execute("select id from leads order by updated desc")]


def table(q, *a):
    return rows(c, q, *a)


def count(name):
    return c.execute("select count(*) from " + name).fetchone()[0]


def flat(d):
    p = d["profile"]
    r = d["result"]
    return dict(
        ID=d["id"],
        Customer=p.get("name") or p.get("username") or p.get("email", "Anonymous"),
        Source=", ".join(p["sources"]),
        Class=r["label"],
        Score=r["score"],
        Status=d["status"],
        Owner=d["owner"],
        Updated=d["updated"][:16],
    )


def detail(d):
    i = d["id"]
    r = d["result"]
    ui.leadcard(d, flat(d)["Customer"])
    st.caption(f"{r['provider']} · {r['model']} · {r['prompt']}   /   {r['reason']}")
    if page == pages[5]:
        reason = table("select reason from reviews where lead=?", i)
        if reason:
            st.warning(reason[0]["reason"], icon=":material/shield:")
        with st.container(border=True):
            ui.section("Latest enquiry", "Inbound")
            st.text(
                json.loads(
                    table(
                        "select payload from events where lead=? order by rowid desc limit 1",
                        i,
                    )[0]["payload"]
                )["message"]
            )
    if page == pages[3]:
        ui.analysis(d)
    else:
        with st.expander("Qualification and evidence", icon=":material/analytics:"):
            ui.analysis(d)
    for x in table("select * from actions where lead=? order by at desc", i):
        with st.container(border=True):
            ui.section(x["kind"].title(), "Simulated", "blue")
            st.text(x["body"])
    for x in table("select * from bookings where lead=?", i):
        st.success(f"Simulation only · {x['platform']} · {x['proposed']}")
    if d["status"] not in (OPT_OUT, REVIEW, BOOKED, "Closed"):
        with st.form(f"reply-{i}", clear_on_submit=True):
            msg = st.text_input("Simulate customer clarification")
            if st.form_submit_button("Process reply") and msg.strip():
                ingest(
                    Event(
                        event_id=uuid.uuid4().hex,
                        source=d["profile"]["sources"][0],
                        message=msg,
                    ),
                    target=i,
                )
                st.rerun()
    if BOOKED in allowed(d["status"]):
        with st.form(f"booking-{i}"):
            platform = st.selectbox("Customer preference", ["Teams", "Google Meet"])
            when = st.text_input("Proposed time and zone")
            if st.form_submit_button("Record simulated booking") and when.strip():
                operate(c, i, d["owner"], BOOKED, booking=(platform, when))
                st.rerun()
    with st.form(f"assign-{i}"):
        ui.section("Assignment and resolution")
        a, b = st.columns(2)
        owner = a.text_input("Owner", d["owner"])
        status = b.selectbox(
            "Status",
            [d["status"]]
            + [x for x in allowed(d["status"]) if x in (OPT_OUT, REVIEW, "Closed")],
        )
        note = st.text_input("Review notes · choose Closed to resolve")
        if st.form_submit_button("Save changes", type="primary"):
            operate(c, i, owner, status, note)
            st.rerun()
    with st.expander("Lead history", icon=":material/history:"):
        ui.timeline(
            table("select * from history where lead=? order by id desc", i),
            f"history-{i}",
        )


if page != pages[0]:
    idx = pages.index(page)
    ui.heading(
        page,
        idx,
        [
            "",
            "Test a fictional enquiry from first contact to qualification.",
            "Find a lead, update ownership or continue a conversation.",
            "Inspect the evidence behind each qualification decision.",
            "Track leads by their current workflow stage.",
            "Review escalated enquiries and record a resolution.",
            "Trace decisions, messages and status changes in UTC.",
            "Compare prompt runs on the same synthetic enquiries.",
            "Inspect failed operations and retry eligible cases.",
            "Configure how future enquiries are qualified and routed.",
        ][idx],
    )
if page == pages[0]:
    activity = workspace.render(leads, flat, count, table, pages)
    with activity:
        if leads:
            a, b = st.columns([2, 1])
            with a.container(border=True):
                st.subheader("Inbound activity")
                fig = px.bar(
                    table(
                        "select substr(at,1,10) as Day, source as Channel,count(*) as Events from events group by 1,2 order by 1"
                    ),
                    x="Day",
                    y="Events",
                    color="Channel",
                    color_discrete_sequence=["#f45916", "#ffb188"],
                )
                st.plotly_chart(fig.update_layout(height=280, margin=dict(t=10, b=10)))
            with b.container(border=True):
                st.subheader("Lead sources")
                st.plotly_chart(
                    px.pie(
                        table(
                            "select source,count(distinct lead) as total from events group by source"
                        ),
                        names="source",
                        values="total",
                        hole=0.68,
                        color_discrete_sequence=["#f45916", "#ffb188"],
                    ).update_layout(height=280, margin=dict(t=10, b=10))
                )
            st.subheader("Recent activity")
            st.dataframe(
                table(
                    "select at,lead,stage,detail from history order by id desc limit 12"
                ),
                hide_index=True,
            )
        else:
            st.info("Open Lead simulator to capture your first enquiry.")
elif page == pages[1]:
    examples = json.loads(Path("data/development_leads.json").read_text())
    ui.section("Try an example", "Simulation")
    with st.container(key="scenarios"):
        for col, (k, v) in zip(
            st.columns([1, 1, 1, 1.5, 1.2], gap="small"), examples.items()
        ):
            if col.button(k, width="stretch"):
                st.session_state.msg = v
                st.session_state.mail = k.lower() + "@example.com"
                st.session_state.handle = "demo_" + k.lower().replace("-", "")
                st.session_state.pop("current", None)
    with st.form("input"):
        ui.section("Customer details", "Synthetic only", "blue")
        source = st.radio("Channel", ["website", "instagram"], horizontal=True)
        a, b = st.columns(2)
        payload = dict(
            name=a.text_input("Name", placeholder="Mira Shah"),
            email=a.text_input("Email", key="mail"),
            phone=a.text_input("Phone"),
            company=b.text_input("Company", placeholder="Example Retail"),
            username=b.text_input("Instagram handle", key="handle"),
            location=b.text_input("Location"),
        )
        msg = st.text_area(
            "Customer message",
            key="msg",
            placeholder="Describe the project, budget and timeline…",
        )
        if st.form_submit_button("Qualify lead", type="primary"):
            try:
                st.session_state.current = ingest(
                    Event(
                        event_id=uuid.uuid4().hex,
                        source=source,
                        message=msg,
                        **{k: v for k, v in payload.items() if v},
                    )
                )["id"]
            except ValueError as ex:
                st.error(str(ex))
    if st.session_state.get("current"):
        detail(get(c, st.session_state.current))
elif page in (pages[2], pages[3], pages[5]):
    review = page == pages[5]
    analysis = page == pages[3]
    if review:
        leads = [d for d in leads if d["status"] == REVIEW]
        ui.stats(
            ("Open reviews", len(leads)),
            ("Unassigned", sum(d["owner"] == "Unassigned" for d in leads)),
            ("Resolved", count("reviews where resolution is not null")),
        )
    elif not analysis:
        ui.stats(
            ("All leads", len(leads)),
            *(
                (label, sum(x["result"]["label"] == label for x in leads))
                for label in ("Hot", "Warm", "Cold")
            ),
        )
    if leads:
        a, b, csv = st.columns([3, 1.35, 1.4])
        q = a.text_input(
            "Search leads",
            placeholder="Search leads…",
            icon=":material/search:",
            label_visibility="collapsed",
        ).lower()
        with b.popover("Filter", icon=":material/filter_alt:", width="stretch"):
            for k in ["Source", "Class", "Status"]:
                val = st.selectbox(
                    k,
                    ["All"]
                    + sorted({v for d in leads for v in flat(d)[k].split(", ")}),
                )
                if val != "All":
                    leads = [d for d in leads if val in flat(d)[k].split(", ")]
        leads = [d for d in leads if q in json.dumps(d, ensure_ascii=False).lower()]
        if leads:
            df = pd.DataFrame(map(flat, leads))
            csv.download_button(
                "Export",
                df.replace(r"^([=@+\-])", r"'\1", regex=True).to_csv(index=False),
                "leads.csv",
                icon=":material/download:",
                width="stretch",
            )
            if not analysis and not review:
                ui.section("Lead directory", f"{len(leads)} results", "blue")
                ui.directory(df.to_dict("records"))
            names = {d["id"]: flat(d)["Customer"] for d in leads}
            selected = st.selectbox(
                "Select lead",
                list(names),
                format_func=lambda i: f"#{i}  ·  {names[i]}",
                key=f"select-{page}",
            )
            detail(get(c, selected))
        else:
            ui.empty(
                "No matching enquiries", "Try another name or clear your filters.", 2
            )
    else:
        ui.empty(
            "All caught up" if review else "No leads yet",
            "No reviews are waiting."
            if review
            else "Start with an example in Lead simulator.",
        )
elif page == pages[4]:
    groups = [
        v
        for v in [
            "Consultation Pending",
            "Awaiting Clarification",
            "Follow-up Sent",
            "Handed Over",
            "Consultation Booked",
            "Parked",
            "Closed",
            "Opted-out",
        ]
        if any(d["status"] == v for d in leads)
    ]
    groups += sorted({d["status"] for d in leads} - set(groups))
    ui.stats(
        ("Total leads", len(leads)),
        ("Occupied stages", len(groups)),
        ("Bookings", count("bookings")),
    )
    if not groups:
        ui.empty("Empty pipeline", "Qualify a lead to start tracking progress.", 4)
    cols = st.columns(2)
    for n, status in enumerate(groups):
        group = [d for d in leads if d["status"] == status]
        with cols[n % 2].container(key=f"lane-{n}"):
            ui.section(status, len(group), ["orange", "blue", "purple", "green"][n % 4])
            for d in group:
                ui.leadcard(d, flat(d)["Customer"], True)
            st.caption("Next · " + (", ".join(allowed(status)) or "Terminal"))
    if groups:
        st.button(
            "Manage leads",
            icon=":material/arrow_forward:",
            on_click=workspace.go,
            args=(pages[2],),
        )
elif page == pages[6]:
    events = table("select * from history order by id desc")
    ui.stats(
        ("Log entries", len(events)),
        ("Decisions", sum(x["stage"] == "decision" for x in events)),
        ("Model attempts", sum(x["stage"] == "model" for x in events)),
    )
    a, b = st.columns([2, 1])
    q = a.text_input(
        "Search events",
        placeholder="Lead ID, event or detail",
        icon=":material/search:",
    ).lower()
    kind = b.selectbox("Stage", ["All"] + sorted({x["stage"] for x in events}))
    filtered = [
        x
        for x in events
        if (kind == "All" or x["stage"] == kind) and q in str(x).lower()
    ]
    ui.section("Event history", f"{len(filtered)} entries", "blue")
    ui.timeline(filtered, "log-range")
elif page == pages[7]:
    report = Path("docs/evaluation_report.md")
    if report.exists() and Path("evaluation/comparison.json").exists():
        runs = json.loads(Path("evaluation/comparison.json").read_text())
        v = (
            st.segmented_control(
                "Prompt run",
                list(runs),
                default=list(runs)[0],
                selection_mode="single",
                format_func=lambda v: "Prompt " + v.upper(),
            )
            or list(runs)[0]
        )
        run = runs[v]
        m = run["metrics"]
        ui.stats(
            *[
                (name, f"{m[k]:.2%}")
                for name, k in [
                    ("Accuracy", "accuracy"),
                    ("Hot recall", "hot_recall"),
                    ("Macro F1", "macro_f1"),
                    ("Routing", "route"),
                ]
            ]
        )
        a, b, d = st.tabs(["Run details", "Comparison", "Full report"])
        with a:
            ui.section(
                "Qualification quality",
                f"{run['cases']} cases · {run['events']} events",
                "blue",
            )
            bars = ""
            for label, k in [
                ("Raw model service match", "raw_service"),
                ("Validated field accuracy", "extraction"),
                ("Duplicate handling", "duplicate"),
                ("Opt-out handling", "opt"),
            ]:
                bars += f'<div class="line">{label}<b>{m[k]:.2%}</b></div><div class="track"><div style="width:{m[k] * 100}%"></div></div>'
            st.html('<div class="box">' + bars + "</div>")
            st.caption(
                f"Mean latency · {m['mean_ms']:.0f} ms   /   Fallback cases · {run['fallback_cases']}"
            )
            with st.expander("Run data"):
                st.json(run)
        with b:
            for f in Path("evaluation").glob("*.png"):
                st.image(str(f))
        with d:
            st.markdown(report.read_text(encoding="utf8"))
    else:
        ui.empty("No runs yet", "Run the evaluation commands in README.", 7)
elif page == pages[8]:
    from workflow import recover_spool

    recover_spool(c)
    errors = table(
        "select id,lead,event,stage,reason,attempts,at,resolved from errors order by id desc"
    )
    done = sum(x["resolved"] for x in errors)
    ui.stats(
        ("Open errors", len(errors) - done),
        ("Resolved", done),
        ("Total logged", len(errors)),
    )
    if not errors:
        ui.empty(
            "No errors to review",
            "Failed operations will appear here with their retry history.",
        )
    for x in errors:
        with st.container(border=True):
            ui.section(
                f"#{x['id']} · {x['stage']}",
                "Resolved" if x["resolved"] else "Open",
                "green" if x["resolved"] else "orange",
            )
            st.text(x["reason"])
            st.caption(
                f"Lead {x['lead']} · Event {x['event']} · {x['attempts']} attempts · {x['at']}"
            )
            if not x["resolved"] and st.button(
                "Retry", key=x["id"], icon=":material/refresh:"
            ):
                try:
                    retry_error(c, x["id"])
                    st.rerun()
                except ValueError as ex:
                    st.warning(str(ex))
else:
    if st.session_state.pop("saved", False):
        st.success("Settings saved for future enquiries.")
    data = s.model_dump()
    with st.form("settings"):
        ui.section("AI provider", s.provider.title(), "green")
        a, b = st.columns(2)
        for col, k, opts in [
            (a, "provider", ["local", "ollama", "gemini", "fallback"]),
            (b, "prompt", ["v1", "v2"]),
        ]:
            data[k] = col.selectbox(k.title(), opts, index=opts.index(data[k]))
        data["model"] = st.text_input("Model name or local file", data["model"])
        st.divider()
        for label, fields in [
            (
                "Scoring rules",
                [
                    ("hot", "Hot score"),
                    ("warm", "Warm score"),
                    ("minimum", "Minimum budget (INR)"),
                    ("days", "Near-term window (days)"),
                    ("threshold", "Confidence threshold (0–1)"),
                ],
            ),
            (
                "Message limits",
                [
                    ("followups", "Follow-ups per week"),
                    ("clarifications", "Clarification messages"),
                    ("hours", "Proactive interval (hours)"),
                ],
            ),
        ]:
            ui.section(label)
            for j, (k, name) in enumerate(fields):
                if j % 2 == 0:
                    cols = st.columns(2)
                data[k] = cols[j % 2].number_input(name, value=data[k])
            st.divider()
        if st.form_submit_button("Save settings", type="primary"):
            try:
                cfg = Settings(**data)
                if cfg.hot <= cfg.warm:
                    raise ValueError("Hot must exceed Warm")
                Path("settings.json").write_text(cfg.model_dump_json())
                st.session_state.saved = True
                st.rerun()
            except ValueError as ex:
                st.error(str(ex))
c.close()
