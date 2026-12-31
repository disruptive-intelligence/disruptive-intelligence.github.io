---
title: Chapitre 2 — Origines et positionnement
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie I — Fondations (ch.1-4)
  - index.md
---

## Synopsis

L'histoire du red teaming comme discipline : Kriegsspiel prussien (1812, puis 1824), premières « équipes rouges » américaines de la guerre froide (années 1960), Team B (1976), Red Cell de la CIA créée après les attentats du 11 septembre 2001, puis programmes du département de la Défense. Le rôle de l'*advocatus diaboli* dans la tradition vaticane comme fonction institutionnalisée de contradiction.

L'adoption par la cybersécurité : le red teaming technique a précédé le red teaming analytique. Les limites du purement technique sont devenues évidentes — tester les défenses sans tester les décisions laisse des angles morts critiques. Le Millennium Challenge 2002 comme cas d'école (red teaming authentique vs. red teaming de façade, puisque les règles ont été changées quand le Red l'a emporté).

Publications fondatrices : *Red Team Handbook* (UFMCS Fort Leavenworth), *Red Team* de Micah Zenko, framework OTAN, adaptations cyber récentes (CBEST, TIBER-EU, DORA TLPT — qui combinent pentest et dimension analytique, mais restent largement techniques dans leur mise en œuvre).

Positionnement dans l'écosystème cyber : à l'intersection de la CTI (comprendre l'adversaire), de la gestion de crise (tester les réponses), de la stratégie (valider les choix), et de l'analyse de renseignement (rigueur méthodologique).

## Deux siècles pour apprendre à se contredire

Au début du XIXᵉ siècle, un officier prussien, le baron von Reisswitz, présente au roi une table sur laquelle des pièces représentent des troupes. Son fils améliore le jeu et publie ses règles en 1824.[^krieg] L'innovation ne réside pas dans la table, mais dans l'arbitre et dans l'incertitude. Les joueurs ne voient pas tout, leurs ordres arrivent avec retard, et le hasard intervient. Pour la première fois, un officier peut perdre une bataille un mardi après-midi, comprendre pourquoi et recommencer le mercredi.

L'Église catholique avait inventé une autre forme de contradiction bien plus tôt. Un office créé en 1587 confie à un homme la mission de présenter les arguments *contre* la canonisation d'une personne. Jean-Paul II en a réduit le rôle en 1983.[^advocatus] L'intérêt pour nous est institutionnel : le contradicteur n'est ni un opposant ni un mauvais esprit. C'est quelqu'un à qui l'on a demandé de contredire, et que l'on respecte pour cela.

Le vocabulaire des couleurs date de la guerre froide. Au début des années 1960, les simulations américaines, notamment celles de la RAND, donnent le rouge à l'Union soviétique et le bleu aux États-Unis.[^redteam] Après le 11 septembre 2001, la CIA crée une petite cellule, la *Red Cell*, chargée de produire des analyses volontairement différentes des analyses habituelles. L'armée de terre américaine ouvre quelques années plus tard une école consacrée à cette pensée, l'UFMCS, à Fort Leavenworth.

## Millennium Challenge, ou l'exercice que l'on a voulu gagner

En 2002, les forces américaines organisent un exercice d'environ 250 millions de dollars. Le général Paul Van Riper dirige l'équipe rouge. Il sait que ses communications radio seront écoutées ; il fait donc passer ses ordres par des motards. Il utilise de petites embarcations pour repérer la flotte adverse, puis lance une attaque massive. Seize navires sont coulés en simulation.[^mc02]

L'exercice est suspendu, les navires sont remis à flot, et de nouvelles règles limitent la liberté de l'équipe rouge. Van Riper quitte son rôle et critique publiquement le résultat. Les organisateurs avaient leurs raisons : des milliers de soldats attendaient réellement sur le terrain, et l'exercice devait aussi tester des équipements précis. Le problème n'est donc pas d'avoir recommencé, mais d'avoir ensuite présenté la suite comme une validation. La bonne question à poser avant tout exercice est contenue dans cette affaire : « Que ferons-nous si l'équipe rouge gagne le premier jour ? »

## Une capacité fragile, même chez ceux qui l'ont inventée

L'armée américaine a annoncé qu'elle cesserait de financer l'UFMCS à partir du 1ᵉʳ octobre 2021, pour une économie d'environ 2,5 millions de dollars.[^ufmcs] Son manuel continue de circuler et reste une excellente lecture. L'épisode éclaire cependant le chapitre 29 : une fonction qui produit de l'inconfort et peu de résultats spectaculaires figure parmi les premières dépenses que l'on supprime. Son utilité se voit surtout lorsqu'elle manque.

## Où se situent TIBER-EU et DORA

Dans la finance européenne, les tests d'intrusion fondés sur la menace sont devenus une obligation pour les établissements désignés. Le règlement DORA les prévoit au moins tous les trois ans, et le règlement délégué 2025/1190 en précise les modalités, dans l'esprit du cadre TIBER-EU.[^tlpt] Ces tests commencent par une étude de la menace et se terminent par un travail commun entre attaquants et défenseurs. Ils contiennent donc une vraie part d'analyse. Leur objet demeure malgré tout la résistance des systèmes et des équipes de détection. Ils ne demandent pas au comité de direction si sa stratégie repose sur une idée fausse. Les deux démarches se complètent très bien, à condition de ne pas facturer l'une sous le nom de l'autre.

> **🪞 MIRRORGATE — Épisode 2 :** Le RSSI : « On fait un pentest annuel et un exercice NIS 2. C'est du red teaming, non ? » Diane : « Le pentest teste vos murs. L'exercice teste votre compliance. Aucun des deux ne teste vos décisions. »

[^krieg]: Wikipédia (en), [Kriegsspiel](https://en.wikipedia.org/wiki/Kriegsspiel), prototypes de 1812 et règles de 1824.
[^advocatus]: Wikipédia (en), [Devil's advocate](https://en.wikipedia.org/wiki/Devil%27s_advocate).
[^redteam]: Wikipédia (en), [Red team](https://en.wikipedia.org/wiki/Red_team), section historique.
[^mc02]: Wikipédia (en), [Millennium Challenge 2002](https://en.wikipedia.org/wiki/Millennium_Challenge_2002).
[^ufmcs]: Red Team Thinking, [U.S. Army moves to close red teaming university](https://www.redteamthinking.com/blog/u-s-army-moves-to-close-red-teaming-university), qui cite l'annonce de l'armée.
[^tlpt]: [Règlement délégué (UE) 2025/1190](https://eur-lex.europa.eu/eli/reg_del/2025/1190/oj) ; BCE, [cadre TIBER-EU](https://www.ecb.europa.eu/paym/cyber-resilience/tiber-eu/html/index.en.html) ; FMA, [présentation des tests DORA](https://www.fma.gv.at/en/dora-digital-operational-resilience/).

---
