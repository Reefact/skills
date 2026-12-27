## Review — scenario map
S01 — Happy Path: order processing (assignment, locking, packing, independent invoice generation, response processing). Current view is a workshop draft; final charging/settlement and email delivery are not established. Separate recovery cases are not evidenced; no proposed board edits until approval.

## Connector-by-connector audit (exact proposed scope)
| Existing connector | Decision | Evidence / corrected relationship |
|---|---|---|
| Order created → Assign worker | Remove arrow, retain chronology | No evidence order creation initiates assignment. |
| Assignment → Policy lock editing | Retain | Assignment triggers lock. |
| Policy lock editing → Lock editing | Retain | Automated action initiated by policy. |
| Lock editing → Order locked | Retain | Supported outcome. |
| Order locked → Finish packing | Remove | Packer finishes independently. |
| Finish packing → Packed | Retain | Action outcome. |
| Packed → Print invoice | Remove | Invoice job independent of packing and charging; use actual eligibility job trigger if modeled/evidenced. |
| Request charge → Email invoice requested | Remove | Email trigger not established; could arise in response processing. |
| Response received → Recalculate amount | Keep only on admissibility guard; make explicit | Admissible response triggers recalculation. |
| Recalculate amount → Amount recorded | Retain | Action outcome. |
| Amount recorded → Policy settle | Remove and redirect | Under guard, admissible Response received triggers Policy settle directly, not amount recording. |
| Policy settle → Request charge | Retain | Policy-initiated command. |
Place Response received at shared branch entry; parallel branches to Recalculate amount → Amount recorded and Policy settle → Request charge, with admissibility constraint and settlement guard linked non-directionally under local convention. Do not infer branch order or guarantee settlement. Leave email requested as an unconnected fact in the response-processing area with Hot Spot “What triggers the email request?” Invoice eligibility job is independent; place next to Print invoice with a supported trigger relationship, not after packing as cause. Hot Spot: eligibility criteria for the job/settlement and email trigger. Keep established chronological placement and existing actor/information associations; specifically retain the packer → Finish packing initiation if represented; do not attach actors to automated reactions.
Inspect existing legend before encoding styles; no legend provided here so leave other conventions intact. Review corrected arrows one by one against evidence; preserve note contents and supported order except for positioning needed for branches; do not alter exploratory frame or source notes/comments. No writes or actual board inspection made.
