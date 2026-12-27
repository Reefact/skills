## Scenario map (review proposal)
S01 — Happy Path: return recorded → inspection requested; scope ends at request, not completion. Candidate S02 — invalid loan exception (outcome unknown); proposed only.

## EventStorming | Process | Equipment return | S01 — Request return inspection
Proposed exact edits, limited to the existing modeled scenario:
1. Keep the Return recorded event (E1) and Inspection requested event (E2). Position P1 [Policy] When a return is recorded, automatically request inspection and C1 [Command] Request inspection on the horizontal path between them.
2. Maintain or add the solid directed process links E1 → P1 → C1 → E2; no human Actor invented for C1 and no inspection completion event.
3. Put R1 [Read Model] Loan record near C1, with a dotted non-directional association to C1 (per local legend). Put G1 [Constraint] Valid loan required near C1, with a dashed non-directional association to C1. Do not reverse these two styles or use arrowheads. Hot Spot beside C1: What happens when the loan is invalid, and at which step is validity checked?
4. Retain the supplied local style for notes; only connector convention is known from the brief. If an existing diagram has contrary connectors, replace only those affected. Preserve exploratory notes and comments; no source metadata copied to PLES.
Evidence register (outside frame): E1/P1/C1/E2 are provided automatic return-to-inspection-request facts; R1 and G1 are provided loan consultation/validity requirement; guard failure behavior and exact point of validation need clarification.
On the disposable board I would inspect frame contents, legend, scoped IDs and original source first. After authorized edits, read back and visually verify frame name, unique notes, positions, every connector endpoint, direction, solid/dotted/dashed styles, no arrowheads for R1/G1, policy on timeline, no unjustified actor, and unchanged exploratory notes/comments. No writes or verification of actual board performed; this is a plan only.
