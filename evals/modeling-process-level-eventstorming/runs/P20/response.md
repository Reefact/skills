## Carte des scénarios
S01 — Happy Path : matériel préparé puis remis à partir d'une réservation affectée ; issue : matériel remis et emplacement libéré. Modélisé, brouillon. Aucune autre issue documentée.
## EventStorming | Process | Retrait de matériel | S01 — Remettre le matériel
Frise éditable (ordre partiel fourni):
- E1 [Événement] Réservation affectée ; E2 [Événement] Réservation devenue non modifiable, conséquence de l'affectation (E1 → E2 pour la relation explicite, sans policy ou commande de verrouillage inventée).
- Plus tard : C1 [Commande] Terminer la préparation → E3 [Événement] Matériel préparé. A1 [Acteur] Magasinier → C1, flèche pleine d'initiation au-dessus de C1. Aucun lien E2→C1 : la non-modifiabilité ne déclenche pas la préparation. Si « demande non modifiable » désigne un autre fait plutôt que cette même contrainte, le sens et l'ordre exact sont à confirmer (H1).
- E4 [Événement] Client arrivé avant la remise. H2 [Hot Spot] Cette arrivée déclenche-t-elle une commande ? Ne pas inventer de commande d'arrivée ou d'acteur lié à la remise.
- C2 [Commande] Remettre le matériel avec deux sorties parallèles : C2 → E5 [Événement] Matériel remis et C2 → E6 [Événement] Emplacement libéré. Les deux sont produits par la même action, aucune flèche E5→E6 ni causalité de réaction. H3 [Hot Spot] Qui initie la remise ? Le magasinier n'est attesté que pour la fin de préparation.
Les étapes sont placées de gauche à droite selon l'ordre fourni, mais pas de flèches entre les groupes indépendants E2/C1, E3/E4 ou E4/C2. Les sorties E5/E6 sont au même niveau temporel. Légende par défaut : événements orange, commandes bleues, acteurs jaunes, Hot Spots rouges ; flèches pleines uniquement pour les liens explicitement établis.
## Registre hors frise
E1/E2 : non-modifiabilité lors de l'affectation. C1/E3/A1 : préparation indépendante, achevée par le magasinier. E4 : arrivée avant remise, déclencheur inconnu. C2/E5/E6 : deux effets frères. H1–H3 : ambiguïté et responsabilités non fournies. Spécification textuelle éditable, non validée ; aucun tableau modifié.
