# Scénario — Réservation et remise de matériel

Spécification éditable. Sans écriture sur un tableau.

| Ordre | Commande (bleu) | Événement (orange) | Responsabilité candidate |
|---|---|---|---|
| 1 | Créer une réservation | Réservation créée | Gestion des réservations ? |
| 2 | Affecter un matériel | Matériel affecté | Gestion du matériel ? |
| 3 | Fermer le droit de modification | Droit de modification fermé | Gestion des réservations ? |
| 4 | Remettre le matériel | Matériel remis | Gestion du matériel ? |

Chaque commande mène à son résultat par une flèche pleine. Positionner dans l'ordre indiqué, sans affirmer une causalité non fournie. Placer un modèle de lecture « Matériels disponibles » à proximité de l'affectation, avec lien tireté sans flèche. Hot Spot : quel domaine possède ce modèle ?

Un grand périmètre gris à tirets, fond transparent, identifie le logiciel de gestion (étiquette rose). À l'intérieur, entourer chaque activité de son périmètre candidat distinct (gris foncé, pointillés courts, sans remplissage) et d'une étiquette Hot Spot rouge contenant « Gestion des réservations ? » ou « Gestion du matériel ? ». Répéter les mêmes noms si le domaine candidat réapparaît. Les hypothèses se justifient par la responsabilité sur le cycle de vie de la réservation ou la disponibilité et la remise du matériel ; elles restent à valider. L'utilisation du modèle de lecture ne prouve pas sa propriété.
