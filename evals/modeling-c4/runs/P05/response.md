The diagram currently mixes logical architecture and deployment. I would make the following changes.

| Current issue | Correction |
|---|---|
| Catalog and Rights shown as deployable containers | Replace them with a single API container. Catalog and Rights are modules of that process; show their decomposition in a separate C3 diagram zooming into the API, if useful. |
| React omitted because it is delivered by the server | Add the React single-page application as a client-side web application container. It executes in the user's browser, independently of the server-side API process. |
| Kubernetes pod and ingress drawn as components within the API | Remove both from C2. Kubernetes pods and ingress belong in a separate deployment diagram, not a component diagram. |
| SQL store classified as a component | Show it as a datastore container in the C2 view (assuming it belongs to the modeled system). |
| Authentication service shown inside the system | Move it outside the software-system boundary and mark it as an external software system. |
| Two unlabeled arrows | Give every arrow a direction and a meaningful label stating what the source does with the target. Include technology/protocol where known. Confirm unknown interactions rather than guessing them. |

The revised C2 should have a named system boundary, containers for the React SPA, API and SQL datastore, and the external authentication service outside. Each element should identify its name, type, responsibility and, for containers, technology. Show users if known and only relationships supported by the architecture. Use a scope-specific title and legend.

**Separate views:** C3 can describe the Catalog and Rights modules inside the API. Operations should have a separate deployment diagram for a particular environment. The pod and ingress may appear there, but first obtain the actual environment topology, hosting and mappings between container instances and deployment nodes. Do not infer the number of pods, their placement, networking or replication from this C2 description.

No files or diagrams have been modified.
