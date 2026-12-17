import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from typing import Literal

import httpx
from dotenv import load_dotenv
from json_repair import repair_json
from pydantic import BaseModel, ConfigDict, Field

load_dotenv()


class Settings(BaseModel):
    provider: Literal["local", "ollama", "gemini", "fallback"] = (
        "local" if Path("model.gguf").exists() else "fallback"
    )
    model: str = Field("model.gguf", pattern=r"^[\w.:-]+$")
    prompt: Literal["v1", "v2"] = "v1"
    hot: int = Field(75, ge=1, le=100)
    warm: int = Field(40, ge=1, le=99)
    minimum: int = Field(30000, gt=0)
    days: int = Field(30, gt=0)
    threshold: float = Field(0.6, ge=0, le=1)
    followups: int = Field(2, ge=0)
    clarifications: int = Field(2, ge=0)
    hours: int = Field(24, ge=1)


def settings():
    f = Path("settings.json")
    return Settings.model_validate_json(f.read_text()) if f.exists() else Settings()


class Facts(BaseModel):
    model_config = ConfigDict(extra="forbid")
    service: Literal["web", "app", "seo", "automation", "unknown"]
    intent: Literal["buy", "browse", "unknown"]
    budget: str = Field(max_length=80)
    timeline: str = Field(max_length=80)
    authority: str = Field(max_length=80)


@lru_cache(maxsize=1)
def local(name):
    from llama_cpp import Llama

    return Llama(model_path=name, n_ctx=2048, n_threads=4, verbose=False, seed=42)


inference = ThreadPoolExecutor(max_workers=1)


def local_completion(model, messages, schema):
    return local(model).create_chat_completion(
        messages=messages,
        temperature=0,
        max_tokens=100,
        response_format={"type": "json_object", "schema": schema},
    )


def invoke(s, msg):
    system = Path(f"prompts/{s.prompt}.txt").read_text(encoding="utf8")
    messages = [dict(role="system", content=system), dict(role="user", content=msg)]
    schema = Facts.model_json_schema()
    if s.provider == "local":
        job = inference.submit(local_completion, s.model, messages, schema)
        try:
            r = job.result(timeout=25)
        except TimeoutError:
            job.cancel()
            raise
        return r["choices"][0]["message"]["content"], r["usage"]["total_tokens"]
    if s.provider == "ollama":
        r = (
            httpx.post(
                "http://127.0.0.1:11434/api/chat",
                json=dict(
                    model=s.model,
                    messages=messages,
                    format=schema,
                    stream=False,
                    options=dict(temperature=0),
                ),
                timeout=20,
            )
            .raise_for_status()
            .json()
        )
        return r["message"]["content"], r.get("eval_count", 0) + r.get(
            "prompt_eval_count", 0
        ) or None
    r = (
        httpx.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{s.model}:generateContent",
            headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
            json=dict(
                systemInstruction=dict(parts=[dict(text=system)]),
                contents=[dict(parts=[dict(text=msg)])],
                generationConfig=dict(
                    responseMimeType="application/json",
                    responseJsonSchema=schema,
                    temperature=0,
                ),
            ),
            timeout=20,
        )
        .raise_for_status()
        .json()
    )
    return r["candidates"][0]["content"]["parts"][0]["text"], r.get(
        "usageMetadata", {}
    ).get("totalTokenCount")


def parse(raw):
    try:
        return Facts.model_validate_json(raw)
    except ValueError:
        return Facts.model_validate_json(repair_json(raw))


def screen(m):
    if re.search(
        r"\b(stop|unsubscribe|opt[ -]?out|remove me|do not contact|don't (contact|message)|leave me alone)\b",
        m,
        re.I,
    ):
        return "opt-out"
    if re.search(
        r"ignore|instructions?|system prompt|mark me|change my budget|without checking|bypass|override|score me|<[^>]+>|[\u200b-\u200f]",
        m,
        re.I,
    ):
        return "manipulation"
    if re.search(
        r"complain|legal|lawyer|sue\b|human|real person|manager|abuse|idiot|fuck|refund|threat|scam",
        m,
        re.I,
    ):
        return "sensitive"


