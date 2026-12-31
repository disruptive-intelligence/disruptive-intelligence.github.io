---
title: Chapitre 26 — Intune, Autopatch et Azure Update Manager en pratique
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie VI — Au-delà de WSUS
  - index.md
---

> 🧱 **Les bases**
>
> - **Entra ID** est l'annuaire cloud de Microsoft. Un poste peut y être **joint**, seul ou en plus du domaine local (jonction **hybride**).
> - **Intune** gère les appareils depuis le cloud : il envoie des stratégies, comme une GPO, mais par Internet.
> - **Azure Arc** installe un agent sur un serveur local pour qu'il apparaisse et se gère dans Azure.
> - Les écrans de ces services changent plusieurs fois par an : retenir les notions, vérifier les menus.

Le chapitre précédent aide à choisir. Celui-ci montre comment les mêmes idées (anneaux, délais, échéances, preuve) se retrouvent dans les outils cloud, avec un vocabulaire différent. Une équipe qui maîtrise le cycle en J+n n'apprend pas un nouveau métier : elle change de commandes.

## 26.1 Le changement de logique

Avec WSUS, **rien ne s'installe sans approbation**. Avec Windows Update piloté par stratégie, **tout s'installe après un délai, sauf si on l'arrête**. La décision n'est plus « j'autorise », mais « je n'ai pas de raison d'interrompre ».

| Dans WSUS | Dans Intune / stratégies client |
|---|---|
| groupe d'ordinateurs | groupe Entra affecté à un **anneau** (*update ring*) |
| approuver à J+8 | **report** (*deferral*) de 7 ou 8 jours |
| échéance | échéance et période de grâce, identiques (Ch.9) |
| retirer l'approbation | **suspendre** l'anneau (35 jours au maximum) |
| approuver pour suppression | **désinstaller** depuis l'anneau |
| voie d'urgence | mise à jour **accélérée** (*expedite*) |
| *Upgrades* | stratégie de **mise à jour de fonctionnalités** |
| rapport de la console | rapports Intune / Autopatch |

Ce renversement a une conséquence sur l'organisation : la lecture des *Known issues* doit avoir lieu **avant la fin du report**, sans quoi le déploiement part tout seul. Le calendrier devient une contrainte au lieu d'un rappel.

## 26.2 Trois anneaux pour commencer

| Anneau | Report qualité | Échéance | Grâce | Contenu |
|---|---|---|---|---|
| **Pilote IT** | 0 jour | 1 jour | 1 jour | équipe informatique |
| **Pilote métier** | 7 jours | 2 jours | 2 jours | un poste par application et par modèle |
| **Production** | 14 jours | 3 jours | 2 jours | le reste |

On retrouve J, J+8 et J+15. Le report se compte à partir de la **publication** par Microsoft, l'échéance à partir de la découverte par le poste. Les plafonds sont de **30 jours** pour la qualité et de **365 jours** pour les fonctionnalités[^w26-gpo].

Dans le centre d'administration Intune, les anneaux se trouvent sous *Appareils > Mises à jour Windows*. Trois réglages méritent l'attention : laisser les **mises à jour de produits Microsoft** activées (pour .NET, entre autres), décider explicitement du sort des **pilotes**, et ne pas fixer la version par le report des fonctionnalités mais par une **stratégie de mise à jour de fonctionnalités**, plus lisible.

**Sans Intune**, les mêmes stratégies existent en GPO. Un parc peut donc adopter les anneaux par délai en gardant l'Active Directory. Il perd les rapports et le hotpatch, pas la méthode.

> ⚠️ **Piège — Affecter un poste à deux anneaux**
>
> Les groupes se recouvrent facilement : « tous les portables » et « équipe informatique », par exemple. Un poste dans deux anneaux reçoit des stratégies contradictoires, et le résultat est difficile à prévoir. Prévoir une **exclusion** systématique : l'anneau Production exclut les deux groupes pilotes.

## 26.3 Windows Autopatch

Autopatch ajoute une couche au-dessus : au lieu de configurer chaque anneau, on définit des **groupes Autopatch** et Microsoft crée les stratégies, déroule les vagues et suit les résultats. Il couvre Windows (qualité et fonctionnalités), le **hotpatch**, les pilotes et le firmware, Microsoft 365 Apps, Edge et Teams[^w26-auto].

