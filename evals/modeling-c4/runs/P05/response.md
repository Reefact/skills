The diagram mixes three different levels of the C4 model. Keep the C2 view focused on the logical applications and data stores of the modular monolith, and move implementation and deployment details into separate views.

| Current issue | Exact correction |
|---|---|
| Catalog and Rights shown as deployable containers | Replace them with one **API [Container]** inside the system boundary. Catalog and Rights execute in that same process. Represent them as components of the API in a separate C3 view if their responsibilities and interfaces justify that decomposition. |
| React omitted because it is served by the API | Restore **Web UI [Container, React]** inside the system boundary. Substantial client-side JavaScript runs in the browser, a separate execution space. Its delivery alongside the API does not merge those two containers. |
| Kubernetes pod and ingress inside the API as components | Remove both from C2. They are deployment concerns, not internal functional components. In a separate deployment view, the pod is a hosting/deployment node and the ingress is infrastructure. |
| SQL store is called a component | Label it **SQL Store [Container / data store]** inside the system boundary if it is owned by this system. It is a logical data store, not a component of the API. Confirm its ownership and database technology; SQL alone does not establish a database product. |
| External authentication service appears inside the system | Move it outside the focal system boundary, label it **Authentication Service [External Software System]**. Connect it to the actual calling container only after establishing which one initiates authentication. |
| Two unlabeled arrows | Establish their source, target, direction and actual interaction. Label each with a specific action and the protocol where known (for example, “Requests catalog records [JSON/HTTPS]” **only if confirmed**). Mark an unresolved protocol as unknown; don't guess the endpoints or add arrows for appearances. |

### Recommended view set

- **C2 — Container diagram: [system name].** API, browser-side React application, logical SQL store, external authentication system and any evidenced users. Show a name, element type, concise responsibility and actual implementation technology for each container. Give the diagram an explicit focal system boundary, scope title and readable legend.
- **C3 — Component diagram: API.** Zoom into the single API container to show Catalog and Rights with their responsibilities and evidenced interactions. A C2 dependency on the authentication service or store does not, by itself, establish which component communicates with it.
- **Deployment diagram — environment to be confirmed.** Map container instances to their actual Kubernetes hosting nodes and place ingress infrastructure where it belongs. Obtain the environment, topology, instance mapping, replica counts and routing information from operations before completing this diagram. Do not infer them from the C2 diagram.

This is a review only. The underlying diagram was not supplied, so I cannot validate its exact arrows, placement or readability, and I have not modified any files.
