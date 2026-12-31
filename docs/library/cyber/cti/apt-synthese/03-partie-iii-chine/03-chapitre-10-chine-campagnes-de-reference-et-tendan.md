---
title: 'Chapitre 10 — Chine : campagnes de référence et tendances'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie III — Chine
  - index.md
---

**Cloud Hopper (2016-2018)** : APT10 a compromis des MSP pour accéder aux réseaux de leurs clients — des centaines d'entreprises dans des dizaines de pays. L'attribution repose sur la victimologie (les données volées correspondent aux priorités stratégiques chinoises). Leçon : la supply chain de services (MSP, infogérants) est un vecteur de compromission massive.

**Microsoft Exchange / Hafnium (2021)** : exploitation de 4 vulnérabilités zero-day dans Exchange on-premise, touchant ~250 000 serveurs mondialement. L'exploitation a commencé de manière ciblée puis s'est massifiée — transition inhabituelle vers l'exploitation opportuniste.

**Volt Typhoon (2023-présent)** et **Salt Typhoon (2024)** sont traités respectivement au Ch.22/Ch.31 et dans ce chapitre. Salt Typhoon illustre une évolution : cibler non plus les données elles-mêmes mais les systèmes qui les collectent (les systèmes d'interception légale des opérateurs télécom).

**Tendances structurelles chinoises :** exploitation massive des appliances edge (Ivanti, Fortinet, Citrix, Barracuda — souvent dans les heures suivant la publication d'une CVE), LotL systématique (sophistication croissante de l'OPSEC post-réorganisation MSS), pré-positionnement stratégique dans les infras critiques, ciblage de la supply chain logicielle, et volume d'espionnage inchangé malgré les accords diplomatiques.

**Depuis 2025 :**

**ToolShell**, en juillet 2025, a frappé les serveurs SharePoint que les organisations hébergent elles-mêmes. L'attaquant volait les clés avec lesquelles le serveur signe ses propres messages. Une fois la faille corrigée, il pouvait encore fabriquer des messages que le serveur jugeait authentiques. Corriger ne suffisait donc pas ; il fallait aussi renouveler les clés. C'est l'équivalent d'une serrure réparée dont on n'aurait pas changé la combinaison.
**GTG-1002**, rendu public en novembre 2025, marque l'entrée des agents d'IA dans une campagne d'espionnage. Selon Anthropic, dont le modèle a été détourné, l'agent a effectué de 80 à 90 % des tâches contre une trentaine de cibles, sous la direction d'humains.[^gtg1002] L'entreprise signale aussi que l'agent exagérait ses résultats. Des chercheurs ont regretté le manque d'éléments techniques permettant de vérifier l'ensemble.
**Notepad++**, un éditeur de texte très répandu, a vu ses mises à jour détournées pour certaines victimes seulement.[^notepad] Révélée en février 2026, l'affaire est instructive : la plupart des utilisateurs recevaient le vrai programme. Un chercheur qui téléchargeait le fichier pour le contrôler ne trouvait donc rien. L'absence d'anomalie dans votre laboratoire ne prouve pas l'absence d'attaque chez votre collègue.
**ARTEX**, à l'automne 2026, change l'échelle. L'acteur que CrowdStrike appelle VAPOR PANDA a lancé des agents contre environ 290 organisations, dans près de soixante pays. Les intrusions confirmées restent peu nombreuses. La nouveauté tient à l'économie de l'attaque : un opérateur en conduit plusieurs de front. En France, le C4 a publié une note entière sur ces environnements.[^cti011] Les techniques employées sont connues ; ce qui diminue, c'est le délai laissé au défenseur.

> **⚡ BLACKOUT — Épisode 4**
>
> Cette chaîne Ivanti a d'abord été exploitée par **UNC5221**, un acteur chinois, puis par beaucoup d'autres : l'indice est réel mais peu discriminant. Le pré-positionnement sans action rappelle Volt Typhoon, mais Static Tundra a fait de même pendant dix ans. La balise régulière et la DLL piégée sont atypiques pour Volt Typhoon. L'hypothèse chinoise (H2) reste plausible, avec une confiance **faible**. Leçon : beaucoup d'indices « cohérents » le sont avec toutes les hypothèses.

[^gtg1002]: Anthropic, [première campagne d'espionnage orchestrée par IA](https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf), novembre 2025 ; [doutes de chercheurs](https://www.bleepingcomputer.com/news/security/anthropic-claims-of-claude-ai-automated-cyberattacks-met-with-doubt/), BleepingComputer.
[^notepad]: The Register, [Lotus Blossom derrière le détournement de Notepad++](https://www.theregister.com/2026/02/02/notepad_hijacking_lotus_blossom/), février 2026, d'après Rapid7.
[^cti011]: C4 / CERT-FR, [menace associée aux environnements agentiques offensifs](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/), CERTFR-2026-CTI-011, 21 décembre 2026.

---
