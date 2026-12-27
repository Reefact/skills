# Scénario — Traitement d'une demande acceptée

Spécification éditable ; aucune modification de tableau.

```mermaid
flowchart LR
 A[Événement : Demande acceptée] --> N[Commande : Notifier]
 A --> R[Commande : Réserver la capacité]
 N --> N2[Événement : Notification envoyée]
 R --> R2[Événement : Capacité réservée]
 N2 --> J{Les deux résultats acquis}
 R2 --> J
 J --> C[Commande : Confirmer le traitement]
 M[Acteur : Responsable] --> C
 U[Modèle de lecture : État des deux résultats] -.- C
 C --> E[Événement : Traitement confirmé]
```

Le losange représente la convergence logique, non une action supplémentaire. Les deux branches sont indépendantes ; aucun ordre entre elles n'est posé. Les flèches pleines désignent les dépendances avérées, le lien pointillé sans flèche la consultation de l'état. À côté du modèle de suivi, un Hot Spot « L'état 'terminé' implique-t-il une clôture définitive ? ». Ne pas transformer cet état en événement de clôture.
