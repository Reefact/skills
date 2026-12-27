I would organize the diagrams into an overview of the organization, followed by progressively more detailed views of Catalog.

| Order | Diagram | Scope |
|---|---|---|
| 1 | System landscape | Catalog and Editorial as separate software systems within the organization, the analyst using Editorial, and Editorial requesting citations from Catalog. Neither system is the central subject. |
| 2 | System context — Catalog | Catalog is the focal system; Editorial is a directly interacting external system relative to Catalog. Show Editorial requesting citations. Do not imply the analyst directly uses Catalog. |
| 3 | System context — Editorial | Editorial is the focal system; show the analyst using it and Catalog as a directly interacting external system providing citations. |
| 4 | Container diagram — Catalog | Once implementation evidence exists, show the applications, runtime boundaries, data stores, technologies and interactions that actually comprise Catalog. |
| 5 | Component diagrams — Catalog (optional) | Zoom into an individual Catalog container when its responsibilities and internal implementation are known and the detail is useful. |
| 6 | Code diagrams (optional) | Use selectively to explain particularly complex components. |

Although the systems share an organization, their boundaries remain independent. Team ownership can be recorded as supplementary information; it does not merge them into one software system.

**Information needed before implementation-level diagrams:**
- Catalog's actual application/process boundaries and data stores.
- Technologies and responsibilities of its containers.
- Internal and external relationships, including how Editorial requests citations.
- Relevant components and code where deeper diagrams are justified.
- Other users or external dependencies, if any.

No specific protocols, databases, components or deployment topology are known yet. The initial landscape and context descriptions can therefore be specified now, but Catalog's implementation diagrams should wait for evidence. This is a plan only; no diagrams or files were created.
