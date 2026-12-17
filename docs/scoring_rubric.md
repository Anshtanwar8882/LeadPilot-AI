# Service enquiry scoring v1

| Signal | Points | Evidence |
|---|---:|---|
| Need |30|Website, app, search optimization or workflow automation phrase|
| Funding |25|Stated INR amount at least 30,000 without uncertainty markers|
| Timing |20|Within 30 days or explicit urgency|
| Authority |15|Approval or ownership wording without recognized negation|
| Reachability |10|Email, phone or handle|

Hot starts at 75. Warm starts at 40. Lower scores are Cold. A funded near-term project with contact reaches Hot even without authority, protecting recall. The budget floor represents a small service engagement, not a customer quote. Bare amounts in budget context and k or lakh notation default to INR. Foreign currency earns no budget points. No eligible need or explicit exclusion such as student work, job seeking, unsolicited promotions or browsing zeros the entire score.

Confidence is a routing heuristic. Eligible reachable leads start at 0.96 and lose 0.09 per missing need, budget, timing or authority. Explicit exclusions receive 0.98. Other unclear cases receive 0.35. Model outages cap confidence at 0.4. Below 0.60 or without contact, review takes priority. Opt-out blocks automation permanently. Manipulation and sensitive requests bypass inference and go to review. Scores for screened messages use only the prior profile and form data. Missing replies never add points.
