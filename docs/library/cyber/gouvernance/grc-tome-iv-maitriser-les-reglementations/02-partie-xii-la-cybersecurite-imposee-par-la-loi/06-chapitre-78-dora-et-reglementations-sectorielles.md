---
title: Chapitre 78 — DORA et réglementations sectorielles
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

## 78.1 Les textes qui s'imposent : vue d'ensemble

Un RSSI hérite rarement d'un seul texte. Le premier travail consiste à dresser la liste de ceux qui s'appliquent, avec pour chacun la raison, l'autorité et la preuve attendue.

| Texte | Qui est concerné | Autorité ou contrôle |
|---|---|---|
| RGPD | Tout organisme qui traite des données personnelles | CNIL |
| Loi Résilience / NIS 2 | Entités essentielles et importantes | ANSSI |
| DORA | Entités financières et leurs prestataires informatiques critiques | ACPR, AMF, autorités européennes |
| HDS | Hébergeurs de données de santé | Organismes certificateurs accrédités |
| PCI DSS | Tout acteur qui stocke, traite ou transmet des données de carte | Contrat avec les réseaux de cartes et la banque |
| Code de la défense, SIIV | Opérateurs d'importance vitale | ANSSI |
| IGI 1300, II 901 | Informations classifiées ; informations sensibles et Diffusion Restreinte | SGDSN, ANSSI, services enquêteurs |
| PSSIE, IGI 1337 | Administrations de l'État et établissements publics | Chaîne ministérielle, ANSSI |
| Loi SREN, article 31 | Données sensibles de l'État dans le cloud | Autorité ministérielle |
| Règlement sur l'IA | Fournisseurs et déployeurs de systèmes d'IA | Autorités nationales désignées |
| Cyber Resilience Act | Fabricants de produits numériques | Autorités de surveillance du marché |

## 78.2 DORA : la résilience numérique de la finance

DORA (Digital Operational Resilience Act, règlement (UE) 2022/2554) s'applique depuis le 17 janvier 2025 aux établissements financiers : banques, assurances, sociétés de gestion, prestataires de paiement, acteurs des crypto-actifs. Il concerne aussi, par ricochet ou directement, leurs prestataires informatiques. Contrairement à une directive, un règlement s'applique sans transposition.

Ses cinq piliers sont les suivants :

- **la gestion du risque informatique**, avec un cadre formalisé, validé par l'organe de direction et revu chaque année ;
- **la gestion des incidents**, avec une classification commune et une notification au régulateur ;
- **les tests de résilience**, dont des tests d'intrusion fondés sur la menace (TLPT), au moins tous les trois ans, pour les entités les plus importantes ;
- **la gestion des prestataires informatiques**, avec un registre de tous les contrats, des clauses obligatoires et une stratégie de sortie ;
- **le partage d'informations** sur les menaces, encouragé entre établissements.

La notification suit un rythme serré, fixé par le règlement délégué (UE) 2025/301[^c12-dora]. La notification initiale part au plus tard quatre heures après que l'incident a été classé majeur, et au plus tard 24 heures après sa détection. Le rapport intermédiaire suit dans les 72 heures, et le rapport final dans le mois. Le point difficile n'est pas l'envoi du formulaire, c'est la classification : il faut savoir en quelques heures combien de clients, combien de transactions et quels pays sont touchés.

Pour une entité financière, DORA prime sur NIS 2 : c'est une *lex specialis*. Un prestataire informatique qui sert des banques doit donc s'attendre à recevoir des clauses issues de DORA, même s'il n'est pas lui-même une entité financière. Le chapitre 114 suit l'un d'eux de la réception du contrat au premier audit.

## 78.3 HDS : héberger des données de santé

Tout hébergeur de données de santé recueillies à l'occasion d'activités de soins ou de suivi, pour le compte de tiers, doit être certifié **HDS**. Ce certificat n'est pas délivré par l'ANSSI. Il l'est par un organisme certificateur accrédité par le COFRAC ou son équivalent européen, sur la base d'un référentiel publié par le ministère de la Santé et l'Agence du numérique en santé. Il s'appuie sur ISO 27001 et y ajoute des exigences propres.

La **version 2** du référentiel est la seule valable depuis le 16 mai 2026. Elle a renforcé la transparence sur la localisation des données et sur l'exposition à des lois étrangères. Le décret n° 2026-209 du 24 mars 2026 va plus loin en matière de souveraineté[^c12-hds] : les données doivent être stockées dans l'Espace économique européen, et l'hébergeur doit indiquer les réglementations extra-européennes qui pourraient l'obliger à donner accès aux données. Une partie de ces dispositions est entrée en vigueur six mois après le reste, soit fin septembre 2026.

Un certificat se lit avec attention, car il porte sur des activités précises : mise à disposition des locaux, de l'infrastructure matérielle, de la plateforme, administration et exploitation, sauvegarde. Un hébergeur peut être certifié pour les locaux et pas pour l'infogérance. On demande donc le certificat, sa date et son périmètre, puis l'on vérifie que chaque maillon de la chaîne est couvert. Enfin, HDS certifie un hébergeur ; il ne dit rien de la sécurité de l'application que l'on y dépose.

