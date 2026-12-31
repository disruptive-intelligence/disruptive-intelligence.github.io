---
title: Guide des mises à jour Windows et WSUS
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
format: cours
revue: '2026-12-31'
---

*Comprendre • Identifier • Qualifier • Déployer • Entretenir • Sécuriser*

**Guide pratique — 27 chapitres • 7 parties • 6 annexes**  
**État des connaissances : 31 décembre 2026**

---

## Comment lire ce guide

Aucune connaissance préalable n'est supposée : chaque chapitre commence par un encadré **« Les bases »** qui rappelle les notions nécessaires.

Il est conçu pour être lu **une fois en entier** (comptez quatre à cinq journées, une partie à la fois), puis gardé sous la main : les annexes (glossaire, cheat sheet, calendrier type, erreurs fréquentes) servent au quotidien.

Trois parcours sont possibles :

- **Découvrir le sujet** : chapitres 1 à 8, puis 13, 16 et 20. C'est l'essentiel, dans l'ordre.
- **Prendre en main un parc** : ajouter les chapitres 9 à 12, puis 14 à 19, avec un laboratoire (Ch.27).
- **Organiser et faire évoluer** : chapitres 20 à 26.

L’annexe F permet de retrouver le chapitre utile à partir d’une question. Pour un rappel des termes et des journaux, consulter aussi [Mises à jour Windows et WSUS](../mises-a-jour-windows-et-wsus.md). La politique de correctifs elle-même (inventaire, délais, obsolescence, indicateurs) est traitée dans [Maintien en condition de sécurité (MCS)](../maintien-en-condition-de-securite-mcs/index.md).

### Les encadrés

| Encadré | Rôle |
|---|---|
| 🧱 **Les bases** | Notions préalables expliquées simplement |
| 🧵 **Fil rouge** | L'histoire (fictive) d'Inès chez ORIAN Mutuelle, qui illustre le chapitre |
| 💡 **Exemple** | Un cas concret, une commande, un chiffre réel |
| ⚠️ **Piège** | Erreur fréquente, faux positif, mauvaise interprétation |
| ✅ **Bonne pratique** | Ce qu'il faut faire |
| 📌 **À retenir** | Le résumé du chapitre en quelques lignes |

### Faits, hypothèses, fiction

- Les **dates Microsoft, numéros de KB, CVE et versions** cités dans le corps du texte sont réels et vérifiés à la date du guide ; les sources sont en note à la fin de chaque chapitre. Ils évoluent : vérifiez toujours sur *Windows release health* et le *Security Update Guide* avant une décision.
- Les **encadrés Fil rouge** sont fictifs (entreprise, personnes, incidents), mais construits sur des situations réelles.
- Quand une information est une tendance ou une estimation, elle est signalée comme telle.

---

## Fil rouge : ORIAN Mutuelle

