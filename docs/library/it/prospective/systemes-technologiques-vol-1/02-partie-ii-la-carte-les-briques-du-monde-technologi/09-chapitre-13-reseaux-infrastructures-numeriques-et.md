---
title: Chapitre 13 — Réseaux, infrastructures numériques et datacenters
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - 'Partie II — La carte : les briques du monde technologique'
  - index.md
---

> **🎯 Pour lire ce chapitre**
>
> **À retenir :**
> * un centre de données est un bâtiment défini par une puissance électrique, et il la transforme en chaleur ;
> * seule la part de la latence due à la distance est incompressible.
>
> **À reconnaître :** gigue · densité par baie · dépendance invisible · cloud comme modèle de déploiement
>
> **Le reste se consulte.** Les mécanismes de détail, les chiffres et les variantes ne sont pas à mémoriser : ils sont là pour que vous puissiez y revenir.

Ce chapitre a un objectif précis pour un lecteur venant de l'informatique : vous faire voir votre infrastructure comme **un objet physique**. Vous en connaissez le fonctionnement logique ; ce chapitre traite de ce qui la contraint réellement, et qui relève de l'électricité, de la thermique, du foncier et du génie civil.

## 13.1 Pourquoi cette famille existe : déplacer l'information

Le problème : transporter de l'information d'un endroit à un autre, de façon fiable, à un débit suffisant, sur une distance donnée, à un coût acceptable.

**Le principe est toujours le même.** On module une grandeur physique — une onde électromagnétique, dans presque tous les cas — et on la fait varier au rythme de l'information à transmettre. Le récepteur observe ces variations et reconstitue le message.

**La bande passante disponible détermine le débit possible.** Plus la plage de fréquences utilisable est large, plus on peut faire varier le signal rapidement, donc plus on transmet d'information par seconde. C'est pourquoi les supports offrant de larges plages de fréquences — les fibres optiques, qui travaillent à des fréquences très élevées — permettent des débits sans commune mesure avec ceux des supports radio classiques.

**Le rapport signal sur bruit fixe la limite.** Le chapitre 8 l'a établi : il existe un plancher de détection. Pour un rapport signal sur bruit donné et une bande passante donnée, il existe un débit maximal au-delà duquel l'information ne passe plus de façon fiable. Ce n'est pas une limite d'équipement mais une limite théorique, et les systèmes modernes en sont proches. **Les gains futurs viendront donc de l'élargissement de la bande ou du nombre de canaux, non d'un meilleur décodage.**

## 13.2 Quatre supports, quatre compromis

| Support | Débit | Portée | Contrainte principale | Coût dominant |
|---|---|---|---|---|
| **Fibre optique** | très élevé | grande, avec amplification | il faut la poser | génie civil |
| **Cuivre** | modéré | courte, atténuation forte | atténuation, diaphonie | existant, déjà posé |
| **Radio terrestre** | variable | limitée par la puissance et les obstacles | spectre partagé, obstacles | licences, sites, densité |
| **Satellite** | variable | très grande | latence selon l'orbite, bilan de liaison | segment spatial |

**Ce que le chapitre 8 permet maintenant de comprendre.** Le choix entre ces supports découle directement du compromis longueur d'onde : plus la fréquence est élevée, plus le débit potentiel est grand, et plus la propagation est difficile — obstacles, pluie, portée réduite. Les fréquences basses traversent mieux et portent plus loin, avec des débits plus faibles. Toutes les architectures de réseau sont des arbitrages sur cet axe.

**Le spectre est une ressource attribuée.** Les fréquences utilisables ne s'achètent pas librement : elles sont réparties par des autorités, nationalement et internationalement, et leur attribution est un processus long. C'est un exemple net de ce que le chapitre 31 appelle une rareté institutionnelle plutôt que physique — la ressource existe, l'accès est régulé.

## 13.3 Protocoles et interopérabilité

Un réseau fonctionne parce que des équipements conçus indépendamment respectent des conventions communes, organisées en couches : chacune rend un service à celle du dessus sans que celle-ci connaisse son fonctionnement.

**Ce que cette organisation permet.** Remplacer une couche sans toucher aux autres — changer de support physique sans réécrire les applications.

