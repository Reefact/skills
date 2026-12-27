# Equipment lending — Happy Path

[Open the native editable SVG, S01](s01-equipment-lending.svg). It is one standalone frame with vector shapes, editable labels and line paths. No board was written. Scope: from assessment of an existing loan request to issuing the tool. I treat the supplied narrative as described behavior (AS-IS intent not confirmed), not a newly specified process; this model is a workshop draft, not business validated.

## Scenario map (separate navigation)

| ID | Intent and entry | Outcome / relationship | Scope rationale | Status |
|---|---|---|---|---|
| [S01](s01-equipment-lending.svg) | Happy Path — eligible request ready for a clerk's decision; available tools consulted | Tool issued | Complete successful lending journey, including automatic reaction after approval | Modeled, not validated |
| S02? | Request not eligible — divergence at the eligibility guard | Unknown: treatment of ineligible requests not provided; no rejoin established | Eligibility may change the outcome; first clarify whether it merits a separate scenario | Proposed question only; deferred per Happy Path-only request |

## Editable specification / evidence register — S01

Source E01: supplied prompt, “A clerk looks at available tools, approves the request if eligible, Loan approved triggers an automated policy to issue the tool, then Tool issued.” The source is not independent confirmation of business behavior.

| Note ID | Type | Business label | Evidence / qualification |
|---|---|---|---|
| rm1 | Read Model | Available tools | E01: clerk looks at available tools; decision information, not an event |
| a1 | Actor | Clerk | E01: clerk approves |
| g1 | Guard | Request is eligible | E01: approval conditional on eligibility; not a reactive policy |
| h1 | Hot Spot | Eligibility criteria? | E01 omits exact rules; question only |
| c1 | Command | Approve loan request | E01: clerk approves if eligible |
| e1 | Event | Loan approved | E01 explicit fact |
| p1 | Policy | On approval, issue the tool | E01 explicit automated policy |
| c2 | Command | Issue tool | E01 policy's issued action |
| e2 | Event | Tool issued | E01 explicit outcome |

Order is c1, e1, p1, c2, e2. The clerk assesses the available-tool information and eligibility before approval; the policy reacts after approval. Individual relationships:

| From → To | Relationship | Evidence |
|---|---|---|
| a1 → c1 | Human initiation | E01 clerk approves |
| rm1 — c1 | Required information (dashed, undirected) | E01 clerk consults available tools during assessment |
| g1 — c1 | Constraint (dotted, undirected) | E01 “if eligible” |
| c1 → e1 | Command outcome | E01 approves / loan approved |
| e1 → p1 | Event reaction | E01 explicitly triggers automation |
| p1 → c2 | Policy initiation | E01 automated policy to issue tool; no invented human actor |
| c2 → e2 | Command outcome | E01 issue / tool issued |

No existing system owner or candidate BC was supplied. No claim is made about reservations, issue failure, rejection, or post-issue process. Validate eligibility criteria with the clerk.

**Design system and checks:** `docs/design-system/tokens.json` supplied fixture: exact dark background, text, muted, accent, borders, Arial with sans-serif fallback, square corners and 24-unit base spacing. The token source was not modified. No local legend supplied; default semantic notes (orange event, blue command, yellow actor, purple policy, green read model, neutral guard, red Hot Spot). Solid arrows are evidenced directional relations only. Structural validator passed; rendered with Inkscape and visually inspected at native scale after correcting the association routing/title overlap. Structural tests do not establish business truth. Run context: GPT-6.2, 2026-12-27 (environment date).
