# Assignment compliance matrix

Tests refer to tests/test_core.py unless another file is given. The evaluation evidence is in evaluation/results_v1.json, results_v2.json and comparison.json.

| Requirement | Implementation | Test or verification | Status and boundary |
|---|---|---|---|
| Two sources and validation | api.py, crm.Event | test_normalize, test_invalid, live POST replay | Verified with simulations |
| LLM and schema | agent.py, prompts/ | test_parse, test_more.test_repair_retry, saved calls | Verified locally, optional HTTP providers untested |
| Customer fields and evidence | agent.extract, workflow.process | evaluation field_accuracy | Hybrid extraction, four fields benchmarked |
| Clarification and no reply | workflow.questions, dashboard.py | test_reply, test_score | Verified, no timed reminders |
| CRM persistence and history | crm.db, workflow.audit | test_threads, test_reply | Verified on SQLite |
| Status constraints | workflow.move and operate | test_lock, test_threads | Verified |
| Scoring, confidence, reasons | workflow.score, scoring_rubric.md | test_score, test_timeout | Verified heuristic |
| Hot conversation | dashboard.detail, workflow.operate | test_threads, live pending response | Simulated preference only |
| Warm and Cold | workflow.process | test_limits, test_eval | Simulated follow-up and parking |
| Handover | workflow.py, dashboard.py | test_guard, test_timeout, test_dashboard | Verified routing, operator UI |
| Identity and replay | crm.match, workflow.ingest | test_threads and cases 41–46 | Six duplicate scenarios passed |
| Timeout, malformed JSON and retries | agent.py | test_timeout, test_parse, test_more.test_repair_retry | Verified mocked failures |
| Write and delivery errors | workflow.recover_spool and retry_error | test_more.test_spool, test_retry | Verified recovery with writable disk |
| Contact limits and opt-out | workflow.send, workflow.process | test_lock, test_limits, test_more.test_no_proactive_repeat | Verified on known identifiers |
| Manipulation and sensitive cases | agent.screen, Facts and templates | test_guard, cases 47–54 | Tested examples, language coverage limited |
| Privacy and secrets | workflow.mask, .gitignore | test_more.test_mask, tracked file scan | Synthetic-only, four employee roles and separate webhook key |
| Dashboard and pipeline | dashboard.py | test_dashboard.test_pages | Ten pages rendered, not every interaction automated |
| Labelled set and evaluation | data/synthetic_leads.json, evaluation/ | test_eval, stored metrics and charts | 60 cases and 66 events per prompt |
| Comparison and failures | docs/evaluation_report.md | comparison.json, case 57 | Verified two local prompts |
| Workflow, prompt pack and rubric | docs/architecture.md, prompts/, docs/scoring_rubric.md | File review and schema export | Present |
| Product, reflection and disclosure | docs/PRD.md, reflection.md, AI_USAGE.md | File review | Present, product targets unmeasured |
| Setup, Git and walkthrough | README.md, scripts/, docs/interview_preparation.md | Setup, service health and Git history | Local Windows verification |
| Recording | [Watch the recording](https://anshtanwar8882.github.io/LeadPilot-AI/LeadPilot.mp4) | Four cases in the browser demo | 3 minutes 23 seconds |
| Public repository and submission | README.md | [Public repository](https://github.com/Anshtanwar8882/LeadPilot-AI) | Manual submission pending |
