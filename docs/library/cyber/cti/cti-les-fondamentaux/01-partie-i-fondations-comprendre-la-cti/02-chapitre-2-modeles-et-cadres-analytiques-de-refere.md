---
title: Chapitre 2 — Modèles et cadres analytiques de référence
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie I — Fondations : comprendre la CTI'
  - index.md
---

## 2.1 Cyber Kill Chain (Lockheed Martin)

Le modèle linéaire en 7 étapes qui décrit le déroulement d'une intrusion, publié par Lockheed Martin en 2011. En CTI, la Kill Chain est utilisée pour positionner les actions d'un acteur dans la séquence d'attaque et identifier les opportunités de détection et de disruption à chaque étape.

**Reconnaissance :** l'attaquant collecte des informations sur la cible (OSINT, scan). L'analyste CTI surveille les signaux de ciblage (scans inhabituels, requêtes OSINT détectées sur l'infrastructure de l'organisation). **Weaponization :** l'attaquant crée le payload (document piégé, exploit). L'analyste CTI documente les outils et les capacités de l'acteur. **Delivery :** l'attaquant envoie le payload (email, watering hole, USB). L'analyste CTI identifie les vecteurs préférés de l'acteur — l'information la plus prédictive pour la défense. **Exploitation :** l'attaquant exploite une vulnérabilité. L'analyste CTI corrèle avec les CVE exploitées in the wild et évalue l'exposition de l'organisation. **Installation :** l'attaquant installe sa persistence (backdoor, service, scheduled task). L'analyste CTI documente les mécanismes de persistance caractéristiques. **Command & Control (C2) :** l'attaquant établit la communication avec son infrastructure. L'analyste CTI cartographie l'infrastructure C2 (domaines, IP, patterns de beaconing, JA3/JA4). **Actions on Objectives :** l'attaquant réalise son objectif final (exfiltration, sabotage, pré-positionnement). L'analyste CTI anticipe les objectifs finaux en fonction du profil de l'acteur.

![Les sept phases de la chaîne d’attaque, de la reconnaissance aux actions sur l’objectif](../../../../assets/cti-les-fondamentaux-kill-chain.webp)

*Les sept phases de la chaîne d’attaque. Couper une seule phase suffit à interrompre l’intrusion. Image : commission du Commerce du Sénat américain, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Intrusion_Kill_Chain_-_v2.png), domaine public.*

**Limites de la Kill Chain :** le modèle est linéaire alors que la réalité est itérative (l'attaquant revient en arrière, pivote, répète des étapes). Il ne traite pas bien le mouvement latéral ni la persistence. MITRE ATT&CK comble ces lacunes.

**Comment on s'en sert un lundi matin.** Prenez un incident récent et placez chaque fait observé sur les sept étapes. Un courriel piégé est arrivé à 9 h 12, un employé l'a ouvert à 9 h 40, une tâche planifiée est apparue à 9 h 43 et l'alerte est tombée à 17 h. La chaîne révèle deux choses. L'attaquant a franchi quatre étapes avant la détection, et trois d'entre elles auraient pu l'arrêter plus tôt. Elle révèle aussi ce que vous ignorez : si rien n'est noté entre 9 h 43 et 17 h, le trou se trouve dans vos journaux, pas forcément dans l'activité de l'attaquant.

## 2.2 Diamond Model of Intrusion Analysis

Le Diamond Model (Caltagirone, Pendergast, Betz, 2013) structure chaque événement d'intrusion autour de quatre sommets reliés par des arêtes.

**Adversary (acteur) :** qui est derrière l'attaque — groupe, individu, organisation, État. **Capability (capacité) :** quel outil ou technique l'acteur utilise — malware, exploit, framework C2, outil légitime détourné. **Infrastructure :** quelle infrastructure l'acteur emploie — domaines C2, serveurs de staging, VPS, services cloud, infrastructure de phishing. **Victim (victime) :** qui est ciblé — organisation, secteur, individu, système spécifique.

La puissance du Diamond Model réside dans le **pivot analytique** entre sommets. À partir d'une infrastructure C2 connue (un domaine identifié dans un incident), l'analyste pivote vers les victimes (quelles autres organisations contactent ce domaine — via passive DNS, telemetry EDR), vers les capacités (quel malware utilise ce domaine — via sandbox, VirusTotal), et vers l'adversaire (qui opère ce domaine — via WHOIS, patterns d'enregistrement, renseignement communautaire). Chaque pivot ouvre de nouvelles pistes d'investigation. Les trous dans le diamant (sommets sans information) indiquent explicitement ce qu'il reste à découvrir.

