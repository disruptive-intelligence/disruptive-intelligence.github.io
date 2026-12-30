---
title: Annexes
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - index.md
---

---


## Annexe A — Glossaire GRC

| Terme | Définition |
|-------|-----------|
| **AIPD / DPIA** | Analyse d'impact relative à la protection des données (art. 35 du RGPD) |
| **AQSSI** | Autorité qualifiée en sécurité des systèmes d'information : dirigeant responsable des SI de son périmètre, dans une administration |
| **Autorité d'homologation** | Personne qui signe la décision d'autoriser l'emploi d'un système |
| **BIA** | *Business Impact Analysis* : analyse d'impact d'un arrêt sur l'activité |
| **CASB** | *Cloud Access Security Broker* : contrôle des accès aux services cloud |
| **CIS Controls** | 18 contrôles de sécurité priorisés du *Center for Internet Security* (version 8.1) |
| **CMDB** | *Configuration Management Database* : base d'inventaire des actifs et de leurs liens |
| **COMEX** | Comité exécutif, direction générale |
| **CSN** | Conseiller à la sécurité numérique, auprès d'une autorité qualifiée |
| **CRA** | *Cyber Resilience Act* : règlement européen sur la sécurité des produits numériques |
| **DdA / SoA** | Déclaration d'applicabilité, *Statement of Applicability* (ISO 27001) |
| **DORA** | Règlement européen sur la résilience numérique du secteur financier |
| **DPO** | *Data Protection Officer* : délégué à la protection des données |
| **EBIOS RM** | Expression des besoins et identification des objectifs de sécurité, *Risk Manager* |
| **EE / EI** | Entité essentielle, entité importante, au sens de NIS 2 |
| **FAIR** | *Factor Analysis of Information Risk* : méthode quantitative d'évaluation du risque |
| **FSSI** | Fonctionnaire de sécurité des systèmes d'information, au niveau d'un ministère |
| **HDS** | Hébergement de données de santé : certification française obligatoire |
| **HFDS** | Haut fonctionnaire de défense et de sécurité d'un ministère |
| **Homologation** | Décision formelle d'autoriser l'emploi d'un SI en connaissance des risques |
| **IAM** | *Identity and Access Management* : gestion des identités et des accès |
| **IGI 1300** | Instruction générale interministérielle sur le secret de la défense nationale |
| **IGI 1337** | Instruction générale interministérielle sur l'organisation de la sécurité numérique de l'État |
| **II 901** | Instruction interministérielle sur les SI sensibles et Diffusion Restreinte |
| **ISO 27001** | Norme internationale de certification d'un SMSI |
| **ISO 27002** | Guide d'application des 93 mesures de sécurité (version 2022) |
| **ISO 27005** | Cadre de gestion des risques aligné sur ISO 27001 |
| **KPI** | *Key Performance Indicator* : indicateur clé de performance |
| **MCO / MCS** | Maintien en condition opérationnelle, maintien en condition de sécurité |
| **MFA** | *Multi-Factor Authentication* : authentification multifacteur |
| **MTTD / MTTR** | Temps moyen de détection, temps moyen de réponse |
| **NIS 2** | Directive (UE) 2022/2555 sur la cybersécurité |
| **NIST CSF** | *Cybersecurity Framework* du NIST (version 2.0, 2024) |
| **OIV** | Opérateur d'importance vitale |
| **PAM** | *Privileged Access Management* : gestion des accès à privilèges |
| **PAS** | Plan d'assurance sécurité : engagements de sécurité d'un prestataire |
| **PASSI** | Prestataire d'audit de la sécurité des SI qualifié par l'ANSSI |
| **PCA / PRA** | Plan de continuité, plan de reprise d'activité |
| **PDCA** | *Plan-Do-Check-Act* : cycle d'amélioration continue |
| **PRIS** | Prestataire de réponse aux incidents de sécurité qualifié par l'ANSSI |
| **PSSI** | Politique de sécurité des systèmes d'information |
| **PSSIE** | Politique de sécurité des systèmes d'information de l'État |
| **PTR** | Plan de traitement des risques |
| **RACI** | Réalise, Approuve, Consulté, Informé : matrice de responsabilités |
| **ReCyF** | Référentiel Cyber France : objectifs de sécurité de l'ANSSI pour NIS 2 |
| **RGS** | Référentiel général de sécurité (secteur public) |
| **RGPD** | Règlement général sur la protection des données (UE) 2016/679 |
| **RPO / RTO** | Perte de données maximale admissible, durée de reprise visée |
| **RSSI / CISO** | Responsable de la sécurité des systèmes d'information |
| **SecNumCloud** | Qualification de l'ANSSI pour les services d'informatique en nuage |
| **Shadow IT** | Applications et services utilisés sans que la DSI les connaisse |
| **SIIV** | Système d'information d'importance vitale |
| **SMSI / ISMS** | Système de management de la sécurité de l'information |
| **SOC 2** | *System and Organization Controls 2* : rapport d'audit des contrôles d'un prestataire, de type I ou II |
| **Waiver** | Dérogation formalisée à une mesure de sécurité |

