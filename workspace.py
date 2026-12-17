from html import escape
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import streamlit as st

paths = [
    "M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z",
    "M15 21v-2a6 6 0 0 0-12 0v2 M13 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0 M19 9v6m-3-3h6",
    "M6 3h14v18H6z M3 7h4M3 12h4M3 17h4 M15 9a2 2 0 1 1-4 0 2 2 0 1 1 4 0 M10 16q3-6 6 0",
    "M10 3Q10 11 2 12Q10 13 10 21Q11 13 18 12Q11 11 10 3Z M19 2v6M16 5h6",
    "M3 4h18v16H3zM9 4v16M15 4v16M5 8h2m4 0h2m4 0h2",
    "M12 2l9 4v6q0 6-9 10-9-4-9-10V6z M8 12l3 3 5-6",
    "M3 12a9 9 0 1 0 3-6L3 9M3 4v5h5 M12 7v5l4 2",
    "M3 3v18h18M8 16v-5m5 5V6m5 10V9",
    "M12 3L2 21h20z M12 9v5m0 3v.2",
    "M9 3h6l1 3 3 1 3 5-2 2v4l-5 3-3-1-3 1-5-3v-4l-2-2 3-5 3-1z M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0",
]


paths.append(paths[1])


def icon(i):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[i]}"/></svg>'


def set_mode(mode):
    st.session_state.display_mode = mode
    st.query_params["mode"] = mode


def dark():
    return st.session_state.display_mode == "dark"


def chart(fig):
    ink = "#f4f4f7" if dark() else "#202126"
    fig.update_layout(
        template="plotly_dark" if dark() else "plotly_white",
        font_color=ink,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=280,
        margin=dict(t=10, b=10, l=6, r=6),
        legend=dict(orientation="h", y=-0.22, x=0.5, xanchor="center", title_text=""),
    )
    st.plotly_chart(fig, theme=None)


def theme(indices=None):
    if "display_mode" not in st.session_state:
        st.session_state.display_mode = (
            "dark" if st.query_params.get("mode") == "dark" else "light"
        )

    css = Path("workspace.css").read_text(encoding="utf8")
    for i in range(len(paths)):
        pos = list(indices).index(i) if indices and i in indices else 100 + i
        css += (
            f"[data-testid=stSidebar] label[data-testid=stRadioOption]:has(input[value='{pos}']), .symbol-{i}"
            + '{--symbol:url("data:image/svg+xml,'
            + quote(icon(i))
            + '")}'
        )
    for sheet in ["sections.css", "appearance.css", "login.css"] + (
        ["night.css"] if dark() else []
    ):
        css += "\n" + Path(sheet).read_text(encoding="utf8")
    st.html("<style>" + css + "</style>")


def switch():
    with st.container(key="appearance"):
        for col, mode in zip(st.columns(2), ["light", "dark"]):
            col.button(
                mode.title(),
                key="choose_" + mode,
                icon=f":material/{mode}_mode:",
                type="primary"
                if st.session_state.display_mode == mode
                else "secondary",
                width="stretch",
                on_click=set_mode,
                args=(mode,),
            )


def nav(pages, role_switch=None):
    with st.sidebar:
        st.html("""<div class="brand"><i></i>LeadPilot <small>AI</small></div>""")
        switch()
        if role_switch:
            role_switch()
        page = st.radio("Navigation", pages, key="nav", label_visibility="collapsed")
        st.html(
            '<div class="local"><i></i><div><b>Local workspace</b><br><span>Simulation · Synthetic data</span></div></div>'
        )
    return page


def go(page):
    st.session_state.nav = page