> 🧵 **Fil rouge — Le décor (fictif)**
>
> **ORIAN Mutuelle** est une mutuelle santé-prévoyance basée à Lyon : 2 400 salariés, 4 sites (Lyon siège, Nantes, Lille, et un datacenter). Elle relève du secteur financier, donc du règlement européen **DORA** (résilience opérationnelle numérique), et traite des données de santé (hébergement **HDS**, **RGPD**).
>
> **Le parc :**
>
> - environ 3 400 postes Windows 11 Entreprise, en 23H2, 24H2 et 25H2 ;
> - 60 postes Windows 10 sous ESU (numériseurs, laboratoire, poste de l'imprimerie) ;
> - 320 serveurs, de Windows Server 2016 à 2025 ;
> - un WSUS central (« amont ») au datacenter et trois WSUS « aval » sur les sites, base SUSDB sur SQL Server ;
> - des GPO Active Directory pour configurer les postes ; un projet Intune démarre.
>
> **Les personnages :**
>
> - **Inès Moreau**, ingénieure MCS junior, arrive le lundi 5 janvier 2026. C'est vous.
> - **Karim Benali**, lead MCS, référent WSUS depuis huit ans.
> - **Claire Dumont**, RSSI (responsable de la sécurité des systèmes d'information).
> - **Thomas Leroy**, responsable de l'exploitation serveurs.
> - Le **CAB** (*Change Advisory Board*), comité qui valide les changements chaque semaine.
>
> On suit Inès de janvier à décembre 2026 : premier Patch Tuesday, une faille à traiter en accéléré, un WSUS qui sature, des serveurs à traiter de nuit, la fin de service de Windows 11 23H2 Entreprise le 10 novembre, puis un mois de décembre où Microsoft publie trois fois en quatre jours.

---

## Sommaire

- [Partie I — Les bases](01-partie-i-les-bases/index.md)
    - [Chapitre 1 — Pourquoi on met à jour](01-partie-i-les-bases/01-chapitre-1-pourquoi-on-met-a-jour.md)
    - [Chapitre 2 — Les notions techniques avant de commencer](01-partie-i-les-bases/02-chapitre-2-les-notions-techniques-avant-de-commenc.md)
    - [Chapitre 3 — Identifier un Windows : édition, version, build, UBR](01-partie-i-les-bases/03-chapitre-3-identifier-un-windows-edition-version-b.md)
    - [Chapitre 4 — Le cycle de vie](01-partie-i-les-bases/04-chapitre-4-le-cycle-de-vie.md)
- [Partie II — Comprendre les mises à jour](02-partie-ii-comprendre-les-mises-a-jour/index.md)
    - [Chapitre 5 — Les types de mises à jour](02-partie-ii-comprendre-les-mises-a-jour/01-chapitre-5-les-types-de-mises-a-jour.md)
    - [Chapitre 6 — Le calendrier Microsoft](02-partie-ii-comprendre-les-mises-a-jour/02-chapitre-6-le-calendrier-microsoft.md)
    - [Chapitre 7 — Identifier et qualifier un correctif, faire sa veille](02-partie-ii-comprendre-les-mises-a-jour/03-chapitre-7-identifier-et-qualifier-un-correctif-fa.md)
- [Partie III — Ce qui se passe dans la machine](03-partie-iii-ce-qui-se-passe-dans-la-machine/index.md)
    - [Chapitre 8 — De la mise à jour au redémarrage](03-partie-iii-ce-qui-se-passe-dans-la-machine/01-chapitre-8-de-la-mise-a-jour-au-redemarrage.md)
    - [Chapitre 9 — Piloter le poste](03-partie-iii-ce-qui-se-passe-dans-la-machine/02-chapitre-9-piloter-le-poste.md)
    - [Chapitre 10 — Outils, journaux et dépannage de premier niveau](03-partie-iii-ce-qui-se-passe-dans-la-machine/03-chapitre-10-outils-journaux-et-depannage-de-premie.md)
    - [Chapitre 11 — Quand ça tourne mal](03-partie-iii-ce-qui-se-passe-dans-la-machine/04-chapitre-11-quand-ca-tourne-mal.md)
    - [Chapitre 12 — Les mises à niveau de version](03-partie-iii-ce-qui-se-passe-dans-la-machine/05-chapitre-12-les-mises-a-niveau-de-version.md)
- [Partie IV — WSUS](04-partie-iv-wsus/index.md)
    - [Chapitre 13 — D'où viennent les mises à jour, et comment WSUS fonctionne](04-partie-iv-wsus/01-chapitre-13-d-ou-viennent-les-mises-a-jour-et-comm.md)
    - [Chapitre 14 — Installer et configurer WSUS pas à pas](04-partie-iv-wsus/02-chapitre-14-installer-et-configurer-wsus-pas-a-pas.md)
    - [Chapitre 15 — Raccorder les machines et réussir le premier déploiement](04-partie-iv-wsus/03-chapitre-15-raccorder-les-machines-et-reussir-le-p.md)
    - [Chapitre 16 — Le cycle mensuel dans WSUS et son entretien](04-partie-iv-wsus/04-chapitre-16-le-cycle-mensuel-dans-wsus-et-son-entr.md)
    - [Chapitre 17 — Administrer WSUS au quotidien](04-partie-iv-wsus/05-chapitre-17-administrer-wsus-au-quotidien.md)
    - [Chapitre 18 — Architectures avancées](04-partie-iv-wsus/06-chapitre-18-architectures-avancees.md)
    - [Chapitre 19 — Sécuriser WSUS et la chaîne de mise à jour](04-partie-iv-wsus/07-chapitre-19-securiser-wsus-et-la-chaine-de-mise-a.md)
- [Partie V — Notre pratique](05-partie-v-notre-pratique/index.md)
    - [Chapitre 20 — Le cycle mensuel de patch management](05-partie-v-notre-pratique/01-chapitre-20-le-cycle-mensuel-de-patch-management.md)
    - [Chapitre 21 — Mettre à jour les serveurs](05-partie-v-notre-pratique/02-chapitre-21-mettre-a-jour-les-serveurs.md)
    - [Chapitre 22 — Microsoft Edge](05-partie-v-notre-pratique/03-chapitre-22-microsoft-edge.md)
    - [Chapitre 23 — Tout ce qui n'est pas Windows](05-partie-v-notre-pratique/04-chapitre-23-tout-ce-qui-n-est-pas-windows.md)
    - [Chapitre 24 — Politique, rôles, communication et bilan de cycle](05-partie-v-notre-pratique/05-chapitre-24-politique-roles-communication-et-bilan.md)
- [Partie VI — Au-delà de WSUS](06-partie-vi-au-dela-de-wsus/index.md)
    - [Chapitre 25 — Et demain : l'après-WSUS](06-partie-vi-au-dela-de-wsus/01-chapitre-25-et-demain-l-apres-wsus.md)
    - [Chapitre 26 — Intune, Autopatch et Azure Update Manager en pratique](06-partie-vi-au-dela-de-wsus/02-chapitre-26-intune-autopatch-et-azure-update-manag.md)
- [Partie VII — S'entraîner](07-partie-vii-s-entrainer/index.md)
    - [Chapitre 27 — Étude de cas, exercices corrigés et cent premiers jours](07-partie-vii-s-entrainer/01-chapitre-27-etude-de-cas-exercices-corriges-et-cen.md)
- [Annexes](08-annexes/index.md)
    - [Annexe A — Glossaire](08-annexes/01-annexe-a-glossaire.md)
    - [Annexe B — Cheat sheet](08-annexes/02-annexe-b-cheat-sheet.md)
    - [Annexe C — Calendrier type et checklists](08-annexes/03-annexe-c-calendrier-type-et-checklists.md)
    - [Annexe D — Erreurs fréquentes et faux positifs](08-annexes/04-annexe-d-erreurs-frequentes-et-faux-positifs.md)
    - [Annexe E — Sources de veille et formation continue](08-annexes/05-annexe-e-sources-de-veille-et-formation-continue.md)
    - [Annexe F — Où chercher dans le guide](08-annexes/06-annexe-f-ou-chercher-dans-le-guide.md)
