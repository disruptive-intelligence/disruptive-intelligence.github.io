---
title: 'Chapitre 74 — NIS 2 : la directive qui change tout'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

## 74.1 D'où vient NIS 2 et ce qu'elle change

NIS 2 (directive (UE) 2022/2555) est la directive européenne de cybersécurité qui remplace NIS 1. Elle part d'un constat : la première directive ne visait qu'un petit nombre d'opérateurs désignés un par un, alors que les attaques touchent tout le tissu économique et passent par les fournisseurs. Le périmètre est donc considérablement élargi, avec 18 secteurs et des critères de taille harmonisés, et la désignation individuelle fait place à une règle générale. L'organisation regarde elle-même si elle entre dans les critères.

En France, la transposition a pris plus de deux ans de retard. Elle est désormais acquise : la **loi n° 2026-1234 du 23 décembre 2026**, dite loi Résilience, a été publiée au Journal officiel du 24 décembre[^c11-loi]. Elle transpose trois textes à la fois : la directive sur la résilience des entités critiques, NIS 2 et la directive qui accompagne DORA. Elle abroge la partie de la loi de 2018 qui transposait NIS 1.

Il faut distinguer ce qui est fixé et ce qui ne l'est pas encore. La loi donne le périmètre, les obligations, les délais de notification et les sanctions. Les exigences techniques détaillées, elles, sont renvoyées à des décrets, attendus au cours des prochains mois. Attendre leur parution pour commencer serait une erreur : le contenu est largement connu par le référentiel que l'ANSSI a publié, et une mise en conformité demande plutôt deux ans que deux mois.

## 74.2 Qui est concerné : le test en trois questions

La loi distingue les **entités essentielles** (EE) et les **entités importantes** (EI). Les obligations se ressemblent, mais l'exigence, le contrôle et les sanctions sont plus forts pour les premières.

**Première question : mon activité figure-t-elle dans la liste ?** Les secteurs *hautement critiques* sont l'énergie, les transports, les banques, les infrastructures des marchés financiers, la santé, l'eau potable, les eaux usées, l'infrastructure numérique, la gestion des services informatiques entre entreprises et l'espace. Les secteurs *critiques* comprennent les services postaux, les déchets, la chimie, l'alimentation, la fabrication de certains produits, les fournisseurs numériques, la recherche et, dans la loi française, les plateformes agréées de facturation électronique. Les administrations s'y ajoutent.

**Deuxième question : quelle est ma taille ?** Les seuils se lisent ainsi :

| Catégorie | Critère de taille | Où |
|---|---|---|
| Entité essentielle | Au moins 250 personnes, ou plus de 50 M€ de chiffre d'affaires et plus de 43 M€ de bilan | Secteur hautement critique |
| Entité importante | Au moins 50 personnes, ou plus de 10 M€ de chiffre d'affaires et de bilan | Secteur hautement critique ou critique, si l'entité n'est pas déjà essentielle |

**Troisième question : suis-je visé quelle que soit ma taille ?** C'est le cas de certains prestataires de confiance qualifiés, des registres de noms de domaine, des fournisseurs de services DNS, des opérateurs d'importance vitale et des anciens opérateurs de services essentiels de NIS 1.

**Côté public**, la loi range parmi les entités essentielles les administrations de l'État et ses établissements publics administratifs (hors défense, sécurité nationale, sécurité publique, répression pénale et diplomatie, qui suivent des règles particulières), les régions, les départements, les communes de plus de 30 000 habitants, les métropoles, communautés urbaines et communautés d'agglomération, les services d'incendie et de secours, les centres de gestion et les établissements publics de santé d'au moins 250 personnes. Les communautés de communes, les établissements publics de santé d'au moins 50 personnes et des établissements d'enseignement et de recherche figurent parmi les entités importantes.

L'ANSSI met en ligne un test et un service de pré-enregistrement[^c11-msc]. L'entité doit ensuite communiquer ses informations et les tenir à jour ; la liste est révisée au moins tous les deux ans. Un groupe raisonne filiale par filiale, sans oublier celles qui rendent des services informatiques aux autres.

## 74.3 Ce qu'il faut mettre en place

L'article 16 de la loi demande des mesures techniques, opérationnelles et organisationnelles adaptées et proportionnées, aux frais de l'entité, avec quatre visées :

