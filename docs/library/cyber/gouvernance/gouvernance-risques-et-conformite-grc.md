---
title: Gouvernance, risques et conformité (GRC)
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
format: cours
resume: Cinq tomes, 114 chapitres, 17 ateliers corrigés, un exercice final et un classeur pour gouverner la sécurité, gérer les risques et maîtriser normes et réglementations.
revue: '2027-01-02'
---

*Le cadre qui donne sens à la technique*

**Cinq tomes • 114 chapitres • 17 ateliers corrigés • 1 exercice final • 16 annexes • 1 classeur**

*Gouvernance • Risques • Normes • Réglementations • Contrôle • Continuité*

---

## Par où commencer

> Un client réclame un certificat, une loi vient de paraître, et personne ne sait si la sauvegarde fonctionne. Par quoi commence-t-on ?

La GRC aide à répondre. **Gouverner**, c'est savoir qui décide. **Gérer les risques**, c'est choisir ce que l'on protège d'abord. **Assurer la conformité**, c'est respecter les règles et pouvoir le montrer. Séparées, ces trois activités produisent du papier. Ensemble, elles aident une organisation à tenir.

Ce cursus part de zéro. Chaque terme est expliqué à sa première apparition. Il s'adresse à la personne qui débute comme à celle qui prépare une certification, un contrôle ou un poste de RSSI.

Une histoire l'accompagne. **Marine Vasseur** devient la première RSSI de Néoforma, un éditeur de logiciels médicaux. Elle hérite de quinze comptes oubliés, d'un hébergeur non certifié et d'un budget serré. D'autres cas, plus petits, montrent que la méthode vaut aussi pour un cabinet vétérinaire, un tramway ou une mairie.

**Trois conseils.** Faites un atelier avant d'ouvrir son corrigé. Vérifiez une date avant de la citer, car les textes bougent. Et demandez-vous après chaque chapitre : qu'est-ce que je pourrais montrer, demain, à quelqu'un qui doute ?

## Les cinq tomes

**[GRC — Tome I, Gouverner la sécurité](grc-tome-i-gouverner-la-securite/index.md)**
*Chapitres 1 à 19, 2 ateliers corrigés.* Les rôles, les règles et la façon de les faire vivre.

**[GRC — Tome II, Maîtriser les risques](grc-tome-ii-maitriser-les-risques/index.md)**
*Chapitres 20 à 37, 3 ateliers corrigés.* Écrire un risque, suivre une méthode jusqu'au bout, décider. **Le meilleur point de départ pour un technicien.**

**[GRC — Tome III, Comprendre et appliquer les normes](grc-tome-iii-comprendre-et-appliquer-les-normes/index.md)**
*Chapitres 38 à 67, 5 ateliers corrigés.* ISO 27001 clause par clause, les 93 mesures une par une, puis le tour des autres référentiels.

**[GRC — Tome IV, Maîtriser les réglementations](grc-tome-iv-maitriser-les-reglementations/index.md)**
*Chapitres 68 à 91, 5 ateliers corrigés.* Données personnelles, NIS 2, DORA, IA, défense, santé, droit pénal et étranger.

**[GRC — Tome V, Contrôler, prouver, durer](grc-tome-v-controler-prouver-durer/index.md)**
*Chapitres 92 à 114, 2 ateliers corrigés et l'exercice final.* Auditer, prouver, gérer les fournisseurs, tenir pendant une crise. Les **annexes** sont à la fin de ce tome.

```mermaid
flowchart LR
    A["Tome I<br/>Gouverner"] --> B["Tome II<br/>Gérer<br/>les risques"]
    B --> C["Tome III<br/>Appliquer<br/>les normes"]
    B --> D["Tome IV<br/>Respecter<br/>la loi"]
    C --> E["Tome V<br/>Contrôler<br/>et durer"]
    D --> E
    E -.->|"ce que l'on découvre<br/>change les décisions"| A
```


## Trouver un texte ou une norme

