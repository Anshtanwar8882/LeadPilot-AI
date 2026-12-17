import secrets

import pytest
from fastapi.testclient import TestClient

import access as a
from agent import Settings
from api import app
from crm import Event, db
from workflow import ingest


@pytest.fixture
def staff(tmp_path, monkeypatch):
    path = tmp_path / "roles.db"
    monkeypatch.setenv("CRM_DB", str(path))
    monkeypatch.setattr("agent.settings", lambda: Settings(provider="fallback"))
    c = db(path)
    a.init(c)
    password = secrets.token_urlsafe(24)
    tokens = {}
    for i, role in enumerate(a.ROLES):
        mail = f"user{i}@example.com"
        a.create(c, tokens.get(a.ADMIN), role, mail, role, password)
        t = a.authenticate(c, mail, password)
        if i:
            with pytest.raises(PermissionError):
                a.require(c, t)
            new = secrets.token_urlsafe(24)
            assert a.change_password(c, t, password, new)
            assert not a.session(c, t)
            t = a.authenticate(c, mail, new)
        tokens[role] = t
    yield c, tokens
    c.close()


def test_matrix(staff):
    c, t = staff
    for role, token in t.items():
        for i in range(11):
            if i in a.PAGES[role]:
                assert a.authorize_page(c, token, i)["role"] == role
            else:
                with pytest.raises(PermissionError):
                    a.authorize_page(c, token, i)
        for p, roles in a.PERMISSIONS.items():
            if role not in roles:
                with pytest.raises(PermissionError):
                    a.require(c, token, p)
    with pytest.raises(PermissionError):
        a.create(
            c, None, "Other", "other@example.com", a.ADMIN, secrets.token_urlsafe(24)
        )
    with pytest.raises(PermissionError):
        a.update(c, t[a.MANAGER], 3, a.ADMIN, True)
    with pytest.raises(ValueError):
        a.update(c, t[a.ADMIN], 1, a.ADMIN, False)
    with pytest.raises(PermissionError):
        a.visible(c, t[a.ANALYST])


def test_assignments(staff):
    c, t = staff
    e = Event(
        event_id="new", message="website", email="shop@example.com", source="website"
    )
    d = ingest(e, s=Settings(provider="fallback"))
    i = d["id"]
    rep = t[a.EXEC]
    assert not a.visible(c, rep)
    with pytest.raises(PermissionError):
        a.edit(c, rep, i, "Closed")
    with pytest.raises(PermissionError):
        a.submit(c, rep, e.model_copy(update={"event_id": "other"}))
    with pytest.raises(PermissionError):
        a.submit(c, rep, e, target=i)
    a.edit(c, t[a.MANAGER], i, d["status"], assignee=3)
    assert a.visible(c, rep)[0]["id"] == i
    with pytest.raises(PermissionError):
        a.edit(c, rep, i, "Closed", assignee=2)
    a.edit(c, rep, i, "Closed")
    assert a.activity(c, rep)[0]["action"] == "Updated · Closed"
    a.update(c, t[a.ADMIN], 3, a.EXEC, False)
    assert not a.session(c, rep)
    assert a.visible(c, t[a.MANAGER])[0]["owner"] == "Unassigned"


def test_throttle_expiry_and_reset(staff):
    c, t = staff
    for _ in range(6):
        assert not a.authenticate(c, "user1@example.com", "invalid")
    assert c.execute("select count(*) from attempts").fetchone()[0] == 5
    a.update(c, t[a.ADMIN], 3, a.EXEC, True, secrets.token_urlsafe(24))
    assert not a.session(c, t[a.EXEC])
    a.logout(c, t[a.MANAGER])
    assert not a.session(c, t[a.MANAGER])
    with c:
        c.execute("update sessions set seen=0")
    assert not a.session(c, t[a.ADMIN])
    assert (
        c.execute("select password from staff").fetchone()[0].startswith("$argon2id$")
    )


def test_webhook(staff):
    c, t = staff
    client = TestClient(app)
    payload = dict(message="Stop contacting me", source="website", event_id="stop")
    assert client.post("/webhook", json=payload).status_code == 401
    key = a.rotate(c, t[a.ADMIN])
    headers = {"Authorization": "Bearer " + key}
    assert client.post("/webhook", json=payload, headers=headers).json() == {
        "accepted": True,
        "replay": False,
    }
    assert client.post("/webhook", json=payload, headers=headers).json()["replay"]
    a.rotate(c, t[a.ADMIN])
    assert client.post("/webhook", json=payload, headers=headers).status_code == 401
