---
title: 'Chapitre 3 — Tradecraft et TTP : comment une APT opère'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - 'Partie I — Fondations : comprendre les APT'
  - index.md
---

## 3.1 Vecteurs d'accès initial

Le **spear-phishing** reste le vecteur le plus courant en volume (APT28 — macros Word, APT35 — fausses pages de login). L'**exploitation de vulnérabilités sur les services exposés** est le vecteur n°1 en impact pour les acteurs sophistiqués : les appliances réseau edge (VPN Ivanti/Pulse Secure, firewalls Fortinet, passerelles Citrix, appliances Barracuda) sont des cibles systématiques car elles sont exposées sur Internet, rarement patchées rapidement, et donnent un accès direct au réseau interne. La **supply chain** (SolarWinds par APT29, 3CX par Lazarus, CCleaner par APT41) exploite la confiance dans un fournisseur. Les **credentials volés** (password spraying, infostealers, achat sur les marchés dark web) permettent l'accès avec des identifiants légitimes. Le **code d'appareil** (*device code*) fait autoriser l'appareil de l'attaquant sur une vraie page de connexion : le second facteur ne protège pas. **ClickFix** fait coller la commande par la victime elle-même. Le **social engineering** avancé (Lazarus — faux recruteurs LinkedIn, APT35 — faux profils académiques, Kimsuky — impersonation) cible le facteur humain. Le **watering hole** (APT32 — sites d'actualité régionaux) compromet un site fréquenté par la cible. Et les **trusted relationships** (APT10 — Cloud Hopper via MSP) abusent de la confiance dans un partenaire.

**Trois entrées qui ne laissent pas les mêmes traces.** Avec un message piégé, un poste montre quelque chose d'anormal : un document qui lance un programme. Avec une faille sur un boîtier VPN, aucun poste ne bronche, et il faut lire les journaux du boîtier lui-même. Avec un compte volé, tout paraît normal, hormis le pays, l'heure ou l'appareil. Une équipe qui ne surveille que les postes voit donc très bien le premier cas et presque rien des deux autres, qui sont précisément ceux qu'un acteur étatique préfère.

## 3.2 Persistence

Les APT installent des mécanismes de persistence pour survivre au reboot, au patch, et à la réinitialisation de mot de passe. Les techniques principales : tâches planifiées/cron (exécution régulière), services/démons malveillants, DLL sideloading (placer une DLL malveillante dans le répertoire d'un exécutable légitime), web shells (backdoor sur un serveur web), modification du registre (clés Run/RunOnce, IFEO), bootkits/firmware (persistence en dessous de l'OS — rare mais existant), comptes backdoor (comptes admin cachés), et tokens/certificats (vol ou création de tokens OAuth, certificats SAML — GoldenSAML par APT29).

Le concept clé est l'**accès redondant** : une APT mature ne dépend jamais d'un seul mécanisme. Si un web shell est détecté et supprimé, l'attaquant revient via une tâche planifiée ou un compte backdoor. C'est pourquoi le containment APT doit identifier TOUS les accès avant d'agir (Ch.27).

Le vocabulaire de l'incendie rend l'idée concrète. Éteindre la flamme visible ne suffit pas si le feu couve dans la charpente. L'intrus qui dispose de trois retours et n'en perd qu'un apprend surtout qu'il est repéré. Il peut alors se taire, changer d'outils ou détruire les preuves.

## 3.3 Living off the Land

Les APT modernes évitent de déposer des malwares détectables et utilisent les outils déjà présents sur le système. PowerShell (téléchargement, exécution en mémoire, C2), WMI (exécution distante, persistence, reconnaissance), certutil (téléchargement de fichiers), mshta/msiexec (exécution de scripts/packages), rundll32 (chargement de DLL), bitsadmin (téléchargement en arrière-plan), et net.exe/nltest (énumération AD). Volt Typhoon est l'exemple extrême : très peu d'outils propres, surtout des LOLBins — ce qui rend la détection la plus difficile.[^volt]

La conséquence pour la défense : bloquer ces outils n'est souvent pas possible (ils sont nécessaires au fonctionnement du système). Il faut monitorer leur usage anormal — PowerShell avec -EncodedCommand, certutil qui télécharge un .exe, WMI depuis un poste utilisateur vers un serveur.

Prenons un cas banal. Un administrateur ouvre PowerShell sur un serveur un mardi à 10 heures : rien à signaler. Le même programme est lancé à 2 h 40 par un compte de sauvegarde, depuis le poste de la comptabilité, avec une commande encodée. Aucun des quatre éléments n'est interdit. Leur réunion ne se produit jamais dans une journée normale. Pour la reconnaître, il faut cependant avoir décrit la journée normale. Le travail contre le *living off the land* commence donc par un inventaire paisible : qui administre quoi, depuis où, avec quels outils ?

## 3.4 Command & Control et exfiltration

Les techniques C2 par difficulté de détection croissante : HTTPS beaconing (trafic chiffré, se fond dans le trafic légitime), DNS tunneling (données encodées dans les requêtes DNS), domain fronting (masque le vrai C2 derrière un CDN ; bloqué par la plupart des grands CDN), **réseaux de relais** (ORB : routeurs et caméras compromis, l'adresse IP visible est celle d'un particulier), fast flux DNS (rotation rapide des IP), dead drops (messages sur des services légitimes — Pastebin, GitHub), et stéganographie (données cachées dans des images). L'exfiltration suit les mêmes canaux : HTTPS, DNS, email, ou services cloud (OneDrive, Google Drive, S3).

**Les relais ont vidé les listes d'adresses d'une partie de leur valeur.** L'adresse qui se connecte à votre VPN appartient à une famille de Lyon, dont le routeur a été compromis. Demain, l'attaquant en utilisera un autre. La bloquer gêne cette famille et ne gêne pas l'espion. Les agences conseillent plutôt de vérifier l'appareil et le compte, et de comparer chaque connexion aux habitudes de la personne.[^reseaux-clandestins] L'adresse garde un intérêt pour l'enquête : elle permet de relier deux victimes touchées la même semaine par le même relais.

[^volt]: CISA et partenaires, [Volt Typhoon dans les infrastructures critiques](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a), 7 février 2024.
[^reseaux-clandestins]: NCSC, CISA et partenaires, [se défendre contre les réseaux clandestins liés à la Chine](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-113a), 23 avril 2026.

---
