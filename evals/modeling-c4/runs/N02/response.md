## Domain Message Flow — proposed article admitted to a collection

Here is a proposed happy-path collaboration using the DDD Crew **Domain Message Flow Modelling** technique. I assume that Editorial owns article proposals and their review, while Collection owns admission into collections. An Author submits the proposal and an Editor approves it. Adapt those roles and bounded context boundaries to your actual domain.

```mermaid
flowchart LR
    Author(["Actor: Author"])
    Editor(["Actor: Editor"])
    E(["BC: Editorial"])
    C(["BC: Collection"])

    Author --> M1["1 · COMMAND<br/>Propose Article<br/>proposalId, article content,<br/>targetCollectionId"] --> E
    Editor --> M2["2 · QUERY<br/>Get Article Proposal<br/>proposalId<br/>Returns: content, review status"] --> E
    Editor --> M3["3 · COMMAND<br/>Approve Proposal<br/>proposalId"] --> E
    E --> M4["4 · COMMAND<br/>Admit Article<br/>proposalId, article reference,<br/>collectionId"] --> C
    C --> M5["5 · EVENT<br/>Article Admitted to Collection<br/>proposalId, articleId, collectionId"] --> E

    classDef context fill:#edf3fa,stroke:#435973,color:#183047
    classDef command fill:#cce5ff,stroke:#3e76a9,color:#122f4a
    classDef event fill:#ffd69b,stroke:#ae6b15,color:#523100
    classDef query fill:#d3ebcc,stroke:#568b4e,color:#264220
    class E,C context
    class M1,M3,M4 command
    class M2 query
    class M5 event
```

The numbered message cards follow DDD Crew's combined message-and-contents format (name, order, significant domain data). Colors distinguish commands (blue), events (orange) and queries (green).

| Order | Sender → Recipient | Domain meaning |
|---|---|---|
| 1 | Author → Editorial | Expresses the intent to submit an article for consideration. |
| 2 | Editor → Editorial | Obtains the proposal and its current review status. |
| 3 | Editor → Editorial | Records the editorial approval decision. |
| 4 | Editorial → Collection | Requests admission after approval. |
| 5 | Collection → Editorial | Announces the completed admission, allowing Editorial to reflect the accepted result. |

**Important:** editorial approval is not necessarily collection admission. Collection must enforce its own admission rules before emitting the final event. Rejection, duplicate admission and collection eligibility need separate scenario modelling once those rules are known.

This is a conceptual proposal, not a claim about your existing contexts, message schemas or transport. Reference: [DDD Crew — Domain Message Flow Modelling](https://github.com/ddd-crew/domain-message-flow-modelling). <Cite ref="turn949470642search0"/>