1. **piloter** la sécurité, avec une direction impliquée et formée ;
2. **protéger** les réseaux et les systèmes, y compris quand on recourt à la sous-traitance ;
3. **défendre**, c'est-à-dire détecter et gérer les incidents ;
4. **assurer la résilience** de l'activité.

On retrouve derrière ces quatre mots la liste de l'article 21 de la directive : analyse de risques et politiques de sécurité, gestion des incidents, continuité et gestion de crise, sécurité de la chaîne d'approvisionnement, sécurité du développement et gestion des vulnérabilités, évaluation de l'efficacité des mesures, hygiène et formation, cryptographie, contrôle d'accès et gestion des actifs, authentification multifacteur et communications sécurisées.

Deux nouveautés pèsent particulièrement. La **chaîne d'approvisionnement** devient une obligation : on répond de la façon dont on choisit et surveille ses fournisseurs. Et la **direction** ne peut plus déléguer le sujet : elle approuve les mesures, suit leur mise en œuvre et se forme.

## 74.4 ReCyF : le mode d'emploi français

Le **Référentiel Cyber France** (ReCyF) est le document par lequel l'ANSSI traduit ces obligations en objectifs concrets. La version 2.5, publiée le 17 mars 2026, est un document de travail : une consultation doit précéder les décrets, et des ajustements restent possibles[^c11-recyf]. Il comporte vingt objectifs. Les quinze premiers s'appliquent à toutes les entités, les cinq derniers aux seules entités essentielles.

| N° | Objectif | EI | EE |
|:---:|---|:---:|:---:|
| 1 | Recensement des systèmes d'information | ✔ | ✔ |
| 2 | Cadre de gouvernance de la sécurité numérique | ✔ | ✔ |
| 3 | Maîtrise de l'écosystème | ✔ | ✔ |
| 4 | Sécurité numérique dans les ressources humaines | ✔ | ✔ |
| 5 | Maîtrise des systèmes d'information | ✔ | ✔ |
| 6 | Maîtrise des accès physiques | ✔ | ✔ |
| 7 | Sécurisation de l'architecture | ✔ | ✔ |
| 8 | Sécurisation des accès distants | ✔ | ✔ |
| 9 | Protection contre les codes malveillants | ✔ | ✔ |
| 10 | Gestion des identités et des accès | ✔ | ✔ |
| 11 | Maîtrise de l'administration | ✔ | ✔ |
| 12 | Identification et réaction aux incidents | ✔ | ✔ |
| 13 | Continuité et reprise d'activité | ✔ | ✔ |
| 14 | Réaction aux crises d'origine cyber | ✔ | ✔ |
| 15 | Exercices, tests et entraînements | ✔ | ✔ |
| 16 | Approche par les risques | — | ✔ |
| 17 | Audit de la sécurité | — | ✔ |
| 18 | Sécurisation de la configuration des ressources | — | ✔ |
| 19 | Administration depuis des ressources dédiées | — | ✔ |
| 20 | Supervision de la sécurité | — | ✔ |

La structure du document mérite d'être comprise, car elle commande la façon de travailler. Un **objectif de sécurité** énonce un résultat à atteindre. Des **moyens acceptables de conformité** proposent une façon d'y arriver. L'entité peut en choisir une autre, à condition de démontrer qu'elle atteint le même résultat. La loi en tire la conséquence à son article 17 : appliquer le référentiel permet de s'en prévaloir lors d'un contrôle ; ne pas l'appliquer oblige à prouver soi-même que l'on satisfait aux exigences.

Quelques attendus concrets donnent la mesure du travail :

- une PSSI approuvée par le dirigeant et revue chaque année ;
- une liste des activités et des systèmes, avec justification écrite de ceux que l'on écarte ;
- une revue annuelle des comptes utilisateurs ;
- des sauvegardes testées au moins une fois par an et protégées d'un rançongiciel, par exemple hors ligne ;
- pour les entités essentielles, une durée maximale d'interruption admissible définie pour chaque activité, un plan de continuité et un plan de reprise ;
- pour les entités essentielles, des événements de sécurité traités sans retard injustifié et au plus tard sous 24 heures, et des journaux conservés au moins trois mois ;
- le recours à une prestation PASSI pour l'audit, ou à un SMSI certifié ISO 27001 pour la gouvernance, dont l'entité peut se prévaloir sur le périmètre couvert.

L'ANSSI fournit un outil de comparaison avec ISO 27001, ISO 27002 et le règlement d'exécution européen, ainsi que des fiches pratiques. Une organisation certifiée part donc avec de l'avance, mais elle vérifie deux points : le périmètre de son certificat, souvent plus étroit que l'entité visée par la loi, et les exigences françaises précises que la norme laisse ouvertes.