---


## Annexe B — Templates de livrables GRC

### Structure type PSSI (sommaire)

```
1. Contexte et périmètre
2. Engagement de la direction (signature DG)
3. Objectifs de sécurité
4. Principes directeurs
5. Organisation et responsabilités (RACI)
6. Classification des données
7. Règles par domaine
   7.1 Gestion des accès
   7.2 Sécurité réseau
   7.3 Sécurité des postes et des serveurs
   7.4 Sécurité cloud
   7.5 Protection des données
   7.6 Gestion des tiers
   7.7 Gestion des incidents
   7.8 Continuité d'activité
8. Gestion des exceptions
9. Sanctions
10. Revue et mise à jour
Annexe : glossaire, contacts, références
```


### Registre des risques (colonnes)

```
ID | Description | Actif | Menace | Vulnérabilité | Vraisemblance (1-4) |
Impact (1-4) | Niveau | Traitement (réduire/transférer/éviter/accepter) |
Mesure(s) | Propriétaire | Statut | Risque résiduel | Date de revue
```


Une ligne remplie montre le niveau de détail attendu :

```
R-03 | Un attaquant accède aux dossiers patients par une faille du portail
       et les publie
Actif : base patients            Menace : vol de données
Vulnérabilité : pas de test d'intrusion depuis 2 ans, pas de limitation
Vraisemblance : 3    Impact : 4    Niveau : critique
Traitement : réduire
Mesures : test d'intrusion annuel, WAF, limitation des extractions, alerte
Propriétaire : directeur produit
Statut : en traitement, échéance M6
Risque résiduel attendu : 1 x 4, élevé, à accepter par le DG
Prochaine revue : M9
```


### Fiche incident (structure)

```
FICHE INCIDENT #[numéro]
Gravité : [P1/P2/P3/P4]    Date de détection : [date UTC]
Détecté par : [SOC/utilisateur/tiers]
Prise de connaissance (départ des délais) : [date et heure, par qui]

RÉSUMÉ : [2 lignes — quoi, qui, impact]
CHRONOLOGIE : [horodatée — chaque événement clé]
ACTIONS PRISES : [confinement, éradication, communication]
NOTIFICATION : [CNIL ? ANSSI ? Clients ? Assureur ? Plainte ?]
IMPACT : [données, services, financier, réglementaire]
CAUSE RACINE : [identifiée / en cours]
ACTIONS CORRECTIVES : [registre des risques mis à jour ?]
RETOUR D'EXPÉRIENCE : [ce qui a fonctionné / échoué / à améliorer]
```


### Demande d'exception

```
EXCEPTION #[numéro]
Mesure concernée : [référence dans la PSSI ou la DdA]
Système et périmètre : [...]
Pourquoi la mesure n'est pas applicable aujourd'hui : [...]
Risque qui en résulte : [une phrase, avec la conséquence métier]
Mesures compensatoires : [et contre quel scénario elles agissent]
Début : [date]        Fin : [date, obligatoire]
Plan de sortie : [action, responsable, budget]
Avis du RSSI : [favorable / réservé / défavorable, et pourquoi]
Propriétaire du risque : [nom, fonction, signature, date]
Renouvellements : [nombre et dates]
```


### Questionnaire fournisseur, version courte

