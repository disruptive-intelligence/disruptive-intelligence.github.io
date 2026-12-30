---
title: 'Chapitre 2 — Cadres et référentiels : la carte du territoire'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie I — Gouvernance de la sécurité
  - index.md
---

## 2.1 Vue d'ensemble

Chaque référentiel répond à un besoin différent, et le choix dépend de la taille, du secteur, des obligations et de la maturité. Avant de les passer en revue, il est utile de distinguer trois familles que l'on mélange souvent. Un **texte réglementaire** (RGPD, NIS 2, DORA) s'impose à ceux qu'il vise, sous peine de sanction. Une **norme** (ISO 27001) est volontaire, sauf quand un client l'exige par contrat ou qu'un texte s'appuie dessus. Un **guide** (hygiène de l'ANSSI, CIS Controls) aide à mettre en œuvre et ne donne lieu à aucun certificat.

**ISO 27001** est le standard international de certification d'un système de management de la sécurité de l'information (SMSI). Il comporte dix clauses, dont les sept dernières portent les exigences : contexte de l'organisme, leadership, planification, support, fonctionnement, évaluation des performances et amélioration. Le cycle PDCA (Plan, Do, Check, Act) en est le moteur : on planifie, on met en œuvre, on vérifie, on corrige. La certification s'obtient par un audit en deux étapes, suivi d'une surveillance annuelle et d'un renouvellement tous les trois ans (Ch.13). La norme fixe le « quoi », pas le « comment » : elle demande de traiter les risques, sans imposer un outil ni un niveau. La liberté de mise en œuvre est grande tant que le résultat est démontrable. La version en vigueur est celle de 2022, complétée en 2024 par un amendement qui demande de se poser la question du changement climatique dans l'analyse du contexte.

**ISO 27002**, dans sa version 2022, est le catalogue de 93 mesures de sécurité réparties en quatre thèmes : 37 organisationnelles, 8 liées aux personnes, 14 physiques et 34 technologiques. Ce sont les mêmes que celles de l'annexe A d'ISO 27001, mais accompagnées de conseils de mise en œuvre. On ne les applique pas toutes : l'analyse de risques guide la sélection, et la déclaration d'applicabilité (Ch.14) la documente.

**NIST CSF 2.0** (Cybersecurity Framework, février 2024) structure un programme de sécurité en six fonctions : Govern, ajoutée dans cette version, puis Identify, Protect, Detect, Respond et Recover[^c2-csf]. Il propose quatre niveaux d'auto-évaluation, de « Partial » à « Adaptive », et la notion de profil : on décrit l'état actuel, puis l'état visé, et l'écart entre les deux devient la feuille de route. C'est un excellent support de discussion avec une direction, parce que ses six verbes se comprennent sans formation.

**CIS Controls v8.1** rassemble 18 contrôles déclinés en mesures élémentaires et répartis en trois groupes de mise en œuvre[^c2-cis]. IG1 couvre l'hygiène de base que toute organisation devrait atteindre, IG2 ajoute une protection renforcée pour les structures qui gèrent des données sensibles, IG3 vise les organisations exposées à des attaquants avancés. IG1 est une très bonne rampe de démarrage quand on part de zéro : la liste est courte, concrète et ordonnée.

**MITRE ATT&CK vu GRC** n'est pas un référentiel de conformité mais une base de connaissance des techniques d'attaque. En rapprochant les mesures de sécurité des techniques qu'elles sont censées gêner, on repère les trous. C'est le pont entre la GRC et le SOC : le cours SOC utilise ATT&CK pour la détection, le cours GRC l'utilise pour la couverture des contrôles.

## 2.2 Comment choisir

On part toujours des obligations, puis des exigences des clients, et seulement ensuite des préférences.

- **Un client impose une certification par contrat** : ISO 27001, en vérifiant que le périmètre certifié couvre bien le service vendu.
- **L'entreprise relève du secteur financier européen** : DORA, souvent accompagné d'ISO 27001.
- **Elle héberge des données de santé en France** : HDS et RGPD.
- **Elle entre dans le champ de NIS 2** : la loi française et le Référentiel Cyber France (ReCyF), ou le règlement d'exécution européen pour certains acteurs du numérique (Ch.11).
- **C'est une administration de l'État ou un établissement public** : PSSIE, cadre de gouvernance de l'État et homologation (Ch.3 et 15).
- **Elle démarre sans contrainte particulière** : CIS Controls IG1 ou guide d'hygiène de l'ANSSI, avec NIST CSF pour présenter l'avancement.

En pratique, la plupart des organisations combinent plusieurs référentiels : ISO 27001 comme cadre de management, un guide d'hygiène pour les premières actions, EBIOS RM pour l'analyse de risques et NIST CSF pour le reporting. Le piège est de tenir autant de tableaux que de référentiels. On construit **un seul catalogue interne de mesures**, et l'on indique pour chacune quelles exigences elle satisfait. Une revue annuelle des accès répond ainsi en une fois à ISO 27001, au RGPD, à HDS et à NIS 2. L'annexe E donne une première table de correspondance, et l'ANSSI met en ligne un outil de comparaison entre ReCyF, ISO 27001, ISO 27002 et le règlement d'exécution de NIS 2.

## 2.3 Les guides de l'ANSSI : lesquels lire, et pour quoi faire

L'ANSSI est l'autorité nationale en matière de sécurité des systèmes d'information. Elle publie des dizaines de guides gratuits, aujourd'hui rassemblés sur le portail MesServicesCyber[^c2-msc]. Ils n'ont pas de valeur obligatoire par eux-mêmes, mais ils pèsent lourd : ils décrivent l'état de l'art français, servent de base aux audits et sont cités dans les marchés publics, dans les décisions de la CNIL et dans le référentiel lié à NIS 2. En cas de contentieux, expliquer pourquoi on s'en est écarté est plus facile que d'expliquer qu'on ne les connaissait pas.

**Pour démarrer.** Le *Guide d'hygiène informatique* expose 42 mesures, chacune avec un niveau standard et parfois un niveau renforcé[^c2-hygiene]. C'est le socle français : connaître le système d'information et ses utilisateurs, authentifier et contrôler les accès, sécuriser les postes et le réseau, administrer proprement, gérer le nomadisme, maintenir à jour, superviser et réagir. Les petites structures commencent plutôt par *La cybersécurité pour les TPE/PME en treize questions*. Enfin, les *mesures cyber préventives prioritaires* tiennent en quelques pages et répondent à la question « que faire tout de suite quand la menace monte ? ».

**Pour gouverner.** *Maîtrise du risque numérique, l'atout confiance*, écrit avec l'association des risk managers AMRAE, s'adresse aux dirigeants et propose une démarche en étapes pour installer la gestion du risque numérique[^c2-atout]. *La méthode EBIOS Risk Manager* est la référence pour l'analyse de risques (Ch.7), accompagnée de fiches méthodes par atelier. *L'homologation de sécurité des systèmes d'information* décrit la décision d'emploi d'un système (Ch.15). La *Cartographie du système d'information* explique comment construire les vues métier, applicative et technique dont toutes les autres démarches dépendent.

**Pour protéger.** Les guides sur l'administration sécurisée, sur l'authentification multifacteur et les mots de passe, sur Active Directory, sur la journalisation, sur l'interconnexion à Internet, sur la sauvegarde et sur le nomadisme donnent des recommandations numérotées. Cette numérotation est précieuse pour la GRC : on peut écrire dans une politique ou dans un contrat « conforme aux recommandations R1 à R12 du guide », ce qui est vérifiable, au lieu de « conforme à l'état de l'art », qui ne l'est pas.

**Pour réagir.** Trois guides couvrent la crise d'origine cyber : les clés d'une gestion opérationnelle et stratégique, l'organisation d'un exercice et la communication. La collection *Cyberattaques et remédiation* aide à piloter la reconstruction. Les fiches réflexes du CERT-FR, plus courtes, se suivent pas à pas le jour de l'incident.

**Pour se préparer à NIS 2.** La collection *ReCyF en pratique*, dont les premières fiches datent de décembre 2026, explique comment atteindre les objectifs du référentiel avec des exemples de mise en œuvre[^c2-fiches].

Un ingénieur y cherche une configuration, une direction y cherche une justification. Les deux lectures sont légitimes, et le travail du RSSI consiste à passer de l'une à l'autre : extraire d'un guide technique de quarante pages les cinq décisions qui demandent un arbitrage ou un budget.

## 2.4 Les visas de sécurité

reconnaître un produit ou un prestataire de confiance

L'ANSSI délivre aussi des **visas de sécurité**, c'est-à-dire des certifications et des qualifications attribuées à des produits et à des services après évaluation. La *certification* atteste qu'un produit résiste à un niveau d'attaque donné. La *qualification* va plus loin : elle signifie que l'État recommande la solution pour un usage précis, après évaluation de sa robustesse et de la confiance que l'on peut accorder à son fournisseur.

Les qualifications de prestataires portent des sigles qu'il faut savoir lire dans un appel d'offres :

| Sigle | Domaine | Quand y recourir |
|---|---|---|
| **PASSI** | Audit de sécurité | Tests d'intrusion, audits d'architecture, de configuration, de code, organisationnels |
| **PACS** | Accompagnement et conseil | Analyse de risques, préparation d'une homologation, architecture |
| **PDIS** | Détection d'incidents | Externaliser un SOC pour un système sensible |
| **PRIS** | Réponse à incident | Investigation, et depuis la version 3.3 de décembre 2026, pilotage de la remédiation |
| **PAMS** | Administration et maintenance | Confier l'infogérance de systèmes sensibles |
| **SecNumCloud** | Services cloud | Héberger des données sensibles à l'abri des lois extra-européennes |

La liste des solutions qualifiées évolue chaque mois. On consulte le catalogue officiel[^c2-catalogue] au lieu de se fier à une plaquette commerciale, et l'on vérifie trois points : la qualification est en cours de validité, elle couvre bien le service proposé, et c'est l'entité avec laquelle on signe qui la détient. « En cours de qualification » ne vaut pas qualification.

[^c2-csf]: NIST, [Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework), février 2024.
[^c2-cis]: Center for Internet Security, [CIS Controls v8.1](https://www.cisecurity.org/controls), juin 2024.
[^c2-msc]: ANSSI, [MesServicesCyber, catalogue des guides](https://messervices.cyber.gouv.fr/guides).
[^c2-hygiene]: ANSSI, [Guide d'hygiène informatique](https://messervices.cyber.gouv.fr/guides/guide-dhygiene-informatique).
[^c2-atout]: ANSSI et AMRAE, [Maîtrise du risque numérique, l'atout confiance](https://messervices.cyber.gouv.fr/guides/maitrise-du-risque-numerique-latout-confiance).
[^c2-fiches]: ANSSI, [Fiches pratiques ReCyF](https://messervices.cyber.gouv.fr/guides/fiches-pratiques-recyf), version 1.0, décembre 2026.
[^c2-catalogue]: ANSSI, [catalogue des produits et services certifiés, qualifiés et agréés](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf) ; [mise à jour du référentiel PRIS en version 3.3](https://cyber.gouv.fr/actualites/mise-a-jour-referentiel-pris/).

---
