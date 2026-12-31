---
title: 'Chapitre 15 — Vecteurs d''accès initial : cartographie et évolution'
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE IV — Vecteurs d'attaque, surfaces émergentes et tendances transversales
  - index.md
---

## 15.1 — Phishing : vecteur dominant en mutation

Le phishing reste la tromperie la plus répandue, et l'ENISA le plaçait encore en 2025 en tête des vecteurs, avec environ 60 % des cas observés.[^etl25-3] Les études fondées sur des enquêtes d'incident donnent un autre ordre : l'exploitation de failles y est passée première.[^mt-3] L'ANSSI observe que les campagnes de phishing reposent de plus en plus sur des comptes légitimes compromis, des services de création d'adresses de messagerie temporaires, ou de l'usurpation d'adresses légitimes — rendant la détection par les filtres anti-spam traditionnels plus difficile.

L'évolution principale est le passage vers le **phishing multi-canal** : combinaison d'emails, de SMS (smishing), de QR codes (quishing), et d'appels téléphoniques (vishing) dans des attaques coordonnées. Le CERT-EU anticipe pour 2026 une intensification de l'ingénierie sociale multi-canal, où les attaquants utiliseront l'IA pour orchestrer des campagnes cohérentes à travers plusieurs canaux simultanément.

Les kits **Adversary-in-the-Middle (AitM)** représentent l'innovation technique la plus significative : ils capturent les tokens de session en interceptant la communication entre la victime et le service légitime, permettant de contourner l'authentification multi-facteurs. Des kits comme **Sneaky 2FA** ciblent spécifiquement les environnements Microsoft 365 — l'environnement cloud le plus déployé dans les organisations européennes.

## 15.2 — Exploitation de vulnérabilités : le pivot vers l'infrastructure

L'exploitation de vulnérabilités logicielles est devenue le premier vecteur d'accès initial dans les deux grandes études fondées sur des incidents, à 32 % chez Mandiant[^mt-3] et environ 31 % chez Verizon.[^dbir] Microsoft note que « l'exploitation de vulnérabilités reste l'une des méthodes d'accès initial les plus fiables, scalables et silencieuses pour les acteurs de la menace ».

Le fait structurant est le **pivot vers la compromission d'infrastructure**. Les attaquants ciblent de moins en moins les postes utilisateurs (via le phishing) et de plus en plus les équipements d'infrastructure : VPN (Ivanti Connect Secure, Fortinet FortiOS), firewalls (Palo Alto PAN-OS), passerelles (Citrix), serveurs de gestion (BeyondTrust, SimpleHelp). Ce pivot est stratégique parce qu'il ne dépend pas de l'interaction utilisateur, offre un accès direct au réseau interne, et cible des équipements souvent moins supervisés que les endpoints.

L'ANSSI confirme que, en 2024, « plus de la moitié des opérations de cyberdéfense de l'ANSSI, ont eu pour origine l'exploitation de vulnérabilités sur ces équipements », en 2025, les équipements de bordure restent des cibles privilégiées.

**Le portier que personne ne surveille.** Le boîtier VPN voit passer tous les visiteurs, il connaît leurs mots de passe, et il se trouve dehors. On ne peut généralement pas y installer d'agent de sécurité. Son redémarrage coupe l'accès de tout le monde, donc sa mise à jour attend. Du point de vue de l'attaquant, il réunit toutes les qualités. Du point de vue du défenseur, trois gestes changent la situation : envoyer ses journaux ailleurs, interdire son interface d'administration depuis Internet, et prévoir une seconde machine pour pouvoir corriger la première à midi.

## 15.3 — La gestion des CVE : un défi croissant

Le nombre de CVE (Common Vulnerabilities and Exposures) publiées explose : environ 48 000 en 2025, et de l'ordre de 125 000 en 2026, parce que des outils d'IA en découvrent et en déclarent beaucoup plus. Le nombre de failles exploitées augmente lui aussi, mais bien moins vite.[^cve26] Le CSE canadien documente cette tendance avec des données montrant une augmentation continue des CVE par sévérité. Le délai d'exploitation diminue parallèlement : les attaques commencent « dans les jours suivant la divulgation » des vulnérabilités.

La priorisation devient un enjeu critique. Le catalogue KEV (Known Exploited Vulnerabilities) de la CISA, l'EUVD européen (Ch. 3.6), et le score EPSS (Exploit Prediction Scoring System) sont les outils de priorisation disponibles. La recommandation convergente de toutes les agences est claire : **patcher les vulnérabilités activement exploitées en priorité**, indépendamment de leur score CVSS théorique.

