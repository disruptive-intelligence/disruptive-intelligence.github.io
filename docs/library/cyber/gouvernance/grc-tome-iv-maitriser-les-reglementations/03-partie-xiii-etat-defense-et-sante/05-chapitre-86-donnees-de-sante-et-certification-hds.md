---
title: Chapitre 86 — Données de santé et certification HDS
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIII — État, défense et santé
  - index.md
---

Une jeune entreprise propose un carnet de suivi pour patients diabétiques. Ses fondateurs ont choisi un grand fournisseur de cloud « certifié HDS ». Ils pensent le sujet réglé. Un hôpital leur demande : « Et vous, l'êtes-vous ? » Silence.

## 86.1 Qui doit être certifié

L'obligation repose sur l'article L. 1111-8 du code de la santé publique. On doit être certifié **HDS** si quatre conditions sont réunies : on héberge pour le compte d'autrui ; des données de santé à caractère personnel ; recueillies lors d'activités de prévention, de soins ou de suivi social et médico-social ; en réalisant une des activités du référentiel.

Ces activités sont au nombre de six : les sites physiques, l'infrastructure matérielle, l'infrastructure virtuelle, la plateforme d'hébergement d'applications, l'administration et l'exploitation du système, et la sauvegarde. Chaque acteur est certifié pour celles **qu'il réalise**. En octobre 2026, on comptait neuf organismes certificateurs et 421 certificats[^c86-ans].

Notre jeune entreprise administre elle-même l'application et la plateforme de ses clients. Selon le montage exact, elle peut donc avoir besoin de son propre certificat, même si les murs et les serveurs sont couverts par celui du fournisseur. Le schéma des responsabilités tranche, pas le logo.

Un hôpital qui héberge ses propres données, pour ses propres soins, n'entre pas dans ce cas. Il devient en revanche concerné s'il héberge celles d'un autre établissement.

## 86.2 Ce que demande le référentiel

On part d'une certification ISO 27001, dont le périmètre mentionne explicitement les données de santé. S'y ajoutent quinze exigences propres à intégrer au système, treize exigences sur les contrats et quatre sur la **souveraineté**.

Ces quatre dernières portent sur le stockage dans l'Espace économique européen, et sur la transparence : l'hébergeur doit dire à ses clients, et publier, à quels accès depuis un pays tiers et à quelles lois étrangères il est exposé. Il ne s'agit pas d'une interdiction générale des acteurs non européens. Il s'agit de savoir.

Le certificat dure trois ans, avec une surveillance chaque année. L'Agence du numérique en santé estime la préparation entre neuf et douze mois, selon la maturité de départ.

## 86.3 Une version qui évolue

Depuis le 16 mai 2026, seuls les certificats de la version 2 sont valables. Une version **2.1** intègre les suites de la loi SREN. Notifiée à la Commission européenne le 25 août 2026, elle devait être publiée au Journal officiel en décembre 2026, pour s'appliquer aux audits à partir de **mars 2027**. Les contrats devront alors comporter de nouvelles mentions. Au 2 janvier 2027, la publication n'était pas confirmée : la date se vérifie avant toute décision[^c86-v21].

## 86.4 Lire un certificat et un contrat

Quatre vérifications suffisent à éviter la plupart des mauvaises surprises. Le certificat figure-t-il sur la liste officielle de l'Agence ? Couvre-t-il les activités que vous achetez ? Est-il en cours de validité ? Le contrat décrit-il le périmètre, les dates du certificat, les prestations, les sous-traitants et les conditions de fin ?

Le tableau ci-dessous montre le travail sur la jeune entreprise.

| Activité | Qui la réalise | Certificat |
|---|---|---|
| Sites physiques, matériel, virtualisation | Fournisseur de cloud | Oui, vérifié |
| Plateforme d'hébergement | L'entreprise, à l'aide du cloud | **Manquant** |
| Administration et exploitation | L'entreprise | **Manquant** |
| Sauvegarde | Fournisseur de cloud, configurée par l'entreprise | À clarifier par écrit |

## 86.5 Le reste du paysage de la santé

La certification ne dit rien de la qualité de l'application, ni des droits des soignants. D'autres cadres s'en occupent : la politique générale de sécurité des systèmes d'information de santé, l'identité des patients et des professionnels, la messagerie sécurisée, et les règles propres aux dispositifs médicaux quand le logiciel aide à diagnostiquer ou à soigner.

Un règlement européen de 2025 crée l'**espace européen des données de santé**. Il facilite l'accès des patients à leurs données dans toute l'Union et encadre leur réutilisation pour la recherche. Son application commence en mars 2027 et s'étale sur plusieurs années[^c86-eeds]. Un éditeur de dossiers médicaux doit le suivre de près. Ses logiciels devront respecter un format d'échange commun.

## 86.6 Le jour de la panne

Un hôpital privé de son logiciel revient au papier. Les erreurs de médicament augmentent, les examens attendent. Dans la santé, la disponibilité et l'intégrité protègent des vies au même titre que le secret. Une analyse de risques qui ne parle que de fuite passe à côté de l'essentiel. Marine ouvre toujours la sienne par la même phrase : « Un infirmier, trois heures du matin, l'écran est noir. Que fait-il ? »

[^c86-ans]: Agence du numérique en santé, [Hébergement des données de santé : cadre applicable et évolutions](https://esante.gouv.fr/sites/default/files/media/document/20261007_ANS_SessionCollective_HDS%20v1.0.pdf), 7 octobre 2026.
[^c86-v21]: Agence du numérique en santé, [référentiel HDS v2.1, les évolutions à anticiper](https://esante.gouv.fr/index%2Ephp/actualites/referentiel-hds-v21-les-evolutions-anticiper-des-maintenant), et la présentation du 7 octobre 2026 pour le calendrier.
[^c86-eeds]: Ministère de la Santé, [Ce que prévoit le règlement EEDS](https://sante.gouv.fr/systeme-de-sante/numerique-en-sante/espace-europeen-des-donnees-de-sante-eeds/article/ce-que-prevoit-le-reglement-eeds) ; règlement (UE) 2025/327.
