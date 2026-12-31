---
title: Chapitre 6 — Le calendrier Microsoft
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie II — Comprendre les mises à jour
  - index.md
---

> 🧱 **Les bases**
>
> - **Redmond** (État de Washington) est le siège de Microsoft. L'heure de référence est celle du Pacifique (PT), en général **9 heures de moins qu'à Paris**.
> - Un **calendrier prévisible** permet aux équipes de planifier tests, fenêtres de maintenance et effectifs.

## 6.1 Les rendez-vous

| Moment | Événement | En entreprise |
|---|---|---|
| **2e mardi du mois**, 10 h à Redmond = **~19 h à Paris** | **Patch Tuesday** (« B release ») : cumulatives Windows, .NET, Office, serveurs… | **le** déploiement mensuel |
| le lendemain | ***Exploit Wednesday*** : analyse des correctifs (*patch diffing*), apparition d'exploits pour les failles corrigées | ne pas traîner sur les failles critiques |
| 4e semaine | **préversion non sécurité** (*optional non-security preview*, anciennement « D release ») : contenu non sécurité de la B suivante | tester sur quelques machines, **jamais en production** |
| n'importe quand | **hors calendrier** (*out-of-band*, OOB) : faille exploitée, régression grave | procédure accélérée |
| chaque semaine ou presque | **Edge** (correctifs Chromium) | cycle Edge (Ch.22) |
| plusieurs fois par jour | définitions **Defender** | automatique |
| septembre-octobre | nouvelle **version annuelle** de Windows 11 | projet annuel |

**Le Patch Tuesday (B).** Le 2e mardi du mois, vers 19 h à Paris. Une exception certaines années : **18 h en mars**, quand les États-Unis sont déjà passés à l'heure d'été (2e dimanche de mars) et pas l'Europe. C'était le cas le 10 mars 2026 ; ce ne sera pas le cas le 9 mars 2027, qui tombe avant le changement d'heure américain. En pratique, une équipe française **découvre les correctifs le mardi soir et travaille dessus le mercredi**. Le **CERT-FR** ne relaie plus tout le Patch Tuesday : depuis le 17 décembre 2026, il publie un avis seulement pour les failles à risque significatif.[^certfr-tri] La liste complète se lit dans le Security Update Guide de Microsoft.

[^certfr-tri]: CERT-FR, [Évolution des publications vulnérabilités du CERT-FR](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-053/), CERTFR-2026-ACT-053, 17 décembre 2026.

**La préversion (D).** En juillet 2026, Microsoft a clarifié son vocabulaire : les anciennes « C » et « D releases » s'appellent désormais *optional non-security preview updates*. Elles sortent généralement la **4e semaine** (en novembre 2026, dès le 19), **jamais en décembre**, sont cumulatives, ne contiennent **aucun correctif de sécurité nouveau**, et préfigurent la B du mois suivant. Leur intérêt pour l'entreprise : **un mois d'avance** pour détecter une régression sur un petit groupe IT. Sur les machines gérées, elles ne s'installent que si la politique le permet ; dans WSUS, elles n'arrivent que si on les synchronise et approuve.

**Le hors calendrier (OOB).** Publié quand on ne peut pas attendre : faille exploitée activement, ou régression grave introduite par la B. Certains OOB ne sont publiés que dans le **catalogue Microsoft Update** (à importer manuellement dans WSUS), d'autres aussi sur Windows Update et WSUS. **Lire la page KB pour savoir par où il passe.**

> 💡 **Exemple — Des OOB réels**
>
> - 23 octobre 2025 : OOB pour CVE-2025-59287 (WSUS), sur toutes les versions de Windows Server supportées.
> - Janvier 2026 : deux OOB en une semaine (17 et 24 janvier), dont un pour des problèmes de connexion RDP introduits par la B de janvier.
> - Fin mars 2026 : la préversion de mars a été **remplacée** par un OOB (KB5086672) pour Windows 11 24H2 et 25H2.

**Le hors calendrier n'est plus une exception.** En 2026, Microsoft a publié **neuf** cumulatives hors calendrier pour Windows 11 25H2 et **sept** pour Windows Server 2025[^w6-rel]. Un mois sur deux, en moyenne, il a donc fallu décider d'une publication imprévue. Une procédure OOB se prépare comme un cycle normal, avec un responsable, un pilote et un délai.

> 💡 **Étude de cas — Décembre 2026 : trois publications en quatre jours, puis une quatrième**
>
> | Date | Publication (25H2) | Pourquoi |
> |---|---|---|
> | mardi 8 | KB5135566, build 26200.10248 | Patch Tuesday : plus de 1 300 CVE, dont deux exploitées (Exchange Server et Azure API Management) |
> | jeudi 10 | KB5143579, build 26200.10251 | **sécurité** : CVE-2026-105519, contournement de restrictions d'accès dans IIS, sans authentification |
> | vendredi 11 | KB5143899, build 26200.10253 | **régression** : appels mains libres Bluetooth cassés par la publication du 8 |
> | lundi 14 | KB5144098, hotpatch seulement | **régression** : des machines en hotpatch risquaient de ne plus démarrer (0xC0000428) |
>
> **Ce qu'on en tire :**
>
> - **Un OOB est cumulatif** : installer celui du 11 suffit. Un cycle en J+8 a donc pris directement la bonne version ; ceux qui avaient tout déployé le 9 ont recommencé.
> - **Chaque OOB se qualifie à part.** Celui du 10 est urgent pour un serveur web exposé, et **WSUS tourne sur IIS** : ses serveurs sont concernés (KB5143580 pour Server 2025). Il ne l'est pas pour un poste sans IIS.
> - **Tous les OOB ne concernent pas tout le monde.** Les serveurs n'ont pas eu celui du 11, faute de problème Bluetooth à corriger.
> - **Le compte des CVE ne dit rien de l'urgence.** 1 300 CVE le même jour, deux exploitées, et aucune des deux dans Windows.
> - **L'urgence peut arriver après la publication.** Le 9 décembre, Microsoft signale l'exploitation d'une faille de .NET Framework corrigée la veille (CVE-2026-142748) ; le 16, celle d'une faille de HTTP.sys (CVE-2026-145705). Les correctifs n'ont pas bougé, leur priorité si. Le déroulé complet de ce mois est repris au Ch.27.