## 74.5 Le cas des entreprises du numérique

Certains fournisseurs suivent un texte européen commun, le **règlement d'exécution (UE) 2024/2690**, qui fixe directement leurs mesures de sécurité et les seuils à partir desquels un incident devient important[^c11-exec]. Sont visés les fournisseurs de cloud, les centres de données, les services DNS, les réseaux de diffusion de contenu, les prestataires de services gérés et de sécurité gérés, les places de marché, les moteurs de recherche, les réseaux sociaux et les prestataires de confiance. L'ANSSI précise que ces entités ne relèvent pas du socle ReCyF défini pour les autres.

Néoforma est concernée. Un logiciel vendu en SaaS est un service d'informatique en nuage au sens de la directive ; avec 1 200 salariés, elle est une entité essentielle du secteur de l'infrastructure numérique. Marine doit donc travailler à partir du règlement d'exécution et non du seul ReCyF. Cette vérification du bon texte, au tout début, évite six mois de travail sur la mauvaise liste.

## 74.6 Notifier un incident important

L'article 19 de la loi organise la notification à l'ANSSI en plusieurs temps :

```mermaid
flowchart LR
    I["Prise de connaissance<br/>de l'incident important"] --> A["Notification initiale<br/>sous 24 heures"]
    A --> B["Notification<br/>intermédiaire<br/>sous 72 heures"]
    B --> C["Rapport final<br/>un mois après la<br/>notification intermédiaire"]
```


La notification initiale dit « quelque chose se passe » et indique si l'on soupçonne un acte malveillant ou un effet au-delà des frontières. La notification intermédiaire apporte une première évaluation de la gravité et de l'impact, avec les indicateurs de compromission s'ils sont disponibles. Le rapport final donne l'analyse complète, les causes et les mesures prises. Il est dû un mois après la notification intermédiaire, et non après la découverte. Si l'incident n'est pas terminé au bout d'un mois, on remet un rapport d'avancement, puis le rapport final dans le mois qui suit son traitement. Pour les prestataires de services de confiance, le délai de la notification intermédiaire est ramené à 24 heures. L'ANSSI répond à la première notification, si possible sous 24 heures. L'entité informe aussi les destinataires de ses services quand l'incident peut leur nuire.

Un incident est important lorsqu'il a causé ou peut causer une perturbation grave ou une perte financière, ou des dommages considérables à d'autres. On fixe ces seuils à l'avance, dans l'échelle de gravité interne, parce que personne ne tranche sereinement une définition juridique à trois heures du matin. La section 74.11 donne les seuils chiffrés déjà fixés pour les entreprises du numérique. Le service de déclaration est déjà ouvert aux futures entités assujetties.

Cette notification ne remplace pas les autres. Un même rançongiciel peut obliger à notifier l'ANSSI au titre de NIS 2, la CNIL au titre du RGPD, un régulateur sectoriel, ses clients par contrat et à porter plainte pour l'assurance. Le chapitre 102 rassemble tous ces délais.

## 74.7 Contrôles, sanctions et responsabilité des dirigeants

L'ANSSI contrôle les entités essentielles à tout moment, et les entités importantes lorsque des éléments laissent penser qu'elles ne respectent pas leurs obligations. Les mesures sont graduées : avertissement, injonction de se mettre en conformité dans un délai qui va en principe d'un à douze mois, astreinte pouvant atteindre 5 000 € par jour.

| | Entité essentielle | Entité importante |
|---|---|---|
| Contrôle | À tout moment | Sur indices |
| Amende maximale | 10 M€ ou 2 % du chiffre d'affaires mondial | 7 M€ ou 1,4 % du chiffre d'affaires mondial |
| Mesures sur la direction | Interdiction temporaire d'exercer possible, hors administrations | — |

L'État, les collectivités territoriales et leurs établissements publics administratifs ne peuvent pas recevoir d'amende, mais ils doivent alors présenter un plan de remédiation dans les trois mois. La loi évite aussi la double peine : l'amende ne se cumule pas avec celle que la CNIL prononcerait pour les mêmes faits. Une décision peut être rendue publique, ce qui inquiète souvent davantage que le montant. Le déroulé d'un contrôle est décrit au chapitre 97.

