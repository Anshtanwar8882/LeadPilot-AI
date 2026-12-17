import json
import os
import re
import sqlite3
from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


def now():
    return datetime.now(timezone.utc).isoformat()


class Event(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True, extra="forbid", str_max_length=180
    )
    event_id: str = Field(min_length=1, pattern=r"^[\w.-]+$")
    source: Literal["instagram", "website"]
    message: str = Field(min_length=1, max_length=3000)
    name: str | None = None
    username: str | None = Field(None, pattern=r"^@?[\w.]{1,40}$")
    email: str | None = Field(None, pattern=r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    phone: str | None = None
    company: str | None = None
    location: str | None = None
    timestamp: datetime | None = None

    @model_validator(mode="after")
    def clean(self):
        if self.email:
            self.email = self.email.lower()
        if self.username:
            self.username = self.username.lower().lstrip("@")
        if self.phone:
            if not re.fullmatch(r"\+?[\d ()-]+", self.phone):
                raise ValueError("Invalid phone")
            n = re.sub(r"\D", "", self.phone)
            if not 10 <= len(n) <= 15:
                raise ValueError("Invalid phone")
            self.phone = "+" + ("91" if len(n) == 10 else "") + n
        return self

    def keys(self):
        return [
            k + "=" + getattr(self, k)
            for k in ("email", "phone", "username")
            if getattr(self, k)
        ]


def db(path=None):
    c = sqlite3.connect(path or os.getenv("CRM_DB", "pilot.db"), timeout=30)
    c.row_factory = sqlite3.Row
    c.executescript("""
 pragma foreign_keys=on;
 create table if not exists leads(id integer primary key,status text,owner text,created text,updated text,profile text,result text);
 create table if not exists identities(key text primary key,lead references leads(id));
 create table if not exists events(id text primary key,lead references leads(id),payload text,source text,at text);
 create table if not exists history(id integer primary key,lead references leads(id),event text,at text,stage text,detail text);
 create index if not exists timeline on history(lead,at);
 create table if not exists actions(id text primary key,lead references leads(id),kind text,body text,at text);
 create table if not exists bookings(lead primary key references leads(id),platform text,proposed text,at text);
 create table if not exists reviews(lead primary key references leads(id),reason text,resolution text);
 create table if not exists errors(id integer primary key,lead integer,event text,stage text,reason text,attempts integer,at text,resolved integer default 0,payload text);
 """)
    return c


def rows(c, q, *a):
    return [dict(r) for r in c.execute(q, a)]


def get(c, i):
    r = rows(c, "select * from leads where id=?", i)
    if not r:
        raise ValueError("Unknown lead")
    d = r[0]
    for k in ("profile", "result"):
        d[k] = json.loads(d[k])
    return d


def match(c, e, target=None):
    ids = {
        x[0]
        for k in e.keys()
        for x in c.execute("select lead from identities where key=?", (k,))
    }
    if target:
        ids.add(target)
    if len(ids) > 1:
        raise ValueError("Conflicting identifiers")
    if ids:
        i = ids.pop()
    else:
        i = c.execute(
            "insert into leads values(null,'New','Unassigned',?,?,'{}','{}')",
            (now(), now()),
        ).lastrowid
    get(c, i)
    for k in e.keys():
        c.execute("insert or ignore into identities values(?,?)", (k, i))
    c.execute(
        "insert into events values(?,?,?,?,?)",
        (e.event_id, i, e.model_dump_json(), e.source, now()),
    )
    return i
