---
title: GRC — Tome I, Gouverner la sécurité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome I, Gouverner la sécurité.md
format: cours
resume: 'Premier tome : comprendre la GRC, répartir les responsabilités, écrire des règles utiles et les faire vivre, de la politique à la gestion des vulnérabilités.'
revue: '2027-01-02'
---

*Qui décide, avec quelles règles, et comment elles vivent*

**Tome I du cursus « Gouvernance, risques et conformité (GRC) » — chapitres 1 à 19 • 4 parties • 2 ateliers corrigés**

*Référentiels • Parties intéressées • Comités • Trois lignes • Dirigeants • Groupes • PSSI • Actifs • Projets • Accès • Vulnérabilités*

---

## Avant-propos

> Trois services pensaient que la sauvegarde était testée par un autre. Aucun n'avait tort : personne ne l'avait écrit.

La gouvernance répond à trois questions simples. Qui décide ? Selon quelles règles ? Comment sait-on qu'elles sont suivies ?

**La partie I** plante le décor : ce qu'est la GRC, la carte des référentiels, la façon de lire une loi ou une norme, et la manière d'apprendre à connaître son organisation.

**La partie II** répartit les rôles, du technicien au conseil d'administration, dans une entreprise comme dans un groupe.

**La partie III** apprend à écrire : une politique, une procédure, une fiche réflexe. Elle suit aussi une information de sa naissance à sa destruction.

**La partie IV** descend sur le terrain, avec les personnes, les lieux, les projets, les accès et les correctifs.

Si vous débutez, lisez les chapitres 1, 3, 4 et 5, puis passez au tome II. Vous reviendrez au reste quand une question se posera.

*Documentation arrêtée au 2 janvier 2027.*

## Fil rouge : Opération COMPLIANCE

