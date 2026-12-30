---
title: Chapitre 22 — CTI et Threat Hunting
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie V — CTI opérationnelle : de l''intelligence à l''action'
  - index.md
---

Le threat hunting est la traduction opérationnelle des hypothèses CTI. Le processus : la CTI formule une hypothèse basée sur le renseignement (« UNC-VOLT utilise le DLL sideloading sur les postes d'ingénieurs OT — si nos postes d'ingénieurs OT sont compromis, on devrait trouver des DLL non signées dans les répertoires d'applications de supervision »). Le hunter traduit l'hypothèse en requête technique (recherche via Velociraptor ou le SIEM de DLL non signées dans des chemins spécifiques, corrélation avec les processus chargés). Les résultats alimentent le cycle : si le hunt est positif (compromission découverte) → escalade IR + mise à jour du profil d'acteur + nouvelles hypothèses. Si le hunt est négatif → renforcement de la confiance dans l'éradication + enrichissement de la baseline (les « normaux » découverts pendant le hunt sont documentés pour réduire les futurs FP).

La boucle vertueuse **CTI → Hunt → IR → CTI** est le mécanisme le plus mature de la sécurité opérationnelle : la CTI oriente le hunting, le hunting découvre des compromissions, l'IR investigue, et les artefacts IR enrichissent la CTI — qui formule de nouvelles hypothèses de hunting. Renvoi vers le cours SOC pour les techniques de hunting détaillées.

**Une chasse, du début à la fin.** La CTI signale qu'un groupe crée des règles de messagerie pour cacher les réponses des victimes. Le hunter formule la question : « Existe-t-il chez nous des règles qui déplacent des messages contenant *virement* ou *facture* vers un dossier rarement ouvert ? » Il en trouve onze. Neuf appartiennent à des comptables organisés. Une date de 2019 et son auteur a quitté l'entreprise. La dernière a été créée mardi à 22 h 40, onze minutes après une connexion depuis un pays où l'entreprise n'a personne.

La chasse se termine de deux façons, et les deux comptent. Un incident s'ouvre pour la onzième règle. Et l'équipe transforme la recherche en détection permanente, pour ne plus avoir à y penser. Une chasse qui ne laisse derrière elle ni incident, ni règle, ni connaissance nouvelle de l'environnement était une promenade.

---
