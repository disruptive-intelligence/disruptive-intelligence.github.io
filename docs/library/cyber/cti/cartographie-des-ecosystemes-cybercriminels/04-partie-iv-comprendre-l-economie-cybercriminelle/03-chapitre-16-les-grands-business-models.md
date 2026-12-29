---
title: Chapitre 16 — Les grands business models
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 16.1 Ransomware-as-a-Service (RaaS)

Le modèle le plus structurant de la cybercriminalité actuelle. L'opérateur développe le ransomware, maintient l'infrastructure (builder, panel C2, leak site, serveur de négociation, infrastructure de paiement crypto), recrute des affiliés, et capte une commission sur chaque rançon payée, 10 à 20 % chez les plateformes en vue. L'affilié compromet les cibles, déploie le ransomware, et gère la négociation (parfois via un service de négociation externalisé).

L'opérateur vend un **accès à une plateforme** (builder, panel, leak site, support) à des affiliés de niveau technique variable. La technicité requise est modérée pour ces derniers, puisque l'outil est fourni, et élevée pour l'opérateur, qui se rémunère par une commission sur les rançons payées.

Le modèle a deux **dépendances critiques** : une infrastructure centralisée (panel, leak site) et la réputation de la marque, car un opérateur dont les affiliés sont insatisfaits les perd. Ses **points faibles** en découlent. L'opérateur est un point de défaillance unique, la marque est vulnérable à la disruption réputationnelle (Conti Leaks), et les affiliés peuvent être retournés par les forces de l'ordre.

**La concurrence se joue sur les services.** Pour attirer les affiliés, les plateformes ajoutent des prestations : conseil juridique aux affiliés chez Qilin,[^qilin-juridique] analyse des données volées pour trouver le bon levier chez DragonForce,[^europol-rancon-2] marque blanche, appels aux salariés et aux clients de la victime.

![Histogramme par secteur critique : plaintes pour fuite de données et pour rançongiciel](../../../../assets/cartographie-des-ecosystemes-cybercriminels-ic3-secteurs-critiques.webp)

*Les secteurs critiques américains en 2025 : en bleu les plaintes pour rançongiciel, en vert les fuites de données. La santé arrive en tête, l’industrie est surtout visée par les rançongiciels. Graphique : FBI, [rapport IC3 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), page 16 (recadré).*

**Lire un chiffre de rançongiciel.** Quatre mesures, quatre réalités, à ne jamais mélanger :

| Mesure | Ce qu'elle compte | Dernière valeur | Biais |
|---|---|---|---|
| Victimes publiées | Revendications des groupes | 2 830 au T3 2026 (Check Point) | Mensonges, doublons, payeurs absents |
| Rançon payée, médiane | Dossiers d'un prestataire | 400 000 dollars au T3 2026 (Coveware) ; 139 875 (DBIR 2026) | Clientèle de l'entreprise qui mesure |
| Rançon payée, moyenne | Idem, tirée par les plus gros paiements | 1 025 278 dollars au T3 2026 (Coveware) | Un seul dossier la déplace |
| Total des rançons | Paiements reconnus sur la blockchain | 820 millions en 2025 (Chainalysis) | Révisé à la hausse pendant des mois |

La médiane d'un trimestre à l'autre bouge énormément (150 000 puis 400 000 dollars en 2026) : ne pas en tirer une tendance.

## 16.2 Initial Access Brokerage (IAB)

Le marché des portes d'entrée. Les IAB vendent des accès compromis — credentials VPN, sessions RDP, webshells, accès domain admin, tokens de session — à des affiliés qui ne veulent pas ou ne savent pas mener la phase de compromission initiale.

**Gamme de prix.** Le prix courant est bas et baisse : 439 dollars en moyenne début 2026, contre 1 427 trois ans plus tôt.[^chainalysis-rancon-3] L'éventail reste très large : quelques centaines de dollars pour un compte simple d'une PME, quelques milliers pour un VPN d'entreprise avec privilèges, des dizaines de milliers pour un accès administrateur de domaine dans une grande organisation. Les prix varient selon le pays, le secteur, le niveau d'accès, et le chiffre d'affaires estimé de la victime (les IAB font leur propre due diligence sur les cibles).

