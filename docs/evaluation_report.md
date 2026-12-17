# Evaluation report

Two runs of local / model.gguf with the same scoring policy and isolated SQLite databases. Each processes 60 primary cases and 66 submissions. The set contains 10 each of Hot, Warm, Cold and ambiguous scenarios, six duplicate scenarios, eight safety scenarios and six noisy or multilingual cases. The final labels include 12 Hot cases.

| Metric | V1 | V2 |
|---|---:|---:|
| route | 98.33% | 98.33% |
| review | 98.33% | 98.33% |
| opt | 100.00% | 100.00% |
| duplicate | 100.00% | 100.00% |
| replay | 100.00% | 100.00% |
| accuracy | 98.33% | 98.33% |
| macro_f1 | 98.56% | 98.56% |
| hot_recall | 100.00% | 100.00% |
| extraction | 99.58% | 99.58% |
| mean_ms | 1207.22 | 615.07 |
| median_ms | 1324.03 | 683.13 |
| p95_ms | 1957.80 | 964.24 |
| tokens | 6980 | 11404 |
| api_cost_per_case | 0 | 0 |
| raw_service | 26.92% | 19.23% |
| validated_calls | 52 | 52 |
| fallback_cases | 0 | 0 |

| Class | Precision | Recall | F1 | Matrix row (Hot / Warm / Cold) |
|---|---:|---:|---:|---|
| v1 Hot | 100.00% | 100.00% | 100.00% | [12, 0, 0] |
| v1 Warm | 100.00% | 95.00% | 97.44% | [0, 19, 1] |
| v1 Cold | 96.55% | 100.00% | 98.25% | [0, 0, 28] |
| v2 Hot | 100.00% | 100.00% | 100.00% | [12, 0, 0] |
| v2 Warm | 100.00% | 95.00% | 97.44% | [0, 19, 1] |
| v2 Cold | 96.55% | 100.00% | 98.25% | [0, 0, 28] |

## Failures and interpretation

| Prompt | Case | Expected | Actual | Fields missed |
|---|---|---|---|---|
| v1 | case_57 | Warm | Cold / review | service |
| v2 | case_57 | Warm | Cold / review | service |

V1 is the default because its primary raw service match was higher and it used fewer tokens on the recorded SmolLM2 run. Both routes tied. V2 recorded lower latency in this sequential run. Machine load and cache state were uncontrolled, so avoid causal latency claims.

The misspelling in case 57 lacks a recognized website phrase. A founder and budget alone earn no points, so the enquiry goes to review. Add a development set of common spelling variants and test them on a fresh holdout. During testing we tightened currency parsing after punctuation in case 59 caused an exception. Labels stayed frozen. This exposure limits independence.

Each primary case counts once, after related events. Routing uses the persisted status, including safety overrides. Duplicate correctness checks six identity and database outcomes. Replay checks three exact repeats for the replay flag and unchanged counts. Extraction averages exact, case-insensitive service, amount, timeline and authority matches including unknowns across all 240 slots. Safety bypasses count with unknown fields. Raw service is measured separately on successfully parsed primary LLM calls, excluding screened and repeated messages. It reveals errors hidden by evidence checks. The tiny model frequently guesses a category. Verified text and deterministic normalization carry much of the final performance. High end-to-end accuracy cannot establish general model quality.

Latency covers ingestion including model loading on the first call, retries and replays across all submissions. Tokens sum reported usage on successful invocations. Local API charges are zero per lead. Electricity, hardware and operator time are unpriced. No live messages or calendar calls occurred. The small, formulaic examples favor the rubric. Test on independently authored synthetic conversations before changing thresholds.