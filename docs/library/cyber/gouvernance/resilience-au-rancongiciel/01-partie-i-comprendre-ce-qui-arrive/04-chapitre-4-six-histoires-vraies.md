---
title: Chapitre 4 — Six histoires vraies
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie I — Comprendre ce qui arrive
  - index.md
---

Les organisations attaquées parlent peu. Quelques-unes ont publié ce qui leur était arrivé, ou ont dû le faire parce qu'elles sont publiques ou cotées. Ces récits valent mieux que des recommandations, car ils montrent ce qui a cédé.

## 4.1 Maersk : la copie qui n'existait pas

En juin 2017, NotPetya, un programme destructeur déguisé en rançongiciel, traverse le réseau mondial du transporteur maritime. Les équipes retrouvent des sauvegardes de presque tous les serveurs, vieilles de trois à sept jours. Il manque une couche : les contrôleurs de domaine. L'entreprise en possédait environ cent cinquante, qui se synchronisaient entre eux, et chacun était censé servir de copie aux autres. Personne n'avait imaginé qu'ils disparaîtraient tous en même temps.

Un seul a survécu, dans un bureau du Ghana, parce qu'une coupure de courant l'avait déconnecté avant l'attaque.[^maersk] Le groupe a rebâti son annuaire à partir de cette machine.

La leçon est restée célèbre, et elle est double. La réplication n'est pas une sauvegarde. Et la seule copie qui a tenu était celle qui n'était **pas branchée**.

## 4.2 Norsk Hydro : l'usine sans ordinateur

En mars 2019, le producteur norvégien d'aluminium est touché dans le monde entier. L'entreprise ne paie pas et communique ouvertement, dès le premier jour. La plupart de ses activités continuent à produire presque normalement, au prix de procédures manuelles et de beaucoup de main-d'œuvre. La branche des profilés, plus dépendante de l'informatique, souffre le plus. Le coût total est estimé à environ 800 millions de couronnes, soit à peu près 80 millions d'euros.[^hydro]

Le contraste entre les branches est instructif. À attaque égale, celles qui savaient encore produire sans écran ont continué, les autres se sont arrêtées.

## 4.3 Le service de santé irlandais : la clé ne suffit pas

Le 14 mai 2021, le HSE, qui gère les hôpitaux publics du pays, coupe l'ensemble de son réseau : plus de 70 000 équipements sur environ 4 000 sites. Une semaine plus tard, le groupe Conti publie gratuitement un outil de déchiffrement. L'histoire aurait pu s'arrêter là.

Le 21 septembre, 130 jours après l'attaque, tous les serveurs étaient enfin considérés comme déchiffrés et 99 % des applications rétablies.[^hse4] Il a fallu vérifier l'outil des criminels, en produire une version maîtrisée, la déployer sur chaque machine, puis remettre les applications en route une à une. **Recevoir la clé ne rend pas l'informatique.** C'est l'un des arguments les plus solides contre l'idée qu'une rançon achète du temps.

## 4.4 British Library : restaurer, mais où ?

En octobre 2023, le groupe Rhysida vole environ 600 Go et détruit une partie des serveurs. Les copies des collections numériques existent. Mais de nombreuses applications anciennes ne peuvent plus être réinstallées : l'éditeur a disparu, ou le logiciel refuse de fonctionner sur une infrastructure moderne et sûre. L'institution rouvre un catalogue consultable en janvier 2024 et reconstruit pendant des mois.

![Entrée principale de la British Library à Londres](../../../../assets/resilience-au-rancongiciel-british-library.webp)

*L'entrée principale de la British Library, à Londres. Photo : Oxyman, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Main_entrance,_British_Library_-_geograph.org.uk_-_711858.jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0).*

Son rapport public est un modèle d'honnêteté. On y lit que la première intrusion détectée passait par un serveur d'accès distant sans double authentification, que ce manque avait été identifié comme un risque, et que ses conséquences avaient été sous-estimées. On y lit surtout cette recommandation : les systèmes anciens ne sont pas seulement difficiles à maintenir et à sécuriser, ils sont **extrêmement difficiles à restaurer**.[^bl4]