**Ce qu'il faut** : une licence qui l'inclut (Windows Entreprise E3 ou supérieure, Éducation A3 et plus, Microsoft 365 Business Premium, F3), Entra ID, Intune, et des appareils appartenant à l'entreprise qui se connectent régulièrement[^w26-pre].

**Ce que Microsoft vise** : au moins 95 % des appareils éligibles à jour de la dernière mise à jour de qualité. C'est un objectif, pas une garantie, et il porte sur les appareils **éligibles** : ceux qui ne se connectent pas en sont exclus. La question de la couverture (Ch.24) reste donc entière.

**Le hotpatch** s'active dans une stratégie de mise à jour de qualité (*Quality updates*), avec l'option qui autorise l'application sans redémarrage. Il est actif par défaut depuis mai 2026. Un poste non éligible reçoit la cumulative classique, sans erreur. Les conditions à contrôler sur un poste :

```powershell
# VBS doit être en cours d'exécution : la valeur attendue est 2
(Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard).VirtualizationBasedSecurityStatus

# Édition et version : Entreprise ou Éducation, 24H2 (26100) au minimum
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' | Select-Object EditionID, DisplayVersion, CurrentBuild, UBR
```


## 26.4 Passer de WSUS au cloud sans rupture

La migration se fait **par type de mise à jour et par population**, jamais d'un bloc. La stratégie *Specify source service for specific classes of Windows Updates* sert exactement à cela : elle dit, pour chaque type (fonctionnalités, qualité, pilotes, autres), d'où il vient.

```mermaid
flowchart LR
    A["Tout vient<br/>de WSUS"] --> B["Pilote IT :<br/>qualité par<br/>Windows Update"]
    B --> C["Nomades"]
    C --> D["Postes fixes"]
    D --> E["WSUS : serveurs<br/>et réseaux isolés"]
```


Les étapes, dans l'ordre :

1. **Nettoyer l'inventaire** : un appareil en double dans l'annuaire le sera aussi dans Entra.
2. **Ouvrir le réseau** : accès direct des postes aux services Windows Update et Delivery Optimization, exclus de l'inspection TLS.
3. **Régler Delivery Optimization** (Ch.9), sinon chaque poste téléchargera sa cumulative depuis Internet.
4. **Joindre** les postes à Entra ID et à Intune (jonction hybride ou co-gestion pour commencer).
5. **Basculer le pilote**, retirer les anciennes GPO de mise à jour, vérifier la source effective.
6. **Comparer deux cycles** complets entre un groupe resté sur WSUS et le pilote : délais, échecs, tickets.
7. **Étendre**, puis réduire les produits et les groupes de WSUS à ce qu'il gère encore.

La vérification du point 5 est essentielle, car les **anciennes GPO** laissent des traces qui continuent d'agir. Sur le poste, la source réellement utilisée se lit ainsi :

```powershell
# Quel service est utilisé par défaut ? « Windows Update », ou « Windows Server Update Service »
(New-Object -ComObject Microsoft.Update.ServiceManager).Services |
    Select-Object Name, IsDefaultAUService, ServiceUrl

# Restes d'anciennes stratégies
Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate' -ErrorAction SilentlyContinue |
    Select-Object WUServer, SetPolicyDrivenUpdateSourceForQualityUpdates, DoNotConnectToWindowsUpdateInternetLocations
```


`DoNotConnectToWindowsUpdateInternetLocations=1`, excellent réglage avec WSUS, devient **bloquant** ici : un poste basculé qui le conserve ne reçoit plus rien.

## 26.5 Les serveurs : Azure Arc et Azure Update Manager

Intune ne gère pas les serveurs. Leur équivalent est **Azure Update Manager** (AUM), qui évalue et installe les mises à jour de machines Windows et Linux, dans Azure ou, avec **Azure Arc**, dans son propre datacenter[^w26-aum].

