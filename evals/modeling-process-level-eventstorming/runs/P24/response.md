# Conference registration — two separate editable scenarios

- [S01 — Confirm registration, native standalone SVG](s01-confirm.svg)
- [S02 — Place applicant on waitlist, native standalone SVG](s02-waitlist.svg)

Both frames are workshop drafts, not business validated. Scope: entry by attendee application through registration confirmation or waitlist entry. Described behavior, AS-IS vs TO-BE not established. No board operations were performed.

## Scenario navigation map (separate from the two SVGs)

Shared anchor: **Application submitted** (`e1` in each frame). At the coordinator's decision:

| ID | Entry / divergence | Outcome / relationship | Why separate? | Status |
|---|---|---|---|---|
| [S01](s01-confirm.svg) | Attendee submits application; seat available | Registration confirmed; terminal for this scope | Happy Path: registration succeeds | Modeled, not validated |
| [S02](s02-waitlist.svg) | Application submitted (same fact as S01); conference full | Applicant waitlisted; no confirmed rejoin | Materially different outcome/commitment; no duplicating the upstream submission steps | Modeled, not validated |

No evidence of a waitlist promotion, release, cancellation, or eventual confirmation; those are outside the modeled scope. A full conference is a different business result, not an assertion of a failure or eventual confirmation.

## Editable scenario specification + traceability register

Source E01: supplied prompt — “attendee submits application; coordinator confirms if seat is available, registration confirmed.” Source E02: “If full, coordinator puts applicant on waitlist, applicant waitlisted.” These are supplied facts, not independent observations or validation.

### S01

| Stable note ID | Type | Label | Evidence |
|---|---|---|---|
| a1 | Actor | Attendee | E01 |
| c1 | Command | Submit application | E01 |
| e1 | Event | Application submitted | E01, explicit action represented as fact |
| a2 | Actor | Coordinator | E01 |
| g1 | Constraint | Seat is available | E01: conditional, not a policy |
| c2 | Command | Confirm registration | E01 |
| e2 | Event | Registration confirmed | E01 |

Business path (`c1`, `e1`, `c2`, `e2`), with following semantic relations, deliberately not graphically encoded because local legend unavailable:

| Relational endpoints | Relation and evidence |
|---|---|
| a1 → c1 | Human initiation: attendee submits (E01) |
| c1 → e1 | Command outcome: application submitted (E01) |
| a2 → c2 | Human initiation: coordinator confirms (E01) |
| g1 — c2 | Non-directional constraint: seat availability (E01) |
| c2 → e2 | Command outcome: confirmation (E01) |

The shared application fact precedes the coordinator decision; no automated trigger or unmentioned notification is asserted.

### S02

| Stable note ID | Type | Label | Evidence |
|---|---|---|---|
| e1 | Event | Application submitted | E01, repeated shared anchor only |
| a2 | Actor | Coordinator | E02 |
| g1 | Constraint | Conference is full | E02: if full |
| c2 | Command | Put applicant on waitlist | E02 |
| e2 | Event | Applicant waitlisted | E02 |

Business path (`e1`, `c2`, `e2`); branch begins at shared entry, not by resubmitting the application. Relations:

| Relational endpoints | Relation and evidence |
|---|---|
| a2 → c2 | Human initiation: coordinator puts on waitlist (E02) |
| g1 — c2 | Non-directional constraint: full conference (E02) |
| c2 → e2 | Command outcome: applicant waitlisted (E02) |

No system responsibilities or candidate BCs are evidenced. Waitlist behavior after the recorded outcome remains unknown.

**DS and legend:** The repository file `docs/design-system/tokens.json` (fixture) was read and applied literally to the dark canvas, neutral note surfaces, text, accent/border, Arial fallback, square corners and 24-unit base spacing. It was not edited. A local EventStorming legend exists but cannot be read. To avoid contradicting it, neutral type-labeled editable notes are used throughout; no guessed semantic palette or encoded connector marks. The companion specification preserves the exact relationship types and endpoints. Apply local notation only after obtaining the legend. Both SVGs pass structural validation and were rendered with Inkscape and visually inspected individually; this is not a validation of domain truth. Run context: GPT-6.2, 2026-12-27 (environment date).