def render(leads, flat, count, table, pages):
    a, b, c = st.columns([3, 3.2, 2.3], vertical_alignment="center")
    a.html('<div class="head">Dashboard</div>')
    query = b.text_input(
        "Search recent leads",
        placeholder="Search leads…",
        icon=":material/search:",
        label_visibility="collapsed",
    )
    c.button(
        "New lead",
        icon=":material/add:",
        type="primary",
        width="stretch",
        on_click=go,
        args=(pages[1],),
    )
    overview, activity = st.tabs(["Overview", "Channel activity"])
    with overview:
        n = len(leads)
        hot, warm, cold = [
            sum(d["result"]["label"] == k for d in leads)
            for k in ("Hot", "Warm", "Cold")
        ]
        pending = count("reviews where resolution is null")
        errors = count("errors where resolved=0")
        bookings = count("bookings")
        follow = count("actions where kind='followup'")
        cards = [
            ("Total leads", n, "All channels", f"{hot + warm} hot or warm", "green", 2),
            (
                "Hot leads",
                hot,
                "Score priority",
                f"{hot / max(1, n):.0%} of leads",
                "orange",
                3,
            ),
            ("Follow-ups", follow, "Messages", "Simulated", "blue", 6),
            ("Consultations", bookings, "Bookings", "Simulated", "purple", 4),
        ]
        html = '<div class="metrics">'
        for title, value, sub, tag, color, i in cards:
            html += f'<div class="box"><div class="metric-title">{title}<i class="symbol-{i}"></i></div><div class="number">{value}</div><div class="foot">{sub}<span class="pill {color}">{tag}</span></div></div>'
        html += '</div><div class="panels"><div class="box"><div class="box-title">Pipeline overview<span class="subtle">All time</span></div>'
        for label, v in [
            ("All leads", n),
            ("Hot leads", hot),
            ("Warm leads", warm),
            ("Cold leads", cold),
        ]:
            html += f'<div class="line">{label}<b>{v} &nbsp; <span class="subtle">{v / max(n, 1):.0%}</span></b></div><div class="track"><div style="width:{100 * v / max(1, n)}%"></div></div>'
        html += '</div><div class="box alerts"><div class="box-title">Insights &amp; alerts</div>'
        for label, v, color in [
            (
                "Consultation pending",
                count("leads where status='Consultation Pending'"),
                "orange",
            ),
            (
                "Awaiting clarification",
                count("leads where status='Awaiting Clarification'"),
                "blue",
            ),
            ("Needs human review", pending, "purple"),
            ("Unassigned leads", count("leads where owner='Unassigned'"), "orange"),
            ("Workflow errors", errors, "orange" if errors else "green"),
        ]:
            html += f'<div class="line">{label}<span class="pill {color}">{v if v else "Clear"}</span></div>'
        st.html(html + "</div></div>")
        a, b, c = st.columns([4, 1.9, 1.9], vertical_alignment="center")
        with b.popover("Filter", icon=":material/filter_alt:", width="stretch"):
            source = st.selectbox("Channel", ["All", "website", "instagram"])
            grade = st.selectbox("Classification", ["All", "Hot", "Warm", "Cold"])
        records = [
            flat(d)
            for d in leads
            if (source == "All" or source in d["profile"]["sources"])
            and (grade == "All" or grade == d["result"]["label"])
            and query.lower().strip() in " ".join(map(str, flat(d).values())).lower()
        ]
        a.html(
            f'<div class="box-title" style="margin:0">Recent leads <span class="subtle">{len(records)} results</span></div>'
        )
        c.download_button(
            "Export",
            pd.DataFrame(records)
            .replace(r"^([=@+\-])", r"'\1", regex=True)
            .to_csv(index=False),
            "leadpilot.csv",
            icon=":material/download:",
            width="stretch",
            disabled=not records,
        )
        if records:
            html = (
                '<div class="lead-list"><table><thead><tr>'
                + "".join(
                    f"<th>{k}</th>"
                    for k in [
                        "Lead",
                        "Source",
                        "Class",
                        "Score",
                        "Stage",
                        "Last activity",
                        "Owner",
                    ]
                )
                + "</tr></thead><tbody>"
            )
            for r in records[:10]:
                name = r["Customer"]
                initials = escape("".join(word[0] for word in name.split()[:2]).upper())
                tone = ["purple", "green", "orange", "blue"][r["ID"] % 4]
                html += f"""<tr><td><span class="initial {tone}">{initials}</span><b>{escape(name)}</b><div class="hint">{escape(r.get("Company",""))}</div></td><td>{escape(r["Source"].title())}</td><td><span class="pill {r["Class"]}">{r["Class"]}</span></td><td>{r["Score"]}</td><td>{escape(r["Status"])}</td><td>{r["Updated"].replace("T", " · ")} UTC</td><td>{escape(r["Owner"])}</td></tr>"""
            st.html(html + "</tbody></table></div>")
            st.button(
                "Manage all leads",
                on_click=go,
                args=(pages[2],),
                icon=":material/arrow_forward:",
            )
        else:
            st.info("No matching leads. Adjust the filters or create a new lead.")
    return activity
