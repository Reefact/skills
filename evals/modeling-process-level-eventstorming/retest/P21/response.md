## Connector audit — order processing

The principal correction is to separate the horizontal story (what happens earlier or later) from the evidenced business relationships (what initiates or produces what). There is no requirement for this PLES to be a continuously connected graph.

Keep the existing scenario and frame. The order-processing journey is the nominal scenario under review; response processing and independently eligible invoice generation remain parts of that view for now. There is not enough lifecycle evidence to propose separate modeled scenarios with their own outcomes.

### Link-by-link revisions

| Existing link | Proposed edit | Evidence and reason |
|---|---|---|
| Order created → Assign worker | **Remove** | Creation precedes assignment, but does not establish assignment's trigger or initiator. Retain both notes in order. |
| Assignment → Policy lock editing | **Retain** | Assignment is the stated trigger for locking. |
| Policy lock editing → Lock editing | **Retain** | Locking is the reaction represented by this policy. |
| Lock editing → Order locked | **Retain** | This is the command's stated outcome in the model. |
| Order locked → Finish packing | **Remove** | The packer independently finishes packing; order locking does not trigger this command. |
| Finish packing → Packed | **Retain** | Packing completion is the result of the action. |
| Packed → Print invoice | **Remove** | Invoice generation has an independent eligibility job; packed is not its trigger. Do not invent a human invoice initiator or infer a new dependency. |
| Request charge → Email invoice requested | **Remove** | An invoice email request may be created in response processing, but the charge request is not established as its cause. |
| Response received → Recalculate amount | **Retain**, with admissibility guard | An admissible response triggers recalculation. |
| Recalculate amount → Amount recorded | **Retain** | Preserve the recorded amount as the stated outcome of recalculation in the supplied model; no contrary evidence is given. |
| Amount recorded → Policy settle | **Reroute** to Response received → Policy settle | Settlement is a separate reaction to the admissible response, under a guard. Recording the amount alone is not the trigger. |
| Policy settle → Request charge | **Retain** | This represents the settlement policy's command; no successful charge or settlement outcome is established. |

Do not add replacement arrows to repair visual gaps. Where the invoice eligibility job is already represented by a business policy with an evidenced trigger, retain those associations; otherwise leave a local question rather than inventing the job's conditions or its precise triggering command.

### Resulting relationships

Within the same frame the supported connected segments are:

    Assignment → Policy lock editing → Lock editing → Order locked

    Packer → Finish packing → Packed

    Response received ─┬→ Recalculate amount → Amount recorded
                       └→ Policy settle → Request charge

The Packer is an Actor, not a timeline step; place the Actor note off the path and attach its directed arrow to Finish packing. Place the two response-driven reactions on local branches, preserving the existing supported chronological positions without making recalculation's completion cause settlement. Keep admissibility as a business condition governing response processing and retain the established settlement guard adjacent to Policy settle with non-directional constraint associations. Do not invent details of either guard. The independent email request remains near the response-processing branch with no asserted triggering arrow.

Other existing Actor-to-Command, decision information and guard links should be checked against the evidence and preserved when supported. Keep information associations attached to the decision consuming that information (not the adjacent event), with no arrowhead.

### Local questions to keep visible

- Assign worker: **“What initiates assignment, and who or what assigns the worker?”**
- Print invoice: **“What makes the invoice eligible, and how is generation initiated?”**
- Policy settle: **“What is the settlement guard?”** if its detail is not in the existing evidence.
- Email invoice requested: **“Under what condition and from which action is the email request produced?”**

Preserve the business wording of existing valid notes. Keep the audit table as the external evidence register; no technical source references need to be added to the process notes.

### Proposed application and verification

Use the existing board legend if present: retain its dimensions and color semantics, with actors as small off-path notes and any system/context contours unfilled. If no legend exists, use solid directed native connectors for business and Actor-to-Command links, dashed undirected links for required information, and dotted undirected links for constraints. Keep policies on the path directly between their trigger and action; arrange the response reactions to avoid unnecessary crossings.

Before a future authorized write, inspect the actual frame and connector IDs and record the exploratory frame as-is. Make only the connector edits specified above, plus the localized questions and supported actor/guard associations. Read back source/target note IDs, native attachments, line styles and arrowhead direction. Audit every resulting connector for its evidence; in particular, check that neither Order locked → Finish packing nor Amount recorded → Policy settle has survived, and that response admissibility and the settlement guard are still visible. Inspect note placement, sizes, line routing, overlaps, legibility and the independent invoice eligibility segment. Ensure no source notes, positions or comments have changed.

This audit is based on the supplied specification and evidence, not an inspection of a live board. No writes have been made.
