## PLES — Prise en charge d'un rendez-vous

**Périmètre :** de l'enregistrement de la demande à l'envoi du rappel, puis aux faits observés au cabinet. L'acceptation du changement est le dernier fait connu, sans supposer la suite.

### Carte des scénarios

| ID | Scénario | Entrée | Issue | Statut |
|---|---|---|---|---|
| S01 | Parcours nominal — Rendez-vous confirmé et rappel envoyé | Demande à enregistrer | Rappel envoyé ; arrivée puis acceptation d'un changement observées | Modélisé, à valider |

On conserve ces événements dans une même vue. Le processus de changement pourrait nécessiter son propre scénario si d'autres décisions sont découvertes ; on ignore encore son point exact de divergence, son déroulement et son issue au-delà de l'acceptation.

### Spécification éditable du cadre unique

`EventStorming | Process | Rendez-vous | S01 — Confirmation et rappel du rendez-vous`

Disposer les éléments suivants de gauche à droite.

| Position | ID | Type | Libellé |
|---:|---|---|---|
| 1 | C1 | Commande, bleu | Enregistrer la demande |
| 2 | E1 | Événement, orange | Demande enregistrée |
| 3 | C2 | Commande, bleu | Confirmer le rendez-vous |
| 4 | E2 | Événement, orange | Rendez-vous confirmé |
| 5 | P1 | Policy, violet | Quand le rendez-vous est confirmé, déclencher le rappel |
| 6 | C3 | Commande, bleu | Envoyer le rappel |
| 7 | E3 | Événement, orange | Rappel envoyé |
| 8 | E4 | Événement, orange | Patient arrivé au cabinet |
| 9 | E5 | Événement, orange | Demande de changement acceptée |

Au-dessus de C1 et C2, deux petites notes jaunes A1a et A1b portant toutes deux le libellé **Réceptionniste** (même rôle, répété localement pour la lisibilité). Sous C2, une note verte R1 **Disponibilité** (Read Model). Le fait que la réceptionniste consulte la disponibilité ne permet pas de déduire une règle d'acceptation plus précise.

#### Connecteurs à créer

| Source | Cible | Relation | Style |
|---|---|---|---|
| A1a | C1 | Initiation humaine | Trait plein fléché vers C1 |
| A1b | C2 | Initiation humaine | Trait plein fléché vers C2 |
| C1 | E1 | Résultat de la commande | Plein fléché |
| R1 | C2 | Information consultée | Tirets, sans flèche |
| C2 | E2 | Résultat de la commande | Plein fléché |
| E2 | P1 | Déclenchement automatique | Plein fléché |
| P1 | C3 | Initiation automatique | Plein fléché |
| C3 | E3 | Résultat de la commande | Plein fléché |

La séquence E2 → P1 → C3 → E3 reste sur la frise. Aucun acteur humain ne déclenche C3. Ne pas relier E1 à C2, E3 à E4, ni E4 à E5 : leur ordre est fourni, mais pas un lien causal.

### Hot Spots

- Sous E4, rouge : **« L'arrivée du patient est-elle déclarée dans le SI ? Si oui, par quelle commande et par qui ? »** Il s'agit d'un fait entrant. Aucun acteur Patient isolé, ni commande de déclaration inventée.
- Sous E5, rouge : **« Qui ou quoi décide d'accepter la demande de changement, et selon quelle décision ? »** L'acceptation est connue ; son initiateur et son mécanisme ne le sont pas. On n'attribue pas la décision à la réceptionniste ou au patient.

### Mise en forme et vérification

Utiliser des rectangles éditables d'environ 160 × 95 px pour les événements, commandes et Hot Spots, et de 105 × 50 px pour les acteurs. La lecture se fait horizontalement ; les acteurs, informations et questions sont déportés verticalement. Les liens sont attachés à leurs deux notes lorsqu'un outil de tableau sera utilisé. Les contraintes, si elles sont confirmées ultérieurement, seront associées par un trait pointillé sans flèche. Aucun contour de système ou de Bounded Context n'est justifié ici (si nécessaire après validation, contour sans remplissage, gris tirets longs pour un système et gris foncé pointillés courts pour un BC candidat avec sa question rouge).

Contrôler les extrémités, sens, styles, tailles, lisibilité, absence de chevauchement et de croisement inutile, et notamment les deux liens Réceptionniste → Commande. Les références restent dans le registre externe : C1–E2 et A1/R1 reposent sur les actions de la réceptionniste ; P1–E3 sur l'automatisme décrit ; E4–E5 sur les deux faits finaux.

Cette spécification est un brouillon narratif à valider avec le métier. Aucune modification ni publication sur un tableau.
