Voici une proposition de **Process Level EventStorming** pour le prêt d'une bouteille (mise à disposition temporaire d'une bouteille physique, puis restitution).

Les règles de disponibilité, d'échéance, d'acceptation et de litige sont des hypothèses à valider avec le métier.

### Légende des post-it

- 🟧 Événement métier : fait survenu, au passé.
- 🟦 Commande : intention de modifier le métier, à l'impératif.
- 🟪 Politique : « Quand… alors… ».
- 🟨 Acteur : personne effectuant la commande.
- 🟩 Read model : informations nécessaires à une décision.
- 🟥 Hot spot : question ouverte ou règle contestée.

## Parcours nominal et exceptions

```mermaid
flowchart TD
    RM["Disponibilité des bouteilles"] --> A["Emprunteur"]
    A --> C1["Demander le prêt"]
    C1 --> E1["Prêt demandé"]
    E1 --> P1["Quand un prêt est demandé,<br/>vérifier son éligibilité"]
    P1 --> C2["Évaluer la demande"]

    C2 -->|Disponible et éligible| E2["Prêt accepté"]
    C2 -->|Indisponible ou inéligible| E3["Prêt refusé"]

    E2 --> G["Gestionnaire"]
    G --> C3["Remettre la bouteille"]
    C3 --> E4["Bouteille remise à l'emprunteur"]
    E4 --> P2["Quand la bouteille est remise,<br/>fixer une échéance"]
    P2 --> C4["Enregistrer l'échéance"]
    C4 --> E5["Échéance de restitution fixée"]

    E5 --> A2["Emprunteur"]
    A2 --> C5["Restituer la bouteille"]
    C5 --> E6["Bouteille restituée"]
    E6 --> P3["Quand une bouteille est restituée,<br/>contrôler son état"]
    P3 --> C6["Contrôler la bouteille"]
    C6 -->|État acceptable| E7["Restitution validée"]
    C6 -->|État non acceptable| E8["Bouteille endommagée constatée"]
    E7 --> P4["Quand la restitution est validée,<br/>clôturer le prêt"]
    P4 --> C7["Clôturer le prêt"]
    C7 --> E9["Prêt clôturé"]
    E8 --> P5["Quand un dommage est constaté,<br/>ouvrir un dossier"]
    P5 --> C8["Ouvrir un litige"]
    C8 --> E10["Litige ouvert"]

    E5 -->|Échéance atteinte sans retour| E11["Échéance de restitution dépassée"]
    E11 --> P6["Quand le prêt est en retard,<br/>demander une restitution"]
    P6 --> C9["Envoyer un rappel"]
    C9 --> E12["Rappel de restitution envoyé"]
    E12 --> A2

    classDef event fill:#FFD199,stroke:#B66D1B,color:#402A12
    classDef command fill:#C9E1FF,stroke:#3378C0,color:#163659
    classDef policy fill:#E5CDF8,stroke:#7C49A7,color:#382253
    classDef actor fill:#FFF0A3,stroke:#A88F1D,color:#51450A
    classDef read fill:#D9F0CE,stroke:#579344,color:#304D25
    class E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12 event
    class C1,C2,C3,C4,C5,C6,C7,C8,C9 command
    class P1,P2,P3,P4,P5,P6 policy
    class A,G,A2 actor
    class RM read
```

L'événement temporel « Échéance de restitution dépassée » ne survient que si le prêt est toujours ouvert et la bouteille non restituée. Un retard n'interdit pas la restitution ultérieure.

## 🟥 Hot spots pour l'atelier métier

- L'acceptation réserve-t-elle la bouteille immédiatement ? Que faire si elle n'est jamais récupérée ?
- Quelle durée de prêt et quelles conditions de prolongation ?
- Quels critères distinguent un dommage acceptable d'un dommage litigieux ?
- À partir de quand une bouteille est-elle considérée comme perdue ?
- Qui décide de clôturer un litige et de remettre la bouteille à disposition ?

Le diagramme montre le comportement métier, pas des écrans, des appels techniques ou des agrégats. Il s'agit d'une première modélisation à confronter à un atelier : notamment, aucun prélèvement, pénalité ou facturation automatique n'est supposé.