Les **méta-features** enrichissent le modèle : timestamp (quand), phase (quelle étape de la Kill Chain), result (succès ou échec), direction (adversary-to-victim ou victim-to-adversary). Ces méta-features permettent de relier plusieurs événements Diamond en une séquence chronologique — une campagne.

**Un diamant rempli à moitié.** Une mairie reçoit un courriel qui imite un fournisseur. Le sommet *victime* est connu : la mairie, et plus précisément son service des marchés. Le sommet *capacité* aussi : un kit qui copie la page de connexion et vole la session. Le sommet *infrastructure* donne un domaine, créé trois jours plus tôt. Le sommet *adversaire* reste vide.

Suivons l'arête qui part du domaine. Le même serveur héberge neuf autres domaines, dont six imitent des fournisseurs d'autres mairies. Le sommet *victime* vient de changer d'échelle : cette mairie n'était pas visée pour elle-même. Nous ne savons toujours pas qui agit, et pourtant la recommandation est déjà différente, puisqu'il faut prévenir les autres communes. Le sommet le plus fascinant était celui dont on avait le moins besoin.

```mermaid
flowchart TB
  V["<b>Victime</b><br/>le service des marchés d'une mairie"] --> K["<b>Capacité</b><br/>un kit qui vole la session"]
  K --> I["<b>Infrastructure</b><br/>un domaine créé trois jours plus tôt"]
  I -->|même serveur| N["Neuf autres domaines"]
  N -->|six imitent des fournisseurs| V2["D'autres mairies sont visées"]
  I -.->|rien ne permet de conclure| A["<b>Adversaire</b><br/>inconnu"]
```


## 2.3 MITRE ATT&CK

