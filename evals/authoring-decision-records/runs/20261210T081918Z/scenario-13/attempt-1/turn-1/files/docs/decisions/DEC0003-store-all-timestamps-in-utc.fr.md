# DEC0003 — Stocker tous les horodatages de la base de données en UTC

## Statut

| Date | Statut | Note | Compte rendu associé |
| - | - | - | - |
| 2026-12-10 | Proposé | | |

## Contexte

Nos services fonctionnent dans trois fuseaux horaires. Ils ont besoin d’une référence de temps unique.

## Décision

Nous stockons en UTC tous les horodatages de la base de données.

## Justification

Les services fonctionnent dans trois fuseaux horaires et ont besoin d’une seule référence ; l’UTC est cette référence unique pour chaque horodatage stocké.

## Alternatives envisagées

Non consigné au moment de la décision.

## Conséquences

### Positives

Non consigné au moment de la décision.

### Négatives

Non consigné au moment de la décision.

### Risques

Non consigné au moment de la décision.
