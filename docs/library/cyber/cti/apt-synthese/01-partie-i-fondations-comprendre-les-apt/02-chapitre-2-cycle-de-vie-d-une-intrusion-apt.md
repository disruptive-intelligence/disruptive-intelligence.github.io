---
title: Chapitre 2 — Cycle de vie d'une intrusion APT
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - 'Partie I — Fondations : comprendre les APT'
  - index.md
---

## 2.1 Le modèle d'intrusion moderne en 7 phases

En pratique, les équipes SOC/IR/CTI utilisent un modèle plus granulaire que la Kill Chain classique de Lockheed Martin.

**Phase 1 — Reconnaissance (J-60 à J-1) :** l'attaquant collecte des informations sur la cible. OSINT (LinkedIn — identifier les employés, les technologies utilisées via les offres d'emploi, les sous-traitants), scanning (Shodan, Censys — identifier les services exposés : VPN, portails web, appliances), et social engineering préliminaire (création de faux profils, préparation de lures de phishing personnalisés). Les APT les plus sophistiqués (APT29, Volt Typhoon) peuvent passer des semaines en reconnaissance avant l'accès initial.

**Phase 2 — Accès initial (J0) :** la première compromission. Le vecteur varie selon l'acteur : phishing ciblé (APT28, APT35), exploitation de vulnérabilité sur un service exposé (Volt Typhoon — Ivanti/Fortinet, APT40 — appliances réseau), supply chain (APT29 — SolarWinds, Lazarus — 3CX), credentials volés (APT29 — password spraying Azure AD), ou social engineering avancé (Lazarus — faux recruteurs LinkedIn).

**Phase 3 — Foothold (J0-J2) :** installation d'une persistence initiale. Dépôt d'un web shell, création d'une tâche planifiée, modification du registre, ou DLL sideloading. L'objectif est de survivre à un reboot et de disposer d'un point de retour si l'accès initial est fermé.

**Phase 4 — Escalade de privilèges (J3-J5) :** obtenir des droits admin/SYSTEM/root. Credential dumping (Mimikatz ou équivalent custom), Kerberoasting, exploitation de vulnérabilités locales, ou abus de configurations AD (ACL permissives, comptes de service surprivilégiés). L'obtention d'un compte Domain Admin est le tournant de l'intrusion.

**Phase 5 — Mouvement latéral (J5-J20+) :** l'attaquant se déplace vers les systèmes de valeur — Domain Controllers, serveurs de fichiers, boîtes mail des dirigeants, systèmes OT. Les techniques dépendent de l'acteur : PsExec (Sandworm), WMI (APT41), RDP (divers), ou uniquement des LOLBins (Volt Typhoon).

**Phase 6 — Collection et staging (J20-J45+) :** identification et rassemblement des données de valeur. Les fichiers sont copiés vers un serveur de staging, compressés et chiffrés. L'attaquant sélectionne — il ne copie pas tout, il cible ce qui correspond à son mandat.

**Phase 7 — Exfiltration / Impact (J45+) :** sortir les données (via HTTPS, DNS, services cloud) ou réaliser l'action finale (déployer un wiper, manipuler un automate OT, publier des données volées). Certaines APT ne réalisent jamais cette phase — elles se pré-positionnent et attendent (Volt Typhoon).

```mermaid
flowchart TB
  A["<b>1. Observer</b><br/>personnes, prestataires, équipements exposés"] --> B["<b>2. Entrer</b><br/>message, faille, compte volé, fournisseur"]
  B --> C["<b>3. S'installer</b><br/>plusieurs moyens de revenir"]
  C --> D["<b>4. Prendre du pouvoir</b><br/>compte d'administration"]
  D --> E["<b>5. Se déplacer</b><br/>vers ce qui intéresse le commanditaire"]
  E --> F["<b>6. Choisir et rassembler</b><br/>peu de fichiers, bien choisis"]
  F --> G["<b>7. Sortir, détruire… ou attendre</b>"]
```


Les jours indiqués donnent un ordre de grandeur, et non une règle. L'attaquant revient en arrière, attend un correctif raté ou abandonne une piste. Le modèle sert surtout au défenseur : devant une alerte, il demande où elle se situe dans la chaîne, puis ce qui a dû se produire *avant*. Un vol de comptes d'administration découvert aujourd'hui suppose une entrée et une installation que personne n'a vues. C'est là qu'il faut chercher, et non uniquement sur la machine qui a sonné.

## 2.2 Dwell time

Médiane mondiale selon Mandiant M-Trends : 10 jours en 2023, 11 en 2024, **14 en 2025**. Pour les intrusions d'**espionnage**, elle monte à **122 jours**. Pour la porte dérobée chinoise BRICKSTORM, la moyenne est de 393 jours.[^mtrends26] À l'inverse, un groupe criminel aidé par des agents d'IA peut aller de l'accès à l'effet en quelques heures. Une seule médiane ne décrit donc pas la menace : il faut regarder par type d'acteur.

Les gaps de détection typiques par phase : pas de logs DNS (C2 invisible), pas d'EDR sur les serveurs (mouvement latéral invisible), pas de monitoring cloud/identity (token theft invisible), pas de DLP (exfiltration invisible).

**Ce que ces durées exigent de vous.** Beaucoup d'entreprises gardent leurs journaux trente jours. Si l'intrus est là depuis quatre mois, la preuve de son entrée a été effacée par la rotation normale, sans qu'il ait eu à y toucher. L'enquête commence alors au milieu de l'histoire. Conserver un an de journaux de connexion, de VPN et de résolution de noms coûte peu, et répond à la question que la direction posera en premier : « Depuis quand ? »

## 2.3 Fil rouge — BLACKOUT : la timeline

> **⚡ BLACKOUT — Épisode 2**
>
> Le CERT reconstitue la timeline : exploitation Ivanti à J0, DLL sideloading pour la persistence à J+3, Kerberoasting ciblant les comptes de service à J+5, mouvement latéral via PsExec à J+8, pivot vers le poste d'ingénierie OT à J+15, lecture de la documentation et copie de quelques dizaines de Mo de schémas entre J+15 et J+30, puis inactivité de J+30 à la détection J+42. L'attaquant s'est pré-positionné et a cessé toute activité visible — comme s'il attendait un signal.

[^mtrends26]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).

---