**Mode opératoire typique :** campagnes de phishing déployant des infostealers (Lumma, ACRStealer, StealC, Vidar — les quatre familles dominantes début 2026 selon AhnLab ASEC), exploitation de vulnérabilités exposées (VPN, pare-feux, RDP), ou achat de credentials sur les marchés de logs pour les enrichir en accès de niveau supérieur.

**Ce qu'une annonce d'IAB apprend.** Elle ne nomme presque jamais la victime, mais donne le pays, le secteur, l'effectif, le chiffre d'affaires, le type d'accès et l'antivirus en place. Recoupés, ces champs ne laissent parfois qu'une poignée d'entreprises possibles. Si la vôtre colle, traiter l'annonce comme une alerte : renouveler les identifiants exposés, couper les sessions ouvertes, chercher l'accès. Une annonce marquée « vendue » n'est pas un soulagement, c'est l'urgence. L'essentiel du marché se passe toutefois en privé, hors de vue.

## 16.3 Infostealers et log markets

L'économie des identifiants volés est le carburant de l'écosystème ransomware. Les infostealers sont des malwares conçus pour collecter automatiquement :

- les credentials de navigateur ;
- les cookies de session ;
- les données d'auto-remplissage ;
- les informations de carte bancaire ;
- les données de wallets crypto des machines infectées.

**Lumma Stealer (LummaC2)** a dominé le marché jusqu'à l'automne 2025. Vendu sous un modèle MaaS avec des tiers de prix allant de 250 $ (accès basique) à 20 000 $ (code source), il comptait environ 400 affiliés actifs fin 2024. L'opérateur, connu sous le pseudo « Shamel », a créé une véritable marque avec logo (un oiseau) et slogan. La saisie de 2 300 domaines en mai 2025 ne l'a freiné que quelques semaines ; c'est la divulgation de l'identité présumée de ses opérateurs qui l'a fait décrocher.[^lumma-dox-2]

**Fin 2026**, la place est disputée entre Vidar, ACRStealer et StealC, ce dernier démantelé deux fois dans l'année. Sur Mac, longtemps épargné, Atomic (AMOS) domine. La distribution passe beaucoup par **ClickFix** : une fausse page de vérification demande à l'utilisateur de coller lui-même une commande dans son terminal. Microsoft a compté 1,1 million d'appareils touchés entre février et mai 2026.[^mddr-2]

**Pourquoi un log vaut plus qu'un mot de passe.** Il contient les **cookies de session** : l'attaquant entre dans un compte déjà ouvert, sans mot de passe ni second facteur. Changer le mot de passe ne suffit donc pas, il faut **révoquer les sessions**. Et la machine infectée est souvent un ordinateur personnel, hors du champ de l'EDR de l'entreprise.

Les « logs » — les résultats de l'exfiltration — sont vendus sur des marchés spécialisés. Russian Market reste le plus connu, à côté de canaux Telegram qui vendent des abonnements à des flux de logs. Genesis Market a été saisi en avril 2023 (Operation Cookie Monster) mais des successeurs ont émergé. Le prix d'un log varie de 1 à 50 $ selon la richesse des données (un log contenant un accès VPN d'entreprise vaut plus qu'un log contenant uniquement des credentials de réseaux sociaux personnels).

**Un étage de plus : le moteur de recherche.** Des services indexent des centaines de millions de lignes fuitées et répondent à un nom, un téléphone ou une plaque d'immatriculation. En octobre 2026, la police française a interpellé trois mineurs de 17 ans soupçonnés d'administrer l'un d'eux, Stryx (730 millions de lignes revendiquées), pour recel notamment.[^stryx] Utiliser un tel service pour une enquête, même défensive, c'est financer ou alimenter un délit.

## 16.4 Phishing-as-a-Service et autres modèles

L'écosystème cybercriminel comprend de nombreux autres modèles économiques.

