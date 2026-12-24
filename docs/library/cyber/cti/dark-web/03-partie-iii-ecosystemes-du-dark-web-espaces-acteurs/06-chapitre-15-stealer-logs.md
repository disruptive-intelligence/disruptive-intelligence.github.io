---
title: Chapitre 15 — Stealer logs
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie III — Écosystèmes du DARK WEB : espaces, acteurs et culture'
  - index.md
---

anatomie, marchés, investigation défensive

*Ce chapitre traite en profondeur l'une des principales sources d'accès initial en 2025-2026, avec l'exploitation de vulnérabilités. Les stealer logs sont une matière première de l'écosystème : ils alimentent la fraude, les prises de compte et les rançongiciels.*

## 15.1 Qu'est-ce qu'un stealer log ?

Un **stealer log** est le produit de l'exécution d'un **infostealer** (malware spécialisé dans le vol de données de sessions) sur la machine d'une victime. Contrairement à un breach de base de données (qui produit des listes de credentials en masse), un stealer log capture **l'intégralité de l'environnement de la session utilisateur** sur un poste spécifique.

Un log typique contient :

- **Credentials du navigateur** : tous les logins/mots de passe enregistrés dans Chrome, Firefox, Edge, Brave, Opera — des dizaines voire des centaines de comptes par victime.
- **Cookies de session actifs** : permettent de reprendre une session déjà ouverte, **sans mot de passe ni MFA**. C'est l'élément **le plus dangereux** du log.
- **Données d'autofill** : noms, adresses, téléphones, données de cartes bancaires stockées.
- **Wallets crypto** : coffres chiffrés des extensions (MetaMask, Phantom) ou d'Exodus, à casser hors ligne, et phrases de récupération traînant dans des notes ou des captures d'écran.
- **Données machine** : hostname, IP, OS, logiciels installés, capture d'écran au moment de l'exécution.
- **Sessions de messagerie** : tokens Discord, Telegram Desktop, WhatsApp Desktop.
- **Données Steam, Epic Games** : sessions gaming, de plus en plus ciblées.
- **Fichiers sélectifs** : certains stealers exfiltrent des fichiers selon patterns (documents avec mots-clés, certains types de fichiers).

La **puissance destructrice** d'un stealer log tient à sa granularité : ce n'est pas un seul couple login/mot de passe — c'est **une grande partie de l'identité numérique** d'un utilisateur, à un instant donné, sur un poste précis. Verizon a croisé victimes de rançongiciel et fuites d'identifiants : 27 % n'en avaient subi aucune dans l'année ; parmi les autres, la moitié en avait connu une dans les **95 jours** précédents[^dbir-3]. Une corrélation, pas une preuve.

## 15.2 Les infostealers dominants en fin 2026

Le classement bouge à chaque opération de police :

| Famille | Situation |
|---|---|
| **Vidar** (dérivé d'Arkei) | Très largement en tête début 2026, avec sa version 2 |
| **Lumma** (LummaC2) | Dominant jusqu'en mai 2025, infrastructure saisie, puis chute après la divulgation de l'identité de membres présumés à l'automne 2025 |
| **StealC** | Visé par la police en juin puis en novembre 2026, reconstruit entre les deux |
| **Atomic (AMOS)** | Premier voleur sur macOS |
| **Rhadamanthys** | Démantelé en novembre 2025 (Endgame) |
| **RedLine, META** | Démantelés en octobre 2024 (opération Magnus) |
| **Raccoon** | Opérateur condamné aux États-Unis en décembre 2024 |
| **RisePro, Phemedrone** | En recul |

Sources : parts de marché[^vidar], Lumma[^lumma-dox], StealC[^endgame-nov], macOS[^mddr].

**Mac n'est plus à l'abri** : Atomic se vend en abonnement comme les autres et vise navigateurs, trousseau et portefeuilles crypto.

**Une course avec les navigateurs.** Depuis 2024, Chrome lie le chiffrement des cookies à l'application (*App-Bound Encryption*) ; les voleurs l'ont contourné en quelques semaines, au prix de techniques plus visibles pour un EDR. L'étape suivante, **DBSC** (*Device Bound Session Credentials*), attache la session à une clé gardée par la puce de sécurité du poste : un cookie copié cesse vite de fonctionner ailleurs. À activer dès que le fournisseur d'identité et le service le proposent.

**Point d'entrée économique**. L'abonnement à un voleur coûte 100 à 200 dollars par mois, un log de 5 à 50[^socradar-prix-2].

**Vecteurs de distribution** :

- **ClickFix et ses variantes** : une fausse vérification (« prouvez que vous êtes humain ») fait **copier et exécuter une commande** par la victime. Microsoft a compté 1,1 million d'appareils touchés de février à mai 2026[^mddr]. Le Terminal de macOS est visé de la même façon.
- **Malvertising** : publicités Google/Bing malveillantes redirigeant vers des téléchargements piégés. Technique en forte croissance 2024-2025.
- **Faux sites de téléchargement logiciels crackés**. Vecteur historique dominant — particulièrement efficace sur utilisateurs cherchant cracks.
- **YouTube tutorials malveillants** : descriptions de tutoriels contenant des liens vers des malwares sous couvert d'outils légitimes.
- **Pièces jointes email** : raccourcis, fichiers HTML ou images disque, archives protégées par mot de passe.
- **Packages npm/PyPI malveillants** : supply chain logicielle.
- **Telegram groupes** : liens de téléchargement douteux.

## 15.3 Les marchés de stealer logs

**Russian Market**. Actif depuis 2019 environ, il a profité de la chute de Genesis Market (avril 2023, Operation Cookie Monster) et reste la référence du secteur. Logs vendus individuellement avec système de **recherche par domaine** — l'acheteur cherche des logs contenant des credentials pour un domaine spécifique (par exemple, un VPN d'entreprise cible). Un log s'y achète souvent une dizaine de dollars, que l'acheteur y trouve ou non un accès d'entreprise : le prix est fixé avant que sa valeur soit connue.

