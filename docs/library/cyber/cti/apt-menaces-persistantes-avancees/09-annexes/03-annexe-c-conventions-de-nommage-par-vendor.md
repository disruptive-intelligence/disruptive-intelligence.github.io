---
title: Annexe C — Conventions de nommage par vendor
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Annexes
  - index.md
---

Chaque vendor CTI utilise sa propre convention. La correspondance n’est jamais parfaite — deux vendors peuvent regrouper ou fragmenter les clusters différemment.

## C.1 Mandiant (Google Cloud)

- **APTxx** : groupes étatiques attribués. Ex : APT1, APT28, APT29, APT40, APT41.
- **UNCxxxx** : « Uncategorized » — clusters en analyse, pas encore promus. Ex : UNC2452 (cluster initial SolarWinds, devenu APT29), UNC4841 (Barracuda breach, Chine).
- **FINxx** : groupes financièrement motivés. Ex : FIN7, FIN8, FIN11.
- **TEMP.xxx** : préfixe temporaire historique. Ex : TEMP.Periscope (devenu APT40).

Le passage de UNC à APT exige des preuves convergentes dans la durée. Beaucoup de groupes actifs restent en UNC pendant des années : un **UNC n’est pas un acteur mineur**.

## C.2 CrowdStrike — animaux par origine géographique

- **Bear** : Russie. Fancy Bear (APT28), Cozy Bear (APT29), Voodoo Bear (Sandworm), Venomous Bear (Turla), Berserk Bear (Static Tundra), Ember Bear (unité 29155).
- **Panda** : Chine. Wicked Panda (APT41), Stone Panda (APT10), Judgment Panda (APT31), Vanguard Panda (Volt Typhoon), Operator Panda (Salt Typhoon), Murky Panda (Silk Typhoon), Vapor Panda (campagne ARTEX).
- **Chollima** : DPRK. Stardust Chollima (APT38), Velvet Chollima (APT43), Silent Chollima (Andariel), Labyrinth Chollima, Famous Chollima (faux entretiens, faux salariés).
- **Kitten** : Iran. Charming Kitten (APT35), Helix Kitten (APT34), Refined Kitten (APT33), Static Kitten (MuddyWater).
- **Buffalo** : Vietnam. OceanBuffalo (APT32).
- **Leopard** : Pakistan. Mythic Leopard (Transparent Tribe).
- **Tiger** : Inde.
- **Crane** : Corée du Sud.
- **Wolf** : Turquie. **Ocelot** : Colombie. **Hawk** : Syrie.
- **Jackal** : hacktivisme.
- **Spider** : cybercrime. Scattered Spider, Wizard Spider.

## C.3 Microsoft — thèmes météo par origine

Refonte en 2023 — ancienne convention (éléments chimiques : NOBELIUM, STRONTIUM) abandonnée.[^ms-noms]

- **Blizzard** : Russie. Midnight Blizzard (APT29), Forest Blizzard (APT28), Seashell Blizzard (Sandworm), Aqua Blizzard (Gamaredon), Secret Blizzard (Turla).
- **Typhoon** : Chine. Volt Typhoon, Salt Typhoon, Flax Typhoon, Brass Typhoon (APT41), Silk Typhoon (Hafnium).
- **Sleet** : DPRK. Diamond Sleet (Lazarus), Sapphire Sleet (APT38), Emerald Sleet (Kimsuky), Onyx Sleet (Andariel).
- **Sandstorm** : Iran. Peach Sandstorm (APT33), Mint Sandstorm (APT35), Hazel Sandstorm (APT34), Mango Sandstorm (MuddyWater).
- **Storm-xxxx** : **groupe en cours d’analyse**, criminel ou étatique. Storm-0558 est devenu Antique Typhoon, Storm-1516 est devenu Neva Flood.
- **Tempest** : criminalité financière. Octo Tempest (Scattered Spider).
- **Flood** : opérations d’influence. Volga Flood (Rybar), Taizi Flood (Spamouflage).
- **Tsunami** : entreprises privées offensives. Caramel Tsunami (Candiru), Night Tsunami (NSO).
- **Autres pays** : Dust (Turquie), Cyclone (Vietnam), Hail (Corée du Sud), Rain (Liban), Vortex (Pakistan), Gust (Émirats), Lightning (Autorité palestinienne).

## C.4 Kaspersky

Nommage moins systématisé, souvent créatif : **Turla**, **Equation Group**, **BlueNoroff**, **ProjectSauron**, **Careto/The Mask**, **Sofacy** (APT28). Reflète l’histoire des découvertes.

## C.5 Secureworks — métaux par origine

- **Bronze** : Chine. Bronze Butler (Tick), Bronze President (Mustang Panda), Bronze Union (APT27).
- **Cobalt** : Iran. Cobalt Gypsy (APT34), Cobalt Mirage.
- **Gold** : cybercrime.
- **Iron** : Russie. Iron Liberty (Dragonfly).
- **Nickel** : Corée du Nord.
- **Tin** : Vietnam.

Secureworks a été racheté par Sophos en 2025 ; les noms restent dans les anciens rapports.

## C.6 Palo Alto Networks / Unit 42

Depuis 2022, un nom de **constellation** par origine :

- **Taurus** : Chine. Stately Taurus (Mustang Panda), Insidious Taurus (Volt Typhoon).
- **Ursa** : Russie. Fighting Ursa (APT28), Cloaked Ursa (APT29), Pensive Ursa (Turla).
- **Pisces** : Corée du Nord. Alluring Pisces (BlueNoroff).
- **Serpens** : Iran. Evasive Serpens (APT34), Agonizing Serpens (Agrius).
- **Libra** : cybercriminalité. Muddled Libra (Scattered Spider).

## C.7 ESET

Nommage souvent simple, parfois hérité d’autres vendors. Publications avec focus technique marqué (Industroyer, Industroyer2, CaddyWiper, DynoWiper).

**CERT-UA** utilise **UAC-xxxx**, **Cisco Talos** **UAT-xxxx**, **Proofpoint** **TA** et **UNK_**, **Recorded Future** des couleurs (RedDelta, BlueCharlie, PurpleBravo).

## C.8 Correspondances pratiques pour l’analyste

Quand un rapport mentionne un nom inconnu :

- Rechercher sur **MITRE ATT&CK Groups** (`attack.mitre.org/groups/`) — la page de chaque groupe liste les alias connus.
- Rechercher sur **Malpedia** (`malpedia.caad.fkie.fraunhofer.de`) — base de données allemande qui consolide les correspondances.
- Consulter la **Threat Group Cards** de l’**ETDA** (Thaïlande, ex-ThaiCERT).
- Consulter la table Microsoft, téléchargeable en JSON, et la galaxie *Threat Actor* de **MISP**.
- Croiser 2-3 vendors sérieux (Mandiant, Microsoft, CrowdStrike) pour consolider la correspondance.

**Règle pratique** : noter systématiquement les alias Mandiant (APTxx) et Microsoft dans vos rapports — ce sont les plus partagées. Écrire « X, que l’éditeur Y suit sous le nom Z » plutôt que « X = Z ».

[^ms-noms]: Microsoft, [comment Microsoft nomme les acteurs](https://learn.microsoft.com/en-us/unified-secops/microsoft-threat-actor-naming), page consultée en décembre 2026.

-----
