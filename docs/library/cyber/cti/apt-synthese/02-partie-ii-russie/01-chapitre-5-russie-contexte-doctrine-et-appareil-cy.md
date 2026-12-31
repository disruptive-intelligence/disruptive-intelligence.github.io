---
title: 'Chapitre 5 — Russie : contexte, doctrine et appareil cyber'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie II — Russie
  - index.md
---

## 5.1 Priorités géopolitiques et doctrine

Les priorités nationales russes qui structurent les cyberopérations : maintien du statut de grande puissance, contrôle de l'« étranger proche » (ex-URSS), confrontation avec l'OTAN, préservation du régime interne. La doctrine cyber russe est intégrée à la « guerre hybride » (gibridnaya voyna) : information warfare + cyber + désinformation + opérations militaires + pression économique. Il n'y a pas de séparation nette entre espionnage et action — le renseignement collecté est utilisé pour des opérations d'influence (hack-and-leak) ou de sabotage (wipers).

Une précision évite un contresens fréquent. L'expression « guerre hybride » vient surtout des analystes occidentaux, pour nommer ce qu'ils observent. Les textes russes parlent plutôt de confrontation informationnelle, un ensemble qui réunit la technique et l'effet sur les esprits. Dans cette conception, pirater une messagerie et publier son contenu ne forment pas deux opérations confiées à deux métiers. Ce sont les deux moitiés d'une même action.

## 5.2 Structure organisationnelle

Le **SVR** (Service de renseignement extérieur) conduit l'espionnage stratégique de haut niveau — gouvernements, diplomatie, think tanks, grandes entreprises tech. Son style est la furtivité maximale, les opérations de long terme, et le tradecraft sophistiqué (supply chain, abus de services cloud). Groupes associés : APT29 / Cozy Bear / Midnight Blizzard.

Le **GRU** (Direction du renseignement militaire) conduit les opérations militaires cyber, le sabotage, et l'influence. Plus agressif et plus bruyant que le SVR. Trois unités identifiées : **Unit 26165** (APT28 / Fancy Bear — espionnage militaire et politique + influence), **Unit 74455** (Sandworm — opérations destructrices, sabotage OT/ICS, supply chain), et **Unit 29155** (identifiée en 2024 — WhisperGate, opérations déstabilisatrices en Ukraine).

Le **FSB** (Service fédéral de sécurité) conduit la sécurité intérieure, le contre-espionnage, et la surveillance des voisins proches. **Centre 16** : Turla / Snake (espionnage long terme) et Static Tundra / Berserk Bear (énergie, équipements réseau). **Centre 18** : Gamaredon (Ukraine, en volume) et Star Blizzard / COLDRIVER (élus, experts, ONG).

![Organigramme : FSB, SVR et GRU, avec les unités et les groupes APT associés](../../../../assets/apt-synthese-services-russes-structure.webp)

*Qui est rattaché à qui, selon le gouvernement britannique : FSB, SVR (APT29) et GRU (APT28, Sandworm). Le schéma ne montre que le Centre 16 du FSB. Image : ministère britannique des Affaires étrangères, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Russian_Intelligence_Services_Cyber_Structure.jpg), [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/).*

**Des services concurrents plutôt qu'une machine.** Ces organisations ne partagent pas toujours leurs informations et poursuivent parfois la même cible sans se prévenir. En 2016, deux d'entre elles se trouvaient en même temps dans le réseau du parti démocrate américain. Il leur arrive aussi de coopérer : ESET a observé Gamaredon ouvrir des portes à Turla en Ukraine.[^gamaredon-turla] « La Russie » n'est donc pas un acteur unique, et une note utile précise de quel service elle parle, ou reconnaît qu'elle l'ignore.

## 5.3 L'écosystème cybercriminel comme zone grise

Les groupes ransomware russophones (Qilin, Akira, Play et LockBit ; Conti et Black Basta hier) opèrent sous une tolérance tacite de l'État tant qu'ils ne ciblent pas la CEI (Communauté des États Indépendants). La frontière entre tolérance et connivence est floue : certains opérateurs RaaS ont des liens documentés avec les services. Cette zone grise complique l'attribution (un ransomware qui touche un secteur stratégique est-il du cybercrime ou un acte étatique déguisé ?).

[^gamaredon-turla]: ESET, [Gamaredon et Turla collaborent](https://www.welivesecurity.com/en/eset-research/gamaredon-x-turla-collab/), 19 septembre 2025.

---