L'implication personnelle des dirigeants est l'élément le plus commenté. Elle n'est pas une nouveauté absolue, puisque DORA la prévoit aussi pour la finance, mais elle s'étend ici à des milliers d'organisations. Pour un RSSI, elle change la conversation : la question n'est plus de convaincre la direction de s'intéresser au sujet, mais de lui donner les moyens d'exercer une responsabilité qu'elle a déjà.

## 74.8 NIS 2, RGPD et ISO 27001 : comment ils s'emboîtent

Les trois se recoupent sans se confondre. Le RGPD protège les personnes à travers leurs données. NIS 2 protège la continuité de services dont la société dépend. ISO 27001 organise le management de la sécurité, sur un périmètre que l'on choisit. Une organisation qui conduit sérieusement son ISO 27001 a fait une grande partie du chemin vers NIS 2 : elle a une analyse de risques, une gouvernance, des audits et des preuves. Il lui reste à étendre le périmètre, à caler les délais de notification, à formaliser la formation des dirigeants et à renforcer la gestion des fournisseurs.

Une révision ciblée de NIS 2 est déjà en discussion à Bruxelles. Le 20 janvier 2026, la Commission a proposé, avec la refonte du Cybersecurity Act, une directive de simplification[^c11-csa2]. Rien n'est adopté, et ce projet ne justifie aucun attentisme.

## 74.9 Par où commencer, en dix actions

1. Déterminer son statut entité par entité, et garder la trace du raisonnement.
2. Se pré-enregistrer sur MesServicesCyber et désigner un point de contact.
3. Présenter le sujet à la direction et programmer sa formation.
4. Lister les activités, les systèmes et leurs responsables.
5. Mesurer l'écart avec ReCyF ou le règlement d'exécution, objectif par objectif.
6. Traiter d'abord ce qui protège du rançongiciel : authentification multifacteur, sauvegardes isolées et testées, correctifs, administration.
7. Écrire la procédure de notification et la tester avec un exercice de deux heures.
8. Classer les fournisseurs et revoir les contrats des plus critiques.
9. Construire un plan pluriannuel, budgété et approuvé par la direction.
10. Suivre la parution des décrets et ajuster.

## 74.10 Les vingt objectifs de ReCyF, traduits en preuves

Lire un référentiel ne dit pas par où le prendre. Le tableau suivant résume chaque objectif par la question qu'un contrôleur pourrait poser, et par ce qu'une entité bien préparée lui montrerait. Il condense le texte de la version 2.5 et ne le remplace pas[^c11-recyf2].

| N° | La question derrière l'objectif | Ce que l'on montre |
|:---:|---|---|
| 1 | Savez-vous quels systèmes soutiennent vos activités ? | Liste des activités, des systèmes et de leurs responsables ; motifs écrits des exclusions ; date de la revue annuelle |
| 2 | Qui dirige et qui décide ? | PSSI signée par le dirigeant exécutif, rôles, comptes rendus de comité, écarts avec échéance |
| 3 | De qui dépendez-vous ? | Carte des fournisseurs et des interconnexions, contacts, clauses, vérifications faites |
| 4 | Les personnes connaissent-elles leurs obligations ? | Charte opposable, programme de sensibilisation, procédure d'arrivée et de départ |
| 5 | Vos systèmes sont-ils connus et à jour ? | Inventaire, versions maintenues, délais de correction, mesures pour ce qui ne peut être corrigé |
| 6 | Qui peut entrer dans les locaux ? | Droits selon le besoin, registre des visiteurs, visites accompagnées |
| 7 | Une intrusion peut-elle se propager ? | Schéma des zones, filtrage qui refuse par défaut, points de passage contrôlés |
| 8 | Comment travaille-t-on à distance ? | Accès chiffrés, MFA (exigée des entités essentielles), disques chiffrés |
| 9 | Comment arrêtez-vous un code malveillant ? | Couverture de la protection ; pour une EE, seules les machines gérées se connectent |
| 10 | Chaque accès correspond-il à une personne ? | Comptes individuels, secrets par défaut changés, revue annuelle, désactivations |
| 11 | Les pouvoirs d'administration sont-ils isolés ? | Comptes réservés à cet usage, liste à jour, annuaire sécurisé pour une EE |
| 12 | Que faites-vous d'une alerte ? | Procédure, outils de signalement, fiches traitées, analyse des causes |
| 13 | Savez-vous restaurer ? | Procès-verbal annuel de restauration, copie protégée ; PCA, PRA et durées maximales pour une EE |
| 14 | Et si tout s'arrête ? | Procédure de crise, annuaire imprimé des personnes et des partenaires, retours d'expérience |
| 15 | L'avez-vous essayé ? | Au moins un exercice sur table ; programme sur trois ans pour une EE |
| 16 | La direction connaît-elle ses risques ? | Analyse de risques par système, plan de traitement, acceptation des risques résiduels |
| 17 | Qui vous a audités ? | Programme d'audit, rapports, suivi des corrections |
| 18 | Vos machines sont-elles durcies ? | Modèles de configuration, logiciels inutiles retirés |
| 19 | D'où administre-t-on ? | Postes et flux dédiés à l'administration |
| 20 | Qui regarde les journaux ? | Traitement sous 24 heures ouvrées au plus, conservation de trois mois au moins, amélioration suivie |

