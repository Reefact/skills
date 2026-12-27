# Préparation et retrait — Happy Path

[Ouvrir le SVG autonome et éditable — S01](s01-preparation-retrait.svg). Un seul cadre, textes et formes vectoriels natifs. Aucun tableau collaboratif n'a été modifié. Périmètre : création de la réservation jusqu'aux deux effets de la remise. Je modélise le récit fourni, sans présumer qu'il s'agit d'une observation AS-IS validée plutôt que d'une description cible. Brouillon à valider en atelier.

## Carte des scénarios (navigation séparée)

| Identifiant | Intention / entrée | Résultat et raccord | Justification | Statut |
|---|---|---|---|---|
| [S01](s01-preparation-retrait.svg) | Happy Path — préparer et remettre le matériel ; entrée : création d'une réservation | Matériel remis et Emplacement libéré. Aucun raccord ultérieur connu | Une seule histoire métier complète, avec la préparation indépendante de la fermeture du droit | Modélisé, non validé |

Aucune alternative établie dans les informations fournies ; aucun autre scénario dessiné.

## Spécification éditable et registre de preuves — S01

Source E01 : récit fourni — le logiciel crée la réservation, affecte le matériel puis ferme le droit de modification ; le magasinier termine ensuite la préparation indépendamment de cette fermeture ; la remise produit Matériel remis et Emplacement libéré. E02 : deux BC candidats nommés, frontières non validées. Les actions et faits découlent directement des verbes et résultats donnés ; ce ne sont pas des preuves indépendantes du comportement réel.

| ID | Type | Libellé | Provenance |
|---|---|---|---|
| sys1 | Système | Logiciel de gestion | E01 |
| c1 / e1 | Action / événement | Créer une réservation / Réservation créée | E01 : logiciel crée |
| c2 / e2 | Action / événement | Affecter le matériel / Matériel affecté | E01 : logiciel affecte |
| c3 / e3 | Action / événement | Fermer le droit de modification / Droit de modification fermé | E01 : logiciel ferme |
| a1 | Acteur | Magasinier | E01 : termine la préparation |
| c4 / e4 | Action / événement | Terminer la préparation / Préparation terminée | E01 |
| c5 | Action | Remettre le matériel | E01 : la remise |
| e5 | Événement | Matériel remis | E01 : effet explicite |
| e6 | Événement | Emplacement libéré | E01 : autre effet explicite |
| bc1, bc3 | Hot Spot | BC : Réservations ? | E02, contours hypothétiques |
| bc2, bc4 | Hot Spot | BC : Matériel ? | E02, contours hypothétiques |
| h1 | Hot Spot | Déclencheur de fin ? | E01 : déclencheur non fourni ; aucune réaction à la fermeture |
| h2 | Hot Spot | Qui effectue la remise ? Quel déclencheur ? | E01 : ni initiateur ni déclencheur explicités |

**Ordre du récit :** (c1, e1), (c2, e2), (c3, e3), (c4, e4), c5, puis {e5, e6}. Les trois étapes du logiciel sont chronologiques, pas nécessairement des réactions causales les unes aux autres. La fin de préparation vient ensuite dans la narration mais ne dépend pas de la fermeture du droit. Les deux effets de la remise sont frères ; aucun ordre ou réaction entre eux n'est établi. La préparation et la remise ne sont pas reliées par une flèche faute de déclencheur établi.

| Connecteur (sens) | Type, preuve |
|---|---|
| c1 → e1 | Effet de l'action, E01 création |
| c2 → e2 | Effet de l'action, E01 affectation |
| c3 → e3 | Effet de l'action, E01 fermeture |
| a1 → c4 | Initiation humaine, E01 magasinier termine |
| c4 → e4 | Effet de l'action, E01 fin de préparation |
| c5 → e5 | Effet de la remise, E01 |
| c5 → e6 | Autre effet de la même remise, E01 |

**Périmètres :** Système attesté `sys1` = c1 e1 c2 e2 c3 e3, un rectangle tireté unique (responsabilité du logiciel uniquement). Rien n'atteste que ce logiciel termine la préparation ou effectue la remise. BC candidats, contours pointillés redéployés seulement pour ne pas englober les activités intermédiaires étrangères : Réservations ? = {c1,e1}, {c3,e3} ; Matériel ? = {c2,e2}, {a1,c4,e4,c5,e5,e6,h1,h2}. L'affectation pourrait légitimement concerner Réservations ; ce rattachement à Matériel est une hypothèse à challenger, pas une décision d'architecture. Les contours ne représentent pas des dépendances ni une responsabilité logicielle. Questions à valider : frontières, déclencheur de la fin de préparation, initiateur/déclencheur de la remise. Pas d'autre acteur, règle, système, politique ou résultat inventé.

**Notation et vérifications :** aucun design system disponible, fallback explicite blanc, texte sombre, Arial/sans-serif. Légende par défaut faute de légende fournie : orange événement, bleu action, jaune acteur, rose système, rouge Hot Spot ; contour gris tireté = système, gris foncé pointillé = BC candidat. Flèche pleine = initiation/effet justifié ; espace seul = ordre temporel. Validation structurelle réussie, rendu Inkscape natif relu visuellement (étiquettes, flèches, périmètres et zones non chevauchantes). Ce contrôle ne valide pas les faits métier. Contexte d'évaluation : GPT-6.2, 2026-12-27 (date de l'environnement).