| Je cherche | Chapitres |
|---|---|
| ISO 27001 et 27002 | [38](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/01-chapitre-38-la-famille-iso-27000.md) · [39](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/02-chapitre-39-clauses-4-et-5-le-contexte-et-la-direc.md) · [40](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/03-chapitre-40-clause-6-risques-objectifs-changements.md) · [41](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/05-chapitre-41-clauses-7-et-8-les-moyens-et-l-executi.md) · [42](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/06-chapitre-42-clauses-9-et-10-mesurer-auditer-corrig.md) · [43](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/07-chapitre-43-declaration-d-applicabilite-et-gestion.md) · [44](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/08-chapitre-44-audits-et-certification-iso-27001.md) · [45](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/09-chapitre-45-un-projet-de-certification-en-douze-mo.md) · [46](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/01-chapitre-46-lire-iso-27002-sans-la-reciter.md) |
| ISO 27005, ISO 31000, EBIOS RM, FAIR | [26](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/02-chapitre-26-iso-27005-pas-a-pas.md) · [22](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/04-chapitre-22-iso-31000-et-la-gestion-des-risques-de.md) · [25](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/01-chapitre-25-methodologies-d-analyse-de-risques.md) · [27](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/03-chapitre-27-ebios-rm-atelier-1-le-cadre-et-le-socl.md) · [28](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/04-chapitre-28-ebios-rm-ateliers-2-et-3-qui-attaquera.md) · [29](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/05-chapitre-29-ebios-rm-ateliers-4-et-5.md) · [30](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/07-chapitre-30-analyse-de-risques-en-pratique.md) · [31](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/08-chapitre-31-chiffrer-un-risque-fair-pas-a-pas.md) |
| Continuité : ISO 22301, bilan d'impact | [55](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/01-chapitre-55-iso-22301-la-continuite-d-activite.md) · [103](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/02-chapitre-103-continuite-pca-et-reprise-pra.md) · [104](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/03-chapitre-104-mener-un-bilan-d-impact-et-un-exercic.md) |
| NIST, CIS, SOC 2, PCI DSS | [59](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/05-chapitre-59-nist-csf-2-0-sp-800-53-et-sp-800-171.md) · [60](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/06-chapitre-60-cis-controls-commencer-par-le-plus-uti.md) · [61](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/07-chapitre-61-soc-2-et-les-rapports-d-assurance.md) · [62](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/09-chapitre-62-pci-dss-les-cartes-bancaires.md) |
| Industrie, automobile, banque | [63](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/10-chapitre-63-iec-62443-les-systemes-industriels.md) · [64](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/11-chapitre-64-tisax-swift-et-les-exigences-de-filier.md) · [76](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/03-chapitre-76-dora-la-resilience-numerique-de-la-fin.md) · [77](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/04-chapitre-77-dora-tests-registre-et-prestataires-cr.md) |
| RGPD et CNIL | [69](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/02-chapitre-69-rgpd-obligations-et-articulation-secur.md) · [70](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/03-chapitre-70-registre-bases-legales-et-durees-de-co.md) · [71](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/05-chapitre-71-sous-traitants-et-transferts-hors-d-eu.md) · [72](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/06-chapitre-72-violation-de-donnees-et-controle-de-la.md) · [73](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/07-chapitre-73-surveiller-sans-espionner-journaux-mes.md) |
| NIS 2, loi Résilience, ReCyF | [74](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/01-chapitre-74-nis-2-la-directive-qui-change-tout.md) · [75](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/02-chapitre-75-nis-2-au-quotidien.md) · [80](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/08-chapitre-80-entites-critiques.md) |
| DORA | [76](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/03-chapitre-76-dora-la-resilience-numerique-de-la-fin.md) · [77](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/04-chapitre-77-dora-tests-registre-et-prestataires-cr.md) · [114](grc-tome-v-controler-prouver-durer/05-partie-xix-cas-complets/05-chapitre-114-cas-complet-un-prestataire-informatiq.md) |
| Intelligence artificielle | [34](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/02-chapitre-34-gouverner-l-intelligence-artificielle.md) · [57](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/03-chapitre-57-iso-42001-et-en-18286-l-intelligence-a.md) · [81](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/09-chapitre-81-le-reglement-sur-l-ia-vu-par-la-confor.md) |
| Cyber Resilience Act | [79](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/07-chapitre-79-cyber-resilience-act.md) |
| Santé, HDS | [86](grc-tome-iv-maitriser-les-reglementations/03-partie-xiii-etat-defense-et-sante/05-chapitre-86-donnees-de-sante-et-certification-hds.md) |
| État, homologation, défense | [82](grc-tome-iv-maitriser-les-reglementations/03-partie-xiii-etat-defense-et-sante/01-chapitre-82-operateurs-d-importance-vitale.md) · [83](grc-tome-iv-maitriser-les-reglementations/03-partie-xiii-etat-defense-et-sante/02-chapitre-83-diffusion-restreinte-et-secret-de-la-d.md) · [84](grc-tome-iv-maitriser-les-reglementations/03-partie-xiii-etat-defense-et-sante/03-chapitre-84-administrations-rgs-pssie-eidas.md) · [85](grc-tome-iv-maitriser-les-reglementations/03-partie-xiii-etat-defense-et-sante/04-chapitre-85-homologation-de-securite.md) · [113](grc-tome-v-controler-prouver-durer/05-partie-xix-cas-complets/04-chapitre-113-cas-complet-homologuer-un-teleservice.md) |
| Cloud, SecNumCloud | [66](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/13-chapitre-66-certifier-un-produit-ou-un-service.md) · [101](grc-tome-v-controler-prouver-durer/02-partie-xvi-les-tiers-et-le-cloud/04-chapitre-101-cloud-souverainete-et-conformite.md) |
| Étranger | [89](grc-tome-iv-maitriser-les-reglementations/04-partie-xiv-numerique-droit-penal-et-etranger/04-chapitre-89-hors-de-l-union-etats-unis-royaume-uni.md) |

