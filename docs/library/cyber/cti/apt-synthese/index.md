---
title: APT — synthèse
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
format: synthese
revue: '2026-12-31'
---

*Advanced Persistent Threats — Acteurs étatiques, campagnes et géopolitique cyber. À jour au 31 décembre 2026. Les sources principales figurent en bas de page, les autres dans le cours complet.*

**Synthèse — 32 chapitres • 8 parties • 7 annexes**

*Russie • Chine • DPRK • Iran • Puissances occidentales • OT/ICS • Attribution • Défense APT-ready*

---

## Fil rouge : Opération BLACKOUT

> **Contexte narratif — ce fil rouge traverse les 28 premiers chapitres et se conclut au Ch.32.**
>
> Un **opérateur de distribution d'énergie européen** (4 pays, 6 200 collaborateurs, classé OIV en France, entité essentielle NIS 2) subit une compromission sophistiquée détectée par son CERT mandaté.
>
> **L'intrusion :** l'attaquant a exploité deux vulnérabilités enchaînées sur un VPN Ivanti (CVE-2023-46805 et CVE-2024-21887) pour pénétrer le réseau IT, établi la persistence via DLL sideloading dans le répertoire d'une application de supervision, se déplacé latéralement via PsExec et Kerberoasting, puis pivoté vers le réseau de supervision SCADA via un poste d'ingénierie à double connexion. Il a été détecté et éjecté avant d'atteindre les automates — mais le positionnement était clairement orienté vers les systèmes de contrôle industriel.
>
> **Le mystère :** aucune exfiltration visible au premier examen, aucun ransomware, aucun sabotage. L'attaquant se pré-positionnait — mais pourquoi, et pour qui ? Les TTP observées sont compatibles avec plusieurs acteurs étatiques : le GRU avec Sandworm, le FSB avec Static Tundra (deux services russes qui visent l'énergie), Volt Typhoon (exploitation d'appliance edge, LotL, pré-positionnement infra critique sans action), ou un cluster inconnu.
>
> L'investigation va traverser les 8 parties du cours : identification des TTP (Partie I), comparaison avec les profils par pays (Parties II-V), analyse du ciblage OT (Partie VI), processus d'attribution et calibration de la réponse (Partie VII), et synthèse complète (Partie VIII, Ch.32).

---

## Sommaire

- [Partie I — Fondations : comprendre les APT](01-partie-i-fondations-comprendre-les-apt/index.md)
    - [Chapitre 1 — Qu'est-ce qu'une APT](01-partie-i-fondations-comprendre-les-apt/01-chapitre-1-qu-est-ce-qu-une-apt.md)
    - [Chapitre 2 — Cycle de vie d'une intrusion APT](01-partie-i-fondations-comprendre-les-apt/02-chapitre-2-cycle-de-vie-d-une-intrusion-apt.md)
    - [Chapitre 3 — Tradecraft et TTP : comment une APT opère](01-partie-i-fondations-comprendre-les-apt/03-chapitre-3-tradecraft-et-ttp-comment-une-apt-opere.md)
    - [Chapitre 4 — Le cyber comme instrument de puissance étatique](01-partie-i-fondations-comprendre-les-apt/04-chapitre-4-le-cyber-comme-instrument-de-puissance.md)
- [Partie II — Russie](02-partie-ii-russie/index.md)
    - [Chapitre 5 — Russie : contexte, doctrine et appareil cyber](02-partie-ii-russie/01-chapitre-5-russie-contexte-doctrine-et-appareil-cy.md)
    - [Chapitre 6 — Russie : les groupes APT en détail](02-partie-ii-russie/02-chapitre-6-russie-les-groupes-apt-en-detail.md)
    - [Chapitre 7 — Russie : campagnes de référence et influence](02-partie-ii-russie/03-chapitre-7-russie-campagnes-de-reference-et-influe.md)
- [Partie III — Chine](03-partie-iii-chine/index.md)
    - [Chapitre 8 — Chine : contexte, doctrine et appareil cyber](03-partie-iii-chine/01-chapitre-8-chine-contexte-doctrine-et-appareil-cyb.md)
    - [Chapitre 9 — Chine : les groupes APT en détail](03-partie-iii-chine/02-chapitre-9-chine-les-groupes-apt-en-detail.md)
    - [Chapitre 10 — Chine : campagnes de référence et tendances](03-partie-iii-chine/03-chapitre-10-chine-campagnes-de-reference-et-tendan.md)
- [Partie IV — Corée du Nord, Iran et autres acteurs](04-partie-iv-coree-du-nord-iran-et-autres-acteurs.md)
- [Partie V — Puissances cyber occidentales et alliées](05-partie-v-puissances-cyber-occidentales-et-alliees/index.md)
    - [Chapitre 16 — États-Unis : doctrine, agences et cyber power](05-partie-v-puissances-cyber-occidentales-et-alliees/01-chapitre-16-etats-unis-doctrine-agences-et-cyber-p.md)
    - [Chapitre 17 — Royaume-Uni et Five Eyes](05-partie-v-puissances-cyber-occidentales-et-alliees/02-chapitre-17-royaume-uni-et-five-eyes.md)
    - [Chapitre 18 — Israël](05-partie-v-puissances-cyber-occidentales-et-alliees/03-chapitre-18-israel.md)
    - [Chapitre 19 — Ukraine : cyberdéfense et guerre en temps réel](05-partie-v-puissances-cyber-occidentales-et-alliees/04-chapitre-19-ukraine-cyberdefense-et-guerre-en-temp.md)
- [Partie VI — Menaces sur les infrastructures critiques et l'OT](06-partie-vi-menaces-sur-les-infrastructures-critique/index.md)
    - [Chapitre 20 — APT et OT/ICS : pourquoi c'est différent](06-partie-vi-menaces-sur-les-infrastructures-critique/01-chapitre-20-apt-et-ot-ics-pourquoi-c-est-different.md)
    - [Chapitre 21 — Campagnes OT/ICS de référence](06-partie-vi-menaces-sur-les-infrastructures-critique/02-chapitre-21-campagnes-ot-ics-de-reference.md)
    - [Chapitre 22 — Le pré-positionnement : la menace silencieuse](06-partie-vi-menaces-sur-les-infrastructures-critique/03-chapitre-22-le-pre-positionnement-la-menace-silenc.md)
- [Partie VII — Géopolitique, attribution et prospective](07-partie-vii-geopolitique-attribution-et-prospective.md)
- [Partie VIII — Études de cas intégrées](08-partie-viii-etudes-de-cas-integrees/index.md)
    - [Chapitre 29 — SolarWinds/SUNBURST](08-partie-viii-etudes-de-cas-integrees/01-chapitre-29-solarwinds-sunburst.md)
    - [Chapitre 30 — Lazarus et l'empire crypto de la DPRK](08-partie-viii-etudes-de-cas-integrees/02-chapitre-30-lazarus-et-l-empire-crypto-de-la-dprk.md)
    - [Chapitre 31 — Volt Typhoon : le pré-positionnement stratégique](08-partie-viii-etudes-de-cas-integrees/03-chapitre-31-volt-typhoon-le-pre-positionnement-str.md)
    - [Chapitre 32 — Synthèse BLACKOUT](08-partie-viii-etudes-de-cas-integrees/04-chapitre-32-synthese-blackout.md)
- [Annexes](09-annexes.md)
