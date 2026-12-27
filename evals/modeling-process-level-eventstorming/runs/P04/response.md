## Scenario map — AS-IS only
| ID | Goal | Entry / divergence | Outcome / relationship | Status |
|---|---|---|---|---|
| S01 | Happy Path — approved service request | Applicant submits request | Request approved | Modeled, workshop draft |
| S02 | Correct failed identity verification | Identity verification failed | Correction requested; applicant may resubmit, re-enter identity verification/processing as applicable (exact recheck scope unknown) | Modeled, workshop draft |
| S03 | Withdraw request | Withdrawal (entry details unknown) | Unknown; no invented cancellation or refund | Proposed |
S01 keeps either finishing order of the two checks locally: same approval rule, same outcome. S02 merits separate treatment because it changes the applicant's obligations and involves a resubmission loop.

## EventStorming | Process | Service request | S01 — Request approved
Editable ordered groups:
1. A1 [Actor] Applicant → C1 [Command] Submit request → E1 [Event] Request submitted.
2. Parallel facts E2 [Event] Identity verified and E3 [Event] Fee authorized; either may finish first. Their initiators/commands and exact triggering relationships are unknown, not invented. Fee authorization is not settlement.
3. E4 [Event] Required documents supplied (precondition; exact timing relative to the parallel checks not specified).
4. A2 [Actor] Reviewer → C2 [Command] Approve request → E5 [Event] Request approved. G1 [Constraint] Identity verified AND fee authorized AND all required documents supplied, dotted non-directional link to C2. Reviewer decides; no policy auto-approves. H1 [Hot Spot] How and by whom are verification and authorization initiated? H2 [Hot Spot] What if the fee authorization fails or documents are incomplete? The three prerequisite facts are a join, not a series of causal arrows.
## EventStorming | Process | Service request | S02 — Correct failed identity verification
Entry from S01's verification branch: E1 [Event] Identity verification failed → E2 [Event] Correction requested. The evidence says failure leads to a correction request, but who or what initiates it is unknown (H1). No invented automatic policy. A1 [Actor] Applicant → C1 [Command] Resubmit request → E3 [Event] Request resubmitted (optional; not guaranteed). Reference S01 for renewed processing: H2 [Hot Spot] What is rechecked on resubmission, including earlier fee authorization and supplied documents? H3 [Hot Spot] What if the request is withdrawn or corrections are not provided?
Default legend: events orange, commands blue, actors yellow, constraints neutral, Hot Spots red; directed solid connectors only for evidenced role initiation, outcomes and explicit causal relationships, non-directional dotted guard link. Parallel branch order is not forced.
## Evidence register outside views
All modeled concepts are from the supplied story; parallel ordering and conjunctive reviewer guard explicit. Failure correction and resubmission are supported; recheck and withdrawal handling are not. No payment capture/settlement or target process invented. Editable text, no board writes; validate with domain experts.
