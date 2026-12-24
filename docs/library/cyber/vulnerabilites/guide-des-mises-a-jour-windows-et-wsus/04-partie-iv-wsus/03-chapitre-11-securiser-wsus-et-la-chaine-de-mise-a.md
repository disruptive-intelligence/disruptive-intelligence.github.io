---
title: Chapitre 11 — Sécuriser WSUS et la chaîne de mise à jour
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie IV — WSUS
  - index.md
---

> 🧱 **Les bases**
>
> - **HTTP** transmet en clair ; **HTTPS** chiffre la communication et authentifie le serveur grâce à un **certificat**.
> - Une attaque de l'**homme du milieu** (*man-in-the-middle*) consiste à s'interposer entre un client et un serveur pour lire ou modifier ce qu'ils échangent.
> - La **chaîne d'approvisionnement** (*supply chain*) désigne tout ce par quoi un logiciel passe avant d'arriver chez vous : éditeur, serveurs de distribution, outils de déploiement.

## 11.1 Pourquoi c'est une cible

Le système de mises à jour **installe du code avec les droits SYSTEM sur toutes les machines**. Qui le contrôle contrôle le parc. C'est vrai pour WSUS, pour ConfigMgr, pour Intune, et pour les outils de mise à jour des éditeurs tiers. L'attaque contre la chaîne de mise à jour de SolarWinds Orion (2020), où une mise à jour légitime et signée contenait une porte dérobée, en est l'exemple le plus connu.

## 11.2 WSUS en HTTP : le risque réseau

