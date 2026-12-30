---
title: 'Chapitre 34 — Cas complet : homologuer un téléservice d''une administration'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

*Une métropole fictive de 300 000 habitants ouvre un service en ligne de demande d'aide à la rénovation des logements. Les usagers créent un compte, déposent un avis d'imposition, un devis et un RIB, puis suivent leur dossier.*

## 34.1 Cadrer, avant d'écrire une ligne de code

L'ouverture est prévue dans neuf mois. La cheffe de projet contacte le RSSI dès la note de cadrage, ce qui est la meilleure décision du projet. Ils répondent ensemble à quatre questions.

**L'homologation est-elle obligatoire ?** Oui. Il s'agit d'un téléservice, soumis de longue date aux règles applicables aux échanges électroniques avec les usagers, et la métropole est par ailleurs une entité essentielle au sens de la loi Résilience. **Qui signe ?** L'exécutif de la métropole, qui a délégué cette compétence au directeur général des services. Le directeur de l'habitat, un temps envisagé, connaît mieux le métier, mais ne dispose pas de l'autorité pour engager la direction informatique. **Quel périmètre ?** L'application, sa base, l'espace de stockage des pièces et l'interface d'instruction. L'authentification passe par FranceConnect, qui reste en dehors et se note comme dépendance. **Quelles données ?** Identité, revenus, coordonnées bancaires et justificatifs. Le DPO est associé, et une AIPD est engagée.

## 34.2 Choisir le niveau

Le comité examine les trois questions de criticité. Un arrêt de deux jours serait gênant, mais pas dramatique. La divulgation des avis d'imposition et des RIB de milliers de foyers causerait un préjudice sérieux et durable. L'altération d'un RIB détournerait une subvention. Le plus élevé des trois l'emporte : criticité **importante**. Le service est ouvert sur Internet, donc l'exposition est **totale**. La matrice donne une démarche **renforcée**.

## 34.3 Construire le dossier au fil du projet

| Mois | Étape du projet | Pièce produite |
|---|---|---|
| M1 | Cadrage | Périmètre, rôles, niveau de démarche, calendrier |
| M2 à M3 | Conception | Dossier d'architecture, ateliers 1 à 3 d'EBIOS RM |
| M3 | Marché d'hébergement | Exigences de sécurité, PAS du titulaire, localisation |
| M4 à M6 | Développement | Matrice de conformité, ateliers 4 et 5, revue de code |
| M6 | Recette | Procédures d'exploitation, plans de maintien |
| M7 | Audit | Test d'intrusion par un prestataire qualifié PASSI |
| M8 | Corrections | Plan d'action, plan de résilience, test de restauration |
| M8 | Comité | Avis motivé |
| M9 | Commission | Décision signée, puis ouverture |

L'analyse de risques retient quatre scénarios : le vol massif de pièces justificatives, le détournement d'une aide par modification d'un RIB, la compromission du compte d'un agent instructeur et l'indisponibilité à la veille d'une date limite. Le deuxième conduit à une mesure que personne n'avait envisagée : tout changement de RIB est confirmé par un second canal et suspend le paiement pendant 48 heures. C'est une règle métier, elle ne coûte presque rien et elle vaut mieux que plusieurs outils.

## 34.4 L'audit et ses conséquences

Le test d'intrusion révèle six constats. L'un est critique : en modifiant un numéro dans l'adresse, un usager connecté peut ouvrir la pièce d'un autre. La faute est banale, et ses effets auraient été désastreux. Elle est corrigée en quatre jours, puis revérifiée par l'auditeur. Quatre constats mineurs sont corrigés avant l'ouverture. Le dernier, l'absence d'alerte sur les consultations en masse par un agent, demande un développement de trois mois.

La direction propose d'ouvrir sans en parler, puisque « ce n'est qu'un point ». Le RSSI l'inscrit au contraire en première page du document d'accompagnement. Il propose une compensation : une revue hebdomadaire manuelle des consultations, et une limite au nombre de dossiers ouverts par jour et par agent.

## 34.5 La commission

La réunion dure cinquante minutes. La cheffe de projet présente le service en cinq minutes, le RSSI les risques en quinze, l'auditeur ses constats en dix. Le directeur général des services pose trois questions. Que se passe-t-il pour les usagers si les données sortent ? Qui regarde les alertes le week-end ? Que se passe-t-il si nous ouvrons un mois plus tard ?

La deuxième question n'a pas de bonne réponse. Personne ne regarde le week-end. Il demande qu'une astreinte soit mise en place avant l'ouverture et suspend sa signature. Une convention avec un centre de surveillance est signée en dix jours.

La décision finale autorise l'emploi du service pour **dix-huit mois**, sous une réserve à lever en quatre mois : l'alerte sur les consultations en masse. Elle énumère les conditions d'emploi, les risques acceptés et la date de la revue annuelle. L'attestation d'homologation est mise à disposition des usagers sur le site, comme il est d'usage pour un téléservice.

## 34.6 Après la signature

La réserve est levée au troisième mois, preuve à l'appui. À la revue annuelle, le RSSI signale deux changements : la connexion à un outil de l'État et le remplacement du prestataire de maintenance. Le premier modifie les flux et les données échangées. Il est considéré comme notable, et l'analyse de risques est mise à jour avant une nouvelle décision. Le second se traite par le PAS du nouveau titulaire et la suppression des comptes de l'ancien.

Six mois avant l'échéance, le comité prépare le renouvellement. Le dossier existe, il est à jour, et la reprise demande quatre jours de travail au lieu de quatre mois. Voilà ce que rapporte une homologation bien conduite.

**Et dans un ministère ?** La démarche est identique, avec d'autres acteurs. L'autorité qualifiée ou son délégué signe, le conseiller à la sécurité numérique anime, le fonctionnaire de sécurité des systèmes d'information est informé et peut alerter. La matrice de conformité s'appuie sur la politique ministérielle et la PSSIE. Si des données relèvent de l'article 31 de la loi SREN, l'hébergement doit répondre à ses exigences, et ce point se tranche avant le marché (Ch.27).

---