```
 1. Quelles données et quels accès nous concernant détenez-vous ?
 2. Qui est responsable de la sécurité ? Nom et contact d'urgence.
 3. Quelles certifications, sur quel périmètre, jusqu'à quelle date ?
 4. La MFA protège-t-elle tous vos accès d'administration ? (preuve)
 5. Quelle est la date de votre dernier test d'intrusion ? (synthèse)
 6. Sous quel délai corrigez-vous une vulnérabilité critique ?
 7. Date et résultat du dernier test de restauration ? (procès-verbal)
 8. Sous quel délai et par quel canal nous prévenez-vous d'un incident ?
 9. Liste de vos sous-traitants ayant accès à nos données, et pays.
10. Comment récupérons-nous nos données, et comment prouvez-vous
    leur destruction ?
```


---


## Annexe C — Evidence pack : preuves par contrôle

*Les preuves se collectent au fil de l'eau. La fréquence indiquée est un rythme courant, à adapter à ses obligations.*

| Contrôle | Preuve attendue | Fréquence | Propriétaire |
|----------|----------------|-----------|-------------|
| MFA | Export de l'annuaire, règles d'accès, liste des exceptions | Trimestrielle | IT / IAM |
| Correctifs | Rapport de scan, tickets clos, part traitée dans les délais | Mensuelle | Exploitation |
| Sauvegardes | Procès-verbal de restauration, RPO et RTO mesurés | Semestrielle | Infrastructure |
| Revue des accès | Compte rendu signé, liste avant et après, droits retirés | Trimestrielle | Propriétaires des données |
| Sensibilisation | Attestations, résultats des simulations, tendance | Annuelle et continue | RSSI / RH |
| Formation de la direction | Feuille de présence, support | Annuelle | RSSI / DG |
| Incidents | Fiches traitées, chronologie, retour d'expérience | Continue | SOC / RSSI |
| Changements | Tickets avec approbation et vérification | Continue | Responsable des changements |
| Supervision | Liste des sources connectées, règles, alertes traitées | Mensuelle | SOC |
| Vulnérabilités | Rapports, tendances, réévaluations justifiées | Mensuelle | Responsable des vulnérabilités |
| Segmentation | Schéma réseau, règles de filtrage, tests de flux | Annuelle | Réseau |
| Classification | Registre classifié, politique appliquée | Annuelle | Propriétaires des données |
| Tiers | Questionnaires, PAS, revues, certificats en cours | Annuelle | RSSI / Achats |
| Exercice de crise | Compte rendu, participants, actions correctives | Annuelle | RSSI / DG |
| PSSI | Version signée, preuve de diffusion | Annuelle | RSSI / DG |
| Analyse de risques | Registre, plan de traitement, compte rendu de revue | Annuelle et trimestrielle | RSSI |
| Homologation | Dossier complet, décision signée, suivi des réserves | Selon la validité (3 ans au plus) | Autorité d'homologation |

---


## Annexe D — Top 20 contrôles à plus fort ROI

| # | Contrôle | Pourquoi prioritaire | Effort |
|---|----------|---------------------|--------|
| 1 | Inventaire des actifs | On ne protège pas ce qu'on ne connaît pas | Moyen |
| 2 | MFA pour l'administration et les accès distants | Rend un mot de passe volé insuffisant | Faible |
| 3 | Correctifs automatisés | Les vulnérabilités connues sont exploitées en masse | Moyen |
| 4 | Sauvegardes 3-2-1 avec copie immuable | Permet de se relever d'un rançongiciel | Moyen |
| 5 | EDR sur les postes et serveurs | Détection et réponse | Moyen |
| 6 | Journaux centralisés | Pas de détection ni d'enquête sans traces | Élevé |
| 7 | Segmentation du réseau | Limite le déplacement de l'attaquant | Élevé |
| 8 | Politique de mots de passe et gestionnaire | Réduit la réutilisation | Faible |
| 9 | Sensibilisation continue | Transforme l'utilisateur en capteur | Faible |
| 10 | Durcissement de l'Active Directory | Qui tient l'annuaire tient tout le reste | Élevé |
| 11 | Plan d'incident et contacts | Savoir quoi faire avant la crise | Faible |
| 12 | Revue trimestrielle des accès | Les droits s'accumulent en silence | Moyen |
| 13 | Gestion des tiers et PAS | L'attaquant passe aussi par les fournisseurs | Moyen |
| 14 | Chiffrement en transit et au repos | Obligation et protection | Moyen |
| 15 | Désactivation des services inutiles | Réduit la surface d'attaque | Faible |
| 16 | Cinq à dix règles de détection utiles | Des journaux sans règles ne préviennent personne | Moyen |
| 17 | Scan de vulnérabilités et délais de correction | Trouver avant l'attaquant | Moyen |
| 18 | Exercice de crise annuel | Se tromper sans conséquence | Faible |
| 19 | Classification des données | Adapter la protection à la sensibilité | Moyen |
| 20 | Assurance cyber | Transférer une partie du risque financier résiduel | Moyen |

