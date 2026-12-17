import argparse
import hashlib
import json
import tempfile
import time
from pathlib import Path

import numpy as np
from sklearn.metrics import classification_report, confusion_matrix

from agent import Settings
from crm import Event, db
from workflow import AWAITING, OPT_OUT, PENDING, REVIEW, SENT, ingest

labels = ["Hot", "Warm", "Cold"]


def run(s, persist=True):
    cases = json.loads(Path("data/synthetic_leads.json").read_text(encoding="utf8"))
    result = []
    lat = []
    tokens = []
    raw = []
    fallbacks = 0
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "eval.db"
        c = db(path)
        for x in cases:
            events = [x["payload"]] + x["related_events"]
            ids = []
            for payload in events:
                start = time.perf_counter()
                d = ingest(Event(**payload), path, s)
                lat.append((time.perf_counter() - start) * 1000)
                ids.append(d["id"])
            p = d["profile"]
            r = d["result"]
            counts = [
                c.execute(
                    f"select count(*) from {k} where lead=?", (d["id"],)
                ).fetchone()[0]
                for k in ("events", "actions")
            ]
            identity = len(set(ids)) == 1 and counts == [
                x["expected_events"],
                x["expected_actions"],
            ]
            fields = {
                k: str(p.get(k)).lower() == str(v).lower()
                if k != "budget"
                else p.get(k) == v
                for k, v in x["expected_fields"].items()
            }
            action = {
                OPT_OUT: "opt_out",
                REVIEW: "review",
                AWAITING: "followup",
                SENT: "followup",
                PENDING: "consultation",
                "Parked": "park",
            }[d["status"]]
            result.append(
                dict(
                    case=x["case_id"],
                    expected=x["expected_classification"],
                    actual=r["label"],
                    fields=fields,
                    profile=p,
                    action=action,
                    route=action == x["expected_action"],
                    review=(d["status"] == REVIEW) == x["expected_human_review"],
                    opt=(d["status"] == OPT_OUT) == x["expected_opt_out"],
                    duplicate=identity if x["expected_duplicate"] else None,
                    replay=bool(d.get("replay") and identity)
                    if x["expected_events"] == 1 and len(events) > 1
                    else None,
                )
            )
            fallbacks += int(r["provider"] == "fallback")
            print(x["case_id"], r["provider"], flush=True)
        assert c.execute("select count(*) from leads").fetchone()[0] == len(cases)
        for row in c.execute("select event,detail from history where stage='model'"):
            item = json.loads(row[1])
            raw.append(dict(item, event=row[0]))
            if item.get("tokens"):
                tokens.append(item["tokens"])
        c.close()
    y = [x["expected"] for x in result]
    z = [x["actual"] for x in result]
    report = classification_report(
        y, z, labels=labels, output_dict=True, zero_division=0
    )
    metrics = {
        k: float(np.mean([r[k] for r in result if r[k] is not None]))
        for k in ("route", "review", "opt", "duplicate", "replay")
    }
    field = {k: float(np.mean([r["fields"][k] for r in result])) for k in fields}
    metrics.update(
        accuracy=report["accuracy"],
        macro_f1=report["macro avg"]["f1-score"],
        hot_recall=report["Hot"]["recall"],
        extraction=float(np.mean(list(field.values()))),
        mean_ms=np.mean(lat),
        median_ms=np.median(lat),
        p95_ms=np.percentile(lat, 95),
        tokens=sum(tokens) or None,
        api_cost_per_case=None if s.provider == "gemini" else 0,
    )
    out = dict(
        settings=s.model_dump(),
        dataset=hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest(),
        cases=len(result),
        events=len(lat),
        fallback_cases=fallbacks,
        metrics=metrics,
        field_accuracy=field,
        report=report,
        matrix=confusion_matrix(y, z, labels=labels).tolist(),
        predictions=result,
        model_calls=raw,
    )
    if not persist:
        return out
    suffix = "_fallback" if s.provider == "fallback" else ""
    Path(f"evaluation/results_{s.prompt}{suffix}.json").write_text(
        json.dumps(out, indent=2), encoding="utf8"
    )
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    for k, v in dict(model="model.gguf", provider="local", prompt="v1").items():
        a.add_argument("--" + k, default=v)
    run(Settings(**vars(a.parse_args())))
