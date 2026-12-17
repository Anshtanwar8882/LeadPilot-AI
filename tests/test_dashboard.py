from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_pages(tmp_path, monkeypatch):
    from agent import Settings
    from crm import Event
    from workflow import ingest

    path = tmp_path / "ui.db"
    monkeypatch.setenv("CRM_DB", str(path))
    ingest(
        Event(
            event_id="ui", source="website", message="website", email="ui@example.com"
        ),
        path,
        Settings(provider="fallback"),
    )
    app = AppTest.from_file(
        str(Path("dashboard.py").resolve()), default_timeout=60
    ).run()
    for mode in ["dark", "light"]:
        app.button(key="choose_" + mode).click().run()
        for page in app.sidebar.radio[0].options:
            app.sidebar.radio[0].set_value(page).run()
            assert not app.exception, page
            assert app.session_state.display_mode == mode
