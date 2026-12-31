---
title: Chapitre 3 — Sept affaires
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie I — Comprendre la chaîne
  - index.md
---

Les récits qui suivent sont publics. Chacun illustre un maillon différent, et presque toutes les mesures de ce cours viennent de l'un d'eux.

## 3.1 SolarWinds : l'usine sabotée

En 2020, des attaquants liés au renseignement russe s'installent sur le système de construction de l'éditeur SolarWinds. Ils ne touchent pas au code source, que les développeurs relisent. Un programme surveille la machine et, au moment précis de la compilation, remplace un fichier par une version modifiée, puis remet l'original en place.

Le résultat est signé avec le vrai certificat de l'éditeur et distribué par le vrai serveur de mise à jour. Environ dix-huit mille clients l'installent. La leçon a fondé toute la discipline : **relire le source ne dit rien de ce qui a été construit**.

## 3.2 Codecov : une ligne dans un script

En 2021, le script que des milliers d'entreprises téléchargeaient à chaque construction pour mesurer leur couverture de tests est modifié. Une seule ligne ajoutée envoie toutes les variables d'environnement, donc les secrets, vers un serveur. La modification dure environ deux mois. Un client la découvre en comparant l'empreinte du script avec celle publiée par l'éditeur. L'empreinte était disponible depuis le début, et personne d'autre ne l'avait vérifiée.

## 3.3 XZ Utils : deux ans de gentillesse

XZ est un outil de compression présent dans presque tous les systèmes Linux, entretenu par une seule personne, fatiguée et bénévole. À partir de 2021, un contributeur nommé « Jia Tan » propose des améliorations utiles. D'autres comptes, probablement complices, reprochent au mainteneur sa lenteur et réclament de l'aide. Jia Tan obtient peu à peu la confiance, puis les droits de publication.[^xz]

En février 2024, il introduit une porte dérobée visant l'accès distant des serveurs. Elle n'apparaît pas dans le code du dépôt : une partie se cache dans des fichiers de test binaires, l'autre dans l'archive publiée, différente du dépôt. Andres Freund, un ingénieur de Microsoft, la découvre fin mars parce que ses connexions prennent une demi-seconde de trop. Quelques semaines plus tard, elle aurait été installée partout.

## 3.4 tj-actions : l'étiquette qui bouge

En mars 2025, un module d'automatisation utilisé par environ 23 000 dépôts est compromis. L'attaquant déplace les étiquettes de version existantes vers son propre code. Tous ceux qui demandaient « la version 35 » reçoivent, à la construction suivante, un programme qui lit la mémoire de la machine et imprime les secrets dans le journal. L'agence américaine CISA inscrit la faille à son catalogue des vulnérabilités exploitées.[^tj]

## 3.5 Shai-Hulud : le ver

En septembre 2025, un programme malveillant présent dans des paquets npm vole les jetons de publication des développeurs qui les installent, puis s'en sert pour piéger **tous les autres paquets** que ces développeurs entretiennent. Chaque victime devient un vecteur. L'attaque se propage sans intervention humaine, comme les vers des années 2000. Plusieurs vagues suivent. Le 12 mai 2026, le code source d'une variante est rendu public, ce qui met la technique à la portée de tous.[^u42]

## 3.6 Trivy : le gardien retourné

Le 19 mars 2026, un groupe nommé TeamPCP compromet Trivy, un outil très répandu qui cherche les failles dans les images de conteneurs. Il détourne 75 des 76 étiquettes de son module d'automatisation. L'intrusion a été rendue possible par un incident antérieur, dont le nettoyage avait été incomplet.[^trivy]

L'effet se propage aussitôt. L'éditeur de LiteLLM, une passerelle vers les modèles d'IA, indique que la compromission de ses paquets Python, le 24 mars, provient vraisemblablement de Trivy, utilisé dans sa chaîne pour vérifier la sécurité.[^litellm] L'outil de contrôle avait accès aux clés. On retiendra que **les outils de sécurité font partie de la surface d'attaque**, et souvent avec plus de droits que les autres.

## 3.7 TanStack : tout était bien fait, ou presque

Le 11 mai 2026, entre 19 h 20 et 19 h 26, 84 versions piégées de 42 paquets paraissent sur npm. L'équipe n'utilisait aucun jeton permanent. La publication passait par une chaîne automatique, à partir d'un code relu, avec une identité temporaire et une attestation d'origine. Le chapitre 13 démonte cette attaque pièce par pièce, car c'est la plus instructive de toutes.

## 3.8 Ce qui se répète

La confiance porte sur un **nom**, une étiquette, une adresse, un compte, alors qu'elle devrait porter sur un contenu. Les secrets sont **à portée** du code inconnu. La détection vient presque toujours de l'**extérieur**, d'un inconnu curieux, en quelques heures ou quelques jours. Et la réaction incomplète prépare l'attaque suivante.

[^xz]: Russ Cox, [*Timeline of the xz open source attack*](https://research.swtch.com/xz-timeline), 2024.
[^tj]: CISA, [*Supply Chain Compromise of Third-Party tj-actions/changed-files*](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction), mars 2025.
[^u42]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), suivi mis à jour en 2026.
[^trivy]: Wiz, [*Trivy Compromised*](https://www.wiz.io/blog/trivy-compromised-teampcp-supply-chain-attack), mars 2026.
[^litellm]: LiteLLM, [*Security update*](https://docs.litellm.ai/blog/security-update-march-2026), mars 2026.

---
