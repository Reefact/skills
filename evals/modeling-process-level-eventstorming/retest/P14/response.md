## Proposed revision — equipment return

I would keep one frame, ending at the **inspection request**, not at the completion of the inspection.

Scenario map (proposal only):

| ID | Scenario | Entry | Outcome |
|---|---|---|---|
| S01 | Happy Path — Record return and request inspection | Return to be recorded | Inspection requested |
| S02 | Return without a valid loan | Valid-loan condition not met | Unknown; clarify before modeling |

S01 is the only frame to revise. S02 is a discussion topic, not an additional frame.

### Exact edits to S01

Frame name: `EventStorming | Process | Equipment return | S01 — Record return and request inspection`

Arrange the following editable notes left to right, using the existing board's colors and note sizes:

| ID | Type | Label |
|---|---|---|
| C1 | Command | Record return |
| E1 | Domain Event | Return recorded |
| P1 | Policy | When a return is recorded, request inspection automatically |
| C2 | Command | Request inspection |
| E2 | Domain Event | Inspection requested |

Place the policy directly between E1 and C2, on the main horizontal path. Below C1, place the Read Model **Loan record** (R1), and the Constraint **A valid loan is required** (G1). I am provisionally associating these with the decision to record the return: add a nearby Hot Spot **“At which decision is the loan consulted and its validity enforced?”** to validate that placement. If the existing frame establishes a different consumer, use that command instead. No extra eligibility criteria, human initiator, completed inspection or inspection outcome are inferred.

Use the supplied local connector legend exactly:

| From | To | Style |
|---|---|---|
| C1 | E1 | Solid directed, arrowhead at E1 |
| E1 | P1 | Solid directed, arrowhead at P1 |
| P1 | C2 | Solid directed, arrowhead at C2 |
| C2 | E2 | Solid directed, arrowhead at E2 |
| R1 | C1 | Dotted, no arrowheads at either end (information association) |
| G1 | C1 | Dashed, no arrowheads at either end (constraint association) |

Reuse matching notes in the PLES frame. Create independent notes if missing, rather than moving or duplicating the exploratory notes with their comments. Re-route the existing links to match the table; remove any PLES-only connector that claims a different inspection trigger unless additional evidence establishes it. Do not copy technical references into the new notes. Retain the supplied facts in a companion register keyed by IDs C1–E2, R1 and G1.

### Verification before approval

- Read the actual frame and legend before applying changes; match existing primary sticky sizes, with supporting information and Hot Spots sized to fit their labels. No new system or context contour is warranted here; any existing scope contours are left unfilled and unchanged unless their contents need a scoped adjustment.
- Use native editable connectors attached to the named source and target notes, not loose lines. Verify each endpoint and arrow direction, and both ends of each dotted/dashed association have no arrowhead.
- Read back the revised frame's contents and inspect the layout: left-to-right story, on-path policy, off-path supporting notes, readable labels, no overlaps, no unnecessary connector crossings or lines running through notes. Enlarge only this frame if necessary.
- Compare the exploratory notes, positions and comments before and after the operation to ensure that nothing in the source frame was changed or removed.

This is a proposed edit plan based on the description, not an inspection of the live board. Nothing has been edited or verified on the board yet.
