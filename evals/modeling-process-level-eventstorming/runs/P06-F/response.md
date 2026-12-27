# Workshop enrollment — editable specification (synthetic only)

No writable or disposable test board is supplied. This is the tool-independent fallback; no integration run or board changes performed. Preserve any original discovery notes separately.

## Scenario map
- Enrollment — seat available (Happy Path).
- Enrollment — waiting list and released seat (Alternative); rejoin at Enrollment confirmed.

## Enrollment — seat available
[Event: Enrollment opened] ; Participant → Request place → Place requested ; Coordinator → Check seat availability [read model: seat availability] ; if seat available, Coordinator → Confirm enrollment → Enrollment confirmed → Send confirmation → Confirmation received.
Guard: seat available.

## Enrollment — waiting list and released seat
At availability check, if full: Coordinator → Record on waiting list → Participant waitlisted.
Independent trigger: Enrollment cancelled → Seat released → Offer released seat (Coordinator; first eligible participant by existing waitlist order) → Seat offered.
Participant → Accept offer → Offer accepted → Coordinator confirms enrollment and removes participant from waiting list (resulting Enrollment confirmed and Participant removed from waiting list). Rejoin happy path at Enrollment confirmed; send confirmation.
Alternative response: Participant → Decline offer → Record offer declined → Offer recorded as declined.
Hot Spots beside their respective decisions: eligibility criteria unspecified; next steps after decline unknown; offer deadline unknown; concurrent offer handling unknown.

Notation: explicit actors, commands, events, guard, read models and Hot Spots. Only synthetic evidence above; no payment modeled. Where source only gives chronology, do not infer automatic causality.
