import json
import uuid
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from agent import Settings, settings
from crm import Event, db, get, rows
from workflow import BOOKED, OPT_OUT, REVIEW, allowed, ingest, operate, retry_error

st.set_page_config(page_title="LeadPilot AI", page_icon="✈", layout="wide")
st.markdown(
    """<style>
[data-testid=stSidebar]{background:#112a32}
[data-testid=stSidebar] *{color:#ecfaf6!important}
[data-testid=stSidebar] label{padding:6px}
[data-testid=stMetric]{background:white;border:1px solid #dbe4e6;border-radius:15px;padding:16px}
[data-testid=stMetricValue]{font-weight:650;letter-spacing:-1px}
h1,h2,h3{letter-spacing:-.04em}
.block-container{padding-top:3.8rem;max-width:1440px}
</style>""",
    unsafe_allow_html=True,
)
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
with st.sidebar:
    st.title("◢ LeadPilot AI")
    st.caption("SALES WORKSPACE")
    page = st.radio("Navigation", pages, label_visibility="collapsed")
    st.divider()
    st.write("◉  Local CRM · Simulation")
    st.caption("Synthetic enquiries only")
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
    st.subheader(f"#{i}  ·  {flat(d)['Customer']}")
    st.write(
        f"**{r['label']} · {r['score']}/100**   /   {d['status']}   /   {r['confidence']:.0%} confidence"
    )
    st.progress(r["score"])
    st.write(r["reason"])
    st.caption(
        f"{r['provider']} · {r['model']} · {r['prompt']}   /   Recommended action · {r['action']}"
    )
    for x in table("select * from actions where lead=? order by at desc", i):
        st.info("Simulated   ·   " + x["body"])
    for x in table("select * from bookings where lead=?", i):
        st.success(f"Simulation only · {x['platform']} · {x['proposed']}")
    with st.expander(
        "Qualification, evidence and scoring", expanded=page == "AI analysis"
    ):
        a, b = st.columns(2)
        a.json(d["profile"])
        b.json(r)
    if d["status"] not in (OPT_OUT, REVIEW, BOOKED, "Closed"):
        with st.form("reply", clear_on_submit=True):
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
        with st.form("booking"):
            platform = st.selectbox("Customer preference", ["Teams", "Google Meet"])
            when = st.text_input("Proposed time and zone")
            if st.form_submit_button("Record simulated booking") and when.strip():
                operate(c, i, d["owner"], BOOKED, booking=(platform, when))
                st.rerun()
    with st.form("assign"):
        a, b = st.columns(2)
        owner = a.text_input("Owner", d["owner"])
        status = b.selectbox(
            "Status",
            [d["status"]]
            + [x for x in allowed(d["status"]) if x in (OPT_OUT, REVIEW, "Closed")],
        )
        note = st.text_input("Review notes · choose Closed to resolve")
        if st.form_submit_button("Save changes"):
            operate(c, i, owner, status, note)
            st.rerun()
    st.dataframe(
        table("select at,stage,detail from history where lead=? order by id desc", i),
        hide_index=True,
    )


st.caption("WORKSPACE    /    " + page.upper())
st.title(page)
if page == pages[0]:
    st.caption("All channels   •   All time   •   " + s.provider + " / " + s.prompt)
    for names, values in [
        (
            ["Total leads", "🔥 Hot", "☀ Warm", "❄ Cold"],
            [len(leads)]
            + [
                sum(d["result"]["label"] == label for d in leads)
                for label in ["Hot", "Warm", "Cold"]
            ],
        ),
        (
            ["Needs review", "Follow-ups", "Simulated bookings", "Open errors"],
            [
                count("reviews where resolution is null"),
                count("actions where kind='followup'"),
                count("bookings"),
                count("errors where resolved=0"),
            ],
        ),
    ]:
        for col, k, v in zip(st.columns(4), names, values):
            col.metric(k, v)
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
                color_discrete_sequence=["#118575", "#f0ab56"],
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
                    color_discrete_sequence=["#118575", "#f0ab56"],
                ).update_layout(height=280, margin=dict(t=10, b=10))
            )
        st.subheader("Recent activity")
        st.dataframe(
            table("select at,lead,stage,detail from history order by id desc limit 12"),
            hide_index=True,
        )
    else:
        st.info("Open Lead simulator to capture your first enquiry.")