**Ce qu'elle coûte.** Le chapitre 9 l'a nommé : les abstractions fuient. Une application indifférente au support découvre que la latence, la perte ou la variabilité du support remontent et affectent son comportement.

**Pourquoi les protocoles sont durables.** Un protocole largement déployé est une base installée au sens du chapitre 27, avec des effets de réseau maximaux : sa valeur vient précisément du fait que tout le monde l'utilise. C'est ce qui explique la longévité remarquable de certains protocoles techniquement imparfaits, et la difficulté à faire adopter leurs successeurs même supérieurs.

## 13.4 Latence, débit, gigue

Trois grandeurs distinctes, régulièrement confondues, et le chapitre 8 a montré qu'une seule est bornée par la physique.

**Le débit** — quantité par unité de temps. S'achète en ajoutant de la capacité.

**La latence** — délai avant l'arrivée du premier élément. Elle a quatre composantes : le temps de propagation, borné par la vitesse de la lumière ; le temps de mise sur le support, qui dépend du débit ; les temps de traitement dans les équipements traversés ; et les temps d'attente dans les files. **Seule la première est incompressible**, et elle vaut environ 200 km par milliseconde dans une fibre.

**Un calcul que l'on peut refaire de tête.** Paris et New York sont séparées d'environ 5 800 kilomètres. À 200 kilomètres par milliseconde, un signal met 29 millisecondes pour traverser, et 58 pour l'aller-retour. Aucun fournisseur ne pourra vendre mieux par fibre, quel que soit le prix. La plupart des applications supportent sans peine ce délai une fois. Une page qui exige trente échanges successifs avec le serveur attendra en revanche près de deux secondes, sans qu'aucun équipement soit lent. Réduire le nombre d'allers-retours rapporte alors bien plus que d'augmenter le débit.

**La gigue** — la variabilité de la latence. Souvent plus gênante que la latence elle-même : un système peut s'adapter à un délai constant, beaucoup plus difficilement à un délai imprévisible.

**Ce que cela impose.** Le chapitre 8 l'a établi : la simultanéité n'existe pas gratuitement, et toute coordination entre systèmes distants suppose du délai, donc une incertitude sur l'état de l'autre. C'est une contrainte physique et non un défaut d'ingénierie logicielle — elle réapparaîtra au chapitre 16 pour les systèmes autonomes, et au Volume 2 pour la coordination distribuée.

## 13.5 Le datacenter comme objet physique

Voici le cœur du chapitre.

Un centre de données est généralement décrit par sa capacité de calcul ou de stockage. Physiquement, c'est **un bâtiment défini par une puissance électrique** — et le chapitre 8 a établi qu'il transforme la quasi-totalité de cette puissance en chaleur.

**Les grandeurs qui le caractérisent réellement :**

| Grandeur | Ce qu'elle détermine |
|---|---|
| Puissance raccordée | la taille réelle de l'installation |
| Densité de puissance par baie | ce qu'on peut y installer, et comment refroidir |
| Efficacité d'usage de l'énergie | la part consommée par autre chose que les équipements |
| Consommation d'eau | selon le mode de refroidissement retenu |
| Surface et foncier | contrainte croissante en zone dense |
| Délai de raccordement | le chapitre 26 l'a chiffré : plusieurs années |

**Un ordre de grandeur pour situer.** Une installation de 100 mégawatts qui fonctionne en continu consomme 876 gigawattheures par an. En comptant 5 000 kilowattheures par foyer, c'est la consommation d'environ 175 000 foyers, concentrée sur quelques hectares. Toute cette énergie en ressort sous forme de chaleur. Un radiateur domestique délivre environ un kilowatt ; il faut donc évacuer l'équivalent de cent mille radiateurs allumés jour et nuit, été compris. Présenté ainsi, le bâtiment ressemble davantage à une usine qu'à un bureau.

**Le refroidissement est la contrainte structurante.** Le chapitre 8 l'a établi en général : évacuer la chaleur exige un écart de température, une surface d'échange et un fluide. À mesure que la densité de puissance par baie augmente — poussée notamment par les équipements de calcul intensif — l'air atteint ses limites, et le refroidissement liquide devient nécessaire. Ce n'est pas un raffinement : c'est un changement de nature de l'installation, avec des conséquences sur la conception du bâtiment, la maintenance et l'exploitation.

