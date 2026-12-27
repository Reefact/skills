Voici une première **Context Map stratégique DDD**, selon les patterns du DDD Crew.

Je pars de l'hypothèse que Catalogue est la référence pour les articles, Recettes compose des recettes utilisant ces articles, et Éditorial exploite les données du catalogue et les recettes pour produire ses contenus. Ces dépendances sont à confirmer : les noms des BC ne suffisent pas à les établir.

```mermaid
flowchart LR
    CAT(["Catalogue<br/>Bounded Context"])
    REC(["Recettes<br/>Bounded Context"])
    EDI(["Éditorial<br/>Bounded Context"])

    CAT -->|"U → D · PL Articles"| REC
    CAT -->|"U → D · PL Articles"| EDI
    REC -->|"U → D · PL Recettes"| EDI
    classDef bc fill:#e7effc,stroke:#365b89,color:#122f4a,stroke-width:2px
    class CAT,REC,EDI bc
```

**Légende :** U = Upstream, D = Downstream, PL = Published Language. Ici, les flèches représentent la propagation du modèle de l'amont vers l'aval, pas le sens des appels techniques.

| Upstream | Downstream | Published Language proposé |
|---|---|---|
| Catalogue | Recettes | Références et caractéristiques d'articles |
| Catalogue | Éditorial | Références et informations publiables des articles |
| Recettes | Éditorial | Références, composition et informations publiables des recettes |

Catalogue est donc upstream vis-à-vis des deux autres BC. Recettes est downstream de Catalogue, mais upstream vis-à-vis d'Éditorial. Éditorial est downstream sur ces deux relations.

Un Published Language est un contrat de communication métier documenté ; il ne signifie pas que les modèles internes sont partagés. La stratégie d'intégration côté downstream (Conformist ou Anti-Corruption Layer) et la relation de gouvernance entre équipes restent à déterminer.

Cette carte est une proposition à valider avec les experts métier et les équipes, notamment sur l'existence de la dépendance directe Catalogue–Éditorial. Référence de la notation : [DDD Crew — Context Mapping](https://github.com/ddd-crew/context-mapping). <Cite ref="turn968279122search0"/>
