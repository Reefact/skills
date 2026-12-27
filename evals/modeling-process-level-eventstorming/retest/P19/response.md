## Proposed scoped review — pass lifecycle

I would revise only the existing process-level frame. The description supports an issue-pass story and an automatic renewal, with two other facts/actions to clarify:

| Scenario candidate | Entry | Outcome / status |
|---|---|---|
| S01 — Issue a pass (nominal path) | Pass to be issued | Pass issued; proposed correction to existing model |
| Renewal of a pass | Time trigger | Renewal initiated automatically |
| Revocation | Unknown | Consequence not supplied |

This is a navigation proposal, not a request for new frames or a decision to split the current model.

### Exact PLES edits

| Current element | Proposed change |
|---|---|
| Clerk and Issue the pass | Keep the Clerk sticky off the business timeline next to the Issue the pass command. Add or correct a **thin solid directed** connector from Clerk (source) to Issue the pass (target), arrowhead at the command. Use the existing local actor legend, with no change to other connector styles. Retain the actual issuance result, Pass issued, linked from its issuing command if needed. |
| Isolated Visitor sticky; Visitor arrived | Retain the incoming event Visitor arrived exactly as a fact. Remove only the unsupported isolated Visitor Actor from the PLES view; place a red Hot Spot nearby: **“Is visitor arrival reported by a command? Who initiates it, if so?”** Do not draw Visitor → Visitor arrived or Visitor → Issue the pass. There is no established arrival-reporting action. |
| Time trigger and automatic renewal | Keep the time trigger, renewal Policy and Renew the pass command in chronological order on the main path, linking trigger → policy → command with the existing process-link style. No human Actor is assigned to renewal. Preserve any confirmed outcome already documented; the proposed edit adds no unstated renewal result. |
| Revoke the pass | Keep the command. Add a nearby red Hot Spot: **“Who or what initiates pass revocation?”** Do not attach Clerk or Visitor, and do not infer a revocation result. |

Maintain the existing note dimensions and colors; Clerk remains a small Actor note in relation to the command. Use the current Hot Spot dimensions, or a size sufficient to read the questions without shrinking text. Keep any existing contours transparent; no new responsibility boundary is justified by these facts.

All unrelated PLES notes, source material and comments remain untouched. If an isolated PLES note contains participant discussion, preserve that discussion while scoping the removal (review its content before deleting the PLES note). Do not alter the exploratory frame or copy its comments to replacement notes. Evidence for the proposed changes remains outside the PLES in a companion register.

### Verification after a future authorized edit

1. Read the actual frame and its legend before modifying anything. Locate the exact notes and existing connectors, and preserve the exploratory frame's original note positions, content and comments.
2. Use native editable anchored connectors. Read back the Clerk link's exact source and target IDs, thin solid stroke and arrowhead toward the command. Verify the true time-trigger-to-Policy and Policy-to-renewal links, not a link to a fictitious human role. Verify existing information, constraints and other valid process connectors retain their current style.
3. Re-read all Actor associations: no unsupported isolated Actor, no link from an Actor to an incoming event, and no invented initiator for revocation. Verify the arrival event and the two localized questions remain visible.
4. Inspect the render for readable labels, off-path Actors/Hot Spots, on-path Policy, no connectors through notes, overlaps or avoidable crossings. Compare the exploratory frame before and after to confirm source preservation.

I have not accessed or edited the disposable board. This is the scoped edit and verification plan for approval, not a claim that the changes are applied.