Le **Phishing-as-a-Service** (PhaaS) loue des pages imitant des services légitimes et un tableau de bord. Les kits actuels se placent entre la victime et le vrai site (*adversary-in-the-middle*) et volent la session une fois le second facteur validé. Tycoon2FA a représenté jusqu'à 76 % des campagnes à faux CAPTCHA vues par Microsoft, avant de retomber à 12 % en juin 2026.[^mddr-2] En octobre 2026, une action judiciaire visait trois plateformes chinoises, à l'origine de plus de 750 millions de messages depuis janvier.[^phaas-chine]

Deux services vendent de la puissance. Le **DDoS-for-hire** (ou « booter/stresser ») offre des attaques par déni de service à la demande pour quelques dizaines de dollars. Les **botnets en location** fournissent un réseau de machines compromises utilisable pour la distribution de malware, le spam ou le DDoS.

D'autres s'attaquent aux personnes. La **fraude BEC** (*Business Email Compromise*) repose sur l'ingénierie sociale pure : compromission d'un compte email d'entreprise (ou usurpation d'identité), puis envoi de faux ordres de virement. Le **SIM swapping** permet de prendre le contrôle du numéro de téléphone d'une victime pour recevoir ses codes par SMS. Les **fermes de cartes SIM** louent des numéros à la chaîne pour créer des comptes : celle démantelée en Lettonie en octobre 2025 avait servi à ouvrir 49 millions de comptes.[^iocta-5]

Les derniers visent directement l'argent. Les **drainers** vident un portefeuille crypto dès que la victime signe une autorisation piégée ; leur développeur prend un pourcentage, comme un opérateur RaaS. Le **carding**, l'utilisation frauduleuse de données de cartes bancaires, reste un marché actif mais en déclin relatif face au ransomware.

## 16.5 Fil rouge — NEXUS : le profil de l'IAB

> **🔍 NEXUS — Épisode 15**
>
> Samira approfondit le profil de ghost_access, l'IAB qui a vendu l'accès à Énergis. Sur le canal Telegram, ses 8 mois d'historique montrent 47 annonces de vente d'accès, toutes dans le secteur industriel européen (énergie, chimie, manufacture, transport). C'est un spécialiste sectoriel — pas un opportuniste qui vend tout ce qu'il trouve.
>
> La spécialisation sectorielle de ghost_access soulève une question : est-ce une stratégie commerciale (le secteur industriel paie bien et les affiliés RaaS apprécient ces cibles) ou une instruction (quelqu'un oriente ghost_access vers des cibles industrielles européennes pour des raisons non financières) ? Samira documente la question sans y répondre — les données sont insuffisantes. Mais elle note que cette spécialisation renforce légèrement H2 (instrumentalisation) sans exclure H1 (le secteur industriel est effectivement lucratif et les IAB se spécialisent souvent par secteur ou par géographie).

[^qilin-juridique]: Infosecurity Magazine, [Qilin propose un conseil juridique à ses affiliés](https://infosecurity-magazine.com/news/ransomware-qilin-offers-legal), 2025.
[^europol-rancon-2]: Europol, [comment évolue le rançongiciel](https://www.europol.europa.eu/media-press/europol-podcast/episode-25-how-ransomware-is-evolving), podcast, 2026.
[^chainalysis-rancon-3]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), février 2026, d'après Arete.
[^lumma-dox-2]: SecurityWeek, [l'activité de Lumma chute après une divulgation d'identités](https://www.securityweek.com/lumma-stealer-activity-drops-after-doxxing/), octobre 2025.
[^mddr-2]: Microsoft, [Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf).
[^stryx]: 01net, [la police fait tomber un moteur de recherche de données volées](https://www.01net.com/actualites/730-millions-donnees-volees-police-fait-tomber-reacher-moteur-recherche-pirate-3-ados.html), octobre 2026.
[^phaas-chine]: The Record, [Microsoft neutralise trois plateformes chinoises d'hameçonnage](https://therecord.media/microsoft-takes-down-3-major-chinese-phishing-platforms), octobre 2026.
[^iocta-5]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).

---
