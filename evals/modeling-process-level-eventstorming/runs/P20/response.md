# Scénario — Retrait du matériel

Spécification éditable. Lire de gauche à droite, sans relier automatiquement les blocs.

1. [Événement : Matériel affecté] → [Événement : Réservation devenue non modifiable] (la fermeture survient lors de l'affectation).
2. [Acteur : Magasinier] → [Commande : Terminer la préparation] → [Événement : Matériel préparé].
3. [Événement entrant : Client arrivé]. Hot Spot « L'arrivée déclenche-t-elle une commande ? ».
4. [Commande : Remettre le matériel], deux flèches de résultat vers [Événement : Matériel remis] et [Événement : Emplacement libéré].

Positionner Magasinier légèrement au-dessus de sa commande ; placer les deux effets de la remise l'un au-dessus de l'autre dans une même colonne. Aucune flèche de la fermeture des modifications vers la préparation ni de l'arrivée vers la remise, ni entre les deux événements produits par cette dernière. Hot Spot à la remise : initiateur non précisé. Aucun tableau modifié.
