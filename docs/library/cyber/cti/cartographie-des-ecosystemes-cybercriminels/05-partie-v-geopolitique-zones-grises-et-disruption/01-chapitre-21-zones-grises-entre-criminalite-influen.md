---
title: Chapitre 21 — Zones grises entre criminalité, influence et para-étatique
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie V — Géopolitique, zones grises et disruption
  - index.md
---

## 21.1 Tolérance étatique

La tolérance étatique est le mécanisme central de la zone grise. Certains États ne poursuivent pas les cybercriminels opérant depuis leur territoire, tant que ceux-ci respectent une règle implicite : ne pas cibler le pays d'origine ni ses alliés proches.

Le cas russe est le mieux documenté. Les groupes de ransomware russophones intègrent des vérifications dans leur code (langue du système, disposition du clavier, géolocalisation IP) pour éviter de chiffrer des machines dans les pays de la CEI. Cette « règle du forum » (ne pas travailler « dans la CEI ») est explicitement mentionnée dans les règles des programmes RaaS et des forums russophones majeurs. Quand les forces de l'ordre occidentales demandent la coopération de la Russie pour arrêter des cybercriminels, la réponse est généralement nulle — sauf dans de rares cas médiatisés servant un intérêt diplomatique ponctuel.

**De la tolérance à la gestion.** Depuis 2023, Recorded Future décrit une « impunité contrôlée », en trois degrés de lien : direct, indirect, tacite.[^darkcov3-2]

Tous les cybercriminels russophones ne sont donc pas logés à la même enseigne. Il y a **ceux que l'on sacrifie** : les services financiers sans valeur stratégique, comme le réseau Cryptex et UAPS, démantelé par la police russe après des sanctions occidentales.

Il y a **ceux que l'on protège**, les groupes utiles au renseignement. Le chef présumé de Black Basta, arrêté en Arménie en juin 2024, échappe au tribunal quelques jours plus tard. Les messages fuités suggèrent une aide de responsables russes : une allégation tirée de ses propres échanges, pas un fait établi.[^blackbasta-2] Il y a enfin **ceux que l'on échange**, des cybercriminels détenus à l'Ouest ayant été rendus à Moscou lors d'échanges de prisonniers.

La question utile n'est donc plus « la Russie protège-t-elle les cybercriminels ? » mais « *lesquels*, *jusqu'à quand* et *contre quoi* ? ». Une vérification de clavier russe dans un malware ne prouve d'ailleurs aucun lien avec l'État : c'est une précaution de tout acteur qui vit sur place.

## 21.2 Sous-traitance implicite et proxys

Le modèle de sous-traitance implicite fonctionne sans contrat ni ordre explicite. Un service de renseignement peut « signaler » à un cybercriminel connu qu'une cible spécifique serait intéressante, sans lui donner d'ordre formel. Le cybercriminel comprend que cibler cette cible lui vaudra une protection accrue. Le résultat est un alignement stratégique sans chaîne de commandement traçable.

Ce modèle est analytiquement redoutable parce qu'il ne laisse pas les traces habituelles d'un commandement étatique (ordres, communications, infrastructure partagée). Le principal indice est l'alignement des cibles et du timing avec les intérêts géopolitiques — un signal faible, pas une preuve.

**L'autre sens : l'État client du marché criminel.** Un service n'a pas besoin de recruter un criminel pour utiliser son écosystème, il suffit d'acheter. Europol le résume ainsi : dans l'économie du crime à la demande, les acteurs hybrides sont des clients comme les autres.[^iocta-6] Accès achetés à un IAB, proxys résidentiels, voleurs d'identifiants loués : l'ANSSI relève que des groupes liés à la Corée du Nord et à la Chine ont déployé des rançongiciels du commerce, dont Qilin.[^anssi-pano] Conséquence : la présence d'un outil criminel n'exclut pas l'État, et son absence ne le désigne pas.

## 21.3 Acteurs hybrides

Certains individus ou groupes combinent explicitement activité criminelle (pour le profit) et activité alignée sur les intérêts étatiques (pour la protection). Le profil type : un hacker compétent qui fait du ransomware la semaine (pour gagner sa vie) et de la collecte de renseignement ou du sabotage occasionnellement (pour maintenir la bienveillance du FSB). La porosité entre les deux activités est totale : les mêmes outils, les mêmes compétences, les mêmes infrastructures servent les deux objectifs.

## 21.4 Porosité entre collecte, sabotage, influence et enrichissement

Les mêmes infrastructures, compétences et acteurs peuvent servir alternativement ou simultanément à la collecte de renseignement (espionnage), au sabotage (destruction de données, perturbation d'infrastructures), à l'influence (désinformation, pression médiatique), et à l'enrichissement (ransomware, fraude). Le cas nord-coréen illustre parfaitement cette polyvalence : le Lazarus Group (RGB) mène des opérations de cyber-espionnage, des attaques destructrices (Sony Pictures 2014, WannaCry 2017), des vols de crypto à grande échelle (Ronin Bridge 2022 — 625 M$), et des opérations de fraude (faux profils LinkedIn de développeurs pour infiltrer des entreprises tech).

## 21.5 Fil rouge — NEXUS : la dimension géopolitique

> **🔍 NEXUS — Épisode 20**
>
> Samira rassemble les éléments qui alimentent l'hypothèse H2 (instrumentalisation para-étatique).
>
> **Pour H2 :** ciblage d'un OIV énergie en période de tension diplomatique, coordination médiatique inhabituelle pour un affilié opportuniste, spécialisation de l'IAB ghost_access sur l'industrie européenne, flux financier (faible confiance) vers un wallet para-étatique, narratifs du blog de façade alignés avec la propagande d'État.
>
> **Contre H2 :** pas de preuve de commandement étatique direct, le secteur énergie est lucratif et attire les affiliés purement criminels, la coordination médiatique pourrait refléter une sophistication individuelle plutôt qu'une directive étatique, le lien financier est indirect et potentiellement artéfactuel.
>
> **Conclusion analytique :** « Les indices disponibles sont compatibles avec une instrumentalisation para-étatique (H2) mais ne permettent pas de la confirmer avec un niveau de confiance suffisant. L'hypothèse la plus parcimonieuse reste H1 (affilié purement criminel ciblant un secteur lucratif). La dimension para-étatique est maintenue comme hypothèse alternative crédible, à explorer par des investigations complémentaires (notamment : analyse approfondie du profil de ghost_access, réquisitions sur les comptes Telegram pour identifier les échanges privés, et analyse du wallet para-étatique par un service spécialisé). »

[^darkcov3-2]: Recorded Future, [Dark Covenant 3.0](https://www.recordedfuture.com/research/dark-covenant-3-controlled-impunity-and-russias-cybercriminals), octobre 2025.
[^blackbasta-2]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.
[^iocta-6]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^anssi-pano]: ANSSI, [Panorama de la cybermenace 2025](https://cyber.gouv.fr/nous-connaitre/publications/panoramas-de-la-cybermenace/panorama-de-la-cybermenace-2025/), mars 2026.

---
