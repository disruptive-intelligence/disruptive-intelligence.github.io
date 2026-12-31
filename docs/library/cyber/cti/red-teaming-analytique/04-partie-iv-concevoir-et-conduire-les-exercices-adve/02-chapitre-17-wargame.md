---
title: Chapitre 17 — Wargame
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

dynamique compétitive, tours et adaptation Red/Blue

## Synopsis

**La promesse du wargame** : observer comment les décisions Blue évoluent face à un adversaire qui s'adapte en temps réel, tour après tour.

Ce qui est propre au wargame : la dynamique compétitive (Red ne joue pas un script mais adapte ses actions aux réponses Blue), la logique de tours (simulation du temps compressé, chaque tour = X heures ou X jours), l'observation des boucles de rétroaction (Blue fait → Red réagit → Blue adapte → Red pivote).

Formats : seminar wargame (discussion, 2-4h), matrix wargame (argumentation + arbitrage facilitateur, 4-8h), wargame avec règles formelles (résolution mécanique par dés pondérés ou tables, plus immersif).

Applications typiques du wargame : simulation d'incident majeur, anticipation de campagnes APT (wargame géopolitique), simulation d'attaque supply chain, exercice d'escalade de crise.

## Un tour, vu de près

Le tour commence par une situation : « Il est 9 heures. Trois serveurs ne répondent plus. » L'équipe bleue discute pendant quinze minutes et annonce ses décisions. L'équipe rouge, dans une autre pièce, reçoit uniquement ce qu'un attaquant pourrait percevoir. Elle voit que ses accès ont disparu, mais elle ignore que la police a été prévenue. Elle choisit sa réaction. L'arbitre compare les deux, décide du résultat et décrit la nouvelle situation. Il est maintenant 13 heures.

```mermaid
flowchart TB
    A["Situation annoncée<br/>par l'arbitre"] --> B["Bleu décide<br/>avec une information incomplète"]
    A --> C["Rouge décide<br/>avec ce qu'il peut percevoir"]
    B --> D["Arbitrage<br/>résultat et temps écoulé"]
    C --> D
    D --> E["Nouvelle situation<br/>conséquences visibles et cachées"]
    E --> A
```


La séparation de l'information fait toute la valeur du format. Si les deux équipes se trouvent dans la même salle, elles négocient un récit commun. Si l'arbitre révèle trop de choses, l'équipe bleue résout une énigme au lieu de décider dans le brouillard.

## Un adversaire réaliste, pas invincible

L'équipe rouge a un objectif, un budget et une patience limitée. Elle peut abandonner. Un groupe criminel dont les accès sont coupés et dont la victime possède de bonnes sauvegardes va peut-être publier quelques fichiers, puis passer à autre chose. Cette fin paraît décevante aux joueurs. Elle est pourtant instructive, car elle montre à l'équipe bleue que ses investissements ont modifié le calcul de l'adversaire.

## Que faire des dés ?

L'emploi du hasard surprend parfois une direction. Il a une fonction sérieuse : empêcher les participants de croire que la bonne décision produit toujours le bon résultat. Une restauration a de bonnes chances de réussir et peut échouer. On fixe la probabilité ensemble, à voix haute, avant de lancer le dé. Cette discussion apprend souvent davantage que le résultat, puisqu'elle oblige chacun à donner un chiffre à ce qu'il appelait jusque-là « sûr ».

Un modèle de langage peut aider l'équipe rouge à proposer des variantes ou à rédiger des messages crédibles. Il ne doit pas décider de l'issue. Dans une étude de 2024, des chercheurs ont observé que plusieurs modèles avaient tendance à provoquer des escalades difficiles à prévoir lors de simulations diplomatiques et militaires.[^escal] Gardez un arbitre humain, qui connaît le métier et peut expliquer ses choix.

> **🪞 MIRRORGATE — Épisode 17 :** Diane explique à l'équipe la différence entre un wargame et un tabletop. « Dans un tabletop, Red est dans le scénario scripté — il fait ce qui est prévu. Dans un wargame, Red est dans la salle d'à côté, il réagit à vos décisions, il change de plan s'il est bloqué. Le wargame est un combat, le tabletop est une répétition. »

[^escal]: J.-P. Rivera et al., [Escalation Risks from Language Models in Military and Diplomatic Decision-Making](https://arxiv.org/abs/2401.03408), 2024.

---
