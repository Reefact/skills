Voici une proposition de **Context Map stratégique DDD**, à valider selon les responsabilités réelles des bounded contexts. Je pars de l'hypothèse que Catalogue fournit les références d'ingrédients ou de produits, et que Recettes fournit à Éditorial les recettes publiables.

```mermaid
flowchart LR
  C["BC Catalogue · U"]
  R["BC Recettes · D / U"]
  E["BC Éditorial · D"]
  C -->|"Published Language : références de produits"| R
  R -->|"Published Language : recettes publiables"| E
```

- **U (Upstream)** : contexte qui fournit le modèle ou le contrat d'intégration.
- **D (Downstream)** : contexte qui consomme le modèle ou le contrat.
- **Published Language (PL)** : langage d'échange documenté et partagé, sans imposer le modèle interne du contexte fournisseur.

Recettes est downstream de Catalogue, mais upstream d'Éditorial. Les flèches représentent ici le sens de fourniture du contrat, pas le sens des appels techniques.

Les contrats d'échange et le sens des dépendances sont des hypothèses : il faudra les confirmer avec les équipes avant de choisir éventuellement des patterns complémentaires, tels qu'Open Host Service ou Anti-Corruption Layer.
