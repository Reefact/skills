# Context Mapping

Reference: DDD Crew [Context Mapping](https://github.com/ddd-crew/context-mapping/tree/6362f2793fd57e8d6e0dc78ed1dbf797ce5aa6c8) and its context-map-cheat-sheet.png.

Show strategic relationships, model influence and collaboration constraints, not runtime message ordering. State perspective and scope. Use labeled circular/oval bounded-context nodes (reference cheat sheet uses circles), short relationship labels and visible small pattern badges attached to the relevant end or between nodes. Adapt sizes and colors to DS without losing boundary identities.

Identify team relationship first: mutually dependent (thick connection), upstream/downstream (solid connection with U/D explicitly at ends), free (dotted connection labeled Free only when explicitly modeling independence, otherwise leave isolated). For U/D the upstream influences the downstream; U/D labels are authoritative, not arrows implying event or call direction. Show direction of influence if an arrow is used and explain it. Never infer a team agreement merely because a context calls another.

Pattern placement and meaning:
- Open Host Service (OHS) at upstream offering stable published integration; Published Language (PL) on the shared contract or publishing upstream with OHS when established.
- Conformist (CF) at downstream accepting upstream model; Anticorruption Layer (ACL) at downstream translating and shielding its model.
- Customer/Supplier (C/S): explicit planning/prioritization agreement, downstream customer and upstream supplier; annotate CUS/SUP only when evidence exists.
- Shared Kernel (SK) between contexts deliberately sharing model/code; distinct from any shared infrastructure.
- Partnership (P) between mutually dependent teams actively coordinating releases; do not infer from technical dependencies.
- Separate Ways (SW) between consciously independent solutions; no fabricated integration.
- Big Ball of Mud (BBoM) as rough irregular boundary for known muddled model; don't propagate its model as a clean bounded context.
If relationship type is unknown, visibly mark it unknown, not an invented pattern. Legend expands abbreviations and outlines connection meanings. Show external boundaries only when supported by scope.

Metadata: data-role="context" per context; data-role="relationship" per asserted relationship, with data-from/data-to and data-kind when known. Review pattern placement visually, especially ACL/CF downstream, OHS upstream, distinction between independence and dependency, explicit U/D labels and evidence for each agreement.
