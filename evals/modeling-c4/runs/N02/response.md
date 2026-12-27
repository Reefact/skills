Here's a proposed **Domain Message Flow Model (DMFM)** for admitting an article to a collection. The exact business terminology and decision rules aren't provided, so this is a starting hypothesis for discussion.

```mermaid
flowchart LR
    A([Editorial reviewer])
    P["Propose article"]
    PE["Article proposed"]
    R["Admit article to collection"]
    AE["Article admitted to collection"]
    D["Reject article"]
    DE["Article rejected"]
    A --> P --> PE
    PE -->|"Eligible according to collection rules"| R --> AE
    PE -->|"Not eligible"| D --> DE
    classDef command fill:#92c9fa,color:#111,stroke:#367fbe
    classDef event fill:#ffc181,color:#111,stroke:#bc702a
    class P,R,D command
    class PE,AE,DE event
```

- Blue: imperative command messages.
- Orange: past-tense domain event messages.
- Arrows: collaboration and causal flow between messages.
- The two outcomes are mutually exclusive alternatives.

Points to clarify with domain experts: Who can propose and admit an article? Is admission manual or governed by an automatic policy? What collection criteria must be satisfied? Is there a distinct review message? These decisions may introduce additional domain messages and boundaries.