> **Résout / coûte.** Le refroidissement liquide : *résout* la densité de puissance évacuable · *coûte* une complexité de plomberie, un risque de fuite au contact d'équipements électriques, une maintenance différente, et une incompatibilité avec le parc existant — donc un problème de base installée.

**La chaleur récupérée est de basse valeur.** Le chapitre 12 l'a expliqué : une chaleur à quelques dizaines de degrés n'est valorisable que s'il existe un besoin à proximité immédiate acceptant ce niveau de température. La récupération est donc possible et géographiquement contrainte — elle ne se décide pas après coup.

**Cette section boucle la chaîne du chapitre 32.** Vous tenez maintenant les six maillons avec leurs chiffres : capacité de calcul, accès mémoire (chapitre 9), énergie et densité de puissance (chapitre 10), évacuation thermique (ici), raccordement électrique et délais d'équipement (chapitre 26).

## 13.6 Le cloud n'est pas une brique

Application directe du chapitre 2, et elle mérite d'être faite explicitement.

Le cloud n'est pas une technologie. C'est un **modèle de déploiement** : mutualisation de ressources physiques, facturation à l'usage, provisionnement à la demande. Les briques sous-jacentes sont des serveurs, des réseaux, du stockage et des bâtiments — objets parfaitement classiques.

**Ce que le modèle change réellement :** la structure de coûts, en transformant du capital en dépense d'exploitation ; l'élasticité, qui est une capacité et non une technologie ; et la localisation de la compétence, qui se déplace vers le fournisseur.

**Une comparaison avec l'hôtel.** Louer une chambre évite d'acheter un immeuble. Vous payez la nuit, vous partez quand vous voulez, et quelqu'un d'autre répare la chaudière. L'hôtel reste pourtant un bâtiment, avec un nombre fini de chambres. Le soir où tout le monde arrive en même temps, la souplesse disparaît, et ceux qui ont réservé passent avant les autres. Le nuage informatique obéit à la même règle. Les clients qui ont besoin d'une capacité précise à une date précise finissent par la réserver des mois à l'avance, donc par retrouver une partie de la rigidité qu'ils avaient quittée.

**Ce qu'il ne change pas :** aucune des contraintes physiques de ce chapitre. Le raccordement, le refroidissement, la latence, le foncier existent identiquement — ils sont simplement supportés par quelqu'un d'autre.

**Pourquoi ce point compte pour vous.** Le raisonnement « le cloud est infiniment élastique » est une abstraction qui fuit. L'élasticité perçue par un client repose sur une capacité physique préexistante, construite des années plus tôt, avec les délais de raccordement du chapitre 26. Quand la demande globale croît plus vite que cette capacité, l'abstraction cesse de tenir — et le client découvre que la ressource qu'il croyait illimitée est allouée.

## 13.7 Les dépendances invisibles

Le chapitre 25 a généralisé cette notion aux chaînes physiques ; voici sa forme d'origine.

Un système numérique dépend d'éléments minuscules, peu coûteux, rarement inventoriés, dont la défaillance l'arrête entièrement :

* **la résolution de noms**, sans laquelle les adresses ne se retrouvent plus ;
* **les certificats**, dont l'expiration interrompt des services parfaitement fonctionnels ;
* **la référence de temps**, dont dépendent les journaux, les protocoles de sécurité et la corrélation d'événements — et qui vient elle-même, dans beaucoup de cas, du système satellitaire du chapitre 18 ;
* **le routage**, dont une annonce erronée peut détourner un trafic à grande échelle ;
* **les câbles sous-marins**, qui portent l'essentiel du trafic intercontinental et dont le nombre sur certaines routes est faible.

**Le point commun.** Aucun de ces éléments n'est cher, et aucun n'apparaît dans les schémas d'architecture. C'est exactement le paradoxe de la criticité du chapitre 25 : **l'élément critique n'est pas l'élément coûteux, c'est celui dont l'absence arrête tout**.

