import secrets
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

import access as a
from agent import Settings
from crm import Event, db
from workflow import ingest


@pytest.mark.parametrize("role", a.ROLES)
def test_pages(tmp_path, monkeypatch, role):
    path = tmp_path / "ui.db"
    monkeypatch.setenv("CRM_DB", str(path))
    c = db(path)
    a.init(c)
    pw = secrets.token_urlsafe(24)
    a.create(c, None, "Test", "admin@example.com", a.ADMIN, pw)
    admin = a.authenticate(c, "admin@example.com", pw)
    email = "admin@example.com"
    if role != a.ADMIN:
        email = "test@example.com"
        temp = secrets.token_urlsafe(24)
        a.create(c, admin, "Employee", email, role, temp)
        a.change_password(c, a.authenticate(c, email, temp), temp, pw)
    d = ingest(
        Event(
            event_id="ui", source="website", message="website", email="ui@example.com"
        ),
        path,
        Settings(provider="fallback"),
    )
    if role == a.EXEC:
        a.edit(c, admin, d["id"], d["status"], assignee=2)
    app = AppTest.from_file(
        str(Path("dashboard.py").resolve()), default_timeout=60
    ).run()
    assert not app.exception and not app.sidebar.radio
    app.text_input[0].set_value(email)
    app.text_input[1].set_value(pw)
    next(b for b in app.button if b.label == "Sign in").click().run()
    assert not app.exception
    assert len(app.sidebar.radio[0].options) == len(a.PAGES[role])
    for mode in ["dark", "light"]:
        app.button(key="choose_" + mode).click().run()
        for page in app.sidebar.radio[0].options:
            app.sidebar.radio[0].set_value(page).run()
            assert not app.exception, page
            assert app.session_state.display_mode == mode
            if role in [a.EXEC, a.ANALYST]:
                assert not app.get("download_button")
    next(b for b in app.button if b.label == "Sign out").click().run()
    assert not app.sidebar.radio and not app.exception
    c.close()


def test_employee_onboarding(tmp_path, monkeypatch):
    path = tmp_path / "employees.db"
    monkeypatch.setenv("CRM_DB", str(path))
    c = db(path)
    a.init(c)
    root = secrets.token_urlsafe(24)
    first = secrets.token_urlsafe(24)
    final = secrets.token_urlsafe(24)
    a.create(c, None, "Test", "admin@example.com", a.ADMIN, root)
    app = AppTest.from_file(
        str(Path("dashboard.py").resolve()), default_timeout=40
    ).run()

    def fill(label, value):
        next(w for w in app.text_input if w.label == label).set_value(value)

    def click(label):
        next(w for w in app.button if w.label == label).click().run()
        assert not app.exception

    def login(email, password):
        fill("Work email", email)
        fill("Password", password)
        click("Sign in")

    login("admin@example.com", root)
    app.sidebar.radio[0].set_value("User management").run()
    fill("Employee name", "New Rep")
    fill("Work email", "rep@example.com")
    fill("Temporary passphrase · 15+ characters", first)
    click("Create account")
    assert c.execute("select count(*) from staff").fetchone()[0] == 2
    click("Sign out")
    login("rep@example.com", first)
    assert not app.sidebar.radio
    fill("Current password", first)
    fill("New passphrase · 15+ characters", final)
    fill("Confirm passphrase", final)
    click("Change password")
    login("rep@example.com", final)
    assert "Settings" not in app.sidebar.radio[0].options
    assert "Lead management" in app.sidebar.radio[0].options
    c.close()
