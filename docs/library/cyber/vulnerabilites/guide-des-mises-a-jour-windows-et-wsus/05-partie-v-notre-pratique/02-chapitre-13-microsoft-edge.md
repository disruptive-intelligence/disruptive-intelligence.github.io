---
title: Chapitre 13 — Microsoft Edge
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie V — Notre pratique
  - index.md
---

> 🧱 **Les bases**
>
> - **Chromium** est le moteur open source de Google Chrome. Edge est construit dessus depuis 2020 : **une faille Chromium touche en général Chrome et Edge**.
> - Le navigateur est l'application **la plus exposée** du poste : elle traite en permanence du contenu venu d'Internet.

## 13.1 Les canaux et le rythme

| Canal | Rythme | Usage |
|---|---|---|
| **Stable** | nouvelle version majeure **toutes les 2 semaines** depuis la version 152 (27 août 2026), contre 4 auparavant ; **correctifs de sécurité dès que nécessaire** | le canal par défaut |
| **Extended Stable** | version majeure **toutes les 8 semaines**, soit une sur quatre (152, 156, 160, 164…) ; correctifs de sécurité entre-temps | organisations qui doivent tester avant de changer |
| **Beta** | la version majeure suivante, environ 2 semaines avant Stable | tester la prochaine version (pilote IT) |
| **Dev** / **Canary** | hebdomadaire / quotidien | développeurs, curiosité ; pas en production |

**Ce que change le passage à deux semaines.** Chrome a pris le même rythme, et Edge a suivi[^w13-cyc]. Pour une équipe MCS, la question du canal se repose :

| Votre situation | Canal conseillé |
|---|---|
| Applications web standard, peu d'incidents navigateur | **Stable** : petits changements fréquents, retour arrière simple |
| Applications métier fragiles, mode Internet Explorer, peu de testeurs | **Extended Stable** : une vraie campagne de test toutes les 8 semaines |
| Parc mixte | Stable sur le pilote, Extended Stable en production : le pilote a jusqu'à 6 semaines d'avance |

**Extended Stable ne dispense pas du rythme de sécurité.** Il espace les nouveautés, pas les correctifs. En décembre 2026, le canal Stable a reçu **cinq** publications en trois semaines (les 3, 10, 17, 18 et 21), et Extended Stable a été corrigé les 17 et 18[^w13-sec].

**Les dates à prévoir** (indicatives, publiées par Microsoft) : version 160 la semaine du 7 janvier 2027, prochaine Extended Stable ; version 164 la semaine du 4 mars ; version 168 celle du 29 avril[^w13-plan].

Les failles Chromium **exploitées** (0-day) sont régulières : Google publie un correctif de Chrome, Microsoft publie l'équivalent pour Edge en général dans les jours qui suivent. En novembre 2026, CVE-2026-125350, exploitée, a été corrigée le 9 dans Edge Stable et le 10 dans Extended Stable[^w13-sec]. Pour le MCS, **Edge est donc un cycle à part, beaucoup plus rapide que le Patch Tuesday**.

## 13.2 Le mécanisme de mise à jour

- Edge se met à jour par son propre composant, **Microsoft Edge Update** (`MicrosoftEdgeUpdate.exe`), avec deux services (`edgeupdate`, `edgeupdatem`) et des **tâches planifiées** qui vérifient régulièrement la disponibilité d'une nouvelle version **directement chez Microsoft**.
- Il est **aussi** publié dans **WSUS** (produit *Microsoft Edge*, classification *Updates*), et dans Intune / ConfigMgr.
- Il se pilote par les **modèles d'administration Edge Update** (ADMX à télécharger chez Microsoft, distincts des ADMX du navigateur) :

| Stratégie | Effet |
|---|---|
| *Update policy override* (par canal) / *Update policy override default* | autoriser les mises à jour automatiques, les mises à jour manuelles seulement, ou les désactiver |
| *Target version override* | figer Edge sur une version (préfixe), par exemple pendant un incident |
| *Rollback to target version* | revenir à la version cible si une version plus récente est installée |
| *Auto-update check period override* | fréquence de vérification |

