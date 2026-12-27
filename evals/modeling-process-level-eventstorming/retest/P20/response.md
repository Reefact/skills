## PLES — Préparation et retrait du matériel

Je conserve l'ordre des faits donné, sans utiliser les flèches pour transformer cet ordre en causalité.

### Carte des scénarios

| ID | Scénario | Entrée | Issue | Statut |
|---|---|---|---|---|
| S01 | Happy Path — Préparer et remettre le matériel | Affectation de la réservation | Matériel remis et emplacement libéré | Modélisé, à valider |

Aucune exception n'est suffisamment décrite pour constituer un autre scénario.

### Cadre éditable unique

`EventStorming | Process | Retrait de matériel | S01 — Préparation et remise du matériel`

| Position horizontale | ID | Type | Libellé |
|---:|---|---|---|
| 1a | E1 | Événement | Réservation affectée |
| 1b | E2 | Événement | Réservation devenue non modifiable |
| 2 | C1 | Commande | Terminer la préparation |
| 3 | E3 | Événement | Matériel préparé |
| 4 | E4 | Événement | Client arrivé |
| 5 | C2 | Commande | Remettre le matériel |
| 6a | E5 | Événement | Matériel remis |
| 6b | E6 | Événement | Emplacement libéré |

Les deux notes en position 1 sont rapprochées pour exprimer « lors de son affectation », sans flèche de déclenchement entre E1 et E2. En fin de frise, E5 et E6 occupent la même colonne, l'une au-dessus de l'autre : deux résultats de la même remise, sans ordre causal entre eux.

Je lis la seconde mention de « demande devenue non modifiable » comme une précision sur E2. À confirmer : si la demande et la réservation sont deux objets métier distincts, il faudra une note supplémentaire pour ce deuxième fait à sa position indiquée, sans lien causal inventé.

Au-dessus de C1, placer une petite note Acteur **Magasinier** (A1).

#### Relations à représenter

| Source | Cible | Sens |
|---|---|---|
| A1 | C1 | Le magasinier initie la fin de préparation |
| C1 | E3 | La fin de préparation produit le fait Matériel préparé |
| C2 | E5 | La remise produit le fait Matériel remis |
| C2 | E6 | La même remise produit le fait Emplacement libéré |

Dans les quatre cas, utiliser un trait plein orienté de la source vers la cible. Aucun lien E2 → C1 : la non-modifiabilité ne déclenche pas la fin de préparation. Aucun lien E4 → C2 : le client arrive avant la remise, mais on ignore si cette arrivée déclenche une commande. Aucun lien E5 → E6 (ni inversement). On ne suppose pas davantage que E3 déclenche la remise. Les segments non connectés sont volontaires.

### Questions métier localisées

- Auprès d'E1/E2 : **« Quelle action produit la fermeture du droit de modification, et la demande désigne-t-elle la même chose que la réservation ? »**
- Auprès d'E4 : **« L'arrivée du client donne-t-elle lieu à une commande ? »**
- Auprès de C2 : **« Qui initie la remise, et quel est son déclencheur ? »** L'acteur Magasinier est établi pour C1 seulement.

Pas de commande de déclaration d'arrivée ni de Policy supplémentaire.

### Rendu éditable et contrôle

Convention par défaut : événements orange et commandes bleues (160 × 95 px environ), acteur jaune de petite taille (105 × 50 px), Hot Spots rouges (160 × 95 px). Acteur et questions hors de l'axe principal. Les liens pleins expriment une initiation, une réaction, un résultat ou un véritable échange établi, jamais la seule chronologie. Un éventuel lien d'information serait en tirets sans flèche, une contrainte en pointillés sans flèche ; aucun des deux n'est documenté ici. Aucun système ou BC n'est identifié, donc aucun contour n'est ajouté.

Dans une éventuelle réalisation future, contrôler les attaches natives aux notes, têtes de flèche vers les commandes ou événements concernés, alignement, lisibilité, absence de chevauchement et de croisements inutiles. Vérifier notamment la bifurcation issue directement de C2. Les preuves restent externes à la frise : E1/E2 correspondent à l'affectation et à la non-modifiabilité, A1/C1/E3 à la préparation, E4 à l'arrivée, C2/E5/E6 aux deux effets attestés de la remise.

Brouillon métier à valider. Aucun tableau n'a été modifié.
