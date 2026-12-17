# Workflow and storage
```mermaid
flowchart TD
 I[Instagram simulation] --> API[FastAPI Event]
 W[Web form simulation] --> API
 UI[Streamlit simulator] --> E[Validated Event]
 API --> E
 E --> T[SQLite immediate transaction]
 T --> D{Event known?}
 D -->|Yes| Return[Return current CRM state]
 D -->|No| M[Match normalized identities]
 M --> S{Safety screen}
 S -->|Stop| O[Opted-out lock]
 S -->|Sensitive| H[Human review]
 S -->|Clear| L[LLM and Facts schema]
 L -->|Bad output| R[Repair and retry once]
 R -->|Exhausted| X[Fallback and error queue]
 X --> C
 L --> C[Evidence checks and CRM profile]
 C --> G[Deterministic score]
 G -->|Uncertain| H
 G -->|Hot| B[Ask time and platform]
 B --> Y[Simulated booking]
 G -->|Warm| F[Follow-up and up to two questions]
 F -->|Reply| E
 G -->|Cold| P[Park]
 F -->|Failure| Q[Retry then error queue]
 B -->|Failure| Q
 T -->|Write failure| Z[Backoff then disk spool]
 H --> U[Operator assigns and closes]
```

```mermaid
erDiagram
 leads ||--o{ identities : owns
 leads ||--o{ events : receives
 leads ||--o{ history : records
 leads ||--o{ actions : simulates
 leads ||--o| reviews : requires
 leads ||--o| bookings : proposes
 leads ||--o{ errors : encounters
```

The lead row holds current profile and decision JSON. History retains model attempts, evidence, transitions and scores. Evaluation files are separate immutable-by-convention snapshots. SQLite serializes writes including inference to make replays simple. A production queue should reserve events first, release the lock during inference, then compare profile versions and recheck consent before dispatch. The Python state machine keeps transitions inspectable and avoids a second checkpoint store.