*Les cinq premiers couvrent une grande part du risque courant. Commencer par eux crédibilise le RSSI et débloque le budget.*

---


## Annexe E — Mapping réglementaire

*Les articles de NIS 2 sont ceux de la directive ; entre parenthèses, ceux de la loi française n° 2026-1234. Les mesures ISO sont celles de l'annexe A, version 2022.*

| Exigence | RGPD | NIS 2 | ISO 27001 | DORA | HDS |
|----------|:---:|:---:|:---:|:---:|:---:|
| Analyse de risques | Art. 32 et 35 | Art. 21 (16) | Clauses 6.1 et 8.2 | Art. 6 et 8 | Oui |
| Politique de sécurité | Art. 24 et 32 | Art. 21 (16) | Clause 5.2, A.5.1 | Art. 6 et 9 | Oui |
| Gestion des incidents | Art. 33 et 34 | Art. 21 et 23 (19) | A.5.24 à A.5.28 | Art. 17 et 18 | Oui |
| Continuité et reprise | Art. 32 (restauration) | Art. 21 (16) | A.5.29, A.5.30, A.8.13 | Art. 11 et 12 | Oui |
| Sous-traitants et fournisseurs | Art. 28 | Art. 21 (16) | A.5.19 à A.5.23 | Art. 28 à 30 | Oui |
| Chiffrement | Art. 32 | Art. 21 | A.8.24 | Art. 9 | Oui |
| Contrôle d'accès | Art. 32 | Art. 21 | A.5.15 à A.5.18, A.8.2 à A.8.5 | Art. 9 | Oui |
| Vulnérabilités | Art. 32 | Art. 21 | A.8.8 | Art. 9 et 25 | Oui |
| Sensibilisation | Art. 39 (mission du DPO) | Art. 20 et 21 (16) | A.6.3 | Art. 13 | Oui |
| Notification d'incident | 72 h, CNIL | 24 h, 72 h, 1 mois, ANSSI (19) | — | Art. 19 : 4 h, 72 h, 1 mois | Selon le contrat et le référentiel |
| Responsabilité des dirigeants | Responsable de traitement | Art. 20 (16 et 40) | Clause 5.1 | Art. 5 | — |
| Tests et audits | Art. 32 (tests réguliers) | Art. 21 | Clause 9.2, A.5.35 | Art. 24 à 27 | Audit de certification |
| Sanctions | 20 M€ ou 4 % | 10 M€ ou 2 % (EE), 7 M€ ou 1,4 % (EI) (40) | Retrait du certificat | Fixées par le droit national | Retrait du certificat |

---


## Annexe F — Mapping de la bibliothèque

| Thématique | Cours principal | Lien avec la GRC |
|-----------|----------------|----------------------|
| Renseignement sur la menace | **Cyber Threat Intelligence** | Ch.8, atelier 2 : sources de risque ; Ch.30 |
| Acteurs APT | **APT — menaces persistantes avancées** | Ch.8 et Ch.30 : scénarios réalistes |
| Écosystèmes cybercriminels | **Cartographie des écosystèmes cybercriminels** | Ch.8 : scénarios de rançongiciel |
| Détection et supervision | **Analyste SOC** | Ch.9 : indicateurs ; Ch.30 : convergence |
| Alertes du quotidien | **Traiter les alertes de sécurité au quotidien** | Ch.22 : qualification et escalade |
| Réponse technique | **Réponse à incident** | Ch.22 : processus ; Ch.24 : crise |
| Investigation | **Investigation numérique (forensic)** | Ch.22 : préservation des preuves |
| Vulnérabilités | **Vulnerability management & intelligence** | Ch.18 à 20 : politique et priorités |
| Correctifs | **Maintien en condition de sécurité (MCS)** | Ch.18 ; plan MCS du dossier d'homologation (Ch.15) |
| Reprise d'activité | **Sauvegardes et reprise d'activité** | Ch.23 : PCA et PRA |
| Identités | **Identités et contrôle d'accès** | Ch.16 : gouvernance des accès |
| Certificats | **Certificats numériques et PKI en entreprise** | Ch.12 : téléservices ; annexe E : chiffrement |
| Intelligence économique | **Intelligence économique** | Ch.21 : secret des affaires ; Ch.26 : tiers |
| Ingénierie sociale | **HUMINT & social engineering** | Ch.17 : sensibilisation |
| Intelligence artificielle | **IA et sécurité** | Ch.12 : règlement sur l'IA |

