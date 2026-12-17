import json
from datetime import datetime
from html import escape

import streamlit as st


def safe(v):
    return escape(str(v if v is not None else "—"))


def badge(v, color="orange"):
    return f'<span class="pill {color}">{safe(v)}</span>'


def heading(title, i, caption):
    st.html(
        f'<div class="pagehead"><i class="symbol-{i}"></i><div><div class="head">{safe(title)}</div><div class="hint">{safe(caption)}</div></div></div>'
    )


def section(title, tag="", color="orange"):
    st.html(
        f'<div class="rowtitle">{safe(title)}{badge(tag, color) if tag else ""}</div>'
    )


def stats(*pairs):
    st.html(
        '<div class="statrow">'
        + "".join(
            f'<div class="minicard"><span>{safe(k)}</span><strong>{safe(v)}</strong></div>'
            for k, v in pairs
        )
        + "</div>"
    )


def empty(title, sub, i=5):
    st.html(
        f'<div class="box blank"><i class="symbol-{i}"></i><strong>{safe(title)}</strong><div class="hint">{safe(sub)}</div></div>'
    )


def leadcard(d, name, compact=False):
    r = d["result"]
    letters = "".join(x[0] for x in name.split()[:2]).upper()
    tone = ["purple", "green", "blue", "orange"][d["id"] % 4]
    meta = (
        f"#{d['id']} · {d['owner']}"
        if compact
        else f"#{d['id']} · {d['status']} · {d['owner']}"
    )
    st.html(f"""<div class="{"mini" if compact else "box"} profile">
 <div class="person"><span class="initial {tone}">{safe(letters)}</span><div><b>{safe(name)}</b><div class="hint">{safe(meta)}</div></div>{badge(r["label"], r["label"])}</div>
 <div class="line"><span>Lead score</span><b>{r["score"]} / 100</b></div>
 <div class="track"><div style="width:{r["score"]}%"></div></div>
 {"" if compact else '<div class="line"><b>' + safe(r["action"].replace("_", " ").title()) + "</b>" + badge(f"{r['confidence']:.0%} confidence", "blue") + "</div>"}
 </div>""")


def analysis(d):
    r, p = d["result"], d["profile"]
    points = {
        "need": ("Service fit", 30),
        "budget": ("Budget", 25),
        "timing": ("Timeline", 20),
        "authority": ("Authority", 15),
        "contact": ("Contact", 10),
    }
    bars = ""
    for k, (title, total) in points.items():
        value = r["signals"][k]
        bars += f'<div class="line">{title}<b>{value} / {total}</b></div><div class="track"><div style="width:{100 * value / total}%"></div></div>'
    fields = [
        ("Service", p.get("service")),
        (
            "Budget",
            f"{p['budget']:,.0f} {p.get('currency', '')}"
            if p.get("budget") is not None
            else None,
        ),
        ("Timeline", p.get("timeline")),
        ("Approver", {True: "Yes", False: "No"}.get(p.get("decision"))),
        ("Intent", p.get("intent")),
        ("Risk", r.get("risk")),
    ]
    facts = "".join(f'<div class="line">{k}<b>{safe(v)}</b></div>' for k, v in fields)
    st.html(
        f'<div class="pair"><div class="box"><div class="rowtitle">Score breakdown</div>{bars}</div><div class="box alerts"><div class="rowtitle">Qualification</div>{facts}</div></div>'
    )
    st.caption("Missing fields · " + (", ".join(r["missing"]) or "None"))
    evidence = p.get("evidence") or {}
    if any(evidence.values()):
        st.html(
            '<div class="box alerts"><div class="rowtitle">Message evidence</div>'
            + "".join(
                f'<div class="line">{safe(k.title())}<b>{safe(v)}</b></div>'
                for k, v in evidence.items()
                if v
            )
            + "</div>"
        )
    with st.expander("Full profile and scoring data"):
        st.json(p)
        st.json(r)


def directory(records):
    html = (
        '<div class="lead-list"><table><thead><tr>'
        + "".join(
            f"<th>{x}</th>"
            for x in [
                "Lead",
                "Source",
                "Class",
                "Score",
                "Stage",
                "Updated UTC",
                "Owner",
            ]
        )
        + "</tr></thead><tbody>"
    )
    for r in records:
        html += f"""<tr><td><b>#{r["ID"]} · {safe(r["Customer"])}</b><div class="hint">{safe(r.get("Company",""))}</div></td><td>{safe(r["Source"].title())}</td><td>{badge(r["Class"], r["Class"])}</td><td>{r["Score"]}</td><td>{safe(r["Status"])}</td><td>{safe(r["Updated"].replace("T", " "))}</td><td>{safe(r["Owner"])}</td></tr>"""
    st.html(html + "</tbody></table></div>")


def timeline(events, key):
    if not events:
        empty("No activity found", "Try a different filter.", 6)
        return
    size = 15
    start = 0
    if len(events) > size:
        start = st.selectbox(
            "Events",
            range(0, len(events), size),
            format_func=lambda n: (
                f"{n + 1} – {min(n + size, len(events))} of {len(events)}"
            ),
            key=key,
        )
    for x in events[start : start + size]:
        stage = x["stage"]
        at = datetime.fromisoformat(x["at"]).strftime("%d %b · %H:%M:%S")
        with st.expander(
            f"#{x['lead']}   ·   {stage.title()}   ·   {at} UTC",
            icon={
                "input": ":material/inbox:",
                "model": ":material/auto_awesome:",
                "decision": ":material/analytics:",
                "status": ":material/swap_horiz:",
            }.get(stage, ":material/bolt:"),
        ):
            st.caption("Event " + x["event"] + " · " + x["at"])
            try:
                st.json(json.loads(x["detail"]))
            except ValueError:
                st.text(x["detail"])