## 78.4 PCI DSS : les données de carte bancaire

PCI DSS n'est pas une loi, c'est une norme imposée par contrat par les réseaux de cartes. La version en vigueur est la 4.0.1[^c12-pci]. Elle comporte douze exigences, très concrètes, et quatre niveaux de validation selon le volume de transactions : questionnaire d'auto-évaluation pour les plus petits, audit complet pour les plus grands. Certaines demandes sont chiffrées, comme la correction des vulnérabilités critiques sous un mois ou les scans externes trimestriels.

La meilleure stratégie est la **réduction du périmètre**. Une entreprise qui confie la saisie de la carte à un prestataire certifié et ne voit jamais passer le numéro sort presque tout son système d'information du champ. C'est l'exemple même du risque que l'on évite au lieu de le réduire.

## 78.5 Opérateurs d'importance vitale et systèmes sensibles

Les **opérateurs d'importance vitale** (OIV) sont désignés par l'État parce que leur défaillance menacerait la Nation. Leurs systèmes d'information d'importance vitale (SIIV) suivent depuis la loi de programmation militaire de 2013 des règles précises : homologation, cartographie, journalisation, détection par un prestataire qualifié, déclaration d'incident à l'ANSSI. La loi Résilience rénove ce dispositif ; ses dispositions sur les opérateurs entreront en vigueur par décret, au plus tard un an après sa promulgation (Ch.80).

L'**instruction interministérielle n° 901** fixe les règles de protection des systèmes qui traitent des informations sensibles, dont celles qui portent la mention Diffusion Restreinte. Elle concerne les administrations, mais aussi toute entreprise qui reçoit ce type d'information, par exemple un sous-traitant industriel de la défense. L'ANSSI l'accompagne d'un guide d'architecture dédié[^c12-dr].

L'**instruction générale interministérielle n° 1300** régit le secret de la défense nationale. Elle suppose des personnes habilitées, des locaux protégés, des équipements agréés et une homologation systématique. On ne s'improvise pas dans ce domaine : le premier réflexe est de prendre contact avec l'officier de sécurité.

## 78.6 Le RGS et les téléservices publics

Le **Référentiel général de sécurité** (RGS) encadre depuis 2010 les échanges électroniques entre les administrations et les usagers, et entre les administrations elles-mêmes. Un portail de paiement de la cantine y est soumis, tout comme une déclaration en ligne. Il impose notamment une analyse de risques, une homologation affichée aux usagers et des fonctions de sécurité reconnues.

Sa base juridique vient de changer. La loi du 23 décembre 2026 abroge les articles de l'ordonnance de 2005 sur lesquels il reposait, et confie au Premier ministre le soin de fixer des exigences spécifiques pour ces échanges, applicables aux administrations visées par NIS 2. L'intention, exposée dans les travaux parlementaires, est d'éviter un double dispositif tout en conservant le même périmètre technique[^c12-rgs]. En attendant les nouveaux textes, une administration a tout intérêt à maintenir ses pratiques : analyse de risques, homologation, produits et services qualifiés resteront demandés.

## 78.7 Règlement sur l'IA et Cyber Resilience Act

Le **règlement européen sur l'intelligence artificielle** classe les systèmes selon leur risque : pratiques interdites, haut risque, obligations de transparence, risque minimal. Un système à haut risque exige une gestion des risques, une gouvernance des données, une documentation technique, une supervision humaine et un niveau de cybersécurité adapté. Le calendrier a été modifié en juillet 2026 par le règlement (UE) 2026/1744 : l'essentiel des obligations sur le haut risque est repoussé au 2 décembre 2027[^c12-ia]. Pour la GRC, la priorité immédiate est un inventaire des usages, y compris ceux que personne n'a déclarés (Ch.34). Le cours « IA et sécurité » de la bibliothèque détaille le sujet.

Le **Cyber Resilience Act** (règlement (UE) 2024/2847) vise les fabricants de produits comportant des éléments numériques, logiciels compris. Depuis le 11 septembre 2026, ils doivent signaler sous 24 heures une vulnérabilité activement exploitée ; l'application générale est prévue pour le 11 décembre 2027[^c12-cra]. Un service purement SaaS relève plutôt de NIS 2, mais une application mobile ou un agent installé chez le client peut entrer dans le champ. Un acheteur, de son côté, y gagne un argument : exiger une durée de support et une politique de divulgation des vulnérabilités. Le chapitre 79 détaille ces obligations.

## 78.8 Le calendrier à garder sous les yeux