**Comment les découvrir avant la panne.** Une méthode simple consiste à suivre une seule action d'un utilisateur, par exemple l'envoi d'un document, et à noter tout ce qui doit répondre pour qu'elle réussisse. On trouve d'abord l'application et le serveur. On trouve ensuite le service d'identité, la résolution de noms, l'horloge, un certificat, le contrat avec un prestataire et parfois un script qu'un collègue exécute chaque lundi. La liste comporte souvent trente lignes là où le schéma en montrait cinq. Il reste à se demander, pour chacune, qui serait prévenu si elle s'arrêtait.

**Cas de panne.** Un certificat expire sur un composant interne. Le service ne tombe pas immédiatement : il commence à refuser certaines connexions, de façon partielle et intermittente. Les symptômes apparaissent loin de la cause, à plusieurs couches d'abstraction de distance. Le diagnostic prend plus de temps que la correction — c'est la signature du chapitre 9 : la panne est deux couches plus bas que le symptôme.

## 13.8 Ce que cela implique

**Le passage à l'échelle.** D'un serveur à un bâtiment, les contraintes changent de nature : l'électricité devient un problème de raccordement au réseau national, le refroidissement un problème d'eau ou d'air, l'implantation une décision d'aménagement. Le chapitre 5 le disait sur cet exemple précis ; vous en tenez maintenant le détail.

**Dépendances.** Cette famille dépend de l'énergie, du foncier, des semi-conducteurs, du spectre, du spatial pour le temps et le positionnement, et de décisions d'attribution publiques. Presque toutes les autres familles dépendent d'elle pour leur exploitation.

**Implication cyber.** Trois points : les **frontières de confiance** se déplacent avec le modèle de déploiement, et une frontière déplacée est rarement redocumentée ; la **dépendance à des tiers non contractuels** — vous dépendez d'infrastructures avec lesquelles vous n'avez aucune relation ; et la **concentration géographique**, qui transforme une redondance apparente en risque commun au sens du chapitre 21.

## 🧪 Lab 5 — La chaîne calcul, énergie, chaleur
**Objectif.** Suivre une contrainte unique à travers trois familles et constater qu'elle change de nom sans changer de nature.
**Durée.** 60 minutes. **Difficulté.** 2/3. **Prérequis.** Chapitres 8, 9, 10, 13.
**Contexte.** Une installation de calcul vous est décrite par sa puissance électrique appelée, sa densité par baie, son mode de refroidissement et sa localisation.

**Travail demandé.**
(a) Établir, en une phrase et sans calcul, ce que devient l'électricité consommée par cette installation.
(b) Calculer la puissance thermique à évacuer, et la comparer à l'ordre de grandeur d'un système de chauffage domestique.
(c) Identifier, parmi les trois maillons — accès mémoire, densité de puissance, évacuation thermique — celui qui limite cette installation précise, et justifier.
(d) Estimer ce que deviendrait chacun des trois si la densité par baie était multipliée par quatre.
(e) Dire quelle amélioration technique serait sans effet sur le calendrier de ce projet, et pourquoi.

**Livrable.** Une page, calculs apparents.

**Éléments attendus.** En (a), la réponse est que la quasi-totalité devient de la chaleur — chapitre 8.2. En (c), il n'y a pas de réponse unique : elle dépend des données fournies, et une copie qui justifie son choix vaut mieux qu'une copie qui devine juste. En (e), la réponse recherchée est qu'une amélioration de performance par puce ne change rien si le raccordement électrique est attendu pour dans plusieurs années — c'est le déplacement de goulet du chapitre 26.4, et le repérer sans qu'on l'ait nommé est le vrai test de ce lab.

---

🎓 **À ce stade, vous savez…** relier le choix d'un support de transmission au compromis du chapitre 8 ; décomposer une latence et identifier sa seule composante incompressible ; décrire un datacenter par sa puissance et sa capacité d'évacuation thermique ; expliquer pourquoi le cloud est un modèle de déploiement et où son abstraction fuit ; inventorier les dépendances invisibles d'un système numérique.

---

## Où en est-on à la fin de 2026

*Section datée du 30 décembre 2026.*

**L'accès au courant décide de l'emplacement des centres de données.** La Grande-Bretagne a retiré plus de 300 gigawatts de projets de sa file de raccordement.[^g13-neso] Un an plus tard, des opérateurs renoncent encore à s'y installer, faute d'une date acceptable.[^g13-britannique] Au Texas, 344 grands projets demandaient ensemble 180 gigawatts en décembre, près du double du record de consommation de l'État ; le gestionnaire lui-même juge improbable que tout soit construit.[^g13-texas] La file d'attente renseigne sur les espoirs, pas sur la capacité future.