---


## Annexe G — Ressources et formation

### Certifications

*Une certification valide des connaissances. Elle ouvre des portes dans un recrutement, sans remplacer une première analyse de risques menée jusqu'au bout.*

| Certification | Organisme | Sujet | Niveau |
|--------------|-----------|-------|--------|
| ISO 27001 Lead Implementer | PECB, BSI et autres | Mettre en place un SMSI | Intermédiaire |
| ISO 27001 Lead Auditor | PECB, BSI et autres | Auditer un SMSI | Intermédiaire |
| ISO 27005 Risk Manager | PECB et autres | Gestion des risques | Intermédiaire |
| CISSP | ISC2 | Sécurité globale (8 domaines) | Avancé |
| CISM | ISACA | Management de la sécurité | Avancé |
| CRISC | ISACA | Gestion des risques informatiques | Avancé |
| CISA | ISACA | Audit des systèmes d'information | Avancé |
| EBIOS Risk Manager | Organismes de formation, Club EBIOS | Analyse de risques | Intermédiaire |
| Certification DPO | Organismes agréés par la CNIL | Protection des données | Intermédiaire |
| CompTIA Security+ | CompTIA | Fondamentaux de la sécurité | Débutant |

### Organismes et ressources

| Organisme | Ce qu'on y trouve | Adresse |
|-----------|----------|-----|
| **ANSSI** | Guides, NIS 2, ReCyF, EBIOS RM, homologation, MonServiceSécurisé | messervices.cyber.gouv.fr |
| **CERT-FR** | Alertes, avis, rapports sur la menace | cert.ssi.gouv.fr |
| **CNIL** | Guides RGPD, sécurité, AIPD, registre, sanctions | cnil.fr |
| **17Cyber** | Assistance aux victimes | 17cyber.gouv.fr |
| **ENISA** | NIS 2, état de la menace, bonnes pratiques | enisa.europa.eu |
| **NIST** | CSF 2.0, SP 800-53, SP 800-61 révision 3, SP 800-63 | nist.gov |
| **ISO** | 27001, 27002, 27005, 22301 | iso.org |
| **CIS** | CIS Controls v8.1, CIS Benchmarks | cisecurity.org |
| **FAIR Institute** | Méthode FAIR | fairinstitute.org |
| **MITRE** | ATT&CK, D3FEND | attack.mitre.org |
| **Club EBIOS** | Communauté, retours d'expérience | club-ebios.org |

---


## Annexe H — Modèle de charte informatique

*Ce modèle est une base de travail. Il s'adapte aux usages réels de l'organisation et se fait relire par le service juridique, le DPO et les représentants du personnel avant adoption (Ch.3).*

### Texte type

