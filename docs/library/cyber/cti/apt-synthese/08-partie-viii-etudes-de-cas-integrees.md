---
title: Partie VIII — Études de cas intégrées
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - index.md
---

*4 cas complets représentant 4 paradigmes et 3 blocs d'acteurs différents : supply chain (Russie), financement (DPRK), pré-positionnement (Chine), et investigation multi-hypothèses (fil rouge).*

---


## Chapitre 29 — SolarWinds/SUNBURST

la supply chain comme vecteur d'espionnage

Le paradigme de l'espionnage via supply chain — le cas le plus sophistiqué documenté publiquement.

**Acteur :** APT29 / Cozy Bear / Midnight Blizzard (SVR). **Attribution publique :** « probablement russe » en janvier 2021, puis SVR nommé en avril 2021 par les États-Unis et leurs alliés. Confiance : élevée.

**Timeline complète :** septembre-octobre 2019 — activité suspecte dans l'environnement SolarWinds, modifications de « test » dans le code Orion. Février 2020 — SUNBURST est injectée dans la compilation. À partir de mars 2020 — la mise à jour piégée est distribuée ; ~18 000 organisations l'installent. Mars-décembre 2020 — APT29 sélectionne ~100 cibles de haute valeur (Trésor US, Commerce, Homeland Security, Microsoft, FireEye) et déploie des outils supplémentaires (TEARDROP, RAINDROP, GoldMax). Décembre 2020 — FireEye/Mandiant détecte l'intrusion en enquêtant sur le vol de ses propres outils Red Team. Divulgation publique.

**TTP détaillées :** Supply Chain Compromise (T1195.002), Code Signing (T1553.002 — le malware est signé avec Orion), Masquerading (T1036 — premier contact par DNS, puis HTTPS imitant l'Orion Improvement Program), Application Layer Protocol (T1071 — C2 HTTPS), Account Discovery (T1087), Forge Web Credentials (T1606.002 — GoldenSAML pour forger des tokens SAML et accéder à Azure AD/O365 sans credentials), Email Collection (T1114 — accès aux boîtes mail via Graph API), Exfiltration Over C2 (T1041).

**Leçons :** la supply chain logicielle est un vecteur APT majeur, le monitoring du plan de contrôle identity (SAML, OAuth, tokens) est indispensable, l'intégrité du build pipeline est un enjeu stratégique, et Zero Trust s'impose (la confiance implicite dans un fournisseur ne protège pas).

---


## Chapitre 30 — Lazarus et l'empire crypto de la DPRK

Le paradigme unique du financement étatique par le cybervol — le seul cas connu d'un État qui se finance à cette échelle par le vol de cryptomonnaies.

**Acteur :** Lazarus Group / Diamond Sleet et sous-groupes (APT38/BlueNoroff). **Attribution publique :** FBI, DOJ, Treasury/OFAC (multiples entre 2018 et 2026). Confiance : élevée.

**Chronologie des vols majeurs :** Bangladesh Bank 2016 ($81M, SWIFT), échanges de crypto 2017-2021 (centaines de millions cumulés), Ronin Network 2022 ($620M, bridge Ethereum), Harmony Bridge 2022 ($100M), Atomic Wallet 2023 ($100M), Bybit 2025 (~$1,5 Mrd) et **Binance 2026 (~$6,3 Mrd)**, le plus gros vol crypto connu. Cumul depuis 2017 : environ $12,8 Mrd (TRM Labs).

**Le pipeline complet :** accès initial (social engineering LinkedIn — fausses offres d'emploi ciblant les développeurs et les employés d'exchanges ; supply chain — 3CX ; exploitation de vulnérabilités DeFi) → compromission des clés privées ou des systèmes de signature (Bybit : la page du prestataire Safe est modifiée, les signataires valident une transaction qui n'est pas celle affichée) → transfert des fonds → blanchiment (mixeurs — Tornado Cash, sanctionné par l'OFAC de 2022 à 2025 —, ponts cross-chain, conversion via des exchanges à KYC faible, mules, et OTC desks en Chine).

**L'impact géopolitique :** l'ONU et ses successeurs relient ces fonds au programme nucléaire et balistique nord-coréen. Le rapport entre coût et gain est sans équivalent connu. Mais voler n'est pas encaisser : une partie des fonds est gelée, perdue ou cédée aux blanchisseurs.

**Contexte DIMEFIL :** Financial (contournement de sanctions, financement du régime), Economic (substitut aux exportations légales bloquées par les sanctions).

---


## Chapitre 31 — Volt Typhoon : le pré-positionnement stratégique

Le paradigme du pré-positionnement sans action — la menace la plus difficile à détecter et la plus lourde de conséquences.

**Acteur :** PRC state-sponsored (service non nommé publiquement ; nom donné par Microsoft). **Attribution publique :** advisory conjoint NSA/CISA/FBI + Five Eyes (mai 2023, réitéré en 2024). Confiance : élevée.

**Timeline :** au moins depuis mi-2021, plus de cinq ans dans certains réseaux. Démantèlement du botnet KV en janvier 2024, cas de la régie de Littleton raconté en 2025 (plus de 300 jours de présence), réseau de relais **Silent Train** décrit en octobre 2026. Les accès ont été découverts dans des opérateurs de télécoms, des fournisseurs d'énergie, des systèmes d'eau, et des infrastructures de transport aux États-Unis et dans les territoires du Pacifique (Guam).

**TTP :** exploitation d'appliances edge (routeurs SOHO, VPN, firewalls — exploitation de vulnérabilités connues sur des équipements non patchés), LotL dominant (PowerShell, WMI, net.exe, ntdsutil — très peu de code propre), credentials légitimes (comptes admin compromis via credential dumping), et maintien d'accès long terme sans action visible. Les communications C2 transitent par des routeurs SOHO compromis (botnets de routeurs domestiques) — ce qui rend la détection réseau extrêmement difficile car le trafic semble provenir de localisations résidentielles légitimes.

**Signification stratégique :** Volt Typhoon est interprété par la communauté de renseignement américaine comme une capacité de dissuasion/représailles chinoise liée au scénario Taïwan. Le message : « si vous intervenez militairement, nous pouvons frapper vos infrastructures critiques ». Selon la presse, des responsables chinois l'auraient laissé entendre à demi-mot lors d'une réunion à Genève fin 2024.

**Leçons :** la menace la plus dangereuse est celle qui ne fait rien — comment détecter ce qui ressemble à de l'activité normale (pas d'IoC, pas de malware, des LOLBins et des credentials légitimes). La réponse : monitoring comportemental, baseline des activités admin, corrélation multi-sources, et collaboration avec les agences nationales.

