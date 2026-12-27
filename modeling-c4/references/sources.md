# C4 Model reference notes (27 December 2026)

Official site by Simon Brown, CC BY 4.0. Retrieved 27 December 2026; read the text of the listed pages in full (example images were not inspected). Summaries below paraphrase the source rather than copying the examples; new examples are original.

- https://c4model.com/ and https://c4model.com/diagrams : four zoomed static views, optional auxiliary views; context/container typically sufficient.
- https://c4model.com/diagrams/system-context : one system in focus, direct users/external systems; broad audience, omit internal technology.
- https://c4model.com/diagrams/container : one system, logical executing apps and data stores, major technologies and communications; deployment belongs to environmental view.
- https://c4model.com/abstractions/container : runtime separation, browser SPA vs server where meaningful, logical data stores; not Docker or infrastructure.
- https://c4model.com/diagrams/component and https://c4model.com/abstractions/component : one container zoom; cohesive responsibilities behind interfaces in same runtime, neighbors directly related; no compulsory component diagram.
- https://c4model.com/diagrams/code : one component, code-level representation (class/interface or equivalent), useful selective detail derived from actual code, optional.
- https://c4model.com/diagrams/system-landscape : portfolio scope; people and systems without one focal system.
- https://c4model.com/diagrams/dynamic : a particular feature, ordered interaction of elements drawn from static architecture, collaboration or sequence style; optional.
- https://c4model.com/diagrams/deployment : one environment, logical system/container instances in nested hosting nodes, infrastructure if relevant.
- https://c4model.com/diagrams/notation and https://c4model.com/diagrams/checklist : flexible visual grammar, explicit type/name/responsibility, title/scope and legend, meaningful directional labeled arrows; tech for containers/components and communication protocol. Do not prescribe blue/grey. Labels make distinction accessible.
- https://c4model.com/abstractions/microservices : depends on system/team boundary, a service can be represented as containers or a system depending on ownership; no universal map.
- https://c4model.com/abstractions/queues-and-topics : represent logical queue/topic data stores or explicit via relation; broker hub hides coupling, actual broker deployment belongs to deployment view. Respect ownership.
