---
title: Chapitre 7 — Identifier et qualifier un correctif, faire sa veille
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
> - **Qualifier** un correctif, c'est décider **quelle urgence** il mérite chez *nous* : pas sa gravité dans l'absolu, mais le risque réel pour *notre* parc.
> - La **veille** consiste à surveiller régulièrement des sources fiables pour apprendre au plus tôt ce qui change : nouvelles failles, régressions, fins de support.

## 7.1 Les identifiants

| Terme | Exemple | Ce que c'est |
|---|---|---|
| **KB** (*Knowledge Base*) | KB5043080 | Numéro de l'**article de support** Microsoft qui décrit un paquet de mise à jour. Par extension : la mise à jour elle-même (« la KB du mois »). La même KB peut exister pour plusieurs architectures (x64, ARM64) |
| **CVE** (*Common Vulnerabilities and Exposures*) | CVE-2025-59287 | Identifiant **universel** d'une vulnérabilité. Une cumulative corrige des dizaines de CVE ; une CVE peut être corrigée par plusieurs KB (une par produit/version) |
| **CVSS** | 9.8 | Note de gravité **technique** (0 à 10) d'une CVE, calculée selon un standard public (versions 3.1 et 4.0, qui ne se comparent pas entre elles) |
| **Gravité MSRC** | Critique, Important, Modéré, Faible | Note de Microsoft ; visible dans WSUS (*MsrcSeverity*) |
| **Exploited / Publicly disclosed** | *Yes* | La faille est-elle déjà **exploitée**, ou ses détails **publics** ? **Le critère n°1 pour accélérer** |
| **Exploitability Index** | *Exploitation More Likely* | Estimation Microsoft de la probabilité d'exploitation prochaine |
| **Security Update Guide** | msrc.microsoft.com/update-guide | Base officielle : CVE ↔ produits ↔ KB |
| **Release notes** du mois | « November 2026 Security Updates » | Récapitulatif du Patch Tuesday |
| **KEV** (CISA) | *Known Exploited Vulnerabilities* | Catalogue américain des failles **exploitées** : référence mondiale pour prioriser |
| **EPSS** | 0,94 | Score statistique (FIRST) de probabilité d'exploitation dans les 30 jours : un **signal**, pas un verdict |
| **EUVD** (ENISA) | EUVD-2026-xxxxx | Base européenne des vulnérabilités, qui relie son identifiant à la CVE et signale les failles exploitées |
| **Avis CERT-FR** | CERTFR-2026-AVI-xxxx | Avis français réservé, depuis décembre 2026, aux failles à **risque significatif** (exploitation, impact, utilisation en France) : pas d'avis ne veut pas dire pas de correctif. Les **alertes** signalent les dangers immédiats |
| **Bulletin MSxx-yyy** | MS17-010 | **Ancien** format Microsoft, abandonné en 2017 au profit du Security Update Guide. On le croise encore dans les scanners et les vieilles documentations |

**Trois changements de 2026 qui touchent ces repères**

- **Le NIST ne note plus toutes les CVE.** Depuis le 15 avril 2026, sa base (NVD) n'enrichit en priorité que certaines failles : exploitées, logiciels de l'administration américaine, logiciels critiques[^w7-nvd]. Une CVE sans note n'est donc pas une CVE sans gravité. Pour les produits Microsoft, la note de Microsoft reste disponible.
- **EPSS est passé en version 5** en mai 2026[^w7-epss]. Les scores ne se comparent pas à ceux de la version 4 : un seuil fixé avant est à recalibrer.
- **Le volume explose.** Le Patch Tuesday de décembre 2026 dépasse 1 300 CVE à lui seul[^w7-pt]. Les lire une par une n'est plus possible : on filtre d'abord par *Exploited*, par KEV et par présence dans le parc.