## Cinq parcours de lecture

Les numéros renvoient aux chapitres.

### L'essentiel en douze chapitres

[1](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/01-chapitre-1-introduction-pourquoi-la-grc-existe.md) · [3](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/03-chapitre-3-lire-une-loi-une-norme-un-referentiel.md) · [5](grc-tome-i-gouverner-la-securite/02-partie-ii-organiser-les-responsabilites/01-chapitre-5-gouvernance-operationnelle-comites-role.md) · [9](grc-tome-i-gouverner-la-securite/03-partie-iii-ecrire-des-regles-qui-servent/01-chapitre-9-la-pssi-rediger-et-faire-vivre-la-polit.md) · [20](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/01-chapitre-20-concepts-fondamentaux-du-risque.md) · [21](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/02-chapitre-21-ecrire-un-risque-que-tout-le-monde-com.md) · [35](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/03-chapitre-35-traiter-accepter-deroger.md) · [38](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/01-chapitre-38-la-famille-iso-27000.md) · [69](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/02-chapitre-69-rgpd-obligations-et-articulation-secur.md) · [74](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/01-chapitre-74-nis-2-la-directive-qui-change-tout.md) · [94](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/04-chapitre-94-le-controle-permanent.md) · [102](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/01-chapitre-102-gestion-des-incidents-de-securite-vue.md)

Ce que toute personne qui travaille dans la sécurité devrait savoir. **À produire :** trois risques de votre organisation, chacun en une phrase.

### Vous venez de la technique

[1](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/01-chapitre-1-introduction-pourquoi-la-grc-existe.md) · [4](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/04-chapitre-4-connaitre-son-organisation-et-ceux-qui.md) · [7](grc-tome-i-gouverner-la-securite/02-partie-ii-organiser-les-responsabilites/03-chapitre-7-ce-que-les-dirigeants-risquent-et-ce-qu.md) · [10](grc-tome-i-gouverner-la-securite/03-partie-iii-ecrire-des-regles-qui-servent/02-chapitre-10-de-la-politique-a-la-fiche-reflexe.md) · [15](grc-tome-i-gouverner-la-securite/04-partie-iv-faire-vivre-les-regles/03-chapitre-15-integrer-la-securite-dans-les-projets.md) · [16](grc-tome-i-gouverner-la-securite/04-partie-iv-faire-vivre-les-regles/04-chapitre-16-gestion-des-identites-et-des-acces-vue.md) · [17](grc-tome-i-gouverner-la-securite/04-partie-iv-faire-vivre-les-regles/05-chapitre-17-pilotage-du-changement-des-vulnerabili.md) · [20](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/01-chapitre-20-concepts-fondamentaux-du-risque.md) · [21](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/02-chapitre-21-ecrire-un-risque-que-tout-le-monde-com.md) · [26](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/02-chapitre-26-iso-27005-pas-a-pas.md) · [46](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/01-chapitre-46-lire-iso-27002-sans-la-reciter.md) · [52](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/08-chapitre-52-mesures-8-1-a-8-12.md) · [53](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/09-chapitre-53-mesures-8-13-a-8-24.md) · [54](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/10-chapitre-54-mesures-8-25-a-8-34-developper-tester.md) · [94](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/04-chapitre-94-le-controle-permanent.md) · [96](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/06-chapitre-96-les-audits-techniques-et-la-qualificat.md) · [108](grc-tome-v-controler-prouver-durer/04-partie-xviii-le-programme-et-le-metier/03-chapitre-108-grc-et-cybersecurite-operationnelle-l.md)

Vous connaissez les mesures. Il reste à les relier à une décision, à une preuve et à un budget. **À produire :** une note d'une page qui demande quelque chose à une direction.