MITRE ATT&CK est le référentiel central de la CTI moderne. Il organise les comportements adverses en **tactiques** (15, représentant les objectifs stratégiques de l'attaquant à chaque phase — Initial Access, Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact, Resource Development, Reconnaissance ; Stealth et Defense Impairment remplacent Defense Evasion depuis avril 2026), **techniques** (227 dans la version 20 d'octobre 2026, les méthodes pour atteindre chaque objectif), et **sous-techniques** (479, les variantes spécifiques d'une technique).[^att20] Ces nombres changent deux fois par an : notez toujours la version utilisée, sinon deux tableaux faits à six mois d'écart ne se comparent plus.

L'usage CTI d'ATT&CK est multiple. Le **profiling** : décrire le tradecraft d'un acteur par ses techniques préférées — « UNC-VOLT utilise T1566.001 (Spearphishing Attachment) pour l'accès initial, T1059.001 (PowerShell) pour l'exécution, T1574.001 (détournement de DLL) pour la persistence, et T1021.002 (SMB/Windows Admin Shares) pour le mouvement latéral ». La **comparaison** : croiser les TTP de deux clusters pour évaluer s'ils sont liés — si UNC-VOLT et Sandworm partagent 80 % de leurs techniques et procédures, c'est un indice de possible lien (mais pas une preuve — les techniques ATT&CK sont partagées par de nombreux acteurs). Le **gap analysis** : croiser les TTP des acteurs pertinents pour l'organisation avec la couverture de détection actuelle — identifier les techniques non détectées et prioriser les développements. La **communication** : ATT&CK fournit un langage universel entre CTI, SOC, IR, red team, et management.

**ATT&CK Navigator** est l'outil web de visualisation qui permet de colorier les techniques sur la matrice, de superposer les profils de plusieurs acteurs, et de visualiser les gaps de couverture. C'est l'outil de travail quotidien de l'analyste CTI.

**Limites d'ATT&CK :** la granularité est variable (certaines techniques sont très spécifiques, d'autres très larges), le biais de reporting (les techniques les plus documentées dans les rapports publics sont surreprésentées — les techniques utilisées par des acteurs furtifs qui ne sont jamais détectés sont sous-représentées), et la confusion technique/procédure (deux acteurs peuvent utiliser la même technique ATT&CK avec des procédures radicalement différentes — c'est la procédure qui distingue les acteurs, pas la technique générique).

**Un nom qui a changé, et ce qu'il faut en retenir.** ATT&CK distinguait autrefois plusieurs manières de faire charger une fausse DLL à un programme légitime. Elles sont aujourd'hui réunies sous T1574.001, simplement intitulée « DLL ».[^t1574] Un vieux rapport qui cite T1574.002 désigne donc un comportement toujours réel, sous un numéro disparu. Avant de comparer deux profils d'acteurs, ramenez-les à la même version du référentiel. À défaut, vous prendrez un changement de catalogue pour un changement de comportement.

**Le piège du pourcentage.** « Ces deux groupes partagent 80 % de leurs techniques » impressionne. Mais la plupart des attaquants envoient des courriels, lancent PowerShell et utilisent des comptes volés. Deux cuisiniers partagent eux aussi 80 % de leurs gestes, puisqu'ils coupent, cuisent et salent. Ce qui les distingue tient dans les 20 % restants et dans la façon de tenir le couteau. Regardez d'abord les techniques rares, puis la procédure exacte.

## 2.4 STIX/TAXII — le standard d'échange

**STIX** (Structured Threat Information eXpression) est le format standard de structuration du renseignement cyber. Les objets STIX incluent : Indicator (IoC), Threat Actor, Malware, Attack Pattern (technique ATT&CK), Campaign, Intrusion Set, Vulnerability, Observed Data, et Report. Les relations STIX relient les objets (« Threat Actor uses Malware », « Campaign targets Identity », « Indicator indicates Malware »). Un bundle STIX est un ensemble cohérent d'objets et de relations — c'est le format d'échange standard entre TIP, SIEM, et EDR.

**TAXII** (Trusted Automated eXchange of Indicator Information) est le protocole de transport qui permet la transmission automatisée des bundles STIX entre systèmes. Les feeds STIX/TAXII sont le mécanisme standard d'injection d'IoC et de renseignement dans les systèmes de détection.

**À quoi ressemble un échange.** Une société observe un domaine malveillant et veut prévenir ses partenaires. Dans un courriel, elle écrirait une phrase que chacun recopierait à sa manière. En STIX, elle envoie trois objets et deux liens, que toutes les plateformes lisent de la même façon.

```json
{
  "type": "indicator",
  "spec_version": "2.1",
  "id": "indicator--8e2e2d2b-17d4-4cbf-938f-98ee46b3cd3f",
  "created": "2026-12-01T09:00:00.000Z",
  "modified": "2026-12-01T09:00:00.000Z",
  "name": "Domaine de commande observé chez un client",
  "indicator_types": ["malicious-activity"],
  "pattern": "[domain-name:value = 'maj-supervision.example']",
  "pattern_type": "stix",
  "valid_from": "2026-12-01T09:00:00Z",
  "valid_until": "2027-01-15T00:00:00Z",
  "confidence": 60
}
```


Trois champs méritent votre attention, car ils manquent dans la plupart des flux. `valid_until` donne une date de fin à l'indicateur. `confidence` dit à quel point l'auteur y croit. Un lien vers un objet *Report* permettrait de comprendre d'où il vient. STIX transporte la boîte ; il ne garantit rien sur la qualité du contenu.

## 2.5 Le vocabulaire d'attribution

Le vocabulaire de la CTI est un terrain miné. Les termes ont des significations précises que les médias et parfois les praticiens utilisent de manière interchangeable.

Un **intrusion set** (terme du format STIX) est un ensemble d'activités et de moyens aux propriétés communes, que l'on pense conduits par une même organisation, sans forcément savoir laquelle. Un **cluster** ou **activity group** (terminologie variable) est un regroupement d'activités similaires sans attribution formelle à un acteur — c'est le statut de UNC-VOLT dans notre fil rouge. Une **campaign** est une série d'attaques liées par un objectif commun, une période, ou une infrastructure partagée. Un **threat actor** est la personne, le groupe ou l'organisation qui agit. Le terme **APT** se réserve aux acteurs persistants et bien dotés, le plus souvent soutenus par un État.

Le **naming chaos** est le cauchemar de la CTI : chaque éditeur utilise sa propre nomenclature. CrowdStrike nomme par animaux (Bear = Russie, Panda = Chine, Kitten = Iran, Chollima = DPRK, Spider = cybercriminalité). Microsoft nomme par phénomènes météo (Blizzard = Russie, Typhoon = Chine, Sandstorm = Iran, Sleet = DPRK). Mandiant utilise APT/UNC/FIN. Résultat : APT28 = Fancy Bear = Forest Blizzard = Sofacy = Sednit = Pawn Storm — c'est le même acteur. La navigation dans ce chaos utilise **Malpedia** (base de données de référence avec les mappings croisés) et **MITRE ATT&CK Groups** (profils d'acteurs avec tous les alias connus).