| Date | Échéance |
|---|---|
| 17 janvier 2025 | Application de DORA |
| 17 avril 2026 | Entrée en vigueur du décret sur les données sensibles de l'État dans le cloud |
| 16 mai 2026 | Seuls les certificats HDS version 2 sont valables |
| 2 août 2026 | Règles de transparence du règlement sur l'IA |
| 18 août 2026 | Application du règlement sur les preuves électroniques |
| 11 septembre 2026 | Signalement des vulnérabilités exploitées au titre du Cyber Resilience Act |
| 24 décembre 2026 | Publication de la loi Résilience, qui transpose NIS 2 |
| 12 janvier 2027 | Fin des frais de changement de fournisseur de cloud (règlement sur les données) |
| 28 février 2027 | MFA attendue sur les systèmes à enjeux de l'État |
| Courant 2027 | Décrets d'application de la loi Résilience attendus |
| 2 décembre 2027 | Obligations sur les systèmes d'IA à haut risque de l'annexe III |
| 11 décembre 2027 | Application générale du Cyber Resilience Act |
| 2 août 2028 | Obligations sur l'IA à haut risque intégrée à des produits réglementés |
| Fin 2028 | Conformité de toutes les entités NIS 2 visée par l'ANSSI, sans échéance dans la loi |

## 78.9 Trois textes européens que l'on oublie souvent

**Le règlement sur les données** (*Data Act*, règlement (UE) 2023/2854) s'applique depuis le 12 septembre 2025. Il intéresse la GRC par un point précis : le droit de quitter un fournisseur de cloud. Les contrats doivent organiser le changement, et les **frais de changement de fournisseur**, sortie des données comprise, sont interdits à partir du **12 janvier 2027**[^c12-data]. L'abonnement restant dû et une pénalité proportionnée de résiliation anticipée ne sont pas concernés. Le plan de sortie du chapitre 98 devient donc moins coûteux, à condition de relire les contrats en cours.

**Le règlement sur les preuves électroniques** (*e-evidence*, règlement (UE) 2023/1543) s'applique depuis le 18 août 2026[^c12-evid]. Une autorité judiciaire d'un État membre peut demander directement à un prestataire établi dans un autre État de produire des données pour une enquête pénale. La réponse est due sous **dix jours**, et sous **huit heures** en cas d'urgence. Un hébergeur ou un éditeur de services en ligne a besoin d'un point de contact, d'une personne capable de vérifier l'authenticité de la demande et d'une procédure validée par un juriste. Sans cela, le premier courrier reçu sera traité comme un hameçonnage, ou suivi trop vite.

**Le règlement sur l'identité numérique** (eIDAS révisé) met en place les portefeuilles européens d'identité. Une organisation qui identifie ses clients en ligne doit prévoir ce nouveau moyen de connexion. Le cours « Gestion des identités et des accès (IAM) » présente le sujet.

```mermaid
flowchart TB
    Q["Que protège le texte ?"] --> A["Les personnes<br/>RGPD"]
    Q --> B["Les services essentiels<br/>NIS 2, REC"]
    Q --> C["Les produits<br/>CRA, règlement IA"]
    Q --> D["Un secteur<br/>DORA, HDS, PCI DSS"]
```


Ce classement aide à s'orienter devant un nouveau sigle. On demande d'abord ce que le texte protège, puis qui il oblige, et enfin à partir de quand. Un même événement peut relever de plusieurs familles à la fois.

[^c12-dora]: [Règlement délégué (UE) 2025/301](https://eur-lex.europa.eu/eli/reg_del/2025/301/2025-02-20/eng) sur la notification des incidents majeurs.
[^c12-hds]: Ministère de la Santé, [un décret renforce les obligations des hébergeurs de données de santé](https://sante.gouv.fr/actualites-presse/presse/communiques-de-presse/article/un-decret-renforce-les-obligations-des-hebergeurs-de-donnees-de-sante-en), mars 2026.
[^c12-pci]: PCI Security Standards Council, [bibliothèque documentaire PCI DSS](https://www.pcisecuritystandards.org/document_library/).
[^c12-dr]: ANSSI, [Recommandations pour les architectures des SI sensibles ou Diffusion Restreinte](https://messervices.cyber.gouv.fr/guides/recommandations-pour-les-architectures-des-si-sensibles-ou-dr).
[^c12-rgs]: Sénat, [rapport n° 393 (2024-2025) de la commission spéciale](https://www.senat.fr/rap/l24-393/l24-393_mono.html), commentaire sur l'ordonnance de 2005 et le RGS.
[^c12-ia]: ActuIA, [état des obligations du règlement sur l'IA après l'omnibus 2026/1744](https://www.actuia.com/en/news/ai-act-obligations-in-force-and-delays-under-omnibus-2026-1744/), 2026.
[^c12-cra]: Commission européenne, [obligations de signalement du CRA](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting).
[^c12-data]: Parlement européen, [résumé du règlement sur les données](https://oeil.europarl.europa.eu/oeil/fr/procedure-document-summary/pdf?id=1770742) ; Datacenter Dynamics, [cloud switching fees to be prohibited in the EU from January 2027](https://datacenterdynamics.com/en/news/cloud-switching-fees-to-be-prohibited-in-the-eu-from-january-2027).
[^c12-evid]: Parlement européen, [résumé du règlement (UE) 2023/1543 sur les preuves électroniques](https://oeil.europarl.europa.eu/oeil/fr/procedure-document-summary/pdf?id=1754183).
