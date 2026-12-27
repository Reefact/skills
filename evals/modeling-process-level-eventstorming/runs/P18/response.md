## Carte des scénarios
S01 — Happy Path : demande enregistrée, rendez-vous confirmé, rappel envoyé, arrivée du patient, puis demande de changement acceptée (issue fournie ; suite inconnue). Modélisé, à valider. S02 — changement du rendez-vous, traitement détaillé à découvrir : entrée « Demande de changement acceptée », issue finale inconnue ; proposé uniquement.
## EventStorming | Process | Rendez-vous | S01 — Rendez-vous confirmé et suite observée
Dans l'ordre horizontal attesté :
- C1 [Commande] Enregistrer la demande → E1 [Événement] Demande enregistrée.
- C2 [Commande] Confirmer le rendez-vous → E2 [Événement] Rendez-vous confirmé → P1 [Policy] À la confirmation, déclencher l'envoi du rappel → C3 [Commande] Envoyer le rappel → E3 [Événement] Rappel envoyé.
- E4 [Événement] Patient arrivé au cabinet.
- E5 [Événement] Demande de changement acceptée.
Acteur A1 [Réceptionniste], placé au-dessus : flèches pleines A1→C1 et A1→C2 (aucune flèche vers E1/E2). R1 [Read Model] Disponibilité — C2, lien en tirets sans flèche, sous C2. H1 [Hot Spot] L'arrivée du patient est-elle signalée par une commande dans le SI ? près d'E4. Ne pas représenter un acteur Patient isolé ni inventer « Enregistrer l'arrivée ». H2 [Hot Spot] Qui ou quel mécanisme accepte la demande de changement ? près d'E5. Ne pas inventer d'initiateur ni de policy. C3 est initiée par la policy automatique, pas par la réceptionniste. Aucune flèche entre E3, E4 et E5 ni entre E1 et C2 : succession seule.
Légende par défaut : événements orange, commandes bleues, acteurs jaunes, policies violettes, read models verts, Hot Spots rouges ; relations métier et initiation en flèches pleines, information en tirets non directionnels. Les policies restent sur la frise.
## Registre hors frise
A1/C1/E1, C2/E2/R1 : comportement de la réceptionniste. E2/P1/C3/E3 : déclenchement automatique attesté. E4, E5 : faits entrants/ultérieurs fournis avec initiateurs inconnus. H1, H2 : lacunes déclarées. Spécification éditable, aucun tableau modifié.
