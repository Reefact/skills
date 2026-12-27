Voici le [diagramme C4 conteneurs de Bibliothèque — SVG éditable](diagram.svg).

Le périmètre logique comprend cinq conteneurs : interface React, API ASP.NET Core, worker .NET, base PostgreSQL et file logique RabbitMQ « analyse ». Catalogue et Droits restent dans le même processus API ; les deux répliques Docker relèvent d'une vue de déploiement distincte.

- Les technologies et protocoles fournis sont indiqués. La publication sur la file et le lien au service d’identité sont explicitement marqués « protocole inconnu ».
- La flèche de consommation représente le worker consommateur qui accède à la file.
- La file est représentée comme ressource logique de Bibliothèque d'après le périmètre fourni, sans déduire son hébergement.
- Aucun design system : convention locale neutre sur fond blanc, avec accent bleu.

**Contrôle effectué :** le SVG passe le validateur de structure C4. Il a été rendu avec Inkscape, puis inspecté visuellement ; les deux libellés traversant la bordure ont été corrigés et le rendu revérifié.
