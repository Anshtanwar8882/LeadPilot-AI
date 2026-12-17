# Technical walkthrough questions

1. **What is agentic here?** The workflow interprets input, requests missing information, revises persistent state on a reply and chooses a bounded action.
2. **Who owns the decision?** Python gates every transition and outbound action. The model suggests fields.
3. **Why FastAPI?** It validates typed events at the HTTP boundary and provides interactive replay through OpenAPI.
4. **Why Streamlit?** The simulator, charts and operator views can share Python domain functions.
5. **Why SQLite?** Transactions and unique keys work locally without a separate database server.
6. **Why a state machine?** The finite list of permitted transitions is easy to inspect and test without another checkpointing layer.
7. **Why a small model?** The quantized 135M model runs on this CPU without a remote key. Its semantic accuracy is limited.
8. **How do providers differ?** Local uses llama.cpp, Ollama uses local HTTP and Gemini uses authenticated remote HTTP.
9. **What is fallback?** Pattern extraction with no model. A failed configured provider also lowers confidence.
10. **What does Pydantic enforce?** Event constraints and a five-field Facts response with restricted categories and no extra keys.
11. **What does validation miss?** A plausible but false amount can still be a valid string.
12. **How is evidence checked?** Proposed spans must occur in the message and match a field pattern. Missing spans can be recovered from the text.
13. **What changes in V2?** Field definitions, unknown handling, multilingual cues and small examples.
14. **Why keep V1?** Better raw service recognition and fewer tokens in these runs with equal final accuracy.
15. **How do you handle malformed JSON?** Attempt direct validation, repair syntax, revalidate, retry once and fall back.
16. **How are injection attempts contained?** Screen suspicious messages, separate system and user content, reject extra output keys and restrict actions.
17. **What if screening misses an attack?** Text can still manipulate extracted evidence. No external tools are available to the model.
18. **How is identity matched?** Exact normalized email, phone or handle. Names never merge records.
19. **What happens on conflicting IDs?** Reject the transaction with a conflict instead of guessing a merge.
20. **What is idempotency?** A committed event ID returns the current lead without running the action again.
21. **How does concurrent replay work?** BEGIN IMMEDIATE serializes writers before checking the event key.
22. **What is the trade-off?** A slow inference holds the SQLite writer lock.
23. **What fails atomically?** Changes to lead, events, actions and history within one transaction roll back together.
24. **What if storage is unavailable?** After retry, write a local spool file. Opening Error queue imports it when storage recovers.
25. **How does retry avoid double sends?** Stable event and action keys, resolution flags and latest-event checks.
26. **What is the follow-up limit?** Two per rolling seven days, with a daily gate on proactive contact.
27. **How does opt-out persist?** A terminal state on the shared identity blocks future sends.
28. **How is a handover resolved?** An operator assigns an owner, adds a note and closes the case.
29. **What is a simulated booking?** One platform preference and proposed time per lead, without any calendar confirmation.
30. **How is Hot computed?** Add need, funding, timing, authority and contact points. The default cutoff is 75.
31. **Why zero ineligible leads?** Budget and authority alone cannot establish a sellable project.
32. **How do you protect Hot recall?** Near-term funded work can reach Hot without an explicit approver.
33. **Is confidence calibrated?** No. It discounts missing fields and caps confidence on service failures.
34. **What is precision?** Correct predictions of a class divided by all predictions of that class.
35. **What is recall?** Correct detections divided by actual members of the class.
36. **How do you read the matrix?** Rows are expected labels. The Warm row has one Cold prediction.
37. **Why macro F1?** Averaging class F1 equally prevents the largest class from dominating.
38. **Why 66 submissions?** Six of the 60 scenarios add a second event or replay.
39. **Why report raw model metrics?** Corrected profiles obscure unsupported model guesses.
40. **Where is latency measured?** Around the entire ingestion call, including replays and the initial model load.
41. **What is the true cost?** Local API fees are zero. Hardware, power and review effort remain unmeasured.
42. **What privacy risk remains?** The CRM and spool contain raw synthetic payloads. Masks cannot reliably remove all personal data.
43. **How would you scale?** Reserve event keys, use isolated workers, version records and dispatch through an outbox.
44. **What needs changing before deployment?** Authenticate webhooks and operators, secure storage, define retention and recheck consent before delivery.
45. **How do you measure product value?** Track time to first action, Hot capture and acceptance of handovers.
46. **What did Codex do?** It generated code, synthetic labels, tests and documentation and executed verification. The candidate must independently review the design.
47. **Did the model improve classification?** The fallback tied both prompt runs. A broader independent benchmark is needed to demonstrate lift.
48. **What is the most important failure?** A misspelled need lost its service signal. Review prevented an unsupported sales message.
