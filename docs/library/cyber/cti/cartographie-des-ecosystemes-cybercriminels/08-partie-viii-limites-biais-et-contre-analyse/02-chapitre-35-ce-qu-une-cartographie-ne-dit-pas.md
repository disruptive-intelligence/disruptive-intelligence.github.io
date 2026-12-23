---
title: Chapitre 35 — Ce qu'une cartographie ne dit pas
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie VIII — Limites, biais et contre-analyse
  - index.md
---

## 35.1 L'absence de preuve n'est pas la preuve de l'absence

Si un lien entre deux entités n'apparaît pas dans la cartographie, cela ne signifie pas qu'il n'existe pas. Cela signifie qu'il n'a pas été détecté avec les données et les outils disponibles. Le cloisonnement OPSEC de l'adversaire, la destruction de données, l'utilisation de canaux de communication non surveillés (rencontres physiques, messageries éphémères), et les limites des outils d'analyse créent des zones d'ombre irréductibles.

## 35.2 Distinction entre proximité et contrôle

Deux entités proches dans le graphe ne sont pas forcément sous le même commandement. Un affilié RaaS qui utilise les services d'un IAB n'est pas « contrôlé » par l'IAB — il est son client. Un hébergeur bulletproof qui sert un opérateur RaaS n'est pas « membre » de l'écosystème — il est un prestataire. La cartographie montre la proximité relationnelle, pas la chaîne de commandement.

## 35.3 Fragmentation irréductible

Les données disponibles pour l'analyste sont toujours fragmentaires. Les messages privés entre acteurs sont inaccessibles sans réquisition judiciaire (et souvent même avec, si les communications sont chiffrées de bout en bout). Les transactions en Monero masquent montants et parties. Les messages éphémères disparaissent de la conversation, mais pas toujours des appareils : captures d'écran, sauvegardes et notifications en gardent parfois une copie, accessible aux seuls enquêteurs qui saisissent le téléphone. Le graphe final est toujours incomplet — et l'analyste doit l'accepter et le documenter plutôt que de combler les lacunes par des spéculations.

**Votre fenêtre d'observation biaise l'image.** On cartographie bien ce qui est visible : les groupes qui publient, les forums ouverts, les acteurs bavards. Les affiliés prudents, les ventes privées et les victimes qui paient en silence manquent. Un écosystème « dominé par les russophones » est aussi un écosystème surveillé par des analystes qui lisent le russe.

## 35.4 Risque de sur-désignation et humilité analytique

Nommer une entité comme « membre d'un écosystème cybercriminel » dans un rapport — même interne — a des conséquences. Si l'identification est erronée, les conséquences peuvent être juridiques (diffamation, atteinte à la présomption d'innocence, traitement illicite de données personnelles), opérationnelles (ressources d'investigation gaspillées sur une fausse piste), et réputationnelles (perte de crédibilité de l'analyste et de l'équipe CTI).

**Écrire un nom, une décision à part.** Avant de faire figurer une identité réelle dans un rapport : est-elle nécessaire à la décision ? Est-elle déjà publique et judiciaire ? Qui la lira ? Si le doute subsiste, garder le pseudonyme et transmettre l'identité supposée aux enquêteurs, par le canal prévu. Une erreur désigne un innocent, parfois à des gens violents.

L'humilité analytique n'est pas de la faiblesse — c'est de la maturité professionnelle. Un analyste qui dit « je ne sais pas, mais voici ce que je peux estimer avec tel niveau de confiance » est plus utile qu'un analyste qui affirme avec une fausse certitude.

Ce chapitre ferme le cours sur la posture qui devrait guider tout analyste : la rigueur, la prudence, et le refus de la certitude là où seule la probabilité est accessible.

---
