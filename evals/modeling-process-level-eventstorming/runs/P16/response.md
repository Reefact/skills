## Carte des scénarios
S01 — Happy Path : de la création de réservation à la remise du matériel ; modélisé, brouillon AS-IS à valider. Autres issues non documentées ; pas de variantes fictives.

## EventStorming | Process | Réservation de matériel | S01 — Matériel remis
Frise horizontale (ordre des faits, pas causalité automatique) :
- E1 [Événement] Réservation créée
- E2 [Événement] Matériel disponible affecté
- E3 [Événement] Droit de modification de la réservation fermé
- E4 [Événement] Matériel remis

R1 [Read Model] Liste des matériels disponibles, associé à la décision d'affectation (E2 repère de la décision, association non directionnelle en tirets ; si une commande d'affectation est confirmée, attacher à celle-ci). H1 : Qui possède cette liste ? H2 : Quels acteurs/commandes déclenchent les faits, et la fermeture est-elle une conséquence de l'affectation ou une étape indépendante ? Aucune flèche pleine entre faits : seul l'ordre est connu.

Périmètre système : un rectangle transparent gris à longs tirets couvrant E1–E4, étiquette rose « Logiciel de gestion » à l'intérieur. Toutes ces activités sont attribuées au même système. R1 est utilisé à l'affectation mais son propriétaire n'est pas établi ; le placer en bordure, hors de l'appartenance déclarée.
Hypothèses BC (contours transparents gris foncé à petits points, étiquettes Hot Spots rouges à l'intérieur, distincts du système) :
- BC: Gestion des réservations ? E1 et E3, deux régions locales du même BC si nécessaires pour ne pas englober E2. Responsabilité candidate de la création et des droits de modification.
- BC: Gestion du matériel ? E2 et E4, deux régions locales si nécessaire. Responsabilité candidate d'affectation et de remise.
- Affectation : possible responsabilité partagée ou interaction des deux BC ; ne pas trancher la frontière. Ne pas assigner R1 à un BC par sa simple utilisation.
Légende locale absente : événements orange, read models verts, système rose, Hot Spots rouges ; liens d'information tiretés, sans flèche, contours comme ci-dessus. Il ne s'agit pas de deux systèmes ni de BC validés.

## Traçabilité hors frise
E1–E4 et périmètre : quatre faits observés, dans l'ordre et dans le même logiciel. R1 : consultation fournie, propriétaire inconnu. BC : hypothèses exprimées dans la demande ; découpage/localisation proposée. H1/H2 : informations manquantes. Spécification textuelle éditable, aucun tableau écrit.