elif page == pages[1]:
    examples = json.loads(Path("data/development_leads.json").read_text())
    for col, (k, v) in zip(st.columns(len(examples)), examples.items()):
        if col.button(k):
            st.session_state.msg = v
            st.session_state.mail = k.lower() + "@example.com"
            st.session_state.handle = "demo_" + k.lower().replace("-", "")
    with st.form("input"):
        source = st.radio("Channel", ["website", "instagram"], horizontal=True)
        a, b = st.columns(2)
        payload = dict(
            name=a.text_input("Name"),
            email=a.text_input("Email", key="mail"),
            phone=a.text_input("Phone"),
            company=b.text_input("Company"),
            username=b.text_input("Instagram handle", key="handle"),
            location=b.text_input("Location"),
        )
        msg = st.text_area("Message", key="msg")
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
    if page == pages[5]:
        st.dataframe(
            table(
                "select lead,reason,owner from reviews join leads on lead=id where resolution is null"
            )
        )
        leads = [d for d in leads if d["status"] == REVIEW]
    q = st.text_input("Search leads").lower()
    leads = [d for d in leads if q in json.dumps(d, ensure_ascii=False).lower()]
    for col, k in zip(st.columns(3), ["Source", "Class", "Status"]):
        val = col.selectbox(
            k, ["All"] + sorted({v for d in leads for v in flat(d)[k].split(", ")})
        )
        if val != "All":
            leads = [d for d in leads if val in flat(d)[k].split(", ")]
    if leads:
        df = pd.DataFrame(map(flat, leads))
        st.dataframe(df, hide_index=True)
        st.download_button(
            "Export CSV",
            df.replace(r"^([=@+\-])", r"'\1", regex=True).to_csv(index=False),
            "leads.csv",
        )
        detail(get(c, st.selectbox("Lead ID", [d["id"] for d in leads])))
    else:
        st.info("No matching enquiries.")
elif page == pages[4]:
    groups = sorted(set(d["status"] for d in leads))
    cols = st.columns(3)
    for n, status in enumerate(groups):
        with cols[n % 3].container(border=True):
            st.subheader(status)
            st.caption("Next · " + (", ".join(allowed(status)) or "Terminal"))
            for d in leads:
                if d["status"] == status:
                    st.write(
                        f"#{d['id']} · {flat(d)['Customer']} · {d['result']['score']} pts"
                    )
elif page == pages[6]:
    st.dataframe(table("select * from history order by id desc"), hide_index=True)
elif page == pages[7]:
    report = Path("docs/evaluation_report.md")
    if report.exists():
        st.markdown(report.read_text(encoding="utf8"))
        for f in Path("evaluation").glob("*.png"):
            st.image(str(f))
        st.json(
            json.loads(Path("evaluation/comparison.json").read_text()), expanded=False
        )
    else:
        st.info("Run the evaluation commands in README.")
elif page == pages[8]:
    from workflow import recover_spool

    recover_spool(c)
    for x in table(
        "select id,lead,event,stage,reason,attempts,at,resolved from errors order by id desc"
    ):
        st.write(x)
        if not x["resolved"] and st.button("Retry", key=x["id"]):
            try:
                retry_error(c, x["id"])
                st.rerun()
            except ValueError as ex:
                st.warning(str(ex))
else:
    with st.form("settings"):
        data = s.model_dump()
        for k, v in data.items():
            opts = {
                "provider": ["local", "ollama", "gemini", "fallback"],
                "prompt": ["v1", "v2"],
            }.get(k)
            data[k] = (
                st.selectbox(k, opts, index=opts.index(v))
                if opts
                else st.text_input(k, v)
                if isinstance(v, str)
                else st.number_input(k, value=v)
            )
        if st.form_submit_button("Apply to future events"):
            try:
                cfg = Settings(**data)
                if cfg.hot <= cfg.warm:
                    raise ValueError("Hot must exceed Warm")
                Path("settings.json").write_text(cfg.model_dump_json())
                st.rerun()
            except ValueError as ex:
                st.error(str(ex))
c.close()
