# DEC0003 — Stocker tous les horodatages de la base de données en UTC

## Statut

| Date | Statut | Note | Compte rendu associé |
| - | - | - | - |
| 2026-12-10 | Proposé | | |

## Contexte

Nous avons des services dans trois fuseaux horaires. Des horodatages sont stockés dans la base de données, et une référence de temps unique est nécessaire pour l’ensemble de ces services.

## Décision

Nous stockons tous les horodatages de la base de données en UTC.

## Justification

L’UTC fournit la référence de temps unique nécessaire aux horodatages stockés par des services répartis dans trois fuseaux horaires.

## Alternatives envisagées

Non consigné au moment de la décision.

## Conséquences

### Positives

Non consigné au moment de la décision.

### Négatives

Non consigné au moment de la décision.

### Risques

Non consigné au moment de la décision.
