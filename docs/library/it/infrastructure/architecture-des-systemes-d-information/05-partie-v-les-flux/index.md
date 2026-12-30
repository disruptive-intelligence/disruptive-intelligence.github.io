---
title: PARTIE V — Les flux
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
---

Voici le cœur du cours : sept chapitres, un pour chaque chose qui circule, et un dernier pour tout réunir.

Reconnaître un composant s'apprend assez vite. Suivre ce qui circule à travers dix composants, y compris ce qui n'est pas dessiné, demande plus de méthode. C'est la compétence qui distingue un lecteur d'un spectateur.

Rappelons les trois familles de flux, qu'il ne faut jamais confondre. Le flux **métier** est ce que le service transporte : s'il s'arrête, le service ne remplit plus son objet. Le flux de **dépendance** est ce sans quoi le service ne peut pas s'établir : s'il s'arrête, le service tombe, et l'on ne comprend pas pourquoi. Le flux d'**exploitation** sert à administrer, observer et restaurer : s'il s'arrête, le service continue, mais on devient aveugle.

## Dans cette partie

- [Chapitre 29 — Suivre une requête](01-chapitre-29-suivre-une-requete.md)
- [Chapitre 30 — Suivre une authentification](02-chapitre-30-suivre-une-authentification.md)
- [Chapitre 31 — Suivre une session](03-chapitre-31-suivre-une-session.md)
- [Chapitre 32 — Suivre une donnée](04-chapitre-32-suivre-une-donnee.md)
- [Chapitre 33 — Suivre un secret](05-chapitre-33-suivre-un-secret.md)
- [Chapitre 34 — Suivre un journal](06-chapitre-34-suivre-un-journal.md)
- [Chapitre 35 — Du serveur au service](07-chapitre-35-du-serveur-au-service.md)