> **1. Objet.** La présente charte fixe les règles d'utilisation des moyens informatiques et numériques mis à disposition par [organisation]. Elle vise à protéger les personnes, les données et l'activité.
>
> **2. Personnes concernées.** Elle s'applique à tous les utilisateurs : salariés ou agents, stagiaires, intérimaires, prestataires et visiteurs disposant d'un accès.
>
> **3. Usage professionnel et usage privé.** Les moyens mis à disposition sont destinés à un usage professionnel. Un usage privé est toléré s'il reste occasionnel, raisonnable, conforme à la loi et sans effet sur le service. Les messages et dossiers privés sont identifiés par la mention « PRIVÉ ». À défaut, ils sont présumés professionnels.
>
> **4. Comptes et mots de passe.** Chaque utilisateur est responsable de l'usage de son compte. Il ne communique son mot de passe ou ses codes à personne, y compris au support informatique. Il utilise le gestionnaire fourni et active l'authentification multifacteur. Il verrouille sa session lorsqu'il s'absente.
>
> **5. Postes, téléphones et supports.** L'utilisateur n'installe pas de logiciel sans autorisation et ne désactive pas les protections. Il ne connecte pas de support d'origine inconnue. Il protège le matériel en déplacement et déclare sans délai une perte ou un vol, à toute heure, au [numéro].
>
> **6. Messagerie et Internet.** L'utilisateur vérifie l'identité de l'expéditeur avant d'ouvrir une pièce jointe ou un lien. Il confirme par un autre canal toute demande inhabituelle de paiement, de changement de coordonnées bancaires ou de transmission de données.
>
> **7. Données et stockage en ligne.** Les documents professionnels sont enregistrés dans les espaces prévus. L'emploi de services en ligne non autorisés pour stocker ou échanger des documents professionnels est interdit.
>
> **8. Intelligence artificielle.** Seuls les outils figurant sur la liste publiée par [service] peuvent recevoir des données professionnelles. Aucune donnée personnelle, confidentielle ou protégée n'est saisie dans un outil grand public. L'utilisateur vérifie les résultats et reste responsable de ce qu'il transmet.
>
> **9. Télétravail et déplacements.** L'utilisateur se connecte par les moyens fournis, protège son écran des regards et ne laisse pas de tiers utiliser son matériel.
>
> **10. Signalement.** Tout message suspect, clic malheureux ou comportement anormal est signalé immédiatement à [contact]. Un signalement fait de bonne foi et sans délai n'entraîne pas de sanction pour l'erreur signalée.
>
> **11. Contrôles et journalisation.** Pour assurer la sécurité et le bon fonctionnement, l'organisation enregistre [connexions, accès aux applications, navigation, messages bloqués]. Ces traces sont conservées [durée] et accessibles aux seules personnes habilitées : [fonctions]. Elles peuvent être exploitées en cas d'incident ou de manquement, dans le respect de la vie privée et du droit du travail. L'utilisateur dispose des droits prévus par le RGPD, qu'il exerce auprès de [contact du DPO].
>
> **12. Administrateurs.** Les personnes disposant de droits étendus sont soumises à une charte complémentaire. Elles sont tenues au secret sur les informations dont elles prennent connaissance.
>
> **13. Départ et absence.** À son départ, l'utilisateur restitue le matériel et supprime ses données privées. Ses comptes sont désactivés le jour même. En cas d'absence, l'accès à des documents nécessaires au service suit la procédure prévue, en présence de deux personnes et avec une trace écrite.
>
> **14. Manquements.** Le non-respect de la charte peut entraîner la suspension de l'accès et des sanctions disciplinaires, dans le respect de la procédure applicable, sans préjudice d'éventuelles poursuites.
>
> **15. Entrée en vigueur.** La charte entre en vigueur le [date], après [consultation, formalités]. Elle est revue chaque année.

### Avant de l'adopter : dix vérifications

1. Les usages interdits le sont-ils vraiment dans la pratique, y compris par la direction ?
2. Une solution autorisée existe-t-elle pour chaque interdiction ?
3. Les contrôles décrits correspondent-ils à ceux qui sont réellement effectués ?
4. Les durées de conservation sont-elles identiques à celles du registre RGPD ?
5. Le DPO a-t-il donné son avis ?
6. Les instances représentatives ont-elles été consultées, et la preuve conservée ?
7. Le texte est-il annexé au règlement intérieur, ou adopté par l'acte qui convient dans une administration ?
8. Les formalités et le délai d'entrée en vigueur sont-ils respectés ?
9. Chaque nouvel arrivant la reçoit-il, avec une trace ?
10. Une version d'une page existe-t-elle pour le quotidien ?

### Clauses à ajouter pour les administrateurs

- utiliser un compte d'administration nominatif et distinct, uniquement pour les tâches qui l'exigent ;
- ne pas consulter le contenu des fichiers ou des messages au-delà de ce que demande l'intervention ;
- conserver la confidentialité de ce qui est vu, y compris vis-à-vis de sa hiérarchie, hors cas prévus par la loi ou la procédure ;
- ne jamais désactiver la journalisation ni effacer des traces ;
- signaler toute demande qui paraît contourner la procédure.

---


## Annexe I — Modèles pour l'homologation

### Document d'accompagnement (deux pages au plus)

