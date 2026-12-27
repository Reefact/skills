# Enrollment — scenario map (synthetic fixture only)
| ID | Intent | Entry / divergence | Outcome / rejoin | Status |
|---|---|---|---|---|
| S01 | Happy Path — immediate enrollment | Enrollment opened; participant requests place | Enrollment confirmed, confirmation sent/received | Modeled |
| S02 | Waiting list and released-seat enrollment | No free seat at coordinator's availability check in S01 | On acceptance, rejoin S01 at Enrollment confirmed; on decline, Offer declined recorded, subsequent behavior unknown | Modeled |
S02 combines waitlisting, seat release, offer and decision: one coherent deferred enrollment story. No separate frames per guard. Other consequences (expired/concurrent offers, next in line) are questions, not modeled scenarios.

## EventStorming | Process | Workshop enrollment | S01 — Immediate enrollment
Path left to right:
- E1 [Event] Enrollment opened (incoming; no command or initiator known).
- A1 [Actor] Participant → C1 [Command] Request a place → E2 [Event] Place requested.
- A2 [Actor] Enrollment coordinator → C2 [Command] Check seat availability; R1 [Read Model] Seat availability — C2, dashed association. The availability check is a decision, not an invented successful result.
- With free seat: A2→ C3 [Command] Confirm enrollment → E3 [Event] Enrollment confirmed; G1 [Constraint] Free seat available ··· C3 (dotted non-directional). E4 [Event] Confirmation received by participant after confirmation; no sender command or mechanism provided (H1).
- No free seat: reference S02 at C2 decision.
No chronology-only arrows from preceding events to later independent human actions.
## EventStorming | Process | Workshop enrollment | S02 — Enroll via waiting list
Entry: no free seat at availability decision (S01).
- A2 [Actor] Enrollment coordinator → C1 [Command] Record participant on waiting list → E1 [Event] Participant waitlisted; G1 [Constraint] No free seat ··· C1.
- Waiting until E2 [Event] An enrolled participant canceled → E3 [Event] Seat released. Explicit release trigger, not release upon waitlisting; no invented cancellation actor or release command.
- Following release, A2→C2 [Command] Offer seat to first eligible waitlisted participant → E4 [Event] Seat offered. Seat released is the explicit offer trigger/precondition. R1 [Read Model] Existing waitlist order — C2 and G2 [Constraint] First eligible according to waitlist order ··· C2. H1 [Hot Spot] Eligibility criteria unknown.
- Accept branch: A1 [Actor] Participant → C3 [Command] Accept offer → E5 [Event] Offer accepted. A2 → C4 [Command] Confirm enrollment → E6 [Event] Enrollment confirmed (same semantic anchor as S01 E3); A2 → C5 [Command] Remove participant from waiting list → E7 [Event] Participant removed from waiting list. Both actions are consequences of acceptance; no invented automated policy. After confirmation and removal E8 [Event] Confirmation sent. Rejoin S01 at Enrollment confirmed; confirmation subsequently sent, receipt on this branch not independently attested.
- Decline branch: A1→C6 [Command] Decline offer → E9 [Event] Offer declined; E10 [Event] Offer decline recorded (recording occurs; recorder unknown). H2 [Hot Spot] What happens after a decline? H3 [Hot Spot] What is the offer deadline, if any? H4 [Hot Spot] How are concurrent offers handled? No further offer, deadline, automatic next recipient, or payment invented.
Default typed notation: orange events, blue commands, yellow actors, green read models, purple policies (none necessarily evidenced), neutral constraints, red Hot Spots. All solid arrows show evidenced initiation, command outcome or explicitly supported fact consequence. Read model and constraint associations are non-directional dashed and dotted respectively. Acceptance/decline and waiting are local branches; no total order between alternatives.
## Traceability and fixture preservation
Source is the provided fictional evidence; S01 E1–E4 and guards come from enrollment opening, place request, coordinator check, free seat confirmation and receipt. S02 E1–E4 and R1/G2 come from full capacity, waiting list, cancellation/release and first eligible offer; E5–E10 from acceptance/removal/confirmation or declined recording. H1–H4 and S01 H1 are missing details. Source remains intact and no comments carried to views. No payment belongs to fixture.
No writable disposable board supplied. The two bounded editable text views are the fallback; no integration test was run and no actual project board read or changed. Both scenarios remain workshop drafts.
