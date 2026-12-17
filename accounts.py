import streamlit as st

import access as auth
import panels as ui
import workspace
from crm import db, rows


def reset():
    mode = st.session_state.display_mode
    st.session_state.clear()
    st.session_state.display_mode = mode
    st.rerun()


def login(c):
    with st.container(key="entry"):
        st.html('<div class="brand"><i></i>LeadPilot <small>AI</small></div>')
        workspace.switch()
        with st.form("login", clear_on_submit=True):
            st.html(
                '<div class="welcome"><h1>Welcome back</h1><div class="hint">Sign in to your sales workspace</div></div>'
            )
            email = st.text_input(
                "Work email",
                placeholder="you@company.com",
                autocomplete="username",
                icon=":material/mail:",
                max_chars=160,
            )
            password = st.text_input(
                "Password",
                type="password",
                autocomplete="current-password",
                icon=":material/lock:",
                max_chars=256,
            )
            if st.form_submit_button(
                "Sign in",
                type="primary",
                width="stretch",
                icon=":material/arrow_forward:",
            ):
                key = auth.authenticate(c, email, password)
                if key:
                    st.session_state.auth_token = key
                    st.rerun()
                st.error(
                    "Unable to sign in. Check your details or try again in 15 minutes."
                )
        if not c.execute("select 1 from staff").fetchone():
            st.info(
                "First setup · Run setup-admin.cmd in your LeadPilot-AI folder to create the administrator.",
                icon=":material/key:",
            )
        else:
            st.caption("Forgot your password? Contact your workspace administrator.")
        st.html(
            '<div class="secure">Private workspace &nbsp; · &nbsp; Authorized employees only</div>'
        )


def change(c, token):
    with st.form("new_password", clear_on_submit=True):
        current = st.text_input("Current password", type="password", max_chars=256)
        new = st.text_input(
            "New passphrase · 15+ characters", type="password", max_chars=256
        )
        confirm = st.text_input("Confirm passphrase", type="password", max_chars=256)
        if st.form_submit_button("Change password", type="primary"):
            if new != confirm:
                st.error("The new passwords do not match.")
            else:
                try:
                    auth.change_password(c, token, current, new)
                    reset()
                except ValueError as e:
                    st.error(str(e))
    st.caption(
        "Changing your password signs you out on all devices. An incorrect current password ends this session."
    )


def signout(c, token):
    if st.button("Sign out", icon=":material/logout:", width="stretch"):
        auth.logout(c, token)
        reset()


@st.fragment(run_every="30s")
def expiry(token):
    c = db()
    try:
        if not auth.session(c, token):
            st.rerun()
    finally:
        c.close()


def gate(c):
    token = st.session_state.get("auth_token")
    user = auth.session(c, token, touch=True)
    if not user:
        if token:
            reset()
        login(c)
        st.stop()
    expiry(token)
    if user["reset"]:
        with st.container(key="entry"):
            ui.heading(
                "Set a new password",
                5,
                "Replace your temporary password before continuing.",
            )
            change(c, token)
            signout(c, token)
        st.stop()
    return token, user


def profile(c, token, user):
    with st.sidebar:
        with st.popover(
            "My profile", icon=":material/account_circle:", width="stretch"
        ):
            st.text(user["name"])
            st.caption(user["email"] + " · " + user["role"])
            signout(c, token)
            with st.expander("Account settings"):
                change(c, token)
        st.html(
            '<div class="hint">'
            + ui.safe(user["name"])
            + " · "
            + ui.safe(user["role"])
            + "</div>"
        )


