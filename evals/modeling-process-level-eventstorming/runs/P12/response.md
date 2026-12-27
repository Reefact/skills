## Scenario map
| ID | Intent | Entry | Outcome | Status |
|---|---|---|---|---|
| S01 | Happy Path — issue a requested tool to an eligible borrower | Tool-loan request | Tool issued | Modeled, workshop draft |
| S02 | Ineligible borrower | Eligibility guard fails at approval | Approval not permitted; subsequent behavior unknown | Proposed, not modeled |
## EventStorming | Process | Tool loan | S01 — Issue tool to eligible borrower
Editable horizontal business path, left to right:
- C1 [Command] Approve loan request → E1 [Event] Loan approved → P1 [Policy] When loan approved, instruct system to issue tool → C2 [Command] Issue tool → E2 [Event] Tool issued.
- A1 [Actor] Clerk, above C1; solid directed A1 → C1.
- R1 [Read model] Available tools list, below C1; dashed non-directional association R1 — C1.
- G1 [Constraint] Borrower eligible, below C1; dotted non-directional association G1 — C1.
- The system carries out C2 under P1; no human actor assigned there. H1 [Hot Spot] How is eligibility determined, and what happens if unavailable or ineligible? beside C1.
Default legend: orange event, blue command, purple policy, small yellow actor, green read model, neutral constraint, red Hot Spot, pink system. All four arrows on path are solid directed, each representing evidenced command outcome or automated reaction; chronology alone is not a link. The initial request is an entry condition, not an invented request command.
## Evidence register (outside frame)
C1, E1, A1, R1, G1: clerk consults list and conditionally approves. E1–P1–C2–E2: automatic issuance after approval and observed tool issue. H1: details not supplied. No invented borrower criteria.
Not a published board; one modeled view in this editable text, one proposed alternative, no business validation performed.
