# LeadPilot AI

**[Watch the 3-minute, 23-second demo](https://anshtanwar8882.github.io/LeadPilot-AI/LeadPilot.mp4)**

The walkthrough covers a Hot lead and booking (0:20), a Warm lead and follow-up (0:59), a Cold lead (1:33), and an adversarial request sent to human review (1:51). At 2:23, the dashboard shows saved results from the local Python evaluation. The recording includes captions and AI-generated narration.

**[Open the interactive demo](https://anshtanwar8882.github.io/LeadPilot-AI/)** · No installation, sign-up or API key required.

Choose a role, open Lead simulator and select Warm. Qualify the lead, then reply “INR 60000 in 10 days” to see the score rise from 40 to 85. Enter a meeting preference or switch roles. Refresh to reset the demo.

The GitHub Pages version in `web/` runs entirely in your tab with 48 synthetic leads and a JavaScript adaptation of the rules. Role selection simulates permissions. It has no live LLM, shared database or external messaging. User management is a read-only preview. Evaluation metrics come from the separate local Python runs. Use the full application below for authenticated access and local model inference.

Local agentic CRM for a small technology services team. Website and Instagram-style enquiries enter one inbox. LeadPilot matches contacts, extracts project details, scores fit, simulates a next step and preserves the decision history. **Use fictional data only.** No real Meta, email, Teams or Google Calendar operations occur.

## Run the Streamlit demo locally

**Windows x64** · Install [uv](https://docs.astral.sh/uv/) and Git. In PowerShell run

```powershell
git clone https://github.com/Anshtanwar8882/LeadPilot-AI.git
cd LeadPilot-AI
uv venv --python 3.11
uv pip install --link-mode copy -r requirements-demo.txt
.\run-demo.cmd
```

**macOS or Linux** · With uv and Git installed, clone the same repo, change into it and run

```bash
uv venv --python 3.11
uv pip install -r requirements-demo.txt
.venv/bin/python -m scripts.demo
```

Open [the demo on localhost](http://127.0.0.1:8502). Select Admin, Sales Manager, Sales Executive or Analyst. Use **Switch role** to compare their dashboards. Look at Lead management, Human review and the Evaluation lab. The demo seeds 48 fictional leads with replies, bookings and a simulated delivery failure. It generates separate local credentials and saves changes across restarts. No external accounts or API keys are needed.

**Demo only** · Anyone with access to this local demo can assume any role. Keep it on loopback. The generated credentials file and database stay under ignored `runtime/`. Never share this directory or enter real data. By default this lightweight demo uses deterministic extraction. Run the full setup below before starting the demo to include the local language model for new enquiries. The saved evaluation reports document separate real model runs.

## Full local application on Windows

Use 64-bit Windows with PowerShell, uv and curl.exe. Run from the repository root. Setup uses CPython 3.11 and a Windows-specific llama.cpp wheel. The first run downloads dependencies and a checksum-verified 112 MB [SmolLM2-135M-Instruct Q5_K_M](https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF) model. No paid key is required.

```powershell
.\scripts\setup.ps1
.\.venv\Scripts\python.exe -m scripts.seed_database
.\setup-admin.cmd
.\run.cmd
```

The optional seed reuses fixed event IDs. For a separate demo set `$env:CRM_DB='practice.db'` before seeding and launching. Start the services only once. Open [dashboard](http://127.0.0.1:8501) and [interactive API](http://127.0.0.1:8000/docs). The launch script runs hidden processes. For visible logs and Ctrl+C shutdown, run these in separate terminals instead.

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8501
```

Sign in with the email and passphrase you chose in setup-admin.cmd. See [employee access](docs/access.md) for role permissions and first sign-in. Open Lead simulator, choose Warm, and qualify. Reply with “Budget INR 55000 within 20 days”. Select a preferred meeting platform and type a time with zone. The saved booking is only a proposal. Use Human review to assign and close a complaint. Use Settings to change future decisions. Open Error queue after storage recovery to import spooled events.

## Webhook examples

POST one JSON object to `http://127.0.0.1:8000/webhook`. Use unique global event IDs. The endpoint requires a bearer token from User management → Webhook. In Swagger, select Authorize and enter just the key. Outside Swagger, use the Authorization header with Bearer followed by a space and the key. Replays return an acknowledgement with a replay flag. Customer records stay inside the dashboard.

```json
{"event_id":"ig001","source":"instagram","username":"fictional_shop","email":"shop@example.com","message":"We need an online store."}
```

```json
{"event_id":"web001","source":"website","name":"Demo Owner","email":"shop@example.com","company":"Example Retail","message":"Owner here. Budget INR 80000 within 2 weeks."}
```

Invalid bodies return 422 and conflicting matched identities return 409. The simulator calls the same Python service directly. Only supplied form identifiers participate in matching. Use a shared identifier or the reply control. Ten-digit domestic numbers default to India.

## Implementation map

| Location | Responsibility |
|---|---|
| access.py, accounts.py and first_admin.py | Account provisioning, role policy, sessions, secure onboarding and integration keys |
| api.py and crm.py | FastAPI, typed normalization, sqlite3 schema and exact identity keys |
| agent.py and prompts/ | Pydantic, local llama.cpp, Ollama, Gemini, JSON repair and evidence validation |
| workflow.py | State machine, consent, clarification, scoring, review, action limits and retry |
| dashboard.py | Streamlit, pandas, Plotly, pipeline, CSV, audit and evaluation |
| data/ and evaluation/ | Frozen cases, development examples, scikit-learn metrics, run JSON and charts |
| scripts/ and tests/ | Setup, launch, seeding, pytest and Streamlit AppTest |
| docs/ | Architecture, product, evaluation, walkthrough and submission evidence |

The [workflow diagram](docs/architecture.md) explains the explicit state machine and transaction boundaries. Using sqlite3 directly keeps write locking visible. The [rubric](docs/scoring_rubric.md) defines the INR 30,000 floor, 30-day window and 75/40 cutoffs. Warm replies include up to two questions per message for up to two messages, within two follow-ups per seven days. A 24-hour limit applies to unsolicited sends. All current sends respond to inbound events. There is no background drip scheduler. Unanswered leads keep the conservative score. Cold records are parked.

## Provider configuration

Settings writes local settings.json. Use **local** with model.gguf and v1 by default. Without the file the initial provider is **fallback**, a deterministic parser. For **ollama**, start a local server on port 11434 and enter an installed chat model tag. For **gemini**, copy .env.example to .env, supply GEMINI_API_KEY, restart and enter an available model ID. This option sends messages to Google and may incur charges. Neither optional provider was live-tested. CRM_DB selects the SQLite file. Never commit settings, .env, raw storage or downloaded model files.

## Verification

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m evaluation.evaluate --provider local --prompt v1
.\.venv\Scripts\python.exe -m evaluation.evaluate --provider local --prompt v2
.\.venv\Scripts\python.exe -m evaluation.compare
```

Run from the root. Evaluation uses fresh temporary databases and overwrites the corresponding evaluation artifacts. For the rules-only baseline run `python -m evaluation.evaluate --provider fallback --prompt v2` with the virtual environment active. Check fallback counts before interpreting any provider run.

42 tests passed, including four-role demo switching, on Windows. The [measured report](docs/evaluation_report.md) covers 60 scenarios and 66 submissions per prompt. Both workflows scored 59/60, detected all 12 Hot leads and routed 59/60 correctly. Both had zero fallback cases. V1 gave 26.92% raw service accuracy versus V2 at 19.23%. The deterministic baseline also scored 59/60. Evidence checks dominate on this synthetic set. No incremental classification benefit is established.

## Boundaries and submission

Keep services on loopback. Employee roles and a separate webhook key restrict application access. Database files remain unencrypted and there is no automatic retention policy. Audit masks common phone and email patterns. Names, operational payloads and recovery files remain accessible locally. Pattern matching can miss negation, adversarial language or unusual budgets. SQLite serializes writes during inference. The timeout stops waiting but cannot interrupt a running native call. A full disk can also prevent spooling. These are pilot constraints.

Codex generated and tested this implementation. Read the [AI disclosure](docs/AI_USAGE.md), [prompt notes](prompts/design_notes.md), [mini PRD](docs/PRD.md), [reflection](docs/reflection.md), [recording script](docs/demo_script.md), [48 interview questions](docs/interview_preparation.md) and [compliance matrix](docs/compliance.md).