```
SYSTÈME : [nom]                      VERSION DU DOSSIER : [n°, date]
AUTORITÉ D'HOMOLOGATION : [fonction]
NIVEAU DE DÉMARCHE : [simplifié / intermédiaire / renforcé]
   Criticité : [mineure à maximale]   Exposition : [nulle à totale]

1. À QUOI SERT LE SYSTÈME
   [Trois phrases, sans jargon. Combien d'utilisateurs, lesquels ?]

2. PÉRIMÈTRE
   Inclus : [...]
   Exclu mais nécessaire : [authentification, hébergement, réseau...]

3. DONNÉES TRAITÉES
   [Nature, sensibilité, volume, données personnelles, AIPD]

4. TEXTES APPLICABLES
   [NIS 2, PSSIE, II 901, HDS, article 31 de la loi SREN...]

5. ARCHITECTURE EN UN SCHÉMA
   [Composants, flux, hébergeur, administrateurs]

6. COMMENT LA SÉCURITÉ A ÉTÉ VÉRIFIÉE
   [Analyse de risques, audit, dates, principaux constats]

7. RISQUES RESTANTS
   | Risque | Conséquence | Niveau | Mesure prévue | Échéance |

8. RÉSERVES ET CONDITIONS D'EMPLOI PROPOSÉES
   [...]

9. AVIS DU COMITÉ
   [Prêt / prêt sous réserve / pas prêt, avec les motifs]
```


### Décision d'homologation

```
DÉCISION D'HOMOLOGATION DE SÉCURITÉ

L'autorité d'homologation, [fonction], désignée par [acte],
Vu [textes applicables],
Vu le dossier d'homologation version [n°] du [date],
Vu l'avis du comité d'homologation du [date],

DÉCIDE

Article 1. Le système d'information [nom], dans le périmètre décrit au
dossier, est homologué pour une durée de [durée, trois ans au plus]
à compter du [date].

Article 2. Les risques résiduels décrits dans le dossier sont acceptés.

Article 3. Cette décision est prise sous les réserves suivantes, à lever
avant le [date, douze mois au plus] : [liste, avec un responsable].

Article 4. Conditions d'emploi : [utilisateurs, interconnexions,
restrictions].

Article 5. Toute évolution notable du système ou de son environnement
est portée à la connaissance de l'autorité avant sa mise en œuvre.

Fait à [lieu], le [date]                     [Nom, fonction, signature]
```


### Questions que l'autorité peut poser

- Que se passe-t-il pour les usagers ou les clients si ce système s'arrête une semaine ?
- Quelle est la pire chose qu'un attaquant pourrait faire avec ces données ?
- Quel est le risque que vous aimeriez me voir remarquer ?
- Qui surveille, la nuit et le week-end ?
- Quand avez-vous restauré une sauvegarde pour la dernière fois ?
- Qu'est-ce qui, dans le plan d'action, n'est pas encore financé ?
- Que se passe-t-il si je refuse, ou si je reporte d'un mois ?

### Tableau de suivi

| Système | Niveau | Autorité | Décision | Fin de validité | Réserves ouvertes | Prochaine revue |
|---|---|---|---|---|:---:|---|
| Téléservice habitat | Renforcé | DGS | 03/2026 | 09/2027 | 0 | 03/2027 |
| Gestion du temps | Intermédiaire | DRH | 11/2025 | 11/2028 | 1 | 11/2026, en retard |
| Site institutionnel | Simplifié | Dircom | À faire | — | — | Comité de janvier |

La dernière ligne est la plus utile du tableau. Un système en service sans décision y reste visible jusqu'à ce que quelqu'un s'en occupe.

---


## Annexe J — Plan de 90 jours et calendrier annuel

### Les 90 premiers jours d'un responsable GRC ou d'un RSSI

| Période | À faire | Ce que l'on montre à la fin |
|---|---|---|
| Jours 1 à 15 | Rencontrer les directions, l'informatique, le DPO, les achats. Lire les audits et les contrats critiques. | Une page : ce qui compte, ce qui inquiète |
| Jours 16 à 30 | Lister les services critiques, les fournisseurs critiques et les textes applicables. Vérifier MFA, sauvegardes et comptes d'administration. | Trois urgences avec un responsable |
| Jours 31 à 45 | Lancer les corrections urgentes. Faire un vrai test de restauration. | Résultat du test, même mauvais |
| Jours 46 à 60 | Conduire un atelier de risques sur le service le plus critique. | Trois à cinq scénarios compréhensibles |
| Jours 61 à 75 | Rédiger une PSSI courte, un plan d'incident d'une page, la liste des contacts. | Documents prêts à signer |
| Jours 76 à 90 | Présenter à la direction trois options chiffrées et une feuille de route. | Une décision, un budget, un premier comité |