### Vous préparez une certification ISO 27001

Lisez les deux premières parties du tome III, puis :

[24](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/06-chapitre-24-tenir-un-registre-des-risques-vivant.md) · [26](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/02-chapitre-26-iso-27005-pas-a-pas.md) · [35](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/03-chapitre-35-traiter-accepter-deroger.md) · [67](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/14-chapitre-67-un-seul-systeme-pour-plusieurs-normes.md) · [92](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/01-chapitre-92-batir-un-programme-d-audit.md) · [93](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/02-chapitre-93-conduire-un-audit-entretiens-echantill.md) · [95](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/05-chapitre-95-gerer-les-preuves-et-choisir-un-outil.md) · [112](grc-tome-v-controler-prouver-durer/05-partie-xix-cas-complets/03-chapitre-112-cas-complet-mise-en-conformite-nis-2.md)

**À produire :** la déclaration d'applicabilité du classeur, avec une vraie justification par ligne.

### Vous êtes chargé de la conformité

Lisez le tome IV, puis :

[3](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/03-chapitre-3-lire-une-loi-une-norme-un-referentiel.md) · [12](grc-tome-i-gouverner-la-securite/03-partie-iii-ecrire-des-regles-qui-servent/05-chapitre-12-la-vie-d-une-information-de-sa-creatio.md) · [24](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/06-chapitre-24-tenir-un-registre-des-risques-vivant.md) · [43](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/07-chapitre-43-declaration-d-applicabilite-et-gestion.md) · [95](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/05-chapitre-95-gerer-les-preuves-et-choisir-un-outil.md) · [97](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/07-chapitre-97-etre-controle-le-deroule-du-courrier-a.md) · [98](grc-tome-v-controler-prouver-durer/02-partie-xvi-les-tiers-et-le-cloud/01-chapitre-98-gouvernance-des-tiers.md) · [99](grc-tome-v-controler-prouver-durer/02-partie-xvi-les-tiers-et-le-cloud/02-chapitre-99-evaluer-cent-fournisseurs-a-trois.md) · [102](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/01-chapitre-102-gestion-des-incidents-de-securite-vue.md)

**À produire :** la matrice unique des exigences qui s'appliquent vraiment à vous.

### Vous dirigez

[1](grc-tome-i-gouverner-la-securite/01-partie-i-comprendre-la-grc/01-chapitre-1-introduction-pourquoi-la-grc-existe.md) · [7](grc-tome-i-gouverner-la-securite/02-partie-ii-organiser-les-responsabilites/03-chapitre-7-ce-que-les-dirigeants-risquent-et-ce-qu.md) · [23](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/05-chapitre-23-appetence-tolerance-et-seuils-de-decis.md) · [33](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/01-chapitre-33-les-risques-qui-viennent-des-autres.md) · [35](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/03-chapitre-35-traiter-accepter-deroger.md) · [36](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/05-chapitre-36-indicateurs-tableaux-de-bord-et-amelio.md) · [37](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/06-chapitre-37-assurance-cyber-et-transfert-de-risque.md) · [74](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/01-chapitre-74-nis-2-la-directive-qui-change-tout.md) · [105](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/05-chapitre-105-gestion-de-crise-cyber.md) · [106](grc-tome-v-controler-prouver-durer/04-partie-xviii-le-programme-et-le-metier/01-chapitre-106-construire-un-programme-de-securite.md)

Dix chapitres pour comprendre ce que l'on attend de vous, et quoi demander. **À produire :** quatre énoncés d'appétence que vos équipes peuvent appliquer seules.

## Les ateliers

Chaque atelier donne une situation, une consigne, un corrigé et un barème.