En HTTP (port 8530), un attaquant présent sur le réseau peut s'interposer et proposer de faux « correctifs ». Le client n'accepte que des fichiers signés par Microsoft, mais des **outils légitimes signés par Microsoft** (comme PsExec) peuvent être détournés avec des paramètres malveillants. Ces attaques sont publiques depuis 2015 (**WSUSpect**), puis 2020 (**WSuspicious**, élévation de privilèges locale via le proxy de l'utilisateur, que Microsoft a corrigée en faisant utiliser par défaut le proxy système). En septembre 2025, TrustedSec a montré un autre usage de la même position : ne pas livrer de fausse mise à jour, mais **relayer l'authentification** de la machine vers un contrôleur de domaine[^w11-ts].

✅ **La première réponse : WSUS en HTTPS (port 8531)** avec un certificat d'une autorité de confiance interne. Elle est indispensable, mais elle ne suffit plus seule (voir plus bas).

1. Émettre un certificat serveur (PKI d'entreprise) au **nom DNS complet** utilisé par les clients.
2. Dans IIS, lier le site WSUS en **HTTPS sur 8531** avec ce certificat.
3. Exiger SSL sur les répertoires virtuels sensibles : `ApiRemoting30`, `ClientWebService`, `DSSAuthWebService`, `ServerSyncWebService`, `SimpleAuthWebService` (pas sur `Content` ni `selfupdate`).
4. Lancer `wsusutil configuressl <nom-dns-complet>`.
5. Modifier la GPO : `https://<nom-dns-complet>:8531` ; vérifier que les clients font confiance à l'autorité.
6. Faire de même entre serveurs amont et aval.

**HTTPS ne vaut que ce que vaut votre PKI : ESC17 (2026)**

En juin 2026, à la conférence Troopers, Alexander Neff et Phil Knüfer ont présenté **ESC17** : une attaque contre des clients WSUS correctement configurés en HTTPS[^w11-esc]. Le raisonnement tient en trois temps :

1. le client WSUS accepte **tout certificat valide émis par une autorité de confiance** au nom du serveur ;
2. dans beaucoup d'Active Directory, un modèle de certificat permet à un simple utilisateur de **choisir le nom** inscrit dans le certificat, avec l'usage « authentification du serveur » ;
3. l'attaquant demande donc un certificat au nom du WSUS, s'interpose sur le réseau, et le client lui fait confiance.

```mermaid
flowchart LR
    M["Modèle AD CS<br/>trop ouvert"] --> C["Certificat valide<br/>au nom du WSUS"]
    C --> I["Position<br/>intermédiaire<br/>sur le réseau"]
    I --> P["Le poste<br/>fait confiance"]
    D1["Corriger<br/>les modèles"] -. "coupe ici" .-> C
    D2["Protéger<br/>le réseau local"] -. "coupe ici" .-> I
    D3["Épingler<br/>le certificat"] -. "coupe ici" .-> P
```


La faille n'est pas dans WSUS : elle est dans les modèles de certificats. Les parades, dans l'ordre :

- **Corriger les modèles AD CS.** Aucun modèle ne doit réunir ces quatre conditions : nom fourni par le demandeur, usage « authentification du serveur », inscription ouverte à tous, pas de validation par un gestionnaire. La méthode est dans [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md).
- **Épingler le certificat du WSUS** (*certificate pinning*). On dépose le certificat dans le magasin **WindowsServerUpdateServices** des clients ; ils refusent alors tout autre certificat, même valide. La fonction existe depuis 2021 et fonctionne avec un WSUS seul, sans Configuration Manager, mais **elle n'est pas active par défaut**. Microsoft la recommande sur tous les postes[^w11-pin]. À prévoir dans la procédure de renouvellement : un certificat renouvelé sans mise à jour du magasin coupe tous les clients.
- **Réduire l'interception et le relais** : protections contre l'usurpation ARP et DNS sur le réseau local, signature LDAP et liaison de canal sur les contrôleurs de domaine.

## 11.3 Le serveur WSUS lui-même : CVE-2025-59287

**CVE-2025-59287** (CVSS 9.8) : une faille de **désérialisation de données non fiables** dans le service WSUS permettait à un attaquant **non authentifié**, capable de joindre les ports 8530/8531, d'**exécuter du code avec les droits SYSTEM** sur le serveur. Chronologie :

- **14 octobre 2025** : correctif au Patch Tuesday, **incomplet** ;
- code d'exploitation public dans les jours qui suivent ;
- **23 octobre 2025** : correctif hors calendrier pour toutes les versions de Windows Server supportées (redémarrage requis) ; exploitations observées dans les heures suivantes ;
- **24 octobre 2025** : inscription au catalogue **KEV** de la CISA[^w11-cve] ;
- **novembre 2025** : l'éditeur AhnLab décrit une intrusion qui commence par cette faille et installe la porte dérobée **ShadowPad**[^w11-sp].

Seuls les serveurs avec le **rôle WSUS activé** étaient concernés. La mesure temporaire recommandée : désactiver le rôle ou bloquer les ports entrants 8530/8531 jusqu'au correctif.

**Leçons** :

- **Patcher le serveur WSUS en priorité**, dans le groupe des serveurs critiques, pas « avec le reste ».
- **Ne jamais exposer 8530/8531 sur Internet**, et **filtrer** qui peut joindre le serveur (réseaux des clients et des serveurs aval, postes d'administration).
- **Détecter** : un processus `cmd.exe` ou `powershell.exe` lancé par `wsusservice.exe` ou par le `w3wp.exe` du pool WsusPool est un **signal fort** de compromission. Le transmettre au SOC comme règle de détection. Dans l'intrusion décrite par AhnLab, `curl.exe` et `certutil.exe` ont servi à télécharger la suite : les ajouter à la règle.

**La base SUSDB, l'autre porte d'entrée**

En août 2026, SpecterOps a montré qu'un WSUS dont la base est sur un **SQL Server distant** peut être pris par la base[^w11-so]. L'attaquant force le serveur WSUS à s'authentifier, relaie cette authentification vers SQL Server, puis crée et approuve une mise à jour directement en base. Les parades données par les auteurs :

- exiger la **protection étendue de l'authentification** (EPA) sur le SQL Server ;
- n'autoriser l'accès réseau à la base que depuis le WSUS et les postes d'administration ;
- surveiller l'exécution inhabituelle des procédures stockées de SUSDB, en particulier `spDeployUpdate` lancée par un compte qui n'est pas celui d'une machine.

Une SUSDB sur **WID**, locale au serveur, n'est pas exposée à ce scénario.

## 11.4 Les comptes et l'administration

- L'administration WSUS = **pouvoir d'installer du code sur tout le parc**. Le groupe local *WSUS Administrators* doit être restreint et revu.
- La console s'utilise depuis un **poste d'administration** dédié, pas depuis un poste bureautique.
- Dans un modèle de **tiering** Active Directory (niveaux d'administration), un serveur qui pilote des contrôleurs de domaine relève du niveau le plus sensible ; beaucoup d'organisations séparent un WSUS (ou un groupe) pour le tier 0 (renvoi : cours *Active Directory*).
- **Surveiller les approbations** : une approbation inattendue, surtout hors des créneaux habituels, doit être vérifiée.

## 11.5 La signature et la publication tierce

Les clients n'installent que des mises à jour **signées par Microsoft**, ou par un certificat **explicitement approuvé** pour la publication locale d'applications tierces (fonction utilisée par ConfigMgr et des outils comme Patch My PC). Ce certificat de publication est un **secret critique** : quiconque le possède peut publier un « correctif » accepté par tout le parc.

## 11.6 Au-delà de WSUS : les autres attaques par les mises à jour

| Attaque | Principe | Défense |
|---|---|---|
| **Fausses mises à jour de navigateur** (familles *FakeUpdates*/SocGholish, ClearFake…) | un site compromis affiche « Votre navigateur doit être mis à jour » et fait télécharger un malware | les mises à jour légitimes ne se téléchargent **jamais** depuis une page web ; sensibilisation ; filtrage |
| **Rétrogradation** (*Windows Downdate*, 2024, CVE-2024-21302 et CVE-2024-38202) | réinstaller d'anciennes versions vulnérables de composants système en détournant le processus de mise à jour | correctifs et mesures de révocation publiés par Microsoft ; VBS |
| **Pilotes vulnérables signés** (BYOVD) | charger un ancien pilote signé mais vulnérable pour désactiver les protections | liste de blocage des pilotes vulnérables, HVCI |
| **Outils de mise à jour tiers compromis** | l'infrastructure de mise à jour d'un éditeur est détournée | inventaire des agents de mise à jour, filtrage réseau, surveillance EDR |

> 💡 **Exemple — Notepad++, 2025** : pendant plusieurs mois, à partir de juin 2025, des attaquants ont détourné les mises à jour de l'éditeur de texte Notepad++. Ils n'ont pas touché au code : ils ont compromis **l'hébergeur du site**, et redirigé certaines victimes choisies vers un faux installeur. L'outil de mise à jour ne vérifiait pas assez la signature ; il a été durci depuis[^w11-npp]. Dans le parc, cela pose une question simple : **combien de logiciels se mettent à jour seuls, depuis Internet, sans que personne ne les suive ?**

## 11.7 Ce qui compte en MCS : la preuve

En MCS, la question n'est pas « WSUS tourne-t-il ? » mais :

- quel est le **délai** entre la publication d'un correctif et son installation **active** (après redémarrage) ?
- quelle est la **liste** des machines et des correctifs qui manquent, et **pourquoi** ?

C'est ce que demandent un auditeur, une RSSI, un régulateur (Ch.12).

> 🧵 **Fil rouge — Mai 2026**
>
> Inès présente au CAB un plan de durcissement : passage en HTTPS du WSUS amont et des trois réplicas (en commençant par Lille, encore en HTTP), filtrage des ports 8530/8531 aux seuls réseaux clients, règle de détection SOC sur les processus enfants de `wsusservice.exe` et `w3wp.exe`, revue du groupe *WSUS Administrators* (on y trouve encore deux comptes de prestataires partis en 2024). En juin, après la publication d'ESC17, elle ajoute deux lignes au plan : revue des modèles de certificats avec l'équipe Active Directory, et épinglage du certificat WSUS sur le groupe pilote. En août, une troisième : protection étendue sur le SQL Server qui héberge SUSDB. Thomas, côté serveurs, intègre les WSUS dans le premier anneau serveurs. Claire valide et demande une revue trimestrielle.

> 📌 **À retenir**
>
> - Le système de mises à jour est une **cible prioritaire** : il installe du code SYSTEM partout.
> - Production = **HTTPS (8531)**, ports jamais exposés sur Internet, accès filtré. HTTPS suppose des modèles de certificats sains ; l'épinglage ferme la porte restante.
> - SUSDB sur un SQL Server distant = protection étendue exigée et accès réseau restreint.
> - Le serveur WSUS se patche **en premier** (CVE-2025-59287).
> - Comptes d'administration restreints, approbations surveillées, détection des processus enfants suspects.

[^w11-ts]: TrustedSec, [WSUS Is SUS: NTLM Relay Attacks in Plain Sight](https://trustedsec.com/blog/wsus-is-sus-ntlm-relay-attacks-in-plain-sight), 12 septembre 2025.
[^w11-esc]: A. Neff et P. Knüfer, [ESC17: Using ADCS to Attack HTTPS-Enabled WSUS Clients](https://troopers.de/downloads/troopers26/TR26_ESC17_WDATRC.pdf), Troopers, juin 2026.
[^w11-pin]: Microsoft Learn, [Policy CSP Update](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-update), réglage *DoNotEnforceEnterpriseTLSCertPinningForUpdateDetection* ; [Configure a software update point to use TLS/SSL](https://learn.microsoft.com/en-us/intune/configmgr/sum/get-started/software-update-point-ssl).
[^w11-cve]: NVD, [CVE-2025-59287](https://nvd.nist.gov/vuln/detail/CVE-2025-59287) ; correctif hors calendrier : [KB5070881](https://support.microsoft.com/help/5070881).
[^w11-sp]: AhnLab ASEC, [Analysis of ShadowPad Attack Exploiting WSUS Remote Code Execution Vulnerability](https://asec.ahnlab.com/en/91166), novembre 2025.
[^w11-so]: SpecterOps, [Turning Enterprise Update Servers Into Backdoor Factories, Part 2](https://specterops.io/blog/2026/08/05/turning-enterprise-update-servers-into-backdoor-factories-part-2/), 5 août 2026, section *Detection*.
[^w11-npp]: Help Net Security, [How state-sponsored attackers hijacked Notepad++ updates](https://www.helpnetsecurity.com/2026/02/02/2025-notepad-supply-chain-compromise/), 2 février 2026 ; [The Register](https://www.theregister.com/2026/02/02/notepad_plusplus_intrusion/).

---