---


## Chapitre 32 — Synthèse BLACKOUT

attribution et réponse face à l'incertitude

Synthèse du fil rouge sous forme de cas autonome — de la détection à la réponse, en passant par l'attribution.

**Détection (J+42) :** l'EDR détecte un comportement anormal sur un poste d'ingénierie OT — rundll32 avec DLL non signée et beaconing HTTPS régulier. Le CERT remonte la chaîne.

**Investigation :** reconstitution de la timeline (exploitation Ivanti J0, persistence J+3, Kerberoasting J+5, mouvement latéral J+8, pivot OT J+15, copie de schémas jusqu'à J+30, inactivité jusqu'à J+42). Collecte des artefacts (logs Sysmon, Event Logs AD, captures réseau, dump mémoire du poste OT). Analyse des TTP (mapping ATT&CK complet).

**Attribution :** acteur étatique **très probable**. Service russe en tête (GRU ou Centre 16 du FSB), confiance faible à modérée, unité non déterminée. Cluster chinois possible, non écarté. Acteur inconnu : impossible à tester. Crime : très improbable. Faux drapeau : aucun indice. Les indicateurs de révision sont écrits.

**Réponse :**

- **Dès J+42** : le poste d'ingénierie est coupé du réseau industriel, sous prétexte de maintenance. Le reste est observé sans bruit, six jours maximum.
- **J+49** : isolation simultanée d'abord, comptes désactivés ensuite, KRBTGT réinitialisé deux fois avec un délai entre les deux, VPN remis à zéro et ses secrets renouvelés, systèmes reconstruits.
- **OT** : comparer le programme de chaque automate avec la copie hors ligne. L'absence d'action observée ne prouve rien.
- **Signalement** : ANSSI au titre d'OIV et de NIS 2 (24 h, 72 h, un mois), autorités des quatre pays, CNIL si des données personnelles sont parties, plainte sous 72 h pour l'assurance.
- **Partage** : ISAC énergie (TLP:AMBER) ; deux autres opérateurs confirment des activités similaires.

**La leçon centrale :** comprendre les acteurs est indispensable pour répondre. Sans la connaissance des profils APT par pays, l'analyste face à BLACKOUT ne sait pas interpréter le pré-positionnement OT (sabotage futur ? capacité de dissuasion ? reconnaissance ?), ne sait pas calibrer l'urgence de la réponse (un acteur qui prépare un sabotage nécessite une éradication immédiate ; un acteur en pré-positionnement stratégique peut justifier une phase de surveillance contrôlée), et ne sait pas qui alerter (le signalement ANSSI déclenche des processus différents selon que l'acteur est russe, chinois, ou inconnu). Un SOC ou un IR sans connaissance des APT est aveugle — c'est la raison d'être de ce cours.

---
