import sqlite3
from unittest.mock import Mock

import agent
import workflow as w
from agent import Settings
from crm import Event, db


def test_spool(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    real = w.db
    monkeypatch.setattr(w, "db", Mock(side_effect=sqlite3.OperationalError))
    import pytest

    with pytest.raises(sqlite3.OperationalError):
        w.ingest(Event(event_id="disk", source="website", message="hello"))
    monkeypatch.setattr(w, "db", real)
    c = db(tmp_path / "disk.db")
    w.recover_spool(c)
    w.retry_error(c, 1, Settings(provider="fallback"))
    assert c.execute("select count(*) from leads").fetchone()[0] == 1


def test_repair_retry(tmp_path, monkeypatch):
    fn = Mock(
        side_effect=[
            ("garbage", 3),
            (
                '{"service":"app","intent":"buy","budget":"999999","timeline":"","authority":""}',
                12,
            ),
        ]
    )
    monkeypatch.setattr(agent, "invoke", fn)
    d = w.ingest(
        Event(event_id="q", source="instagram", username="demo", message="app please"),
        tmp_path / "x.db",
        Settings(provider="ollama"),
    )
    assert fn.call_count == 2 and d["result"]["score"] == 40
    assert not d["profile"].get("budget")


def test_mask():
    assert "private" not in w.mask("private@example.com")
    assert "9000000000" not in w.mask("+91 9000000000")


def test_no_proactive_repeat(tmp_path):
    path = tmp_path / "crm.db"
    s = Settings(provider="fallback")
    e = Event(
        event_id="a", source="website", email="user@example.com", message="website"
    )
    w.ingest(e, path, s)
    with db(path) as c:
        assert not w.send(
            c,
            1,
            e.model_copy(update={"event_id": "b"}),
            "followup",
            "test",
            s,
            reply=False,
        )
