# C4 views and abstraction boundaries

The C4 Model (Simon Brown) supplies hierarchical software architecture abstractions and independent supporting views. These are working conventions paraphrased from the official pages listed in the skill’s source notes.

| View | Focal scope and primary elements | Include only useful direct supporting elements |
|---|---|---|
| C1 System context | Exactly one software system; what it provides | People/roles and other software systems with a direct relationship to that system. No internal applications, stores, frameworks or protocols. A system can be organizationally internal but outside this view's scope. |
| C2 Container | Exactly one system boundary, with applications/runtime boundaries and logical data stores | People and external systems related to those containers. Show major technology and interface/protocol if known. No internal components/classes, deployment instances, hosts, Kubernetes pods or load balancers. |
| C3 Component | Exactly one container boundary; cohesive groups of functionality with meaningful interfaces, within that execution space | Directly related other containers, people or systems. Do not expand neighboring containers into their internal components. Distinguish an enclosing system context if helpful without changing the focal boundary. |
| C4 Code | Exactly one component; source-level entities such as classes, interfaces, functions, schema tables | Relevant real signatures/members and code relationships only, using UML class/ER or other appropriate notation. Dependencies and implementation are not interchangeable. Do not reverse engineer absent source. Prefer automated extraction for long-lived detail. |

C1 and C2 are the usual starting point. Add C3/C4 only for useful detail; no requirement to produce all four. Keep identically named logical elements consistent across views, no cross-level arrows to invented children. Separate an actual (AS-IS) inventory and a proposed TO-BE design. Unknown technology or interaction is not a blank to fill with a plausible guess.

## Runtime boundaries and ownership

- A C4 container is an executing application or a logical data store, irrespective of how it is hosted. A significant browser-side SPA and server API run in different process spaces even when shipped together. Server-rendered HTML with incidental JavaScript need not create another container. An in-process module, class library, DLL or Bounded Context is not automatically a separate container. A separate worker process can be one. A database schema or blob store can be a container; the database server or disk host is a deployment node where relevant.
- Represent a microservice as a software system if the agreed system and ownership scope justifies it, otherwise as one or more containers in the focal system. Do not assume one per team or one per BC; use evidence, ask when consequential.
- Show stated queue/topic as a logical message store (or use named via relationships if the point-to-point coupling is clearer without separate nodes). Avoid a generic broker hub that hides which producers and consumers collaborate. Distinguish publish, consume and subscribe, direction and supplied protocol. The broker host, cluster and replica counts belong to a deployment view. Determine store ownership before drawing system boundaries.
- Logical system/container views do not assert environmental topology, instance counts or availability.

## Supporting diagrams

- **System landscape:** portfolio, department or organization as scope; several systems and their users, no one privileged focal system. It can link to individual C1 views. Do not turn departments or BCs into systems absent evidence.
- **Dynamic:** one feature/scenario at a time; reuse existing static element identities and types. Use numbered interactions to show order or a sequence-style layout if useful. State conditional/parallel behavior from evidence, keep request and response distinct. Unknown technology remains unknown. Do not manufacture a static dependency or a service merely to complete the sequence. A generic UML sequence or DDD message flow request belongs to its own method, unless explicitly asking for C4 dynamic.
- **Deployment:** one named environment per diagram, with instances of existing software systems/containers mapped into actual deployment nodes (devices, VMs, runtimes, Docker, hosted stores, etc.). Nested nodes express hosting; infrastructure nodes (DNS/load balancer/firewall) may be shown where relevant. Replicas of one logical container share its identity, not different C2 containers. Draw only known communication, no guessed topology, availability or staging. Types and environment must be clear.

## Evidence and review

Element names, concise responsibilities, level/type and technology where relevant make the view comprehensible independent of color. Include a title/type/scope and visible key for any shapes/styles and acronyms used. A specific directed edge should say what its source does to its target; where an inter-process protocol is applicable but unknown mark it unknown. Do not attach a caller to a C3 endpoint simply because that caller communicates with the API at C2. Read the actual route, handler or evidence or flag that unresolved binding outside the C3 view. At C4 use explicit realization/dependency/association notation and a legend, omit unsupplied visibility, types, return values and multiplicities.
