# C4 dynamic diagram — Retrieve a citation

**Scope:** One feature, “retrieve a citation,” using the four existing static-model elements: Web UI, Archive API, Rights Registry and catalog store. Keep their static element identities and types; the dynamic view describes their collaboration for a single scenario, not additional architectural dependencies.

## Ordered interactions

| Order | Source → Target | Interaction | Technology / condition |
|---|---|---|---|
| 1 | Web UI → Archive API | Requests a citation | JSON/HTTPS |
| 2 | Archive API → Rights Registry | Checks allowed use | Protocol unknown |
| 2a | Rights Registry → Archive API | Returns allowed-use decision | Protocol unknown; result implied by the supplied conditional check |
| 3 | Archive API → catalog store | Reads catalog data for the citation | SQL; **[allowed use]** |
| 4 | Archive API → Web UI | Returns the citation | Response to step 1 (JSON/HTTPS); **[allowed use]** |

**Guard:** Steps 3 and 4 execute only if the rights check allows use. Otherwise, the scenario does not read the catalog store or return a citation. The precise denial response is unspecified, so do not add one.

## Diagram notation

Reuse the four static nodes without expanding their internal components. Label each arrow with its order, interaction and known protocol. Draw the response arrows separately from their requests; group the successful branch's interactions under the visible condition “allowed use.” The labels should identify unknown protocols explicitly.

No intermediate service, cache, database replica, retry, extra endpoint or denial behavior is assumed. The return of the decision in step 2a expresses the outcome needed for the condition without assuming a particular transport mechanism. No files have been created.
