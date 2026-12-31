---
title: Chapitre 5 — Modélisation des menaces (Threat Modeling)
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

Le threat modeling identifie les risques de sécurité au moment de la conception — le shift-left ultime. **STRIDE** appliqué (Spoofing — un attaquant forge un JWT, Tampering — modification du prix dans la requête, Repudiation — pas de logs d'audit, Information Disclosure — stack trace en production, Denial of Service — requête sans pagination, Elevation of Privilege — mass assignment role=admin). Les **DFD** (Data Flow Diagrams — entités externes, processus, data stores, flux, trust boundaries — chaque trust boundary est un point où la validation et l'authentification doivent être appliquées). DREAD (scoring) et alternatives.

Threat modeling en pratique : atelier collaboratif 1-2h avec l'équipe de développement, au début de chaque fonctionnalité significative. Attack trees et abuse cases. Les limites : identifie les failles de design, pas les bugs d'implémentation — ne remplace pas les tests.

## Quatre questions suffisent pour commencer

Un atelier n'a pas besoin d'un vocabulaire impressionnant. Dessinez le service, puis demandez : que construisons-nous ? Qu'est-ce qui peut mal tourner ? Que faisons-nous pour l'empêcher ? Avons-nous vérifié que cela fonctionne ? Le développeur connaît le code, le médecin connaît les usages, le support connaît les erreurs quotidiennes. Leurs trois regards valent mieux qu'une liste remplie seul.

Dans le partage de dossier, quelqu'un demande : « Que se passe-t-il si le médecin envoie le lien à la mauvaise adresse ? » Cette question ne concerne pas seulement un pirate. Elle conduit à limiter la durée du lien, à demander une connexion et à permettre son annulation. La sécurité améliore ici directement le service.

## Éviter la fausse précision

DREAD donne des notes à plusieurs éléments, puis calcule une moyenne. Le résultat paraît scientifique alors que deux personnes peuvent attribuer des notes très différentes. Vous pouvez décrire simplement l'attaque, son effet et ce qui la rend facile. Classez ensuite les actions en trois groupes : avant livraison, à planifier, accepté par une personne identifiée.

La décision la plus importante est la suite donnée. Une menace sans action, sans responsable ou sans test reste une conversation intéressante. L'atelier se termine donc par quelques tâches écrites dans le même outil que le reste du projet, et par une date à laquelle on regardera de nouveau le schéma.

> **🎯 SecureHealth — threat modeling :** partage de dossier patient avec un médecin externe. DFD : médecin → SPA → API /share → PostgreSQL → SendGrid. Trust boundaries identifiées. STRIDE : Spoofing (vérification identité médecin ?), Information Disclosure (lien de partage devinable ?), Elevation of Privilege (accès à d'autres dossiers ?). 7 menaces identifiées, 3 critiques, mitigations intégrées au backlog avant le code.

---
