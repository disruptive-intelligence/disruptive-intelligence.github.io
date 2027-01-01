---
title: Chapitre 1 — Ce que « souveraineté numérique » veut dire
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie I — Comprendre la puissance numérique
  - index.md
---

## 1.1 Un mot emprunté aux États

La **souveraineté** est une notion de droit public. Elle désigne le pouvoir de décider en dernier ressort sur un territoire, sans dépendre d'une autorité supérieure. Un État souverain fait ses lois, lève ses impôts, juge ses litiges.

Accolé à « numérique », le mot pose tout de suite un problème. Le courriel d'un ministère français peut être écrit sur un ordinateur assemblé en Chine, autour d'un processeur conçu en Californie et gravé à Taïwan, passer par un câble posé par un opérateur privé, et être conservé en Irlande par une entreprise dont le siège est près de Seattle. À quel endroit de ce trajet l'État français « décide-t-il en dernier ressort » ?

La **souveraineté numérique** désigne donc quelque chose de plus modeste et de plus utile : **la capacité à faire ses propres choix numériques, à les faire respecter et à en changer.** Elle s'applique à un État, mais aussi, par extension, à une entreprise, un hôpital ou une commune. Une circulaire du Premier ministre du 5 février 2026 en a fait un critère des achats numériques de l'État, à côté de la performance, de la sécurité et du coût[^c1-bdt-circ].

## 1.2 Cinq mots qu'on prend l'un pour l'autre

Beaucoup de débats tournent en rond parce que les participants ne parlent pas de la même chose.

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| **Indépendance** | Se passer entièrement des autres | Fabriquer soi-même ses puces, du sable au boîtier. Personne n'y arrive aujourd'hui |
| **Autonomie stratégique** | Pouvoir agir seul quand il le faut, même si on coopère d'habitude | Avoir un moyen de communication par satellite à soi pour les armées |
| **Résilience** | Absorber un choc et continuer | Tenir trois semaines sans sa messagerie |
| **Résidence des données** | L'endroit physique où les données sont stockées | Des serveurs situés à Paris ou à Francfort |
| **Souveraineté** | Décider, faire respecter sa décision, pouvoir en changer | Choisir la loi qui s'applique à ses données et pouvoir partir |

La confusion la plus coûteuse porte sur les deux dernières lignes. Un fournisseur qui promet des données « hébergées en France » parle de résidence. Cela dit où sont les disques ; cela ne dit rien de la loi à laquelle obéit l'entreprise qui les exploite. Le 10 juin 2025, devant une commission d'enquête du Sénat, le directeur des affaires publiques et juridiques de Microsoft France a reconnu sous serment qu'il ne pouvait pas garantir que des données de citoyens français, hébergées en France, ne seraient jamais transmises aux autorités américaines sans l'accord des autorités françaises[^c1-senat-ms]. Il précisait que le cas ne s'était pas produit. Les deux affirmations sont compatibles : l'une parle du passé, l'autre de ce qui est possible.

## 1.3 Trois questions qui remplacent la définition

Pour décider, une définition aide moins qu'un test. Devant n'importe quel service, composant ou logiciel, trois questions suffisent à commencer.

**Qui peut l'arrêter ?** Le fournisseur, son gouvernement, un propriétaire de brevet, un seul administrateur. C'est la question de la *disponibilité*.

**Qui peut y regarder ?** Un employé du fournisseur, un juge étranger, un service de renseignement. C'est la question de la *confidentialité*.

**Qui peut en changer les règles ?** Augmenter le prix, modifier les conditions d'utilisation, supprimer une fonction, imposer une mise à jour. C'est la question qu'on oublie, et c'est celle qui fait le plus de dégâts au quotidien.

La troisième mérite un exemple. En novembre 2023, le fabricant de puces Broadcom a racheté **VMware**, l'éditeur du logiciel qui permet à une bonne partie des entreprises de faire tourner plusieurs serveurs virtuels sur une même machine (c'est la *virtualisation*). L'association européenne de fournisseurs de cloud CISPE a dénoncé des hausses de prix de 800 à 1 500 % et a saisi la Commission européenne en mars 2026 ; Broadcom conteste ces accusations[^c1-heise-vmware][^c1-heise-vmware2]. Aucun État n'est intervenu, aucune donnée n'a fui. Des organisations ont pourtant découvert qu'une décision prise en Californie pouvait multiplier une ligne de leur budget, sans qu'elles aient d'autre choix à court terme.

## 1.4 Ce que la souveraineté n'est pas

**Ce n'est pas un label de sécurité.** Un petit hébergeur national peut être parfaitement souverain et mal protégé. Un géant étranger peut offrir la meilleure sécurité du monde et rester soumis à une loi que vous ne choisissez pas. Il faut évaluer les deux séparément.

**Ce n'est pas un état qu'on atteint.** Une entreprise qui remplace son cloud américain par un cloud français garde des serveurs à processeurs américains, gravés à Taïwan par des machines néerlandaises. Elle a déplacé une dépendance, réduit certains risques, et c'est souvent un bon résultat.

**Ce n'est pas gratuit.** Quitter un fournisseur coûte de l'argent, du temps et des fonctions. Le débat honnête porte sur le prix qu'on accepte de payer, pour protéger quoi.

**Ce n'est pas toujours un argument sincère.** Le mot fait vendre. Les Anglo-Saxons parlent de *sovereignty washing* (souveraineté de façade) quand une offre reçoit l'étiquette sans changer de contrôle réel. On verra au chapitre 30 comment la détecter.

> **À retenir.** La souveraineté numérique est la capacité de choisir, de faire respecter son choix et d'en changer. On la teste avec trois questions : qui peut arrêter, qui peut regarder, qui peut changer les règles ? L'emplacement des serveurs ne répond à aucune des trois.

[^c1-bdt-circ]: [Banque des Territoires, sur la circulaire du 5 février 2026 relative aux achats numériques](https://www.banquedesterritoires.fr/les-administrations-incitees-acheter-des-solutions-numeriques-souveraines).
[^c1-senat-ms]: [Sénat, commission d'enquête sur la commande publique, audition de Microsoft France, 10 juin 2025](https://senat.fr/compte-rendu-commissions/20250609/ce_commande_publique.html).
[^c1-heise-vmware]: [heise online, sur les hausses de prix de VMware après le rachat par Broadcom](https://heise.de/-10394974).
[^c1-heise-vmware2]: [heise online, suite du dossier VMware et Broadcom](https://heise.de/-11220013).

---
