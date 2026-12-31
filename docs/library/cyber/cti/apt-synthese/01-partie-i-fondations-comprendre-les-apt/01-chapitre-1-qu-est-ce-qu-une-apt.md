---
title: Chapitre 1 — Qu'est-ce qu'une APT
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - 'Partie I — Fondations : comprendre les APT'
  - index.md
---

## 1.1 Définition opérationnelle

Le terme APT (Advanced Persistent Threat) désigne un adversaire généralement state-sponsored ou state-aligned qui mène des cyberopérations sophistiquées, durables et ciblées. Chaque mot compte.

**Advanced** : l'adversaire dispose d'une capacité d'adaptation élevée, d'un tradecraft mature (OPSEC, évasion, persistence), de ressources conséquentes, et d'un renseignement préalable sur la cible. « Advanced » ne signifie pas forcément zero-day : beaucoup d'APT réussissent avec des credentials volés, des vulnérabilités connues non patchées, ou du Living off the Land. C'est la combinaison adaptation + OPSEC + ressources + mandat qui fait la différence.

**Persistent** : l'objectif n'est pas un coup unique mais un accès durable. L'adversaire investit dans la persistence (backdoors multiples, accès redondants, réinfection si éjecté). Le dwell time moyen (temps entre la compromission et la détection) se mesure en semaines à mois — et pour certaines opérations de pré-positionnement, en années.

**Threat** : c'est une menace intentionnelle, dirigée par des humains. Des opérateurs prennent des décisions en temps réel, adaptent leur approche, et ont des objectifs stratégiques définis par un commanditaire — un service de renseignement, un état-major militaire, ou un appareil gouvernemental.

Une image aide à garder ces trois mots en tête. Le cambrioleur ordinaire essaie toutes les portes d'une rue et entre dans la maison restée ouverte. L'APT, elle, a reçu l'ordre d'entrer dans *votre* maison. Si la porte est fermée, elle essaie la fenêtre, puis se fait embaucher par l'entreprise de nettoyage. Chassée une fois, elle revient, parce que la mission n'a pas changé. Voilà pourquoi la question « sommes-nous mieux protégés que le voisin ? » perd une partie de son sens face à elle. La bonne question devient : « combien de temps lui faudra-t-il, et la verrons-nous ? »

## 1.2 APT vs cybercriminalité vs hacktivisme vs insider

| Critère | APT (étatique) | Cybercriminel | Hacktiviste | Insider |
|---------|:---:|:---:|:---:|:---:|
| Motivation | Espionnage, sabotage, influence, pré-positionnement | Profit financier | Idéologie, réputation | Vengeance, profit, négligence |
| Sponsor | État, proxy, contractor | Autonome ou groupe organisé | Groupe idéologique | Employé/contractant |
| Temporalité | Mois à années | Jours à semaines | Ponctuel | Variable |
| Sélection cibles | Très ciblé (secteur, organisation) | Opportuniste ou semi-ciblé | Symboles politiques | Leur propre organisation |
| OPSEC | Très élevé (furtivité maximale) | Variable | Faible à moyen | Variable |
| Tolérance au bruit | Très faible | Moyenne (smash & grab) | Haute (cherche la visibilité) | Variable |
| Critère de succès | Accès maintenu, données exfiltrées, effet stratégique | Monétisation | Impact médiatique | Dommage ou gain personnel |

Les frontières sont floues : APT41 mène à la fois de l'espionnage étatique et du cybercrime personnel. Les groupes ransomware russophones opèrent sous la tolérance tacite de l'État. La DPRK utilise le cybervol comme source de financement étatique. Ces zones grises sont traitées au Ch.15 et analysées au Ch.24.

**Lire le tableau dans les deux sens.** On s'en sert d'habitude pour décrire un acteur connu. Il devient plus utile lorsqu'on part des traces. Un intrus qui copie trois dossiers précis, efface ses journaux et ne demande rien se rapproche de la première colonne. Un autre qui compresse tout ce qu'il trouve en une nuit relève plutôt de la deuxième. Aucun de ces indices ne suffit. Ils indiquent seulement quelle hypothèse examiner en premier, donc quelles preuves chercher avant qu'elles disparaissent.

## 1.3 Typologie d'objectifs APT

