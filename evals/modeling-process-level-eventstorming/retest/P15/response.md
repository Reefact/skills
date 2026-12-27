## AS-IS — Subscription shipment

Here is a board-independent, editable specification of the observed journey. Its objective is to follow a subscription from validation through recording of its delivery status.

### Scenario map

| ID | Scenario | Entry | Outcome | Status |
|---|---|---|---|---|
| S01 | Happy Path — Subscription shipment and delivery | Subscription request to validate | Delivery status recorded by Portal | Modeled, awaiting domain validation |

There is no evidence for a separate exception or fraud-handling scenario. The fraud question remains open within this draft.

### Scenario frame

`EventStorming | Process | Subscription shipment | S01 — Subscription shipment and delivery`

Place the notes in the following left-to-right order, in **three local responsibility regions, but only one scenario frame**. IDs and regions make this specification editable without a board.

| Column | ID | Type | Note | System region |
|---:|---|---|---|---|
| 1 | E1 | Event | Subscription request validated | Portal #1 |
| 2 | E2 | Event | Subscription recorded | Portal #1 |
| 3 | E3 | Event | Shipment scheduled | Portal #1 |
| 4 | E4 | Event | Delivery accepted | Carrier |
| 5 | E5 | Event | Delivery completed | Carrier |
| 6 | E6 | Event | Delivery confirmation sent | Carrier |
| 7 | E7 | Event | Delivery confirmation received | Portal #2 |
| 8 | E8 | Event | Delivery status recorded | Portal #2 |

These are the supported business milestones. No human action, additional command or validation rule is supplied. The confirmation sent by Carrier and its receipt by Portal are related sides of an actual handoff: draw a solid directed connector **E6 → E7**. The other successive positions establish the chronology, not automatically a triggering relationship. In particular, the mechanism by which Carrier accepts the shipment scheduled by Portal is not described; do not draw an additional technical dispatch or assume a trigger.

### Region membership and representation

| Local region | Members | Visible system label |
|---|---|---|
| Portal #1 | E1, E2, E3 | Portal |
| Carrier | E4, E5, E6 | Carrier |
| Portal #2 | E7, E8 | Portal |

Enclose each group in an editable transparent rectangle with a grey long-dashed outline (#595959, dash pattern 5,5). Place a pink system sticky inside each rectangle. The two Portal regions have the exact same visible label **Portal**: they are successive interventions by the same system, not new systems. The first three activities belong to one merged Portal region; do not expand it around Carrier. The Carrier region ends with its sending of the confirmation; the receipt and status recording belong to Portal.

Use orange event notes of approximately 160 × 95 px, pink system labels of 120 × 50 px, and red Hot Spots of around 160 × 90 px. Space adjacent notes and regions so the boundary and the single cross-system handoff remain legible. No local legend was provided, so this is a proposed default convention. If commands or actors become established later, use blue action notes, small yellow actor notes and solid directed links for evidenced initiation/results; information associations are dashed and non-directional and constraint associations dotted and non-directional.

### Unresolved business questions

- Red Hot Spot, outside any system contour and near the request validation area: **“Fraud check? Does it occur, at what point, and under whose responsibility?”** This is a question copied in substance from exploration, not a planned step. Even its precise position is provisional. No connector or ownership is assigned.
- At the transition from shipment scheduling to Carrier acceptance: **“How is the scheduled shipment handed to Carrier?”** No missing transmission or request event is asserted.

No candidate Bounded Context is inferred merely from the two existing systems.

### Evidence and verification

External traceability: E1–E3 come from the stated Portal activities; E4–E6 from Carrier's activities; E7–E8 from the stated receipt and status recording by Portal. E6→E7 traces the supplied confirmation handoff. The fraud Hot Spot traces the lone exploratory question.

On future realization of this specification, verify the frame name, note order, membership and identical Portal labels, transparent contours, native connector E6→E7 attached to the sending and receiving notes with the head at E7, and adequate spacing without crossing lines or clipped labels.

This is an AS-IS workshop draft, not a board export or a confirmed architecture. No board has been written.