### Le calendrier annuel

| Trimestre | Rendez-vous |
|---|---|
| T1 | Revue de direction, budget engagé, mise à jour du registre des risques, revue des accès à privilèges |
| T2 | Audit interne, test de restauration, revue des fournisseurs critiques, revue des accès |
| T3 | Test d'intrusion, exercice sur table, préparation du budget, mise à jour de l'inventaire |
| T4 | Exercice de crise, revue annuelle des homologations, second test de restauration, révision de la PSSI et de la charte |

Chaque mois : indicateurs, exceptions arrivant à échéance, vulnérabilités prioritaires, veille réglementaire. Chaque trimestre : comité de sécurité et tableau de bord de la direction.

---


## Annexe K — Écrire à une direction : note type

*Une direction dispose de cinq minutes. Une note utile tient sur une page, commence par la décision attendue et chiffre les options.*

### Exemple rédigé

> **Objet : sécuriser les accès distants — décision attendue avant le 15 mars**
>
> **Ce que nous vous demandons.** Valider l'authentification multifacteur pour les 1 200 salariés, y compris la direction, et un budget de 45 K€ cette année, puis 18 K€ par an.
>
> **Pourquoi maintenant.** Un mot de passe volé suffit aujourd'hui pour entrer dans la messagerie et consulter des dossiers de patients. En janvier, deux comptes ont été utilisés depuis l'étranger. Nous les avons bloqués en onze heures. La CNIL a sanctionné plusieurs organismes pour ce type de faiblesse.
>
> **Les options.**
>
> - *Ne rien changer.* Aucun coût. Le risque de fuite reste critique, et vous l'acceptez formellement.
> - *Protéger seulement l'administration et les accès distants.* 15 K€. Le risque baisse nettement, mais la messagerie depuis un navigateur reste exposée.
> - *Protéger tout le monde (recommandé).* 45 K€. Le risque devient modéré.
>
> **Ce que cela change pour les équipes.** Une validation supplémentaire par jour et par appareil. Déploiement par groupes sur six semaines, avec un correspondant dans chaque service.
>
> **Ce que nous ne savons pas encore.** Trois applications anciennes pourraient ne pas être compatibles. Vérification en cours, réponse le 1er mars.

### Pourquoi cette note fonctionne

Elle place la demande en premier, et non en conclusion. Elle décrit le risque par ses conséquences, avec un fait récent et vérifiable. L'option « ne rien changer » est présentée honnêtement, ce qui rend visible qu'elle constitue aussi une décision. Elle annonce la gêne pour les utilisateurs au lieu de la laisser découvrir. Elle dit enfin ce qui reste incertain, et cette dernière partie renforce la confiance plus qu'elle ne l'affaiblit.

À l'inverse, une note se condamne quand elle commence par l'historique du projet, qu'elle parle de « FIDO2 » et de « Conditional Access », ou qu'elle prédit une catastrophe sans dire ce qu'il faut signer.

---

> **Note de clôture**
>
> La gouvernance, l'analyse des risques et la conformité permettent au RSSI de relier les choix techniques aux décisions de la direction.
>
> L'opération COMPLIANCE illustre cette ambition. Marine ne se contente pas de déployer des outils : elle construit un programme. Elle ne coche pas des cases, elle réduit des risques. La PSSI n'est pas un fichier de plus, c'est un engagement signé par le directeur général. L'analyse de risques n'est pas un exercice académique, c'est l'outil qui débloque le budget. L'homologation n'est pas un tampon, c'est la décision formelle d'accepter de vivre avec les risques résiduels.
>
> Le cours assume trois convictions. Première : la conformité sans sécurité est un leurre, car cocher les cases d'un référentiel ne protège pas. Deuxième : la sécurité sans gouvernance est fragile, car les mesures techniques se dégradent sans politique, sans budget et sans arbitrage. Troisième : le risque sans décision formelle est de la négligence, car accepter un risque est un acte de management, pas un oubli.
>
> *Gouverner • Évaluer • Se conformer • Protéger • Décider — avec rigueur et pragmatisme.*
