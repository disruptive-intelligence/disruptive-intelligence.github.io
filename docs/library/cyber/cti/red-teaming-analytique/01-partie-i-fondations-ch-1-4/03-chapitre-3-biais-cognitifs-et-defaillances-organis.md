---
title: Chapitre 3 — Biais cognitifs et défaillances organisationnelles
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie I — Fondations (ch.1-4)
  - index.md
---

## Synopsis

Le chapitre central sur le « pourquoi » profond du red teaming analytique.

**Biais cognitifs critiques pour le décideur cyber :** confirmation, ancrage, illusion de contrôle, biais du survivant, normalisation de la déviance (Challenger, Columbia, et, dans l'affaire SolarWinds, des indices remarqués dès mai 2020 mais compris en décembre), biais d'optimisme, biais de disponibilité (on se prépare au dernier incident, pas au prochain).

**Défaillances organisationnelles :** groupthink (Janis — Baie des Cochons, escalade au Vietnam), silos informationnels (le SOC sait ce que le RSSI ignore, que le DG n'apprendra jamais), effet HIPPO, culture du « oui » (personne ne contredit le plan du RSSI en réunion).

**Le paradoxe de la préparation :** les organisations les plus convaincues d'être préparées sont souvent les moins bien préparées — parce que leur confiance inhibe le questionnement.

Chaque biais illustré par un cas cyber réel : SolarWinds (normalisation de la déviance), Colonial Pipeline (illusion de contrôle — l'attaque touchait l'informatique de gestion, et l'entreprise a dû décider elle-même d'arrêter l'oléoduc, par précaution), Capital One (biais de confirmation — le WAF était supposé bloquer les SSRF).

## Trois affaires relues lentement

**SolarWinds : l'indice que l'on range.** En mai 2020, le ministère américain de la Justice remarque un trafic inhabituel provenant d'un serveur sur lequel il teste le logiciel Orion. Il fait venir Mandiant et Microsoft. Personne ne trouve d'explication complète, le problème semble réglé, et chacun reprend son travail. L'ampleur de l'opération n'est comprise que six mois plus tard.[^dojsw] Il serait trop facile de se moquer. Ces équipes étaient compétentes et elles avaient regardé. Elles ont fait ce que nous faisons tous devant une anomalie isolée : lui trouver une raison acceptable et passer à la suivante. La normalisation de la déviance ne ressemble pas à de la négligence. Elle ressemble à une journée ordinaire.

**Colonial Pipeline : le plan qui s'arrête trop tôt.** En mai 2021, un rançongiciel touche l'informatique de gestion d'un grand réseau de transport de carburant. Les attaquants étaient entrés par un ancien compte VPN, sans second facteur. L'entreprise arrête elle-même l'oléoduc, par précaution.[^colonial] La conséquence la plus grave, la pénurie, provient donc d'une décision du défenseur. Un plan construit autour de la question « comment empêcher l'attaquant d'arrêter la production ? » ne prépare pas à « à quel moment l'arrêterons-nous nous-mêmes, et comment repartirons-nous ? ».

**Capital One : le contrôle devenu passage.** En 2019, une attaquante exploite un pare-feu applicatif mal configuré pour obtenir les droits de la machine, puis les données. L'équipement chargé de protéger l'application a servi de point de départ. Le biais de confirmation prend ici une forme très courante. Parce qu'un produit porte le nom de « protection », on cesse de le regarder comme un ordinateur, avec ses propres droits et ses propres défauts.

## Le groupe ajoute ses propres erreurs

Une personne seule se trompe parce que son attention est limitée. Un groupe se trompe pour une autre raison : ses membres veulent continuer à travailler ensemble. Le psychologue Irving Janis a décrit ce mécanisme à partir de décisions américaines, dont le débarquement de la baie des Cochons. Les doutes existaient. Certains participants les ont tus, en pensant que les autres étaient convaincus, et ces derniers pensaient la même chose.

On reconnaît ce phénomène à des signes très ordinaires. La réunion se termine en avance. Personne ne pose de question après la présentation. Un collègue vous confie dans le couloir ce qu'il n'a pas dit dans la salle. Le couloir est d'ailleurs un excellent instrument de mesure : plus la vérité s'y réfugie, moins vos réunions servent à décider.

## Connaître un biais ne protège pas

Beaucoup de formations présentent une liste de biais et supposent que les participants s'en trouveront guéris. L'expérience montre plutôt que nous les reconnaissons facilement chez les autres. La solution n'est pas la lucidité individuelle mais la procédure. On demande un avis écrit *avant* la discussion. On fait parler la personne la moins gradée en premier. On note la raison d'une décision pour pouvoir la relire six mois plus tard. Aucune de ces habitudes n'exige d'être plus intelligent. Elles modifient seulement l'ordre des événements, ce qui suffit souvent à laisser passer une idée qui aurait disparu.

![Roue de plus de 180 biais cognitifs, regroupés en quatre familles](../../../../assets/red-teaming-analytique-codex-biais-cognitifs.webp)

*Plus de 180 biais recensés, en quatre familles : trop d’information, pas assez de sens, besoin d’agir vite, que retenir. Cliquer pour agrandir. Image : John Manoogian III et Buster Benson, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cognitive_bias_codex_en.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

> **À essayer.** Lors de votre prochaine réunion importante, demandez à chacun d'écrire sur un papier le principal risque du projet, sans parler. Lisez ensuite tous les papiers. Comparez leur diversité avec celle des avis exprimés habituellement à voix haute.

> **🪞 MIRRORGATE — Épisode 3 :** Diane demande à 5 responsables clés le scénario de menace n°1 pour Hélio. 5 réponses différentes. Aucune ne correspond au scénario qui a effectivement touché l'entreprise.

[^dojsw]: Wired, [The DOJ Detected the SolarWinds Hack 6 Months Earlier Than First Disclosed](https://www.wired.com/story/solarwinds-hack-public-disclosure/), 2023.
[^colonial]: Wikipédia (en), [Colonial Pipeline ransomware attack](https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack).

---