> **Contexte narratif — ce fil rouge traverse les cinq tomes et se conclut au chapitre 110.**
>
> **Marine Vasseur** vient d'être nommée RSSI de **Néoforma**, une ETI française de 1 200 collaborateurs qui édite des logiciels SaaS pour le secteur médical : gestion de dossiers patients, télémédecine, facturation. L'entreprise réalise 45 M€ de chiffre d'affaires, s'appuie sur un hébergement hybride (Azure et un datacenter propre à Nantes) et sert 200 clients, hôpitaux, cliniques et cabinets. Elle détient les données de santé de 3 millions de patients. Elle n'a jamais eu de RSSI.
>
> La DSI gérait « la sécurité » en parallèle du reste : un firewall Fortinet, un antivirus sur les postes, des sauvegardes « quelque part sur un NAS ». Il n'y a ni politique de sécurité formalisée, ni analyse de risques, ni classification des données, ni gestion structurée des tiers, ni plan de continuité testé. Quinze comptes « admin temporaire » créés il y a deux ans sont toujours actifs.
>
> Marine a **18 mois** pour construire le programme de sécurité : structurer la gouvernance, conduire l'analyse de risques, mettre l'entreprise en conformité (RGPD pour les données de santé, HDS pour l'hébergement, NIS 2 parce que Néoforma fournit des services numériques au secteur de la santé), préparer la certification ISO 27001 exigée par les CHU clients, reprendre la main sur trois sous-traitants critiques, dont un hébergeur non certifié HDS, construire la résilience et obtenir l'homologation des systèmes sensibles. Son budget est de 400 K€ par an et son équipe de trois personnes : elle-même, un consultant GRC et un analyste sécurité.

## Sommaire

- [Partie I — Comprendre la GRC](01-partie-i-comprendre-la-grc/index.md)
    - [Chapitre 1 — Introduction : pourquoi la GRC existe](01-partie-i-comprendre-la-grc/01-chapitre-1-introduction-pourquoi-la-grc-existe.md)
    - [Chapitre 2 — Cadres et référentiels : la carte du territoire](01-partie-i-comprendre-la-grc/02-chapitre-2-cadres-et-referentiels-la-carte-du-terr.md)
    - [Chapitre 3 — Lire une loi, une norme, un référentiel](01-partie-i-comprendre-la-grc/03-chapitre-3-lire-une-loi-une-norme-un-referentiel.md)
    - [Chapitre 4 — Connaître son organisation et ceux qui attendent quelque chose d'elle](01-partie-i-comprendre-la-grc/04-chapitre-4-connaitre-son-organisation-et-ceux-qui.md)
- [Partie II — Organiser les responsabilités](02-partie-ii-organiser-les-responsabilites/index.md)
    - [Chapitre 5 — Gouvernance opérationnelle : comités, rôles et reporting](02-partie-ii-organiser-les-responsabilites/01-chapitre-5-gouvernance-operationnelle-comites-role.md)
    - [Chapitre 6 — Trois lignes, et qui vérifie qui](02-partie-ii-organiser-les-responsabilites/02-chapitre-6-trois-lignes-et-qui-verifie-qui.md)
    - [Chapitre 7 — Ce que les dirigeants risquent et ce qu'ils doivent décider](02-partie-ii-organiser-les-responsabilites/03-chapitre-7-ce-que-les-dirigeants-risquent-et-ce-qu.md)
    - [Chapitre 8 — Gouverner un groupe, des filiales et des sites](02-partie-ii-organiser-les-responsabilites/04-chapitre-8-gouverner-un-groupe-des-filiales-et-des.md)
    - [Atelier 1 — La filiale qui a toujours répondu « oui »](02-partie-ii-organiser-les-responsabilites/05-atelier-1-la-filiale-qui-a-toujours-repondu-oui.md)
- [Partie III — Écrire des règles qui servent](03-partie-iii-ecrire-des-regles-qui-servent/index.md)
    - [Chapitre 9 — La PSSI : rédiger et faire vivre la politique de sécurité](03-partie-iii-ecrire-des-regles-qui-servent/01-chapitre-9-la-pssi-rediger-et-faire-vivre-la-polit.md)
    - [Chapitre 10 — De la politique à la fiche réflexe](03-partie-iii-ecrire-des-regles-qui-servent/02-chapitre-10-de-la-politique-a-la-fiche-reflexe.md)
    - [Atelier 2 — Réduire quatre pages en une](03-partie-iii-ecrire-des-regles-qui-servent/03-atelier-2-reduire-quatre-pages-en-une.md)
    - [Chapitre 11 — Inventaire des actifs, classification et propriété](03-partie-iii-ecrire-des-regles-qui-servent/04-chapitre-11-inventaire-des-actifs-classification-e.md)
    - [Chapitre 12 — La vie d'une information, de sa création à sa destruction](03-partie-iii-ecrire-des-regles-qui-servent/05-chapitre-12-la-vie-d-une-information-de-sa-creatio.md)
- [Partie IV — Faire vivre les règles](04-partie-iv-faire-vivre-les-regles/index.md)
    - [Chapitre 13 — Sensibilisation](04-partie-iv-faire-vivre-les-regles/01-chapitre-13-sensibilisation.md)
    - [Chapitre 14 — Les personnes et les lieux](04-partie-iv-faire-vivre-les-regles/02-chapitre-14-les-personnes-et-les-lieux.md)
    - [Chapitre 15 — Intégrer la sécurité dans les projets](04-partie-iv-faire-vivre-les-regles/03-chapitre-15-integrer-la-securite-dans-les-projets.md)
    - [Chapitre 16 — Gestion des identités et des accès vue GRC](04-partie-iv-faire-vivre-les-regles/04-chapitre-16-gestion-des-identites-et-des-acces-vue.md)
    - [Chapitre 17 — Pilotage du changement, des vulnérabilités et du patching](04-partie-iv-faire-vivre-les-regles/05-chapitre-17-pilotage-du-changement-des-vulnerabili.md)
    - [Chapitre 18 — Référentiels vulnérabilités utiles à la gouvernance : CVE, CWE, CVSS, EPSS, KEV](04-partie-iv-faire-vivre-les-regles/06-chapitre-18-referentiels-vulnerabilites-utiles-a-l.md)
    - [Chapitre 19 — Politique de gestion des vulnérabilités](04-partie-iv-faire-vivre-les-regles/07-chapitre-19-politique-de-gestion-des-vulnerabilite.md)