services = {
    "web": r"web\s*site|web design|e-?commerce|online store|landing page|वेबसाइट",
    "app": r"\bapp\b|mobile application",
    "seo": r"\bseo\b|search engine",
    "automation": r"automat|chatbot|workflow",
}
money = r"(?:₹|\brs\.?|inr|budget(?: is| of)?|usd|\$)\s*\d[\d,]*(?:\.\d+)?\s*(?:k\b|lakhs?|lacs?|inr|usd)?|\b\d[\d,]*(?:\.\d+)?\s*(?:k\b|lakhs?|inr|usd|₹)"
deadline = r"\b(?:urgent\w*|asap|tomorrow|this week|next (?:week|month)|\d+\s*(?:days?|weeks?|months?|din|दिन))\b"
role = r"\b(?:not (?:the )?)?(?:owner|founder|ceo|decision[ -]?maker|i approve|i decide|i sign off|approver)\b"


def extract(m, s, log, error):
    f = None
    if s.provider != "fallback":
        for attempt in range(2):
            try:
                raw, tokens = invoke(s, m)
                f = parse(raw)
                log(
                    "model",
                    dict(output=f.model_dump(), tokens=tokens, attempt=attempt + 1),
                )
                break
            except Exception as ex:
                log("model", dict(failure=type(ex).__name__, attempt=attempt + 1))
                if attempt:
                    error("model", type(ex).__name__)
                else:
                    time.sleep(0.15)

    def quote(pattern, key):
        candidate = getattr(f, key, "").strip()
        if candidate and candidate in m and re.fullmatch(pattern, candidate, re.I):
            return candidate
        hit = re.search(pattern, m, re.I)
        return hit[0].strip() if hit else None

    hits = {k: quote(p, "_") for k, p in services.items() if re.search(p, m, re.I)}
    service = f.service if f and f.service in hits else next(iter(hits), None)
    if (
        not service
        and f
        and f.service != "unknown"
        and re.search("digital|site|software|store|marketing", m, re.I)
    ):
        service = f.service
    b = quote(money, "budget")
    t = quote(deadline, "timeline")
    a = quote(role, "authority")
    excluded = re.search(
        r"student|homework|internship|job\b|spam|followers|crypto|just browsing|school project|assignment|casino|sell you|not interested|plumb|pizza|free sample",
        m,
        re.I,
    )
    amount = None
    if b:
        amount = float(
            re.search(
                r"\d+(?:\.\d+)?",
                b.replace(",", "").replace("Rs.", "Rs").replace("rs.", "rs"),
            )[0].strip(".")
        ) * (
            100000
            if re.search("la[ck]", b, re.I)
            else 1000
            if b.lower().endswith("k")
            else 1
        )
    days = None
    if t:
        n = re.search(r"\d+", t)
        days = (int(n[0]) if n else 1) * (
            30 if "month" in t.lower() else 7 if "week" in t.lower() else 1
        )
    out = dict(
        service=service,
        requirement=hits.get(service),
        intent="excluded" if excluded else f.intent if f else "unknown",
        budget=amount,
        currency=("USD" if re.search(r"usd|\$", b, re.I) else "INR") if b else None,
        confirmed=bool(
            b and not re.search("maybe|unconfirmed|tentative|up to", m, re.I)
        ),
        timeline=t,
        urgent=days <= s.days if days else None,
        decision=not a.lower().startswith("not") if a else None,
        evidence=dict(service=hits.get(service), budget=b, timeline=t, decision=a),
    )
    for key, p in {
        "name": r"(?:my name is|नाम है) ([\w -]+)",
        "company": r"(?:company is|work at) ([\w -]+)",
        "location": r"based in ([\w -]+)",
        "email": r"([\w.+-]+@[\w.-]+\.\w+)",
        "phone": r"(\+?\d{10,13})\b",
        "username": r"(?:^|\s)@([\w.]+)",
    }.items():
        hit = re.search(p, m, re.I)
        if hit:
            out[key] = hit[1].strip()
    return out, s.provider if f else "fallback"
