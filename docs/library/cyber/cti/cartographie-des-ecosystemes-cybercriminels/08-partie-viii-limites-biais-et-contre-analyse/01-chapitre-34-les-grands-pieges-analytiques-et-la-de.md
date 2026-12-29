---
title: Chapitre 34 — Les grands pièges analytiques et la déception adverse
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie VIII — Limites, biais et contre-analyse
  - index.md
---

## 34.1 Biais de confirmation

Le biais le plus dévastateur en analyse de renseignement. L'analyste formule une hypothèse initiale (souvent inconsciemment), puis recherche et retient sélectivement les données qui la confirment, tout en minimisant ou ignorant les données qui la contredisent. Le résultat est une analyse qui semble rigoureuse mais qui est en réalité circulaire.

Le remède est l'ACH (Ch.13) et la discipline de l'hypothèse alternative : pour chaque conclusion, l'analyste doit formuler explicitement l'explication alternative la plus crédible et rechercher activement les données qui permettraient de la confirmer. L'ACH seule ne suffit pas, les études le montrent (voir Ch.13) : le remède le plus sûr reste un collègue à qui l'on demande de démolir la conclusion avant qu'elle ne parte.

## 34.2 Surcorrélation et fascination du graphe

Un graphe complexe n'est pas un graphe juste. La beauté visuelle d'un réseau de 200 nœuds densément connectés peut créer une illusion de compréhension profonde alors que la majorité des liens sont faibles, non qualifiés, ou artefactuels. L'analyste doit résister à la tentation de « remplir » le graphe et privilégier la qualité des liens à leur quantité.

## 34.3 Effet tunnel

L'effet tunnel est la tendance à s'enfermer dans une piste au détriment des alternatives. L'analyste qui passe trois semaines à tracer un wallet finit par surévaluer l'importance du lien financier par rapport aux autres types de liens, simplement parce qu'il a investi du temps et de l'effort. Le remède est le recul périodique : s'arrêter régulièrement pour revoir le graphe dans son ensemble et réévaluer les priorités.

## 34.4 Déception et faux drapeaux

L'adversaire peut façonner activement la perception de l'analyste. Les techniques de déception les plus simples touchent à l'identité : créer de faux profils pour détourner l'investigation, ou signer du nom d'un acteur connu pour lui attribuer des activités.

D'autres touchent aux traces. L'attaquant peut **planter des indices** pointant vers un autre groupe, ou **imiter ses TTP**, jusqu'à la langue employée dans le code. D'autres enfin touchent au récit : publier des versions contradictoires sur les forums pour semer le doute, **revendiquer** une attaque que l'on n'a pas commise, ou republier une vieille fuite comme neuve.

**Le cas d'école : Olympic Destroyer (2018).** Le malware qui a frappé l'ouverture des Jeux de Pyeongchang portait l'empreinte de compilation (*Rich header*) d'un outil nord-coréen. Kaspersky a montré que cet en-tête ne correspondait pas au code réel : il avait été copié pour tromper.[^rich-header] L'opération a ensuite été attribuée au GRU russe. Ne pas confondre avec NotPetya (2017), souvent cité à tort : c'était un sabotage *déguisé en rançongiciel*. Le leurre portait sur le **motif**, pas sur l'auteur.

**Le leurre le plus courant est commercial.** Dans le cybercrime, on ment surtout pour vendre : victimes inventées, chiffres gonflés, forum « de retour » tenu par des inconnus.

La défense contre la déception est la rigueur méthodologique : qualifier chaque lien, documenter les niveaux de confiance, maintenir les hypothèses alternatives, et ne jamais conclure sur la base d'un seul type de données. Une question suffit souvent : *cet indice était-il facile à fabriquer, et à qui profite-t-il que je le trouve ?* Un indice coûteux à falsifier (une signature, un flux financier, une habitude tenue des mois) vaut mieux que dix indices gratuits.

---

## 34.5 L'IA dans la boucle d'analyse

Résumer mille messages russes, extraire des entités, proposer des pivots : le gain est réel. Il s'accompagne de trois risques, qui demandent chacun une règle simple.

Le premier est l'**invention** : une relation plausible, bien rédigée et fausse. Tout lien proposé par un modèle entre donc dans le graphe avec la mention « à vérifier », et une source ouverte par un humain.

Le deuxième est l'**injection**. Un message de forum ou une page web peut contenir des consignes destinées à l'assistant qui les lira. Le contenu collecté reste une donnée, jamais une instruction.

Le troisième est la **fuite** : coller des éléments d'enquête dans un service en ligne, c'est les transmettre à un tiers.

[^rich-header]: Kaspersky, [The devil's in the Rich header](https://securelist.com/the-devils-in-the-rich-header/84348/), mars 2018.

---
