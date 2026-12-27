# Proposed connector audit

| Existing link | Action | Reason |
|---|---|---|
| Order created → Assign worker | Remove arrow | Precedence only; assignment initiator unknown |
| Assignment → Policy lock editing | Retain | Assignment triggers lock |
| Policy lock editing → Lock editing | Retain | Policy initiates the command |
| Lock editing → Order locked | Retain | Command result |
| Order locked → Finish packing | Remove arrow | Packer finishes independently |
| Finish packing → Packed | Retain | Command result |
| Packed → Print invoice | Remove arrow | Invoice eligibility job is independent |
| Request charge → Email invoice requested | Remove arrow | Charge is not established as the trigger |
| Response received → Recalculate amount | Retain, guard admissibility | Admissible response triggers recalculation |
| Recalculate amount → Amount recorded | Retain | Command result |
| Amount recorded → Policy settle | Remove and reroute | Amount recording alone does not trigger settlement |
| Policy settle → Request charge | Retain under guard | Settlement policy requests charge |

Reroute Response received (admissible) → Policy settle (guard as evidenced) in parallel to recalculation, not after Amount recorded. Keep the email request in the response-processing vicinity without an asserted trigger; add a localized question about it. Keep invoice generation separated; the independent eligibility job can be mentioned but no assumed actor or policy implementation. Verify true actor (packer) and information links are kept unchanged unless independently contradicted. Preserve horizontal chronology with gaps and independent branches. On a subsequent authorized edit, attach connectors natively at the correct anchors, inspect arrow heads and line styles, eliminate crossings and recheck all links against evidence. Exploratory frame out of scope. Nothing was changed.
