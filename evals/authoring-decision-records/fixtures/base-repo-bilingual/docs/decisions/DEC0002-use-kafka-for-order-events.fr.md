# DEC0002 — Utiliser Kafka pour les événements de commande

## Statut

| Date | Statut | Note | Compte rendu associé |
| - | - | - | - |
| 2026-02-10 | Proposé | | |
| 2026-02-17 | Accepté | | |

## Contexte

Les événements de commande sont produits par le service de paiement et consommés par la facturation et l’expédition. Ils sont actuellement échangés par interrogation périodique de la base. La facturation et l’expédition doivent chacune recevoir tous les événements.

## Décision

Nous utilisons Kafka comme broker des événements de commande.

## Justification

Kafka permet à la facturation et à l’expédition de consommer indépendamment les mêmes événements. Son partitionnement garantit l’ordre strict des événements requis par l’entrepôt.

## Alternatives envisagées

### Conserver l’interrogation périodique de la base

Elle est déjà en place. **Rejetée car :** elle ne passe pas à l’échelle avec le nombre de consommateurs.

## Conséquences

### Positives

Les consommateurs sont découplés du producteur et les uns des autres.

### Négatives

Un cluster Kafka doit être exploité.

### Risques

Le cluster pourrait devenir un point unique de défaillance.