**Où en est-on à la fin de 2026.** Les noms n'ont pas été unifiés, mais les correspondances s'améliorent. Microsoft et CrowdStrike ont rapproché leurs listes en 2025 et annoncé plus de 80 acteurs mis en correspondance.[^crowdms] Microsoft publie une table à jour, qui rattache chacun de ses noms aux autres appellations connues.[^msnom] Ces tables restent des équivalences approximatives. Deux entreprises n'observent pas les mêmes victimes et ne tracent pas les mêmes frontières ; « connu ailleurs sous le nom de » signifie souvent « recouvre en grande partie ».

## 2.6 Fil rouge — MERIDIAN : les cadres de l'investigation

> **🔎 MERIDIAN — Épisode 2**
>
> Élise commence par structurer les artefacts de l'incident EDE dans un Diamond Model. Adversary : UNC-VOLT (inconnu). Capability : DLL sideloading, PsExec, Kerberoasting, exploitation Ivanti — tradecraft sophistiqué. Infrastructure : 3 domaines C2, 2 IP VPS, certificats Let's Encrypt. Victim : EDE, opérateur d'énergie OIV. Les trous du diamant sont clairs : l'adversaire est inconnu (c'est l'objectif 1-2 de la mission), et la victimologie est limitée à un seul cas (EDE) — il faut déterminer si d'autres opérateurs sont ciblés (objectif 3).
>
> Elle mappe les TTP observées dans l'incident sur ATT&CK Navigator : T1566.001 (Spearphishing Attachment), T1059.001 (PowerShell), T1574.001 (DLL), T1558.003 (Kerberoasting), T1003.006 (DCSync), T1021.002 (SMB/Admin Shares), T1053.005 (Scheduled Task), et T1190 (Exploit Public-Facing Application — Ivanti). Ce mapping sera comparé avec les profils d'acteurs connus pour identifier les correspondances (Ch.16-17).

[^att20]: MITRE ATT&CK, [notes de version d'octobre 2026](https://attack.mitre.org/resources/updates/updates-october-2026/) (v20) et [d'avril 2026](https://attack.mitre.org/resources/updates/updates-april-2026/) (v19).
[^t1574]: MITRE ATT&CK, [T1574.001, Hijack Execution Flow: DLL](https://attack.mitre.org/techniques/T1574/001/).
[^crowdms]: CrowdStrike, [accord avec Microsoft sur les correspondances de noms](https://www.crowdstrike.com/en-us/blog/crowdstrike-and-microsoft-unite-to-deconflict-cyber-threat-attribution/), juin 2025.
[^msnom]: Microsoft, [comment Microsoft nomme les acteurs](https://learn.microsoft.com/en-us/unified-secops/microsoft-threat-actor-naming), table de correspondance tenue à jour.

---
