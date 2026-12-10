# DEC0001 — Utiliser une seule base de données relationnelle

## Statut

| Date | Statut | Note | Compte rendu associé |
| - | - | - | - |
| 2024-06-03 | Accepté | | |

## Contexte

Le produit est constitué d’une application déployable. L’équipe a une expérience limitée de l’exploitation de bases distribuées. Les volumes devraient rester faibles pendant les deux prochaines années.

## Décision

Nous stockons toutes les données applicatives dans une seule base relationnelle.

## Justification

Une base relationnelle simplifie l’exploitation pour une équipe peu expérimentée en bases distribuées et suffit aux volumes attendus.

## Alternatives envisagées

### Une base distribuée

Envisagée pour la croissance future. **Rejetée car :** les volumes attendus ne la justifient pas.

## Conséquences

### Positives

Exploitation simple et transactions sur toutes les données.

### Négatives

Le passage à plusieurs instances nécessitera des modifications.

### Risques

Les volumes pourraient croître plus vite que prévu.