## 4.5 Marks & Spencer : le prix des semaines

En avril 2025, le distributeur britannique suspend ses ventes en ligne. Elles ne reprennent qu'en juin, et progressivement. L'entreprise chiffre à environ 136 millions de livres les frais directs liés à l'attaque, dont 83 pour la réponse immédiate et la remise en état des systèmes. Son assurance en rembourse jusqu'à 100. Le résultat semestriel recule de plus de moitié.[^ms4] La facture technique est lourde, et la perte d'activité l'est davantage.

## 4.6 Jaguar Land Rover : l'onde de choc

À partir du 1er septembre 2025, le constructeur arrête ses usines pendant environ cinq semaines. Le Cyber Monitoring Centre, un organisme britannique indépendant, estime le coût pour l'économie du pays à 1,9 milliard de livres, dans une fourchette de 1,6 à 2,1, et à plus de 5 000 le nombre d'organisations touchées.[^jlr4] Des sous-traitants qui n'avaient subi aucune attaque se retrouvent sans commandes, donc sans trésorerie. Le gouvernement garantit un prêt pouvant atteindre 1,5 milliard de livres pour soutenir la chaîne d'approvisionnement.[^gov4]

## 4.7 Ce qui revient

En superposant ces récits, on voit réapparaître les mêmes lignes.

| Ce qui a manqué | Où | Chapitre qui y répond |
|---|---|---|
| Une copie de l'annuaire hors d'atteinte | Maersk | 19 à 22 |
| Une infrastructure de remplacement | British Library | 24 à 26 |
| Des applications réinstallables | British Library | 17, 26 |
| Une réaction aux premiers signes | HSE, British Library | 13 |
| L'estimation réaliste des délais | HSE, M&S | 7, 18 |
| Des procédures sans informatique | HSE, à l'inverse de Hydro | 28 |
| La prise en compte des fournisseurs | JLR | 6, 31 |

> **Fil rouge, épisode 2**
>
> Soline présente ces six cas au comité de direction, une diapositive chacun, sans parler de technique. Le directeur de la collecte l'interrompt à la deuxième. « Eux savaient travailler à la main. Nous, si la tablette du chauffeur ne marche pas, il ne sait pas dans quelles fermes aller. »
>
> C'est la première dépendance inscrite au dossier AUBE, et elle ne vient pas de l'informatique.

[^maersk]: S. Bekker, [*Inside a Domain Controller Nightmare*](https://redmondmag.com/Blogs/Scott-Bekker/2018/08/Domain-Controller-Nightmare.aspx), *Redmondmag*, août 2018, d'après l'enquête d'Andy Greenberg dans *Wired*.
[^hydro]: Norsk Hydro, [*Cyber-attack on Hydro*](https://www.hydro.com/en/global/media/on-the-agenda/cyber-attack/).
[^hse4]: Comptroller and Auditor General, [rapport cité au chapitre 2](https://www.audit.gov.ie/en/find-report/publications/2022/12-financial-impact-of-cyber-security-attack.pdf).
[^bl4]: British Library, [rapport cité au chapitre 1](https://cdn.sanity.io/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf), sections 1 et 6.
[^ms4]: *The Register*, [*M&S pegs cyberattack cleanup costs at £136M as profits slump*](https://theregister.com/2025/11/05/ms_pegs_cyberattack_cleanup_costs/), 5 novembre 2025.
[^jlr4]: *Computer Weekly*, [*Jaguar Land Rover attack to cost UK £1.9bn, say cyber monitors*](https://www.computerweekly.com/news/366633395/Jaguar-Land-Rover-attack-to-cost-UK-19bn-say-cyber-monitors), octobre 2025.
[^gov4]: Gouvernement britannique, [*Government backs Jaguar Land Rover with £1.5 billion loan guarantee*](https://www.gov.uk/government/news/government-backs-jaguar-land-rover-with-15-billion-loan-guarantee), 28 septembre 2025.

---
