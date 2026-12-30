---
title: Chapitre 43 — Où peut-on agir ?
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VIII — La vue cybersécurité
  - index.md
---

## 43.1 Les cinq actions

Sur un point donné d'une architecture, la sécurité opérationnelle se ramène pour l'essentiel à cinq actions :

- **observer** : voir ce qui passe, sans l'empêcher ;
- **filtrer** : empêcher ce qui ne doit pas passer ;
- **authentifier** : exiger une preuve d'identité avant de laisser passer ;
- **segmenter** : empêcher deux choses de se joindre ;
- **journaliser** : conserver la trace de ce qui s'est passé.

Deux propriétés en découlent. Chaque action exige un point d'observation ou de décision : ce qui ne rencontre aucun composant capable d'observer, de décider ou de tracer échappe à tout. Et chaque action a un coût, en délai, en exploitation, en fausses alertes ou en volume.

Les endroits où l'on peut agir sont donc les points de passage du réseau, et les composants capables de produire un événement. La nuance est importante, car tout ne passe pas par le réseau. Quand une application écrit « Marie a exporté 4 000 lignes », aucun intermédiaire n'a vu passer cette information sous cette forme. Un poste, de même, observe une activité locale que rien ne traverse. Pour l'observation, la bonne question est plus large que « par où cela passe-t-il ? ». C'est : *quel composant est en position de savoir ?*

## 43.2 Où chaque action est possible

| Action | Points possibles | Où c'est difficile ou impossible |
|---|---|---|
| **Observer** | Pare-feu, mandataires, commutateurs, postes, serveurs | Dans un flux chiffré que l'on ne termine pas, chez un tiers |
| **Filtrer** | Pare-feu, mandataires, pare-feu locaux | À l'intérieur d'un segment sans mécanisme dédié, chez un tiers |
| **Authentifier** | Mandataire inverse, applicatif, annuaire, accès distant | Entre deux serveurs qui se font confiance par adresse |
| **Segmenter** | Entre zones, entre segments, sur le poste | Entre machines d'un même segment, sans mesure explicite |
| **Journaliser** | Tout composant qui voit ou qui décide | Là où aucun composant ne journalise |

La colonne de droite est la plus utile. Elle dit ce qu'aucun achat ne résoudra tant que l'architecture ne change pas. Trois cas reviennent.

*À l'intérieur d'un segment.* Sans pare-feu local, isolation de ports ou microsegmentation, six cents postes se joignent librement, et aucun pare-feu de périmètre n'y change rien.

*Dans un flux chiffré que l'on ne termine pas.* On n'en voit que l'enveloppe : les adresses, les volumes, les horaires, parfois le nom du site demandé. Pour voir le contenu, il faut terminer le chiffrement, comme le fait un mandataire inverse, ou observer aux extrémités.

*Chez un tiers.* Les cinq actions ne s'appliquent pas à son infrastructure. Elles se déplacent vers ce que vous maîtrisez encore : la configuration, les identités, les données et les journaux exposés.

## 43.3 Les points de passage d'une architecture type

Reprenons le schéma 1.1 et notons ce que l'on peut faire à chaque endroit. « Fort » signale un point particulièrement riche.

| Point | Observer | Filtrer | Authentifier | Segmenter | Journaliser |
|---|---|---|---|---|---|
| **Pare-feu** | Oui | Oui | Rarement | Oui | Oui |
| **Mandataire inverse** | Fort | Oui | Fort | Non | Fort |
| **Répartiteur** | Oui | En partie | Rarement | Non | Oui |
| **Web** | Oui | En partie | En partie | Non | Oui |
| **Applicatif** | Oui | Par les droits | Fort | Non | Fort |
| **Base** | Oui | Par les droits | En partie | Non | Oui |

Deux points concentrent la valeur, et ce ne sont pas les mêmes. Le **mandataire inverse** est le plus riche sur le plan technique : il voit le trafic externe en clair, peut le filtrer, l'authentifier et le journaliser. Mais il ne voit que les accès qui passent par lui. L'**applicatif** est le seul à connaître en même temps l'utilisateur réel et l'action métier. C'est toute la différence entre une trace technique et une trace que l'on peut exploiter.

En pratique, beaucoup d'organisations investissent d'abord au périmètre, c'est-à-dire loin de ces deux points.

## 43.4 Ce qui rend une action impossible, par cause

Quatre causes existent, et elles n'appellent pas la même réponse. La cause est **architecturale** quand il n'y a pas de point de passage : il faut changer l'architecture, ou déclarer la zone non couverte. Elle est **technique** quand le composant ne sait pas produire de journal : on observe ailleurs sur le chemin. Elle est **contractuelle** quand un service en ligne ne donne pas ses journaux : on négocie, ou l'on accepte et l'on déclare. Elle est **organisationnelle** quand le composant est administré par une autre équipe.

Cette dernière cause mérite d'être nommée, car elle est très fréquente et se résout souvent sans budget. Beaucoup d'angles morts existent simplement parce que personne n'a demandé. C'est le cas des journaux d'un équipement réseau, d'un progiciel métier ou d'un service géré par une filiale.

## 43.5 Le coût de chaque action

*Observer* coûte du volume, du stockage et du temps ; on y renonce quand personne ne regarde ce qui est collecté. *Filtrer* produit de faux blocages et des règles à maintenir ; on y renonce quand une règle trop stricte casse un usage légitime. *Authentifier* ajoute un délai, une dépendance et une gêne ; les utilisateurs finissent par contourner. *Segmenter* impose d'ouvrir des flux et complique le dépannage ; on y renonce quand le processus d'ouverture devient trop lent. *Journaliser* coûte du volume et de la conservation ; on réduit la durée pour tenir le budget.

Ce dernier renoncement est le plus coûteux en incident. La durée de conservation est souvent la première dépense réduite, et c'est exactement ce qui empêche d'enquêter plus tard.

### Scénario — le contrôle existe, il ne voit rien

Une compromission interne a duré onze jours, sans aucune alerte. On pense que le dispositif de détection a échoué. En réalité, il était placé au périmètre, alors que toute l'activité était interne. Le schéma aurait dû montrer les points de passage internes et ce qu'ils observent. La leçon est de *segmenter d'abord* : sans point de passage, une sonde réseau n'a rien à observer.

Ce scénario ferme la boucle du cours. La segmentation n'est pas seulement une mesure de protection, c'est aussi une condition de la détection par le réseau. Dans une architecture plate, seuls les agents installés sur les machines peuvent voir un attaquant se déplacer.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On a de la visibilité » | Des sondes ou des agents existent | Sur quel périmètre ? |
| « Tout est loggé » | Beaucoup de sources sont collectées | Combien de temps ? L'identité est-elle conservée ? |
| « On a mis un WAF » | Un filtrage applicatif est placé devant | Il ne voit que les accès qui passent par lui |
| « Ce n'est pas possible techniquement » | Une action est écartée | Cause architecturale, technique, contractuelle ou organisationnelle ? |