**Genesis Market (historique, saisi 2023)** — modèle innovant qui mérite mention. Genesis ne vendait pas seulement des credentials, mais des **bots** — navigateurs virtuels répliquant l'empreinte exacte de la victime (fingerprint navigateur, cookies, résolution d'écran, timezone, liste des plugins). Permettait d'usurper la session sans déclencher les contrôles anti-fraude basés sur fingerprint. Modèle repris par d'autres marchés.

**Canaux Telegram**. De nombreux logs distribués en bulk via canaux spécialisés, souvent **gratuitement** (« free logs ») pour attirer vers des services premium. Canaux gratuits contiennent logs anciens ou faibles valeur, mais constituent point d'entrée pour acteurs peu sophistiqués.

**2easy** : marché spécialisé apparu en 2018, aujourd'hui marginal.

**Boutiques des développeurs** : certaines familles, comme Lumma, ont eu leur propre place de marché intégrée au panneau.

## 15.4 Investigation défensive : workflow

Pour un analyste défensif surveillant l'exposition de son organisation.

**Étape 1 — Monitoring des domaines**. Configurer des alertes sur marchés de logs (plateformes commerciales type Flare, Hudson Rock, SOCRadar, Flashpoint, ou les alertes de domaine de Have I Been Pwned, qui réserve les données de logs à son offre Pro[^hibp-offres-2]) pour les domaines de l'organisation. Chaque nouveau log contenant des credentials du domaine déclenche une alerte.

**Étape 2 — Évaluation du log**. Pour chaque log détecté, évaluer la criticité :

- **Log avec credentials webmail uniquement** : préoccupant mais gérable (reset mot de passe + vérif MFA).
- **Log avec credentials VPN/Citrix + cookies de session actifs** : **urgence** — l'attaquant peut accéder au SI sans connaître le mot de passe actuel si le cookie est encore valide.
- **Log avec credentials cloud (Azure, AWS, GCP)** : critique — impact potentiellement majeur sur l'infrastructure.

**Étape 3 — Identification du poste source**. Les métadonnées du log (hostname, IP, OS, softwares installés) permettent souvent d'identifier le poste compromis. Ce poste est **potentiellement toujours infecté** par le stealer — **changer le mot de passe sans éradiquer le stealer ne fait que fournir un nouveau mot de passe à l'attaquant**. C'est l'erreur la plus fréquente et la plus dangereuse.

