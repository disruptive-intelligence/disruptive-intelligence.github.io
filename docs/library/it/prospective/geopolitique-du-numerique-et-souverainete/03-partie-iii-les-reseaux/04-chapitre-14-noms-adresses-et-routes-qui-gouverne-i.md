---
title: 'Chapitre 14 — Noms, adresses et routes : qui gouverne Internet ?'
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie III — Les réseaux
  - index.md
---

## 14.1 Trois fonctions qui doivent rester uniques

Internet n'a pas de chef, mais il a besoin de trois accords mondiaux.

![Armoires réseau portant le logo DE-CIX et des faisceaux de fibres optiques](../../../../assets/geopolitique-du-numerique-et-souverainete-14-point-echange.webp){ width="620" }

*Un point d'échange Internet à Francfort, où des centaines de réseaux se raccordent les uns aux autres. Crédit : Stefan Funke, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:DE-CIX_GERMANY_-_Switch_Rack_%286218137120%29.jpg), CC BY-SA 2.0.*

- **Les adresses IP** : le numéro de chaque machine joignable. Deux machines ne peuvent pas porter le même.
- **Les noms de domaine** : le **DNS** (*Domain Name System*) traduit un nom lisible, comme `exemple.fr`, en adresse IP. Au sommet se trouve la **racine**, une courte liste qui dit où trouver `.fr`, `.com` ou `.cn`.
- **Les routes** : le protocole **BGP** (*Border Gateway Protocol*) permet aux 75 000 et quelques réseaux du monde de s'annoncer mutuellement les chemins.

Le cours [Réseau](../../../reseau/reseau/index.md) explique ces mécanismes. Ici, une seule question : qui tient le registre ?

## 14.2 L'ICANN, une curiosité juridique

Le registre central est géré par l'**ICANN**, une association à but non lucratif de Californie. Jusqu'en 2016, elle travaillait sous contrat avec le gouvernement américain. Depuis, elle rend des comptes à une communauté mondiale d'entreprises, de techniciens, d'associations et d'États. Cinq registres régionaux distribuent les adresses ; celui de l'Europe, le **RIPE NCC**, est à Amsterdam.

Ce mode de gestion porte un nom : le **multipartisme** (*multistakeholder model*), où les gouvernements sont une voix parmi d'autres. Il s'oppose au modèle **multilatéral**, où les États décident entre eux, comme à l'ONU. Les démocraties occidentales défendent le premier ; la Chine et la Russie préfèrent le second, au nom de la souveraineté.

En mars 2022, l'Ukraine a demandé à l'ICANN de retirer `.ru` de la racine. L'ICANN a refusé, au motif que son rôle était de faire fonctionner le système, sans sanctionner. Ce refus a sans doute préservé l'Internet mondial : une racine utilisée une fois comme arme aurait donné à chaque pays une raison d'en créer une autre.

Le 17 décembre 2025, l'Assemblée générale des Nations unies a renouvelé le compromis : elle a réaffirmé l'approche multipartite et rendu permanent le **Forum sur la gouvernance de l'Internet**, lieu de discussion sans pouvoir de décision[^c14-isoc-wsis].

## 14.3 L'Internet qui se fend

On appelle **fragmentation** (*splinternet*) le risque de voir le réseau mondial se diviser en blocs. Elle se produit à trois niveaux.

**Par le contenu.** Depuis la fin des années 1990, la Chine filtre les échanges avec l'extérieur ; on parle de la *Grande Muraille numérique*. Les grands services occidentaux y sont inaccessibles et des équivalents nationaux ont grandi à l'abri. Les mêmes protocoles fonctionnent, on ne voit pas la même chose.

**Par l'infrastructure.** Depuis 2019, une loi russe impose aux opérateurs des boîtiers de filtrage centralisés et une racine de secours nationale, pour que le pays puisse fonctionner coupé du monde. En 2026, WhatsApp a été bloqué, Telegram restreint, une messagerie d'État nommée Max promue, et des coupures d'Internet mobile n'ont laissé passer que des sites inscrits sur une liste blanche[^c14-zona-russia].

**Par l'arrêt complet.** Le 8 janvier 2026, pendant des manifestations, l'Iran a coupé l'accès de sa population à l'Internet mondial, en maintenant un réseau national fermé pour les banques et les administrations. La coupure a duré des semaines ; les terminaux Starlink introduits clandestinement ont été brouillés[^c14-chatham-iran].

Les trois exemples partagent une condition : **pour pouvoir couper sans se ruiner, il faut avoir construit d'abord l'intérieur.** Un pays qui dépend des services étrangers ne peut pas débrancher. La souveraineté technique donne donc un pouvoir à l'État ; elle ne dit pas s'il l'emploiera pour protéger ses citoyens ou pour les faire taire. C'est l'une des raisons de se méfier d'un mot employé sans précision.

## 14.4 Ce que l'Europe défend

La position européenne tient en une ligne : un Internet mondial, avec des règles de droit locales. Elle est moins confortable qu'il n'y paraît. Chaque obligation de blocage, même justifiée, habitue les opérateurs à filtrer. Et chaque exigence de stockage local ressemble, vue de loin, à celles de pays moins démocratiques. Ce qui les distingue se trouve dans la procédure : une loi publique, un juge, un recours.

> **À retenir.** Internet repose sur trois registres mondiaux, gérés par des associations où les États n'ont pas le dernier mot. La fragmentation progresse par le filtrage, par l'infrastructure et par la coupure. Elle suppose d'avoir construit un intérieur capable de fonctionner seul.

[^c14-isoc-wsis]: [Internet Society, sur la résolution SMSI+20, décembre 2025](https://www.internetsociety.org/blog/2025/12/wsis20-reaffirms-multistakeholder-governance-and-a-lasting-igf).
[^c14-zona-russia]: [Mediazona, sur la censure de l'Internet russe en 2026, 7 avril 2026](https://en.zona.media/article/2026/04/07/russian_internet_censorship_2026).
[^c14-chatham-iran]: [Chatham House, sur la coupure d'Internet en Iran, janvier 2026](https://chathamhouse.org/2026/01/irans-internet-shutdown-signals-new-stage-digital-isolation).

---