Les valeurs se trouvent sous `HKLM\SOFTWARE\Policies\Microsoft\EdgeUpdate`, avec le GUID du canal Stable `{56EB18F8-B008-4CBD-B6D2-8C97FE7E9062}`.

> ⚠️ **Piège — Deux maîtres pour un seul navigateur**
>
> Si Edge Update reste libre de se mettre à jour **et** que l'équipe approuve Edge dans WSUS, c'est le plus rapide qui gagne : le navigateur se met à jour seul depuis Internet, et le groupe test ne teste rien. **Choisir un seul mécanisme maître** (WSUS ou Edge Update piloté par stratégie), le documenter, et vérifier sur le pilote que l'installation fonctionne avec les stratégies choisies.

## 13.3 La cadence bi-hebdomadaire

Un rythme de **deux passes par semaine, avec un groupe test, principalement pour les mises à jour de sécurité**, est adapté au rythme Chromium. Une organisation possible :

| Jour | Action |
|---|---|
| **Lundi** | synchronisation, approbation de la dernière version Stable sur le **groupe test Edge** |
| **Mardi-mercredi** | retours du groupe test (applications web métier, authentification unique, extensions, PDF, **mode Internet Explorer**) |
| **Jeudi** | approbation en **production** si rien n'est signalé |
| **À tout moment** | **0-day Chromium exploité** : groupe test quelques heures, production **sous 24 à 48 h** |

**Ce que le groupe test doit couvrir** : les applications web critiques (portail de tiers payant, intranet, outils RH), l'authentification (SSO, Entra ID), les extensions autorisées, l'impression depuis le navigateur, et les sites en **mode Internet Explorer** (applications anciennes déclarées dans la liste de sites d'entreprise), qui sont les plus fragiles.

**À suivre aussi** : le **runtime WebView2**, composant Edge utilisé par de nombreuses applications (nouveau Teams, nouvel Outlook, applications métier). Il se met à jour par Edge Update, **séparément du navigateur** : bloquer Edge Update pour figer Edge peut figer aussi WebView2, donc laisser Teams ou Outlook avec un moteur vulnérable. Vérifier comment il est couvert avant de couper quoi que ce soit.

**Vérifier** : `edge://version` sur un poste ; à l'échelle du parc, l'inventaire de la version d'`msedge.exe` ou le rapport WSUS du produit *Microsoft Edge*.

> 🧵 **Fil rouge — Jeudi 2 juillet 2026 (scénario fictif)**
>
> Google annonce une faille Chromium exploitée ; Microsoft publie la version Edge corrigée le lendemain. Inès l'approuve sur le groupe test Edge à 10 h, reçoit deux retours positifs du service Prestations (portail de tiers payant) et un du service RH (mode IE), puis approuve la production à 15 h. Le soir, 91 % des postes ont la nouvelle version (le navigateur se met à jour au redémarrage d'Edge). Elle découvre en vérifiant que 300 postes avaient **déjà** la version, téléchargée seule via Edge Update : la stratégie de désactivation ne s'appliquait pas à l'OU des nomades. Elle corrige la GPO : un seul maître.

> 📌 **À retenir**
>
> - Edge = cycle Chromium : version majeure toutes les 2 semaines (8 en Extended Stable), sécurité chaque semaine ou presque dans les deux cas.
> - Un seul mécanisme maître (WSUS ou Edge Update piloté), sinon le groupe test ne sert à rien.
> - 0-day Chromium exploité : production sous 24 à 48 h.

[^w13-cyc]: Microsoft, [Faster updates, enterprise-friendly schedule: the new Microsoft Edge release cycle](https://blogs.windows.com/msedgedev/2026/06/11/faster-updates-enterprise-friendly-schedule-the-new-microsoft-edge-release-cycle/), 11 juin 2026.
[^w13-sec]: Microsoft Learn, [Release notes for Microsoft Edge Security Updates](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security), consulté le 24 décembre 2026.
[^w13-plan]: Microsoft Learn, [Microsoft Edge release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule).

---
