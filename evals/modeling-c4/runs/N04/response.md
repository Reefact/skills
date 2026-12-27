Voici une proposition de **Process Level EventStorming** pour le prêt d'une bouteille (je suppose qu'il s'agit d'une bouteille consignée, identifiable et retournable). Les règles de prêt sont à confirmer avec les experts métier.

### Parcours nominal

🟨 Emprunteur  
→ 🟦 Demander le prêt d'une bouteille  
→ 🟧 Prêt demandé  
→ 🟪 Lorsqu'un prêt est demandé, vérifier sa recevabilité et la disponibilité  
→ 🟦 Autoriser le prêt  
→ 🟧 Prêt autorisé  
→ 🟦 Remettre la bouteille  
→ 🟧 Bouteille remise à l'emprunteur  
→ 🟦 Enregistrer la restitution  
→ 🟧 Bouteille restituée

### Exceptions à explorer

| Déclencheur | Politique 🟪 | Commande 🟦 | Événement 🟧 |
|---|---|---|---|
| Prêt demandé | Si aucune bouteille n'est disponible | Refuser le prêt | Prêt refusé |
| Prêt demandé | Si l'emprunteur n'est pas éligible | Refuser le prêt | Prêt refusé |
| Échéance dépassée | Si la bouteille n'a pas été restituée, relancer l'emprunteur | Envoyer une relance | Relance envoyée |
| Bouteille restituée | Si elle est endommagée, ouvrir une anomalie | Signaler un dommage | Dommage signalé |

### Légende
- 🟧 Orange : événement métier, formulé au passé.
- 🟦 Bleu : commande, formulée à l'impératif/infinitif.
- 🟪 Violet : politique métier (lorsque… alors…).
- 🟨 Jaune : acteur.
- 🟥 Rose/rouge : hotspot ou question métier.

🟥 Règles restant à établir : qui peut emprunter, durée du prêt, nombre de bouteilles autorisées, réservation éventuelle, traitement des retards et dommages, gestion de la consigne.

Les événements doivent être placés chronologiquement sur le mur, puis les commandes et politiques ajoutées entre eux. Les parcours alternatifs peuvent être disposés sous le flux nominal.