**Dans WSUS**, une mise à jour est identifiée par un **UpdateID** (GUID) et un **numéro de révision** : Microsoft peut republier une mise à jour (métadonnées corrigées, règle d'applicabilité modifiée) **sans changer de KB**. Les anciennes révisions sont supprimées par l'assistant de nettoyage (Ch.16).

## 7.2 Lire une page KB

Une page KB se lit **avant chaque déploiement**, pas après l'incident.

| Section | Ce qu'on y cherche |
|---|---|
| *Summary* / *Highlights* | ce qui est corrigé, les nouveautés éventuelles |
| *Improvements* | les changements non sécurité (souvent repris de la préversion) |
| **Known issues** | **les problèmes connus** : à lire systématiquement, avec les contournements proposés |
| *How to get this update* | par où elle passe (Windows Update, WSUS, catalogue), **prérequis** (SSU, checkpoint) |
| *File information* | liste des fichiers et versions (utile pour vérifier une installation) |

Compléments indispensables : **Windows release health** (problèmes connus par version, état des déploiements, fins de support) et, pour un administrateur Microsoft 365, le **Message Center** (annonces de changements).

## 7.3 Remplacement, expiration, KIR

- **Remplacée** (*superseded*) : une mise à jour plus récente fait la même chose et plus. Dans WSUS, on la **refuse** quand plus aucune machine n'en a besoin (Ch.16).
- **Expirée** : retirée par Microsoft (défaut grave). À refuser.
- **KIR** (*Known Issue Rollback*) : quand un changement **non sécurité** d'une cumulative pose problème, Microsoft le désactive à distance sur les machines non gérées. Sur un parc géré par WSUS, Microsoft publie un **fichier .msi** qui installe un modèle de GPO ; on applique cette GPO aux machines concernées, puis on redémarre. Le correctif de sécurité, lui, reste installé[^w7-kir]. **C'est une mesure temporaire** : une cumulative ultérieure corrige le problème, et la GPO doit alors être retirée. La noter comme une dérogation, avec une date de revue.

![Schéma : Microsoft désactive un correctif dans le nuage, les postes reçoivent la configuration](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-kir-grand-public.webp)

*KIR sur un poste non géré : Microsoft change la configuration, le poste la reçoit seul par Windows Update. Image : Microsoft, documentation [Known Issue Rollback](https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/known-issue-rollback), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

![Schéma : l’administrateur télécharge un modèle de stratégie et le déploie aux postes du domaine](../../../../assets/guide-des-mises-a-jour-windows-et-wsus-kir-entreprise.webp)

*KIR sur un parc géré : rien n’arrive tout seul. L’administrateur télécharge le modèle, crée la GPO et la cible. Image : Microsoft, documentation [Known Issue Rollback](https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/known-issue-rollback), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

## 7.4 La grille de qualification

La gravité Microsoft ou le CVSS ne suffisent pas. Une faille « critique » dans un composant absent du parc ne vaut rien ; une faille « importante » exploitée, sur des postes exposés, vaut une urgence. On croise **quatre questions** :

1. **Est-elle exploitée ?** (*Exploited: Yes*, présence au KEV, alerte CERT-FR)
2. **Sommes-nous concernés ?** (produit, version, rôle ou fonction activée : WSUS, RDP, Hyper-V, spouleur…)
3. **Sommes-nous exposés ?** (accessible depuis Internet ? depuis les postes utilisateurs ? seulement en local ?)
4. **Quelle est la criticité métier** des machines touchées ? (contrôleurs de domaine, serveurs exposés, postes de la direction…)

| Priorité | Critère typique | Délai cible indicatif | Circuit |
|---|---|---|---|
| **P0 — Urgence** | exploitée (ou PoC public) **et** concerne un actif exposé ou critique | **24 à 72 h** | voie d'urgence (Ch.20) |
| **P1 — Accélérée** | exploitée sur un composant présent mais peu exposé, ou critique non exploitée sur un actif exposé | **7 jours** | pilote raccourci |
| **P2 — Standard** | le reste du Patch Tuesday | **cycle mensuel** (≈ 15 jours) | cycle normal |
| **P3 — Différée** | non applicable de fait, ou risque de régression avéré avec mesure compensatoire | dérogation datée | CAB + RSSI |

Les délais sont **indicatifs** : chaque organisation les fixe dans sa politique de mise à jour, validée par la RSSI. Le guide d'hygiène de l'ANSSI demande de définir et d'appliquer une telle politique ; certains référentiels ou contrats imposent des délais précis.

**Un point de comparaison récent.** La directive BOD 26-04 de la CISA (juin 2026) fixe aux agences américaines des délais selon le risque, et non plus selon la seule présence au KEV[^w7-bod]. Elle ne s'impose pas en France, mais sa logique est la même que celle de cette grille : exposition, exploitation, facilité d'automatisation, impact. Sa grille est commentée dans [Maintien en condition de sécurité (MCS)](../../maintien-en-condition-de-securite-mcs/index.md).

> ⚠️ **Pièges de qualification**
>
> - Un **CVSS 9.8 n'est pas une urgence** si le composant est absent ; un **CVSS 7.8 exploité** (élévation de privilèges locale) peut l'être, car c'est l'étape qui suit souvent un hameçonnage.
> - Un **scanner de vulnérabilités** qui signale une KB manquante peut se tromper : KB remplacée (la cumulative suivante est installée), redémarrage en attente, détection par version de fichier mal mise à jour. Un scanner est un **signal**, à confirmer par l'UBR (Annexe D).
> - Le score **EPSS** est statistique : il aide à trier, il ne remplace pas la question « sommes-nous exposés ? ».

## 7.5 La veille

| Catégorie | Source | Ce qu'on y trouve |
|---|---|---|
| Microsoft officiel | **Security Update Guide** (MSRC) | toutes les CVE, KB, gravités, mentions *Exploited* |
| | **Windows release health** | problèmes connus, fins de support, état des versions |
| | **Windows IT Pro Blog** (Tech Community) | annonces de changements (hotpatch, WSUS, calendrier) |
| | **Message Center** (centre d'administration Microsoft 365) | changements planifiés, rappels de fin de service |
| | Notes de version **Microsoft Edge** | versions Stable et correctifs de sécurité |
| Institutionnel | **CERT-FR** (avis, alertes) | failles à traiter d'abord, état de l'exploitation, contournements ; ne couvre pas tous les correctifs |
| | **CISA KEV** | failles exploitées, avec flux RSS et fichier JSON |
| Communauté | mégafil *Patch Tuesday* de r/sysadmin, liste **patchmanagement.org** | **retours de terrain** sur les régressions, dans les heures qui suivent |
| | Analyses mensuelles ZDI, Tenable, Rapid7, Qualys | lecture commentée et priorisée du Patch Tuesday |
| | BleepingComputer, Born's Tech and Windows World | actualité des régressions et des OOB |

✅ **Organiser sa veille**

- **Un agrégateur RSS** (ou un canal Teams/Slack alimenté par flux) avec les sources ci-dessus, plutôt que des visites au hasard.
- **Une routine** : mardi soir lecture rapide (gravités, *Exploited*) ; mercredi matin qualification ; lecture quotidienne des retours communautaires pendant la semaine pilote.
- **Une fiche de veille mensuelle** (modèle en Annexe C) : CVE exploitées, KB par produit, *known issues*, décision, date. C'est aussi une **preuve** en audit.
- **Automatiser** ce qui peut l'être : l'API du Security Update Guide (formats CVRF et CSAF, lisibles par un script) permet de récupérer chaque mois la liste des CVE et KB par produit. Le KEV se télécharge aussi en JSON : croiser les deux donne en une minute la liste courte à lire vraiment (script au §7.7).

> ⚠️ **Fiabilité** — Une régression signalée sur Reddit le mercredi matin peut être un cas isolé (pilote tiers, configuration exotique). Avant de suspendre un déploiement, chercher **la confirmation** : plusieurs témoignages indépendants, entrée dans les *known issues* Microsoft, reproduction sur votre groupe pilote.

## 7.6 Lire une fiche du Security Update Guide

Quand le filtre a laissé cinq failles sur mille, il faut les lire vraiment. Chaque CVE a sa fiche sur le *Security Update Guide*. Elle est dense, mais on y cherche toujours les mêmes choses, dans le même ordre.

| Ordre | Zone de la fiche | Question à laquelle elle répond |
|---|---|---|
| 1 | *Exploitability* : *Exploited*, *Publicly disclosed* | est-ce déjà utilisé, ou connu ? |
| 2 | *Security Updates* : produits et KB | sommes-nous concernés, et par quel correctif ? |
| 3 | *CVSS* : note et vecteur | comment attaque-t-on, et avec quels droits ? |
| 4 | *FAQ* | des conditions limitent-elles l'attaque ? Faut-il une action **après** l'installation ? |
| 5 | *Mitigations*, *Workarounds* | que faire si l'on ne peut pas installer tout de suite ? |
| 6 | *Revisions* | l'avis a-t-il changé depuis ma dernière lecture ? |

La ligne 4 est la plus oubliée. Certains correctifs ne protègent qu'après une **étape manuelle** (clé de registre, changement de configuration) ; installés sans elle, ils laissent la faille ouverte alors que le rapport est vert.

**Le vecteur CVSS** résume l'attaque en quelques lettres. Il en dit plus que la note. Prenons celui de la faille .NET Framework de décembre 2026, CVE-2026-142748, notée 9,8 : `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.

| Élément | Sens | Valeurs à repérer |
|---|---|---|
| **AV** (*Attack Vector*) | d'où attaque-t-on ? | **N** réseau, A réseau voisin, L local, P accès physique |
| **AC** (*Attack Complexity*) | est-ce difficile ? | **L** facile, H conditions particulières |
| **PR** (*Privileges Required*) | faut-il déjà un compte ? | **N** aucun, L utilisateur, H administrateur |
| **UI** (*User Interaction*) | une victime doit-elle agir ? | **N** non, R oui (ouvrir, cliquer) |
| **S** (*Scope*) | l'attaque sort-elle du composant ? | U non, **C** oui |
| **C / I / A** | confidentialité, intégrité, disponibilité | **H** fort, L faible, N nul |

`AV:N/PR:N/UI:N` se lit « depuis le réseau, sans compte, sans que personne ne clique ». C'est la combinaison qui permet une attaque automatisée, donc celle qui inquiète le plus. À l'inverse, `AV:L/PR:L` décrit une élévation de privilèges : l'attaquant est déjà sur la machine. Moins bien notée, elle est pourtant présente dans presque toutes les intrusions.

> 💡 **Exemple — Un avis qui change après sa publication**
>
> Le mardi 8 décembre 2026, CVE-2026-142748 est publiée comme **non exploitée**, avec une exploitation jugée probable. Le lendemain, une révision annonce des attaques observées, et la CISA l'inscrit au KEV. Le 16, même chose pour CVE-2026-145705, une faille de HTTP.sys publiée le 8 avec l'indice « exploitation peu probable »[^w7-rev]. Dans les deux cas, le correctif était disponible depuis le premier jour, et **c'est le classement qui était à revoir**. Relire les révisions fait partie de la veille, au même titre que les nouveautés.

## 7.7 Obtenir la liste courte par un script

Le *Security Update Guide* se consulte aussi par une interface de programmation, sans compte ni clé. En la croisant avec le KEV, on obtient en une minute la liste à lire d'abord. Ce script fonctionne sous Windows PowerShell 5.1 ; il ne fait que lire deux sources publiques.

```powershell
$mois = '2026-Dec'                     # année et mois en anglais : Jan, Feb, Mar…
$doc  = Invoke-RestMethod "https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/$mois" -Headers @{ Accept = 'application/json' }
$kev  = (Invoke-RestMethod 'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json').vulnerabilities.cveID

$liste = foreach ($v in $doc.Vulnerability) {
    $etat      = ($v.Threats | Where-Object Type -eq 1).Description.Value -join ' '
    $exploitee = $etat -match 'Exploited:Yes'
    if ($exploitee -or $v.CVE -in $kev) {
        [pscustomobject]@{
            CVE       = $v.CVE
            Titre     = $v.Title.Value
            Exploitee = $exploitee
            KEV       = $v.CVE -in $kev
            Revision  = ($v.RevisionHistory.Date | Sort-Object | Select-Object -Last 1)
        }
    }
}
"$($doc.Vulnerability.Count) CVE dans le document, $(@($liste).Count) à lire d'abord"
$liste | Sort-Object Revision -Descending | Format-Table -AutoSize -Wrap
```


Le résultat du 31 décembre 2026, pour le mois de décembre :

| CVE | Produit | *Exploited* | KEV depuis le |
|---|---|---|---|
| CVE-2026-139934 | Azure API Management (service cloud) | oui | 4 décembre |
| CVE-2026-145693 | Exchange Server | oui | 7 décembre |
| CVE-2026-142748 | .NET Framework | oui | 9 décembre |
| CVE-2026-105519 | IIS | oui | 10 décembre |
| CVE-2026-145705 | HTTP.sys | non dans ce champ, mais oui dans la révision du 16 | 16 décembre |

Cinq lignes au lieu de **4 947** : le document mensuel contient aussi les composants tiers et tout ce qui a été publié en dehors du Patch Tuesday. La dernière ligne montre pourquoi il faut **deux sources** : Microsoft y a reconnu l'exploitation dans le texte d'une révision, sans modifier le champ que lisent les scripts. Sans le KEV, elle aurait été manquée.

> 🧵 **Fil rouge — Mercredi 10 juin 2026 (scénario fictif bâti sur un cas réel)**
>
> Le Patch Tuesday de juin corrige une faille divulguée publiquement hors du processus coordonné : Microsoft la livre exceptionnellement en « base » pour les appareils en hotpatch. Inès remplit la grille : faille d'élévation de privilèges, *Publicly disclosed: Yes*, présente sur tous les postes Windows 11, exploitable après une simple infection par hameçonnage. Elle propose un **P1** : pilote de 48 h au lieu de 7 jours, puis déploiement général à J+3. La RSSI valide, le CAB est informé *a posteriori* selon la procédure d'urgence.

> 📌 **À retenir**
>
> - KB = paquet ; CVE = faille ; une cumulative = des dizaines de CVE.
> - Lire **toujours** la section *Known issues* de la KB et Windows release health avant de déployer.
> - Qualifier = croiser **exploitation**, **présence**, **exposition**, **criticité métier** ; pas seulement le CVSS.
> - Veille : sources officielles + CERT-FR + KEV + retours communautaires, avec une routine et une trace écrite.

[^w7-nvd]: NIST, [NIST Updates NVD Operations to Address Record CVE Growth](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth), 15 avril 2026.
[^w7-epss]: Empirical Security, [EPSS V5 Is Here](https://research.empiricalsecurity.com/research/epss-v5-is-here), mai 2026.
[^w7-pt]: Petri, [Microsoft's December 2026 Patch Tuesday](https://petri.com/microsoft-december-2026-patch-tuesday-updates/) ; [Thurrott](https://www.thurrott.com/windows/344669/microsoft-releases-december-2026-patch-tuesday-updates). Le total varie selon qu'on compte ou non les composants tiers : 1 329 ou 1 541.
[^w7-kir]: Microsoft Learn, [Known Issue Rollback (KIR) for Windows updates](https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/known-issue-rollback).
[^w7-bod]: CISA, [BOD 26-04: Prioritizing Security Updates Based on Risk](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), 10 juin 2026.
[^w7-rev]: Microsoft, *Security Update Guide*, [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) et [CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705), rubrique *Revisions*, consultés le 31 décembre 2026.

---