**L'alimentation électrique des machines change.** Les baies destinées à l'IA absorbent une telle puissance que les fabricants passent à une distribution en courant continu à 800 volts.[^g13-800] Pour une même puissance, une tension plus élevée demande un courant plus faible, donc moins de cuivre et moins de pertes. C'est un exemple de contrainte physique qui remonte jusqu'au plan du bâtiment.

**Certains regardent vers l'orbite.** Google y a fait fonctionner un petit modèle d'IA sur ses propres puces à l'automne.[^g13-orbite] L'argument est l'énergie solaire, disponible presque en permanence. L'obstacle est la chaleur, parce que le vide ne permet pas de souffler de l'air sur une machine. Le chapitre 18 explique pourquoi il faut de grands radiateurs. L'essai montre qu'une puce survit et calcule. Il ne montre pas qu'un centre de données orbital serait rentable.

**Les pannes ont confirmé la liste des dépendances invisibles.** En novembre 2026, une panne mondiale a touché les services de Microsoft, puis une panne de communication a suspendu tous les décollages aux États-Unis pendant environ cinq heures.[^g13-faa] En octobre, un incident chez un hébergeur avait bloqué les paiements d'une banque en ligne.[^g13-revolut] Les autorités américaines n'ont trouvé aucun signe d'attaque dans la série de novembre. L'ancienneté des équipements, les mises à jour et la concentration ont suffi.

**Les réseaux mobiles avancent plus lentement que leur publicité.** Environ 390 opérateurs proposaient la 5G à l'été 2026, et un peu plus de 90 seulement avaient ouvert un réseau 5G complet, indépendant de la génération précédente.[^g13-5g] La liaison directe entre un téléphone ordinaire et un satellite est en revanche devenue un service commercial dans plusieurs pays, le plus souvent grâce à un même fournisseur.[^g13-satellite]

[^g13-neso]: NESO, [les résultats de la réforme des raccordements](https://www.neso.energy/industry-information/connections-reform/connections-reform-results), 2025-2026.
[^g13-britannique]: Le Monde, [le réseau britannique peine à alimenter les centres de données](https://www.lemonde.fr/economie/article/2026/12/12/vetuste-et-surcharge-le-reseau-electrique-britannique-peine-a-alimenter-les-centres-de-donnees_6821127_3234.html), décembre 2026.
[^g13-texas]: ActuIA, [les grands projets devant le gestionnaire du réseau texan](https://www.actuia.com/actualite/le-reseau-texan-ecarte-18-grands-projets-apres-laudit-des-centres-de-donnees/), décembre 2026.
[^g13-800]: Wolfspeed, [des alimentations à 800 volts pour les centres d'IA](https://www.wolfspeed.com/company/news-events/news/wolfspeed-and-liteon-partner-to-support-hyperscale-ai-data-center-deployments-with-800-vdc-power-solutions/), 2026.
[^g13-orbite]: Numerama, [les puces d'IA de Google ont répondu depuis l'espace](https://www.numerama.com/tech/2365065-google-envoie-un-prompt-a-ses-puces-dia-dans-lespace-elles-ont-repondu.html), 2026.
[^g13-faa]: Ars Technica, [le troisième arrêt national des décollages](https://arstechnica.com/tech-policy/2026/11/faa-orders-third-nationwide-ground-stop-in-its-history/), novembre 2026.
[^g13-revolut]: INCYBER, [la panne de Revolut liée à Google Cloud](https://incyber.org/article/revolut-une-panne-majeure-liee-a-un-incident-chez-google-cloud/), octobre 2026.
[^g13-5g]: Ericsson, [rapport sur la mobilité](https://ericsson.com/en/reports-and-papers/mobility-report/reports/june-2026), juin 2026.
[^g13-satellite]: Computer Weekly, [le service satellite de Virgin Media O2](https://computerweekly.com/news/366643852/Virgin-Media-O2-to-switch-on-O2-Satellite-for-iPhone), 2026.

---