def manage(c, token, user):
    auth.require(c, token, "users")
    people = rows(c, "select id,name,email,role,active,reset from staff order by name")
    ui.stats(
        ("Employees", len(people)),
        ("Active", sum(x["active"] for x in people)),
        ("Admins", sum(x["active"] and x["role"] == auth.ADMIN for x in people)),
    )
    employees, add, history, keys = st.tabs(
        ["Employees", "New account", "Access log", "Webhook"]
    )
    with employees:
        st.dataframe(people, hide_index=True)
        others = {x["id"]: x for x in people if x["id"] != user["id"]}
        if others:
            uid = st.selectbox(
                "Edit employee", list(others), format_func=lambda k: others[k]["email"]
            )
            person = others[uid]
            with st.form(f"access-{uid}", clear_on_submit=True):
                role = st.selectbox(
                    "Role", auth.ROLES, index=auth.ROLES.index(person["role"])
                )
                enabled = st.toggle("Active", value=bool(person["active"]))
                temporary = st.text_input(
                    "Reset password · leave blank to keep",
                    type="password",
                    max_chars=256,
                )
                st.caption(
                    "Saving revokes this employee’s sessions. Deactivation or moving to Analyst releases their leads."
                )
                if st.form_submit_button("Update access", type="primary"):
                    try:
                        auth.update(c, token, uid, role, enabled, temporary)
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))
        else:
            st.caption("Use New account to invite your first team member.")
    with add:
        with st.form("create", clear_on_submit=True):
            name = st.text_input("Employee name", max_chars=65)
            email = st.text_input("Work email")
            role = st.selectbox("Access level", auth.ROLES, index=2)
            password = st.text_input(
                "Temporary passphrase · 15+ characters", type="password", max_chars=256
            )
            st.caption(
                "Share the temporary passphrase privately. The employee must replace it on first login."
            )
            if st.form_submit_button("Create account", type="primary"):
                try:
                    auth.create(c, token, name, email, role, password)
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
    with history:
        st.dataframe(auth.activity(c, token), hide_index=True)
    with keys:
        ui.section("Inbound webhook", "Bearer token")
        st.caption(
            "Generate a key for a trusted sender. Replacing it immediately disables the previous key. Copy it now and store it privately."
        )
        if st.checkbox(
            "I understand existing integrations will need the new key"
        ) and st.button("Generate webhook key"):
            st.code(auth.rotate(c, token))


def summary(c, token, index):
    user = auth.authorize_page(c, token, index)
    if user["role"] == auth.EXEC:
        leads = auth.visible(c, token)
        ui.stats(
            ("Assigned to me", len(leads)),
            ("Hot", sum(d["result"]["label"] == "Hot" for d in leads)),
            ("In review", sum(d["status"] == "Handed Over" for d in leads)),
        )
        ui.section("My leads")
        for d in leads:
            ui.leadcard(d, d["profile"].get("name") or f"Lead {d['id']}", True)
        if not leads:
            ui.empty(
                "No assignments yet",
                "Ask a manager to assign a lead or use the simulator.",
                2,
            )
        return
    groups = rows(
        c,
        "select status,json_extract(result,'$.label') as label,count(*) as n,avg(json_extract(result,'$.score')) as score,avg(json_extract(result,'$.confidence')) as confidence from leads group by status,label",
    )
    total = sum(x["n"] for x in groups)
    ui.stats(
        ("Total leads", total),
        *(
            (label, sum(x["n"] for x in groups if x["label"] == label))
            for label in ["Hot", "Warm", "Cold"]
        ),
    )
    if index == 0 and total:
        ui.section("Lead sources", "Distinct leads", "blue")
        for item in rows(
            c, "select source,count(distinct lead) as n from events group by source"
        ):
            st.progress(
                item["n"] / total, text=f"{item['source'].title()} · {item['n']}"
            )
        ui.section("Current workload")
        ui.stats(
            *[
                (title, sum(x["n"] for x in groups if x["status"] == status))
                for title, status in [
                    ("Waiting", "Awaiting Clarification"),
                    ("In review", "Handed Over"),
                    ("Booked", "Consultation Booked"),
                ]
            ]
        )
        return
    if index == 3 and total:
        ui.section("Model and prompt performance", "Aggregate only", "blue")
        for item in rows(
            c,
            "select json_extract(result,'$.provider') as provider,json_extract(result,'$.prompt') as prompt,count(*) as n,avg(json_extract(result,'$.confidence')) as confidence,avg(json_extract(result,'$.score')) as score from leads group by provider,prompt",
        ):
            st.html(
                f"""<div class="box"><div class="rowtitle">{ui.safe(item["provider"])} · {ui.safe(item["prompt"])}{ui.badge(str(item["n"]) + " leads", "blue")}</div><div class="line">Mean score {item["score"]:.1f} · Mean confidence {item["confidence"]:.0%}</div><div class="track"><div style="width:{100 * item["confidence"]}%"></div></div></div>"""
            )
        st.caption(
            "Confidence is a routing heuristic. See Evaluation lab for measured accuracy."
        )
        return
    ui.section(
        "Stage distribution" if index == 4 else "Qualification by stage",
        "Aggregate only",
        "blue",
    )
    for x in groups:
        st.html(
            f"""<div class="box"><div class="rowtitle">{ui.safe(x["status"])}{ui.badge(x["label"], x["label"])}</div><div class="line">{x["n"]} leads · Mean score {x["score"]:.1f} · Confidence {x["confidence"]:.0%}</div><div class="track"><div style="width:{100 * x["n"] / total}%"></div></div></div>"""
        )
    if not groups:
        ui.empty("No leads yet", "Charts appear after qualification.", 4)
