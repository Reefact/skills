## C4 dynamic diagram — Retrieve a citation

**Scope:** One feature, retrieving a citation. Reuse the four elements of the existing static model: Web UI, Archive API, Rights Registry and catalog store.

### Ordered interactions

| Order | Source → Destination | Interaction |
|---|---|---|
| 1 | Web UI → Archive API | Requests a citation [JSON/HTTPS] |
| 2 | Archive API → Rights Registry | Checks allowed use [protocol unknown] |
| 3 | Archive API → catalog store | [Only if allowed] Reads the catalog record to obtain its citation [SQL] |
| 4 | Archive API → Web UI | [Only if allowed] Returns the citation in the response |

Steps 3 and 4 belong together to the conditional branch following the rights check. The denied-use response and status codes are not specified and should not be invented.

Use the same element names, element types and boundaries as the static model. The diagram consists of these existing elements linked by arrows labeled with the interaction numbers and responsibilities, with a guard indicating the allowed-use condition. This is a C4 dynamic view of a specific collaboration, not another static architecture view or a new architecture of services.

No files were created.