*Sources de l'étude de cas : historique des versions, pages KB et presse spécialisée[^w6-rel][^w6-579][^w6-899][^w6-098][^w6-pt].*

## 6.2 Le calendrier 2026-2027

| Mois | Patch Tuesday | Particularité hotpatch |
|---|---|---|
| décembre 2026 | mardi 8 (passé) | hotpatch ; pas de préversion en fin de mois |
| **janvier 2027** | **mardi 12** | base (redémarrage) ; **dernier correctif gratuit de Server 2016** |
| février 2027 | mardi 9 | hotpatch |
| mars 2027 | mardi 9 | hotpatch ; suivant à J+35 |
| avril 2027 | mardi 13 | base (redémarrage) |
| mai 2027 | mardi 11 | hotpatch |
| juin 2027 | mardi 8 | hotpatch ; suivant à J+35 |
| juillet 2027 | mardi 13 | base ; J+1 = 14 juillet, férié |
| août 2027 | mardi 10 | hotpatch ; suivant à J+35 |
| septembre 2027 | mardi 14 | hotpatch |
| octobre 2027 | mardi 12 | base ; fin de 24H2 Entreprise, de 25H2 Pro et de l'ESU année 2 de Windows 10 |
| novembre 2027 | mardi 9 | hotpatch ; suivant à J+35 |
| décembre 2027 | mardi 14 | hotpatch |

Les bases hotpatch sont celles du calendrier **prévu** ; une base imprévue peut s'ajouter.

## 6.3 Le piège du « Nième mercredi »

Beaucoup d'équipes expriment leur cycle en « 2e mercredi », « 3e mercredi »… C'est **faux une partie de l'année** : quand un mois commence un mercredi, le 2e mercredi tombe **avant** le Patch Tuesday.

> 💡 **Exemple — Avril et juillet 2026**
>
> - **Avril 2026** : le 1er avril est un mercredi. 2e mercredi = **8 avril** ; Patch Tuesday = **14 avril**. Un cycle « on récupère les mises à jour le 2e mercredi » récupère… celles de mars.
> - **Juillet 2026** : même situation (1er juillet = mercredi ; 2e mercredi = 8 juillet ; Patch Tuesday = 14 juillet).
> - **En 2027** : le piège revient en **septembre** et en **décembre**, dont le 1er est un mercredi.

✅ **Bonne pratique** — Exprimer tout le cycle en **J+n**, où **J = le Patch Tuesday** : J+1 (le mercredi qui suit), J+8, J+15, J+22. Attention aussi : selon les mois, le Patch Tuesday suivant tombe à J+28 ou à **J+35**. Le cycle complet est détaillé au Ch.20.

## 6.4 Ce que le calendrier implique pour l'équipe

- **Mardi soir** : synchronisation WSUS (planifiée après 19 h 30), première lecture des notes et des avis.
- **Mercredi (J+1)** : qualification (Ch.7), approbation sur le groupe pilote.
- **Les jours suivants** : surveillance des retours (régressions signalées par la communauté, *known issues* de Microsoft).
- **Quatrième semaine** : préversion sur un petit groupe IT, nettoyage WSUS, préparation du mois suivant.
- **À tout moment** : capacité à traiter un OOB en quelques heures.

> 🧵 **Fil rouge — Avril 2026**
>
> En reprenant les procédures, Inès remarque que la consigne écrite dit « 2e mercredi du mois : approbation des applicatifs en pilote ». Elle vérifie le calendrier d'avril : le 2e mercredi est le 8, le Patch Tuesday le 14. Karim se souvient qu'en octobre 2025 (le 1er octobre était aussi un mercredi), l'équipe avait approuvé le pilote… avec les mises à jour du mois précédent, sans s'en rendre compte. La procédure est réécrite en J+n et validée au CAB.

> 📌 **À retenir**
>
> - Patch Tuesday = 2e mardi, ~19 h à Paris. Préversion non sécurité = 4e semaine, sauf décembre. OOB = n'importe quand, et neuf fois en 2026 pour Windows 11 25H2.
> - Raisonner en **J+n après le Patch Tuesday**, jamais en « Nième mercredi ».
> - Sur le hotpatch : bases en janvier, avril, juillet, octobre, plus des bases imprévues.

[^w6-rel]: Microsoft Learn, [Windows 11 release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information), consulté le 24 décembre 2026. Pour les serveurs : [Windows Server release information](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info). Décompte fait sur ces deux historiques.
[^w6-579]: Microsoft, [KB5143579](https://support.microsoft.com/help/5143579) et, pour Server 2025, [KB5143580](https://support.microsoft.com/help/5143580).
[^w6-899]: Microsoft, [KB5143899](https://support.microsoft.com/help/5143899).
[^w6-098]: Microsoft, [KB5144098](https://support.microsoft.com/help/5144098).
[^w6-pt]: Petri, [Microsoft's December 2026 Patch Tuesday](https://petri.com/microsoft-december-2026-patch-tuesday-updates/) ; [Thurrott](https://www.thurrott.com/windows/344669/microsoft-releases-december-2026-patch-tuesday-updates). Le total varie selon qu'on compte ou non les composants tiers : 1 329 ou 1 541.

---
