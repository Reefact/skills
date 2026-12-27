# AS-IS — Subscription shipment

Editable layout specification — no board changed.

| Region (existing system) | Responsibility and left-to-right cards |
|---|---|
| Portal (A) | Command Validate request → Event Request validated; Command Record subscription → Event Subscription recorded; Command Schedule shipment → Event Shipment scheduled |
| Carrier | Command Accept delivery → Event Delivery accepted; Command Complete delivery → Event Delivery completed; Command Send confirmation → Event Confirmation sent |
| Portal (B) | Event Confirmation received; Command Record delivery status → Event Delivery status recorded |

Arrange the blocks adjacent and in story order: Portal A / Carrier / Portal B. Use one transparent gray dashed container per block and identical pink Portal labels on both Portal regions. The two Portal regions represent the same existing system. Connect Confirmation sent → Confirmation received to express the handoff. Within a region, use solid directed command-result arrows. Horizontal placement for the remaining sequence unless a causal trigger is evidenced.

Separate red Hot Spot below the story, outside any system boundary: “Fraud check?” No ownership, action or business context inferred.