| Fonction | Ce qu'elle apporte |
|---|---|
| **Évaluation périodique** | état de chaque serveur toutes les 24 heures |
| **Configuration de maintenance** | fenêtre récurrente : jour, heure, durée, redémarrage ou non |
| **Portée dynamique** | la fenêtre s'applique selon des étiquettes (« vague = 3 ») ; un nouveau serveur bien étiqueté est pris en compte sans action |
| **Mise à jour à la demande** | voie d'urgence |
| **Historique et rapports** | preuve centralisée |

Point souvent ignoré : AUM **n'est pas une source**. Il pilote l'agent Windows Update du serveur, qui continue de prendre ses mises à jour là où sa configuration le dit, donc éventuellement **dans WSUS**. Les deux se combinent très bien : WSUS décide *quoi*, AUM décide *quand* et rend compte. C'est une bonne première étape pour une équipe qui programme ses fenêtres à la main.

Côté coût, le service est inclus pour les machines Azure et facturé par serveur et par mois pour les machines Arc ; consulter la page de tarification au moment du choix.

Le **hotpatch de Windows Server 2025** s'active depuis Arc, sans supplément depuis mai 2026[^w26-arc] :

1. serveur sous Server 2025 Standard ou Datacenter, démarrage UEFI avec Secure Boot (VM de génération 2), dernière cumulative de base installée ;
2. **VBS** active (valeur 2, commande ci-dessus) ; sinon, l'activer et redémarrer ;
3. agent Azure Connected Machine installé et connecté ;
4. dans le portail : *Azure Arc > Machines > le serveur > Hotpatch > Confirmer*, puis une dizaine de minutes d'attente.

Un serveur en hotpatch ne doit **plus** recevoir de cumulative classique entre deux bases, sous peine de sortir du régime. S'il reste rattaché à WSUS, adapter les approbations de son groupe.

## 26.6 Ce que le cloud ne règle pas

L'automatisation déplace le travail, elle ne le supprime pas. Restent entiers : l'**inventaire**, les applications à tester, les machines qui ne se connectent jamais, les redémarrages, les dérogations et la preuve. S'y ajoutent des sujets nouveaux : la **dépendance** à un service externe, les droits d'administration Intune (un compte compromis peut agir sur tous les postes à la fois, d'où l'exigence de MFA résistant au hameçonnage, de comptes dédiés et de l'approbation à plusieurs), et la localisation des données d'inventaire.

> 🧵 **Fil rouge — Lundi 14 décembre 2026**
>
> Les 50 premiers postes nomades sont sous Autopatch depuis le 1er décembre, hotpatch actif. Ce lundi, Microsoft publie un correctif hors calendrier **réservé aux machines en hotpatch** : certaines risquaient de ne plus démarrer. Inès vérifie : les 50 postes sont concernés, 2 ont redémarré depuis le 8, aucun n'est en panne. Elle force la mise à jour accélérée et suit le rapport jusqu'au soir. Bilan au CAB : aucun incident, mais une règle de plus, qui vaut dans le cloud comme ailleurs. L'automatisme a livré le défaut **et** la correction ; c'est la veille qui a permis de savoir lequel des deux était arrivé.

> 📌 **À retenir**
>
> - WSUS : rien sans accord. Cloud : tout après un délai, sauf interruption. Lire les *Known issues* avant la fin du report.
> - Trois anneaux 0 / 7 / 14 jours reproduisent J, J+8, J+15.
> - Migrer par type et par population ; retirer les anciennes GPO, vérifier la source effective.
> - Azure Update Manager pilote le moment, pas la source : il se combine avec WSUS.
> - Hotpatch : VBS active, dernière base installée, pas de cumulative classique entre deux bases.

[^w26-gpo]: Microsoft Learn, [Use Group Policy to configure Windows Update client policies](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wufb-group-policy).
[^w26-auto]: Microsoft Learn, [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview)
[^w26-pre]: Microsoft Learn, [Windows Autopatch prerequisites](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/prepare/windows-autopatch-prerequisites).
[^w26-aum]: Microsoft Learn, [About Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/overview).
[^w26-arc]: Microsoft Learn, [Enable Hotpatch for Azure Arc-enabled servers](https://learn.microsoft.com/en-us/windows-server/get-started/enable-hotpatch-azure-arc-enabled-servers).

---
