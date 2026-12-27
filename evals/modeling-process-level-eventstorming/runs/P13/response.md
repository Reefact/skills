## Carte des scénarios
| ID | Intention | Entrée | Issue / statut |
|---|---|---|---|
| S01 | Happy Path — confirmer le traitement | Demande acceptée | Traitement confirmé ; clôture définitive inconnue. Modélisé, à valider. |
| S02 | Échec d'une notification ou réservation | Branche concernée | Reprise et issue à clarifier. Proposition uniquement. |

## EventStorming | Process | Traitement d'une demande | S01 — Traitement confirmé
Frise éditable ; les deux branches ne sont pas ordonnées entre elles.

- E1 [Événement] Demande acceptée.
- Branche haute : E1 → P1 [Policy] À l'acceptation, déclencher la notification → C1 [Commande] Notifier → E2 [Événement] Notification terminée.
- Branche basse : E1 → P2 [Policy] À l'acceptation, réserver la capacité → C2 [Commande] Réserver la capacité → E3 [Événement] Réservation de capacité terminée.
- Jonction : E2 ET E3 sont les préconditions de C3 [Commande] Confirmer le traitement → E4 [Événement] Traitement confirmé. Il s'agit d'une décision du responsable, pas d'une réaction automatique. Aucun lien E2 → E3.
- A1 [Acteur] Responsable → C3 (flèche pleine d'initiation, acteur au-dessus).
- R1 [Read Model] État de la notification et de la réservation — C3 (trait discontinu, sans flèche, en dessous).
- G1 [Contrainte] Les deux opérations sont terminées ··· C3 (pointillé sans flèche).
- H1 [Hot Spot] Traitement confirmé = clôture définitive ? près de E4. L'état de suivi « terminé » n'est pas un événement de clôture.
- H2 [Hot Spot] Que se passe-t-il si une branche échoue ? près de la jonction.
Légende par défaut : événements orange, commandes bleues, policies violettes, acteurs jaunes, modèles verts, contraintes neutres, Hot Spots rouges. Les flèches pleines indiquent exclusivement réactions, actions et résultats attestés. Jonction exprimée par la contrainte et l'ordre partiel.
## Registre hors frise
E1, P1/P2, C1/C2, E2/E3 : déclenchements et achèvements indépendants décrits. A1, C3, R1, G1, E4 : décision humaine après les deux achèvements. H1 : état technique observé, sens métier non établi. H2 : gestion des échecs non fournie. Brouillon éditable, aucun tableau modifié.