**Étape 4 — Remédiation**. Le poste source doit être **isolé, analysé, puis réinstallé**. Tous les credentials contenus dans le log doivent être réinitialisés — pas seulement les credentials corporate, mais aussi les comptes personnels qui pourraient servir de pivot (compte GitHub personnel avec accès à des repos de l'entreprise). **Sessions révoquées** : un nouveau mot de passe n'invalide pas toujours les jetons ouverts. Révoquer aussi clés API, jetons d'accès personnels, applications OAuth et appareils MFA ajoutés récemment.

**Étape 5 — Hunting**. Le SOC vérifie si les credentials du log ont été utilisés pour des connexions suspectes depuis la date estimée de compromission. Recherche dans logs d'authentification (VPN, AD, applications cloud) pour connexions depuis IPs inhabituelles, user agents inconnus, horaires atypiques.

## 15.5 Statistiques et géographie

Données SOCRadar 2025, à lire comme un ordre de grandeur (une même victime compte plusieurs fois) :

- Facebook : 93M+ logs
- Google : 67M+
- Roblox : 66M+
- Instagram : 34M+
- Microsoft Live : 31M+
- Amazon : 22M+
- Netflix : 22M+
- PayPal : 19M+

Géographie : Inde domine (2,7M logs), Brésil (1,9M), Indonésie (1,3M), États-Unis (1,2M). Ce classement reflète d'abord la population connectée, l'usage de logiciels piratés et les sources de l'éditeur ; il ne dit rien de la qualité de la détection.

**Implications** : plateformes gaming (Roblox, Twitch, Epic Games — utilisateurs jeunes avec hygiène credentials faible) et e-commerce/streaming (Amazon, Netflix — données de paiement stockées) sont cibles privilégiées. PayPal se distingue comme facilitateur direct de fraude.

## 15.6 Limites et faux positifs

**Expiration**. La durée d'un cookie dépend du service : quelques heures à plusieurs mois, les mots de passe peuvent avoir été changés, le poste peut avoir été réimaginé. Log ancien (6+ mois) a une probabilité d'exploitation réussie **beaucoup plus faible** qu'un log frais.

**Faux positifs**. Domaine similaire (typosquatting), employé utilisant email pro sur site grand public, log recyclé déjà traité. Filtrage humain indispensable.

**Bruit**. Un grand compte monitoring génère des dizaines d'alertes par jour — priorisation nécessaire (criticité, fraîcheur).

## 15.7 Fil rouge — DARKSTREAM : les stealer logs Vectris

> **🌐 DARKSTREAM — Épisode 9 : découverte collatérale**
>
> En parallèle de son investigation sur aero_source, Lucas vérifie l'exposition Vectris sur les marchés de logs. Recherche dans la plateforme de surveillance d'Athéna (jamais d'achat de log) : **12 logs** contenant des credentials du domaine `vectris-aerospace.eu`.
>
> Analyse des 12 logs :
>
> - 3 logs contiennent **credentials VPN (Fortinet FortiClient) avec cookies de session** — **à traiter en premier** : même périmés, ils désignent des postes infectés et des mots de passe à changer.
> - 4 logs avec credentials webmail Outlook 365.
> - 2 logs avec accès à une application SaaS RH.
> - 3 logs avec credentials divers (Jira, GitLab enterprise).
>
> Les 3 logs VPN datent de **2 à 4 mois** — compatible avec la timeline de la compromission Vectris. Les cookies sont sans doute expirés, les identifiants peut-être pas. **Hypothèse** : un infostealer a fourni l'accès, les logs ont été vendus sur Russian Market par un courtier (possiblement distinct de l'auteur de l'exfiltration finale), et aero_source est soit le même acteur, soit un acheteur final qui revend les données.
>
> Hostnames des 3 logs VPN :
>
> - VECTRIS-SALES-047 : laptop commercial.
> - VECTRIS-RD-112 : poste R&D — **celui-ci est particulièrement préoccupant**, potentiellement le vecteur de l'exfiltration initiale des 420 Go.
> - VECTRIS-IT-008 : poste IT.
>
> Lucas escalade immédiatement au RSSI Vectris. Le prestataire de réponse à incident confirme : VECTRIS-RD-112 est bien le poste central de la compromission, déjà identifié comme point d'entrée. Les deux autres sont des compromissions collatérales non identifiées jusqu'ici — actions immédiates enclenchées (isolement, forensics, reset massif).
>
> Découverte collatérale précieuse : la surveillance dark web a révélé **deux postes compromis supplémentaires** que l'investigation interne n'avait pas identifiés. Illustration concrète de la valeur défensive de la veille dark web.

[^dbir-3]: Verizon, [DBIR 2026](https://www.verizon.com/business/resources/T343/reports/2026-dbir-data-breach-investigations-report.pdf).
[^vidar]: RansomNews, [statistiques des infostealers](https://ransomnews.com/infostealer-statistics/), 2026, données Flashpoint.
[^lumma-dox]: SecurityWeek, [l'activité de Lumma chute après une divulgation d'identités](https://www.securityweek.com/lumma-stealer-activity-drops-after-doxxing/), octobre 2025.
[^endgame-nov]: Help Net Security, [Endgame, novembre 2026](https://www.helpnetsecurity.com/2026/11/12/europol-operation-endgame-malware-takedown/), 12 novembre 2026.
[^mddr]: Microsoft, [Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf).
[^socradar-prix-2]: SOCRadar, [Dark Web Price Index 2026](https://socradar.io/blog/dark-web-price-index-2026/). Prix affichés, pas prix payés.
[^hibp-offres-2]: Have I Been Pwned, [offres](https://haveibeenpwned.com/Subscription), consulté le 24 décembre 2026.

---
