Start with a **System Landscape diagram**, then zoom into Catalog. Do not put either system inside the other's system boundary: they are distinct systems with separate owning teams, even though Editorial depends on Catalog.

## Proposed view set

| Order | View | Scope and content | Readiness |
|---|---|---|---|
| 1 | C4 System Landscape | Organization-wide view of **Catalog**, **Editorial** and the **Analyst**. Show Editorial → Catalog: “Requests citations”; Analyst → Editorial: “Uses”. Annotate each system's distinct team ownership. Neither system is the focal system of this view. | Ready from the supplied information |
| 2 | C1 — Catalog | Catalog is the sole focal software system. Editorial appears outside Catalog's scope and requests citations from it. Do not show Analyst as a direct Catalog user; no such relationship is stated. | Ready |
| 3 | C1 — Editorial | Editorial is the sole focal software system. Analyst uses it, and Catalog is a separate supporting software system that Editorial calls for citations. Useful as a companion view if this system also needs standalone documentation. | Ready |
| 4 | C2 — Catalog | One Catalog system boundary, populated with its real executing applications and logical data stores. Show the evidenced interfaces to Editorial. | Wait for implementation evidence |
| 5 | C3 — selected Catalog container; optionally C4 — selected component | Only produce these views if the detail helps an implementation stakeholder. Scope each diagram to a single selected container or component respectively. | Optional; requires source or design evidence |

The C1 diagrams can be prepared from the landscape inventory without inventing internal structure. Catalog and Editorial should have consistent names and identities across all views.

## Evidence needed before the implementation zoom

- Catalog's actual applications and their execution boundaries, data stores, responsibilities and technologies.
- Invocation path from Editorial, the actual receiving container, interaction contract and protocol.
- Component boundaries, internal dependencies and actual code details if C3 or C4 are subsequently required.
- Team names and responsibilities beyond the fact that the teams are distinct.

No infrastructure, deployment topology, database, API technology, protocol or implementation stack can be asserted yet. In particular, Catalog may or may not contain an API, worker or database. I would gather architectural documentation and code before proposing its C2.

This is a planning-only deliverable; no diagrams or files have been created.