Les deux colonnes de droite de n'importe quel plan de mise en conformité peuvent partir de là : ce que l'on a déjà, ce qui manque. L'exercice prend deux jours avec les bonnes personnes, et donne à la direction une image plus juste qu'un pourcentage.

## 74.11 Quand un incident devient-il « important » ?

Pour les entreprises du numérique, le règlement d'exécution (UE) 2024/2690 a déjà fixé des seuils chiffrés[^c11-exec]. Ils ne valent officiellement que pour elles, mais donnent aux autres un repère en attendant les décrets.

| Critère | Seuil |
|---|---|
| Perte financière directe | Plus de 500 000 €, ou 5 % du chiffre d'affaires annuel si ce montant est inférieur |
| Secrets d'affaires | Exfiltration avérée ou possible |
| Personnes | Décès ou atteinte considérable à la santé |
| Intrusion | Accès non autorisé, soupçonné d'être malveillant, pouvant causer une perturbation grave |
| Répétition | Au moins deux incidents en six mois, de même cause apparente, qui atteignent ensemble le seuil financier |

Des critères propres à chaque service s'y ajoutent. Pour un **service de cloud**, l'incident est important si le service est totalement indisponible pendant plus de trente minutes, ou si sa disponibilité est limitée pendant plus d'une heure pour plus de 5 % des utilisateurs de l'Union, ou pour plus d'un million d'entre eux. Une maintenance programmée ne compte pas.

Appliquons ces critères à Néoforma. Une panne complète de quarante minutes causée par une mauvaise mise à jour dépasse le seuil : elle se notifie, sans qu'aucun attaquant soit en cause. Un compte d'administrateur utilisé depuis l'étranger se notifie également, même si rien n'a encore été volé. Un phishing bloqué par le filtre ne se notifie pas. Ces trois exemples, écrits à l'avance dans la procédure, évitent un débat en pleine nuit.

[^c11-loi]: Sénat, [dossier législatif de la loi relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité](https://www.senat.fr/dossier-legislatif/pjl24-033.html), loi n° 2026-1234 du 23 décembre 2026 ; [texte définitif](https://www.senat.fr/leg/tas26-045.html). Les numéros d'articles cités sont ceux de ce texte.
[^c11-msc]: ANSSI, [MesServicesCyber, page NIS 2](https://messervices.cyber.gouv.fr/nis2) : test, pré-enregistrement, déclaration d'incident.
[^c11-recyf]: ANSSI, [suivi des modifications de ReCyF, version 2.4 vers 2.5](https://messervices.cyber.gouv.fr/documents-ressources/20260317_NIS_V2_Suivi%20des%20modifications%20ReCyF%20v2.4%20vers%20v2.5-vfinale.pdf), 17 mars 2026 ; [présentation de l'ANSSI](https://numeum.fr/wp-content/uploads/2026/04/ANSSI-nis2-lancons-collectivement-la-dynamique-de-securisation.pdf).
[^c11-exec]: [Règlement d'exécution (UE) 2024/2690](https://eur-lex.europa.eu/eli/reg_impl/2024/2690/oj) du 17 octobre 2024.
[^c11-csa2]: Parlement européen, [fiche de procédure « Règlement sur la cybersécurité 2 »](https://oeil.europarl.europa.eu/oeil/fr/document-summary?id=1884092), 2026.
[^c11-recyf2]: ANSSI, [MesServicesCyber, documents relatifs à NIS 2](https://messervices.cyber.gouv.fr/nis2), Référentiel Cyber France, version 2.5 du 17 mars 2026 (document de travail).
