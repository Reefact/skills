# DEC0003 — Stocker tous les horodatages de la base de données en UTC

## Statut

| Date | Statut | Note | Compte rendu associé |
| - | - | - | - |
| 2026-12-10 | Proposé | | |

## Contexte

L’organisation exploite des services dans trois fuseaux horaires. Des horodatages sont stockés dans la base de données.

## Décision

Nous stockons tous les horodatages de la base de données en UTC.

## Justification

Les services opèrent dans trois fuseaux horaires et ont besoin d’une référence commune ; stocker tous les horodatages en UTC la fournit.

## Alternatives envisagées

Non consigné au moment de la décision.

## Conséquences

### Positives

Non consigné au moment de la décision.

### Négatives

Non consigné au moment de la décision.

### Risques

Non consigné au moment de la décision.