## 15.4 — Zero-day : marché et utilisation

Les vulnérabilités zero-day (inconnues au moment de l'exploitation) sont le vecteur le plus dangereux parce qu'il n'existe aucun patch disponible. Les grands programmes étatiques en exploitent : du côté russe, APT28 a utilisé la CVE-2023-23397, une faille d'Outlook ; du côté chinois, plusieurs groupes ont exploité des failles inédites d'équipements de bordure. Le marché des zero-day est un secteur où acteurs étatiques, cyber-mercenaires et cybercriminels coexistent — les États étant les principaux acheteurs via des programmes de renseignement ou des intermédiaires.

**Se défendre contre ce que l'on ne connaît pas.** On ne corrige pas une faille inconnue, mais on peut limiter ce qu'elle rapporte. Si le serveur vulnérable n'a pas le droit de se connecter à Internet, l'attaquant peine à récupérer ses outils. S'il ne contient aucun mot de passe d'administration, il n'ouvre pas la suite du réseau. S'il envoie ses journaux, on saura ce qui s'est passé. La plupart des dégâts viennent de ce qui suit la faille, et cette suite-là se ressemble d'une fois à l'autre.

## 15.5 — Living-off-the-Land (LotL)

La technique Living-off-the-Land consiste à utiliser les outils natifs du système ciblé (PowerShell, WMI, certutil, bitsadmin sous Windows ; bash, curl, python sous Linux) plutôt que de déployer des malwares personnalisés. Cette technique rend la détection beaucoup plus difficile parce que les outils utilisés sont légitimes et leur exécution est « normale » dans l'environnement.

Volt Typhoon est l'exemple emblématique d'utilisation systématique du LotL à des fins de prépositionnement. La détection des techniques LotL nécessite une analyse comportementale — identifier les séquences d'actions anormales plutôt que la présence de fichiers malveillants — ce qui requiert des capacités de monitoring avancées (EDR, SIEM avec règles comportementales, hunting proactif).

**Comment repérer un intrus qui utilise vos outils ?** Un trousseau de clés n'est pas suspect. Un trousseau utilisé à 3 heures par le comptable l'est. Regardez qui lance l'outil, depuis où, à quelle heure et juste après quoi. PowerShell ouvert par un administrateur sur un serveur : normal. PowerShell ouvert par un lecteur de PDF sur le poste de l'accueil : à examiner tout de suite. La règle ne porte pas sur l'outil, elle porte sur la relation entre la personne, l'outil et le moment.

## 15.6 — Nouveaux vecteurs émergents

Le CERT-EU anticipe pour 2026 plusieurs vecteurs émergents. **ClickFix** : fenêtres pop-up imitant des erreurs système qui guident l'utilisateur vers l'exécution d'un script malveillant copié dans le presse-papier. **QR phishing** (quishing) : QR codes malveillants dans des emails professionnels, sur des supports physiques ou dans des documents partagés. **Vishing-to-OAuth** : appels téléphoniques qui guident la victime vers une page d'authentification OAuth légitime mais avec un grant malveillant, accordant à l'attaquant un accès persistant au compte sans mot de passe ni token MFA.

**La prévision s'est réalisée.** Dans les données de Microsoft pour 2025-2026, la commande que l'on fait copier et coller à la victime représente à elle seule 13 % des accès initiaux, devant l'hameçonnage classique (11 %).[^mddr-3] Une phrase suffit pour former tout le monde : *aucun site honnête ne vous demandera jamais d'ouvrir une fenêtre système et d'y coller du texte.* Elle est plus facile à retenir qu'une liste de logos falsifiés, et elle ne vieillira pas.

[^etl25-3]: ENISA, [Threat Landscape 2025](https://www.enisa.europa.eu/publications/enisa-threat-landscape-2025), 4 875 incidents de juillet 2024 à juin 2025.
[^mt-3]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.
[^dbir]: SecurityWeek, [les chiffres du DBIR 2026](https://www.securityweek.com/verizon-dbir-2026-vulnerability-exploitation-overtakes-credential-theft-as-top-breach-vector/), mai 2026.
[^cve26]: CSO, [les divulgations de failles doublent](https://www.csoonline.com/article/4230247/ai-accelerates-n-day-attacks-as-flaw-disclosures-and-exploits-double.html), 2026, d'après le Google Threat Intelligence Group.
[^mddr-3]: Microsoft, [Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), octobre 2026.

---
