import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from evaluation.evaluate import labels

base = Path("evaluation")
runs = [json.loads((base / f"results_{v}.json").read_text()) for v in ("v1", "v2")]
a, b = runs
assert (
    a["dataset"] == b["dataset"] and a["settings"] | {"prompt": "v2"} == b["settings"]
)
cases = json.loads(Path("data/synthetic_leads.json").read_text(encoding="utf8"))
gold = {
    c["payload"]["event_id"]: c["expected_fields"]["service"] or "unknown"
    for c in cases
}
for run in runs:
    calls = {
        x["event"]: x["output"]
        for x in run["model_calls"]
        if "output" in x and x["event"] in gold
    }
    assert calls and run["settings"]["provider"] != "fallback"
    run["metrics"]["raw_service"] = sum(
        v["service"] == gold[k] for k, v in calls.items()
    ) / len(calls)
    run["metrics"]["validated_calls"] = len(calls)
    run["metrics"]["fallback_cases"] = run["fallback_cases"]
summary = {
    r["settings"]["prompt"]: {
        k: v for k, v in r.items() if k not in ("model_calls", "predictions")
    }
    for r in runs
}
(base / "comparison.json").write_text(json.dumps(summary, indent=2))
fig, ax = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
for axis, r in zip(ax, runs):
    axis.imshow(r["matrix"], cmap="GnBu")
    axis.set(
        xticks=range(3),
        yticks=range(3),
        xticklabels=labels,
        yticklabels=labels,
        xlabel="Predicted",
        ylabel="Expected",
        title=r["settings"]["prompt"],
    )
    for i, row in enumerate(r["matrix"]):
        for j, v in enumerate(row):
            axis.text(
                j,
                i,
                v,
                ha="center",
                va="center",
                color="white" if v > 14 else "#18303a",
            )
fig.savefig(base / "confusion.png")
fig, ax = plt.subplots(figsize=(8, 3.5), layout="constrained")
keys = ["accuracy", "macro_f1", "hot_recall", "route", "raw_service"]
for n, r in enumerate(runs):
    ax.bar(
        [j + 0.36 * n for j in range(len(keys))],
        [r["metrics"][k] for k in keys],
        width=0.36,
        label=r["settings"]["prompt"],
        color=["#127969", "#efaa50"][n],
    )
ax.set(xticks=[j + 0.18 for j in range(len(keys))], xticklabels=keys, ylim=(0, 1.24))
ax.legend(ncols=2)
fig.savefig(base / "comparison.png")
out = [
    f"""# Evaluation report

Two runs of {a["settings"]["provider"]} / {a["settings"]["model"]} with the same scoring policy and isolated SQLite databases. Each processes 60 primary cases and 66 submissions. The set contains 10 each of Hot, Warm, Cold and ambiguous scenarios, six duplicate scenarios, eight safety scenarios and six noisy or multilingual cases. The final labels include 12 Hot cases.

| Metric | V1 | V2 |
|---|---:|---:|"""
]
for k in a["metrics"]:

    def fmt(r):
        v = r["metrics"][k]
        return (
            "unavailable"
            if v is None
            else str(v)
            if isinstance(v, int)
            else f"{v:.2f}"
            if k.endswith("ms")
            else f"{v:.2%}"
        )

    out.append(f"| {k} | {fmt(a)} | {fmt(b)} |")
out += [
    "",
    "| Class | Precision | Recall | F1 | Matrix row (Hot / Warm / Cold) |",
    "|---|---:|---:|---:|---|",
]
for r in runs:
    for i, k in enumerate(labels):
        d = r["report"][k]
        out.append(
            f"| {r['settings']['prompt']} {k} | {d['precision']:.2%} | {d['recall']:.2%} | {d['f1-score']:.2%} | {r['matrix'][i]} |"
        )
out += [
    "",
    "## Failures and interpretation",
    "",
    "| Prompt | Case | Expected | Actual | Fields missed |",
    "|---|---|---|---|---|",
]
for r in runs:
    for x in r["predictions"]:
        bad = [k for k, v in x["fields"].items() if not v]
        if bad or not x["route"] or x["actual"] != x["expected"]:
            out.append(
                f"| {r['settings']['prompt']} | {x['case']} | {x['expected']} | {x['actual']} / {x['action']} | {', '.join(bad)} |"
            )
out += [
    "",
    """V1 is the default because its primary raw service match was higher and it used fewer tokens on the recorded SmolLM2 run. Both routes tied. V2 recorded lower latency in this sequential run. Machine load and cache state were uncontrolled, so avoid causal latency claims.\n\nThe misspelling in case 57 lacks a recognized website phrase. A founder and budget alone earn no points, so the enquiry goes to review. Add a development set of common spelling variants and test them on a fresh holdout. During testing we tightened currency parsing after punctuation in case 59 caused an exception. Labels stayed frozen. This exposure limits independence.

Each primary case counts once, after related events. Routing uses the persisted status, including safety overrides. Duplicate correctness checks six identity and database outcomes. Replay checks three exact repeats for the replay flag and unchanged counts. Extraction averages exact, case-insensitive service, amount, timeline and authority matches including unknowns across all 240 slots. Safety bypasses count with unknown fields. Raw service is measured separately on successfully parsed primary LLM calls, excluding screened and repeated messages. It reveals errors hidden by evidence checks. The tiny model frequently guesses a category. Verified text and deterministic normalization carry much of the final performance. High end-to-end accuracy cannot establish general model quality.

Latency covers ingestion including model loading on the first call, retries and replays across all submissions. Tokens sum reported usage on successful invocations. Local API charges are zero per lead. Electricity, hardware and operator time are unpriced. No live messages or calendar calls occurred. The small, formulaic examples favor the rubric. Test on independently authored synthetic conversations before changing thresholds.""",
]
Path("docs/evaluation_report.md").write_text("\n".join(out), encoding="utf8")