Le **cyberespionnage** est l'objectif le plus courant : vol de données stratégiques (propriété intellectuelle, plans militaires, communications diplomatiques, secrets commerciaux). Le **pré-positionnement** maintient un accès dormant dans des infrastructures critiques pour une activation future (Volt Typhoon — Ch.22 et Ch.31). Il a déjà servi : en Pologne fin 2025, des accès sont devenus du sabotage.[^certpl] Le **sabotage** vise à endommager ou détruire des systèmes (NotPetya — $10 Mrd, Industroyer — blackouts Ukraine). L'**influence/désinformation** manipule l'opinion et déstabilise politiquement (ingérence électorale 2016, hack-and-leak). Et le **financement** génère des revenus pour contourner les sanctions (Lazarus — milliards volés en crypto — Ch.30).

## 1.4 Le vocabulaire terrain

Un **intrusion set** est un ensemble d'activités malveillantes regroupées par TTP, infrastructure et victimologie communes — c'est ce que les vendors appellent un « groupe APT », mais c'est un regroupement analytique, pas forcément une seule équipe physique. Un **cluster** (UNC chez Mandiant, Storm chez Microsoft) est un regroupement préliminaire pas encore attribué. En français, l'ANSSI parle de **mode opératoire d'attaque (MOA)** et distingue l'**imputation** (technique) de l'**attribution** (politique). Une **campaign** est une série d'intrusions liées par un objectif commun sur une période donnée. Les **TTP** (Tactics, Techniques, Procedures) décrivent le « comment » de l'attaquant — plus durables que les IoC. Le **tradecraft** est le savoir-faire opérationnel global de l'attaquant (OPSEC + TTP + habitudes).

**Pourquoi ces nuances comptent-elles dans un rapport ?** Parce qu'un mode opératoire n'est pas une équipe. Le même service peut en conduire plusieurs : le Centre 16 du FSB est derrière Turla et derrière Static Tundra. À l'inverse, un seul nom peut recouvrir plusieurs organisations, comme Salt Typhoon, qui rassemble l'activité de plusieurs entreprises chinoises. Écrire « l'activité observée est compatible avec tel mode opératoire » engage donc beaucoup moins qu'écrire « tel service nous a attaqués ». La première phrase vient de l'analyste, la seconde d'un gouvernement.

## 1.5 Le naming chaos

Chaque éditeur CTI nomme les acteurs selon sa propre convention. CrowdStrike utilise des animaux par pays (Bear = Russie, Panda = Chine, Kitten = Iran, Chollima = DPRK, Spider = cybercrime). Microsoft utilise des phénomènes météo (Blizzard = Russie, Typhoon = Chine, Sandstorm = Iran, Sleet = DPRK, Tempest = cybercrime, Storm = groupe en cours d'analyse). Mandiant utilise APT/UNC/FIN. Résultat : APT28 = Fancy Bear = Forest Blizzard = Sofacy = Sednit — le même acteur avec 5+ noms. La navigation utilise Malpedia (base de données de référence avec les mappings croisés) et MITRE ATT&CK Groups. L'Annexe C fournit le tableau comparatif complet.

Deux noms rapprochés ne sont d'ailleurs presque jamais des synonymes parfaits. Chaque éditeur a construit son groupe à partir de ses propres clients et de ses propres traces. Les ensembles se recouvrent, sans coïncider.[^ms-noms] Dans une note, choisissez un nom, indiquez une fois les autres entre parenthèses, et précisez d'où vient la correspondance. Le lecteur qui utilise un autre outil vous remerciera.

## 1.6 Fil rouge — BLACKOUT : le contexte

> **⚡ BLACKOUT — Épisode 1**
>
> L'alerte initiale vient du CERT mandaté : l'EDR a détecté un comportement anormal sur un poste d'ingénierie OT — un processus `rundll32.exe` chargeant une DLL non signée, avec un beaconing HTTPS régulier (27 minutes, à 3 minutes près) vers un domaine hébergé derrière Cloudflare. Le parent process est un service légitime de l'application de supervision — la DLL a été placée dans son répertoire (DLL sideloading). Le CERT remonte la chaîne : l'infection initiale date de 6 semaines, via deux vulnérabilités Ivanti enchaînées. 6 semaines de présence non détectée. L'analyste CTI en charge doit répondre à la question : « qui est derrière ? ».

[^certpl]: CERT Polska, [rapport sur l'incident du secteur de l'énergie](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/), 30 janvier 2026.
[^ms-noms]: Microsoft, [comment Microsoft nomme les acteurs](https://learn.microsoft.com/en-us/unified-secops/microsoft-threat-actor-naming), page consultée en décembre 2026.

---