| N° | Atelier |
|:---:|---|
| 1 | [La filiale qui a toujours répondu « oui »](grc-tome-i-gouverner-la-securite/02-partie-ii-organiser-les-responsabilites/05-atelier-1-la-filiale-qui-a-toujours-repondu-oui.md) |
| 2 | [Réduire quatre pages en une](grc-tome-i-gouverner-la-securite/03-partie-iii-ecrire-des-regles-qui-servent/03-atelier-2-reduire-quatre-pages-en-une.md) |
| 3 | [Dix lignes à réécrire](grc-tome-ii-maitriser-les-risques/01-partie-v-raisonner-en-risques/03-atelier-3-dix-lignes-a-reecrire.md) |
| 4 | [Mener les cinq ateliers sur un petit cas](grc-tome-ii-maitriser-les-risques/02-partie-vi-les-methodes/06-atelier-4-mener-les-cinq-ateliers-sur-un-petit-cas.md) |
| 5 | [Cinq demandes de dérogation](grc-tome-ii-maitriser-les-risques/03-partie-vii-decider/04-atelier-5-cinq-demandes-de-derogation.md) |
| 6 | [Remonter le fil d'un risque](grc-tome-iii-comprendre-et-appliquer-les-normes/01-partie-viii-iso-27001-l-essentiel-par-clauses/04-atelier-6-remonter-le-fil-d-un-risque.md) |
| 7 | [La revue des accès qui n'a rien retiré](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/04-atelier-7-la-revue-des-acces-qui-n-a-rien-retire.md) |
| 8 | [Choisir vingt mesures pour une petite structure](grc-tome-iii-comprendre-et-appliquer-les-normes/02-partie-ix-iso-27002-les-93-mesures-expliquees/11-atelier-8-choisir-vingt-mesures-pour-une-petite-st.md) |
| 9 | [Un rapport, un certificat et une décision](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/08-atelier-9-un-rapport-un-certificat-et-une-decision.md) |
| 10 | [Quatre demandes, un seul plan](grc-tome-iii-comprendre-et-appliquer-les-normes/03-partie-x-les-autres-normes-et-referentiels/15-atelier-10-quatre-demandes-un-seul-plan.md) |
| 11 | [Un registre, douze lignes, sept erreurs](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/04-atelier-11-un-registre-douze-lignes-sept-erreurs.md) |
| 12 | [Vendredi, 18 h 20](grc-tome-iv-maitriser-les-reglementations/01-partie-xi-les-donnees-personnelles/08-atelier-12-vendredi-18-h-20.md) |
| 13 | [Classer l'incident avant midi](grc-tome-iv-maitriser-les-reglementations/02-partie-xii-la-cybersecurite-imposee-par-la-loi/05-atelier-13-classer-l-incident-avant-midi.md) |
| 14 | [La faille du concurrent](grc-tome-iv-maitriser-les-reglementations/04-partie-xiv-numerique-droit-penal-et-etranger/03-atelier-14-la-faille-du-concurrent.md) |
| 15 | [Fusionner quatre exigences sans en perdre une](grc-tome-iv-maitriser-les-reglementations/04-partie-xiv-numerique-droit-penal-et-etranger/07-atelier-15-fusionner-quatre-exigences-sans-en-perd.md) |
| 16 | [Auditer les départs en une matinée](grc-tome-v-controler-prouver-durer/01-partie-xv-controler-et-auditer/03-atelier-16-auditer-les-departs-en-une-matinee.md) |
| 17 | [Concevoir un exercice de deux heures](grc-tome-v-controler-prouver-durer/03-partie-xvii-tenir-et-repartir/04-atelier-17-concevoir-un-exercice-de-deux-heures.md) |
| Final | [Les cent premiers jours chez Hélianthe](grc-tome-v-controler-prouver-durer/05-partie-xix-cas-complets/06-exercice-final-les-cent-premiers-jours-chez-helian.md) |

Dix exercices plus courts se trouvent à l'annexe L du tome V.

## Le classeur

[Télécharger le classeur d'analyse d'écart (Excel, 9 feuilles)](https://disruptive-intelligence.github.io/assets/grc/grc-analyse-ecart.xlsx).

Il réunit les exigences d'ISO 27001, les 93 mesures de l'annexe A, les objectifs du ReCyF, une table de correspondance, un registre des risques, un programme d'audit et un plan d'actions. On remplit les cellules jaunes. Le tableau de bord se calcule seul.

## Un parcours sur huit mois

Trois heures par semaine suffisent.

| Mois | À lire | À faire |
|---|---|---|
| **1** | Tome I, parties I à III | Ateliers 1 et 2 |
| **2** | Tome I, partie IV ; chapitres 20 à 24 | Atelier 3, trois risques réels |
| **3** | Chapitres 25 à 37 | Ateliers 4 et 5 |
| **4** | Chapitres 38 à 54 | Ateliers 6 à 8, feuille « Clauses » du classeur |
| **5** | Chapitres 55 à 67, selon votre secteur | Ateliers 9 et 10 |
| **6** | Chapitres 68 à 91 | Ateliers 11 à 15 |
| **7** | Chapitres 92 à 109 | Ateliers 16 et 17 |
| **8** | Chapitres 110 à 114 | L'exercice final |

*Documentation arrêtée au 2 janvier 2027. Entreprises et personnes des récits sont fictives ; les affaires réelles sont sourcées. Ce cursus n'est pas un conseil juridique et ne remplace pas le texte des normes.*
