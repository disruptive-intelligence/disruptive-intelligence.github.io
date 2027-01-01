---
title: Gouvernance, risques et conformité (GRC)
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
format: cours
revue: '2027-01-01'
---

*Le cadre qui donne sens à la technique*

**Cours complet — 44 chapitres • 8 parties • 13 annexes**

*Gouvernance • Analyse de risques • Conformité • Résilience • Maturité*

---

## Fil rouge : Opération COMPLIANCE

> **Contexte narratif — ce fil rouge traverse les 30 premiers chapitres et se conclut au Ch.31. La partie VIII retrouve Marine pour sa deuxième année.**
>
> **Marine Vasseur** vient d'être nommée RSSI de **Néoforma**, une ETI française de 1 200 collaborateurs qui édite des logiciels SaaS pour le secteur médical : gestion de dossiers patients, télémédecine, facturation. L'entreprise réalise 45 M€ de chiffre d'affaires, s'appuie sur un hébergement hybride (Azure et un datacenter propre à Nantes) et sert 200 clients, hôpitaux, cliniques et cabinets. Elle détient les données de santé de 3 millions de patients. Elle n'a jamais eu de RSSI.
>
> La DSI gérait « la sécurité » en parallèle du reste : un firewall Fortinet, un antivirus sur les postes, des sauvegardes « quelque part sur un NAS ». Il n'y a ni politique de sécurité formalisée, ni analyse de risques, ni classification des données, ni gestion structurée des tiers, ni plan de continuité testé. Quinze comptes « admin temporaire » créés il y a deux ans sont toujours actifs.
>
> Marine a **18 mois** pour construire le programme de sécurité : structurer la gouvernance, conduire l'analyse de risques, mettre l'entreprise en conformité (RGPD pour les données de santé, HDS pour l'hébergement, NIS 2 parce que Néoforma fournit des services numériques au secteur de la santé), préparer la certification ISO 27001 exigée par les CHU clients, reprendre la main sur trois sous-traitants critiques, dont un hébergeur non certifié HDS, construire la résilience et obtenir l'homologation des systèmes sensibles. Son budget est de 400 K€ par an et son équipe de trois personnes : elle-même, un consultant GRC et un analyste sécurité.

---

## Sommaire

- [Partie I — Gouvernance de la sécurité](01-partie-i-gouvernance-de-la-securite/index.md)
    - [Chapitre 1 — Introduction : pourquoi la GRC existe](01-partie-i-gouvernance-de-la-securite/01-chapitre-1-introduction-pourquoi-la-grc-existe.md)
    - [Chapitre 2 — Cadres et référentiels : la carte du territoire](01-partie-i-gouvernance-de-la-securite/02-chapitre-2-cadres-et-referentiels-la-carte-du-terr.md)
    - [Chapitre 3 — La PSSI : rédiger et faire vivre la politique de sécurité](01-partie-i-gouvernance-de-la-securite/03-chapitre-3-la-pssi-rediger-et-faire-vivre-la-polit.md)
    - [Chapitre 4 — Gouvernance opérationnelle : comités, rôles et reporting](01-partie-i-gouvernance-de-la-securite/04-chapitre-4-gouvernance-operationnelle-comites-role.md)
    - [Chapitre 5 — Inventaire des actifs, classification et propriété](01-partie-i-gouvernance-de-la-securite/05-chapitre-5-inventaire-des-actifs-classification-et.md)
- [Partie II — Gestion des risques](02-partie-ii-gestion-des-risques/index.md)
    - [Chapitre 6 — Concepts fondamentaux du risque](02-partie-ii-gestion-des-risques/01-chapitre-6-concepts-fondamentaux-du-risque.md)
    - [Chapitre 7 — Méthodologies d'analyse de risques](02-partie-ii-gestion-des-risques/02-chapitre-7-methodologies-d-analyse-de-risques.md)
    - [Chapitre 8 — Analyse de risques en pratique](02-partie-ii-gestion-des-risques/03-chapitre-8-analyse-de-risques-en-pratique.md)
    - [Chapitre 9 — Indicateurs, tableaux de bord et amélioration continue](02-partie-ii-gestion-des-risques/04-chapitre-9-indicateurs-tableaux-de-bord-et-amelior.md)
- [Partie III — Conformité réglementaire](03-partie-iii-conformite-reglementaire/index.md)
    - [Chapitre 10 — RGPD : obligations et articulation sécurité](03-partie-iii-conformite-reglementaire/01-chapitre-10-rgpd-obligations-et-articulation-secur.md)
    - [Chapitre 11 — NIS 2 : la directive qui change tout](03-partie-iii-conformite-reglementaire/02-chapitre-11-nis-2-la-directive-qui-change-tout.md)
    - [Chapitre 12 — DORA et réglementations sectorielles](03-partie-iii-conformite-reglementaire/03-chapitre-12-dora-et-reglementations-sectorielles.md)
    - [Chapitre 13 — Audits et certification ISO 27001](03-partie-iii-conformite-reglementaire/04-chapitre-13-audits-et-certification-iso-27001.md)
    - [Chapitre 14 — Déclaration d'applicabilité et gestion des exceptions](03-partie-iii-conformite-reglementaire/05-chapitre-14-declaration-d-applicabilite-et-gestion.md)
    - [Chapitre 15 — Homologation de sécurité](03-partie-iii-conformite-reglementaire/06-chapitre-15-homologation-de-securite.md)
- [Partie IV — Sécurité opérationnelle vue GRC](04-partie-iv-securite-operationnelle-vue-grc/index.md)
    - [Chapitre 16 — Gestion des identités et des accès vue GRC](04-partie-iv-securite-operationnelle-vue-grc/01-chapitre-16-gestion-des-identites-et-des-acces-vue.md)
    - [Chapitre 17 — Sensibilisation](04-partie-iv-securite-operationnelle-vue-grc/02-chapitre-17-sensibilisation.md)
    - [Chapitre 18 — Pilotage du changement, des vulnérabilités et du patching](04-partie-iv-securite-operationnelle-vue-grc/03-chapitre-18-pilotage-du-changement-des-vulnerabili.md)
    - [Chapitre 19 — Référentiels vulnérabilités utiles à la gouvernance : CVE, CWE, CVSS, EPSS, KEV](04-partie-iv-securite-operationnelle-vue-grc/04-chapitre-19-referentiels-vulnerabilites-utiles-a-l.md)
    - [Chapitre 20 — Politique de gestion des vulnérabilités](04-partie-iv-securite-operationnelle-vue-grc/05-chapitre-20-politique-de-gestion-des-vulnerabilite.md)
    - [Chapitre 21 — Sécurité contractuelle et juridique](04-partie-iv-securite-operationnelle-vue-grc/06-chapitre-21-securite-contractuelle-et-juridique.md)
- [Partie V — Résilience et continuité](05-partie-v-resilience-et-continuite/index.md)
    - [Chapitre 22 — Gestion des incidents de sécurité vue GRC](05-partie-v-resilience-et-continuite/01-chapitre-22-gestion-des-incidents-de-securite-vue.md)
    - [Chapitre 23 — Continuité (PCA) et reprise (PRA)](05-partie-v-resilience-et-continuite/02-chapitre-23-continuite-pca-et-reprise-pra.md)
    - [Chapitre 24 — Gestion de crise cyber](05-partie-v-resilience-et-continuite/03-chapitre-24-gestion-de-crise-cyber.md)
    - [Chapitre 25 — Assurance cyber et transfert de risque](05-partie-v-resilience-et-continuite/04-chapitre-25-assurance-cyber-et-transfert-de-risque.md)
- [Partie VI — Gestion des tiers et cloud](06-partie-vi-gestion-des-tiers-et-cloud/index.md)
    - [Chapitre 26 — Gouvernance des tiers](06-partie-vi-gestion-des-tiers-et-cloud/01-chapitre-26-gouvernance-des-tiers.md)
    - [Chapitre 27 — Cloud, souveraineté et conformité](06-partie-vi-gestion-des-tiers-et-cloud/02-chapitre-27-cloud-souverainete-et-conformite.md)
- [Partie VII — Maturité, programme et cas de synthèse](07-partie-vii-maturite-programme-et-cas-de-synthese/index.md)
    - [Chapitre 28 — Construire un programme de sécurité](07-partie-vii-maturite-programme-et-cas-de-synthese/01-chapitre-28-construire-un-programme-de-securite.md)
    - [Chapitre 29 — Modèles de maturité et amélioration continue](07-partie-vii-maturite-programme-et-cas-de-synthese/02-chapitre-29-modeles-de-maturite-et-amelioration-co.md)
    - [Chapitre 30 — GRC et cybersécurité opérationnelle : la convergence](07-partie-vii-maturite-programme-et-cas-de-synthese/03-chapitre-30-grc-et-cybersecurite-operationnelle-la.md)
    - [Chapitre 31 — Cas complet : construction d'un programme de sécurité de 0 (synthèse COMPLIANCE)](07-partie-vii-maturite-programme-et-cas-de-synthese/04-chapitre-31-cas-complet-construction-d-un-programm.md)
    - [Chapitre 32 — Cas complet : gestion de crise ransomware dans une ETI](07-partie-vii-maturite-programme-et-cas-de-synthese/05-chapitre-32-cas-complet-gestion-de-crise-ransomwar.md)
    - [Chapitre 33 — Cas complet : mise en conformité NIS 2 pour un opérateur](07-partie-vii-maturite-programme-et-cas-de-synthese/06-chapitre-33-cas-complet-mise-en-conformite-nis-2-p.md)
    - [Chapitre 34 — Cas complet : homologuer un téléservice d'une administration](07-partie-vii-maturite-programme-et-cas-de-synthese/07-chapitre-34-cas-complet-homologuer-un-teleservice.md)
- [Partie VIII — Les chantiers de la deuxième année](08-partie-viii-les-chantiers-de-la-deuxieme-annee/index.md)
    - [Chapitre 35 — Intégrer la sécurité dans les projets](08-partie-viii-les-chantiers-de-la-deuxieme-annee/01-chapitre-35-integrer-la-securite-dans-les-projets.md)
    - [Chapitre 36 — Chiffrer un risque : FAIR pas à pas](08-partie-viii-les-chantiers-de-la-deuxieme-annee/02-chapitre-36-chiffrer-un-risque-fair-pas-a-pas.md)
    - [Chapitre 37 — Le contrôle permanent](08-partie-viii-les-chantiers-de-la-deuxieme-annee/03-chapitre-37-le-controle-permanent.md)
    - [Chapitre 38 — Externaliser la sécurité sans perdre la main](08-partie-viii-les-chantiers-de-la-deuxieme-annee/04-chapitre-38-externaliser-la-securite-sans-perdre-l.md)
    - [Chapitre 39 — Les personnes et les lieux](08-partie-viii-les-chantiers-de-la-deuxieme-annee/05-chapitre-39-les-personnes-et-les-lieux.md)
    - [Chapitre 40 — Gouverner l'intelligence artificielle](08-partie-viii-les-chantiers-de-la-deuxieme-annee/06-chapitre-40-gouverner-l-intelligence-artificielle.md)
    - [Chapitre 41 — Cyber Resilience Act](08-partie-viii-les-chantiers-de-la-deuxieme-annee/07-chapitre-41-cyber-resilience-act.md)
    - [Chapitre 42 — Entités critiques](08-partie-viii-les-chantiers-de-la-deuxieme-annee/08-chapitre-42-entites-critiques.md)
    - [Chapitre 43 — Être contrôlé : le déroulé, du courrier à la décision](08-partie-viii-les-chantiers-de-la-deuxieme-annee/09-chapitre-43-etre-controle-le-deroule-du-courrier-a.md)
    - [Chapitre 44 — Cas complet : un prestataire informatique face à DORA](08-partie-viii-les-chantiers-de-la-deuxieme-annee/10-chapitre-44-cas-complet-un-prestataire-informatiqu.md)
- [Annexes](09-annexes/index.md)
    - [Annexe A — Glossaire GRC](09-annexes/01-annexe-a-glossaire-grc.md)
    - [Annexe B — Templates de livrables GRC](09-annexes/02-annexe-b-templates-de-livrables-grc.md)
    - [Annexe C — Evidence pack : preuves par contrôle](09-annexes/03-annexe-c-evidence-pack-preuves-par-controle.md)
    - [Annexe D — Top 20 contrôles à plus fort ROI](09-annexes/04-annexe-d-top-20-controles-a-plus-fort-roi.md)
    - [Annexe E — Mapping réglementaire](09-annexes/05-annexe-e-mapping-reglementaire.md)
    - [Annexe F — Mapping de la bibliothèque](09-annexes/06-annexe-f-mapping-de-la-bibliotheque.md)
    - [Annexe G — Ressources et formation](09-annexes/07-annexe-g-ressources-et-formation.md)
    - [Annexe H — Modèle de charte informatique](09-annexes/08-annexe-h-modele-de-charte-informatique.md)
    - [Annexe I — Modèles pour l'homologation](09-annexes/09-annexe-i-modeles-pour-l-homologation.md)
    - [Annexe J — Plan de 90 jours et calendrier annuel](09-annexes/10-annexe-j-plan-de-90-jours-et-calendrier-annuel.md)
    - [Annexe K — Écrire à une direction : note type](09-annexes/11-annexe-k-ecrire-a-une-direction-note-type.md)
    - [Annexe L — Dix exercices corrigés](09-annexes/12-annexe-l-dix-exercices-corriges.md)
    - [Annexe M — Modèles pour la deuxième année](09-annexes/13-annexe-m-modeles-pour-la-deuxieme-annee.md)
