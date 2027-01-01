---
title: Chapitre 18 — Le logiciel libre, bien commun et sujet géopolitique
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie
  - index.md
---

## 18.1 Ce qu'il apporte

Un logiciel **libre** (ou *open source*) est publié avec son code et une licence qui autorise chacun à l'utiliser, l'étudier, le modifier et le redistribuer. Linux fait tourner la plupart des serveurs du monde, et presque toute application contient des dizaines de composants libres.

Du point de vue de ce cours, il répond bien à deux des trois questions du chapitre 1. *Qui peut l'arrêter ?* Personne ne peut retirer une copie que vous possédez. *Qui peut en changer les règles ?* Si l'éditeur s'égare, d'autres peuvent reprendre le code et continuer : on appelle cela un **fork**, une bifurcation. C'est une assurance que le logiciel propriétaire n'offre pas.

## 18.2 Ce qu'il ne règle pas

**Libre ne veut pas dire sans pays.** En octobre 2024, une douzaine de développeurs, russes pour la plupart, ont été retirés de la liste des responsables du noyau Linux, sur le conseil d'avocats, parce que leurs employeurs figuraient sur des listes de sanctions[^c18-record-linux]. Ils pouvaient toujours lire et copier le code. Ils avaient perdu leur rôle. La fondation qui héberge le projet est américaine, comme la plateforme GitHub.

**Libre ne veut pas dire entretenu.** Un composant utilisé par des millions d'entreprises peut dépendre de deux bénévoles fatigués. La souveraineté demande des gens payés pour s'en occuper. Le cours [Chaîne logicielle et CI-CD](../../../../cyber/hardening/chaine-logicielle-et-ci-cd/index.md) traite ce risque.

**Libre ne veut pas dire facile.** Il faut l'installer, le surveiller, former les utilisateurs. L'argent économisé en licences se dépense en personnes ; il se dépense souvent plus près de chez soi.

## 18.3 Ceux qui l'ont fait

**Le Schleswig-Holstein**, Land du nord de l'Allemagne, a migré 44 000 boîtes aux lettres et installé LibreOffice sur environ 80 % des postes hors administration fiscale. Il annonce plus de 15 millions d'euros de licences économisés par an pour un investissement unique de 9 millions en 2026[^c18-heise-sh]. L'opposition régionale signale des erreurs de migration et des agents mécontents. Les deux choses sont vraies à la fois.

**L'armée autrichienne** a remplacé la suite bureautique de Microsoft par LibreOffice sur 16 000 postes, après cinq ans de préparation, et **a payé du développement** : plus de cinq années-hommes de code reversées au projet[^c18-lmi-autriche]. Elle avançait un argument de souveraineté, et non d'économie. C'est sans doute la raison pour laquelle elle a tenu.

Ces réussites ont trois traits communs : un responsable politique qui reste en poste assez longtemps, une migration par étapes, et du budget pour l'accompagnement.

## 18.4 L'Europe en fait une stratégie

Le 3 juin 2026, la Commission a publié une **stratégie pour le logiciel libre**, intégrée à son paquet sur la souveraineté : lignes directrices pour les achats, renforcement des équipes publiques spécialisées, soutien aux structures qui maintiennent les projets essentiels[^c18-ec-oss]. L'idée directrice est de faire du secteur public un client régulier. L'*Open Source Initiative* y retrouve la plupart de ses demandes[^c18-osi]. La *Free Software Foundation Europe* rappelle que la stratégie n'oblige personne et que tout dépendra des règles et des financements à venir[^c18-fsfe].

## 18.5 Les registres communs

Certains biens communs reposent sur un seul payeur. En avril 2025, le programme **CVE**, qui attribue un numéro à chaque faille de sécurité connue dans le monde, a manqué de s'arrêter parce qu'un contrat du gouvernement américain arrivait à échéance. Il a été prolongé la veille au soir[^c18-register-cve]. Les défenseurs du monde entier ont découvert qu'une ligne budgétaire à Washington soutenait leur vocabulaire commun. L'agence européenne ENISA a ouvert depuis sa propre base, l'EUVD. Le sujet est développé dans [Vulnerability intelligence](../../../../cyber/vulnerabilites/vulnerability-intelligence/index.md).

> **À retenir.** Le logiciel libre donne un droit de copie et un droit de continuer sans l'éditeur, ce qui en fait un outil de souveraineté sérieux. Il dépend toujours de fondations, de plateformes et de mainteneurs situés quelque part. Les migrations réussies ont eu du temps, un pilote durable et de l'argent pour les personnes.

[^c18-record-linux]: [The Record, sur le retrait de mainteneurs russes du noyau Linux, octobre 2024](https://therecord.media/linus-torvalds-russian-linux-kernel-maintainers-removed).
[^c18-heise-sh]: [heise online, sur la migration du Schleswig-Holstein, décembre 2025](https://heise.de/-11105459).
[^c18-lmi-autriche]: [Le Monde informatique, « L'armée autrichienne abandonne Microsoft Office », 29 septembre 2025](https://www.lemondeinformatique.fr/poste-travail/2025-09-29-l-armee-autrichienne-abandonne-microsoft-office).
[^c18-ec-oss]: [Commission européenne, stratégie pour le logiciel libre, juin 2026](https://digital-strategy.ec.europa.eu/en/policies/open-source-strategy).
[^c18-osi]: [Open Source Initiative, sur le paquet européen, 5 juin 2026](https://opensource.org/blog/osi-welcomes-the-european-unions-tech-sovereignty-package).
[^c18-fsfe]: [Free Software Foundation Europe, sur le paquet européen, 3 juin 2026](https://fsfe.org/news/2026/news-20260603-01.html).
[^c18-register-cve]: [The Register, sur le financement du programme CVE, 16 avril 2025](https://www.theregister.com/2025/04/16/cve_program_funding_save/).

---
