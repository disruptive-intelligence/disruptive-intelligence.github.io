---
title: Chapitre 43 — Les textes à connaître
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VII — Décider et gouverner
  - index.md
---

## 43.1 Une carte, pas un code

| Texte | Vous concerne si | Ce qu'il demande pour le cloud |
|---|---|---|
| **RGPD** | Vous traitez des données personnelles | Contrat de sous-traitance, sécurité, encadrement des transferts |
| **NIS 2** | Vous êtes une entité essentielle ou importante | Maîtrise des risques et des fournisseurs, notification |
| **DORA** | Vous êtes une entité financière | Registre des prestataires, clauses, stratégie de sortie |
| **HDS** | Vous hébergez des données de santé pour un tiers | Hébergeur certifié ; stockage dans l'Espace économique européen |
| **Data Act** | Vous achetez ou vendez du cloud | Changement de fournisseur, portabilité |
| **Loi SREN, article 31** | Vous êtes une administration de l'État ou un organisme visé | Protection renforcée de certaines données |

En France, la loi qui transpose NIS 2 a été promulguée le 23 décembre 2026, et ses décrets restent attendus. La version 2 du référentiel HDS impose que les données de santé soient physiquement conservées dans l'Espace économique européen[^c43-hds]. Une version 2.1 était annoncée pour la fin de l'année 2026 : vérifiez laquelle s'applique au moment où vous lisez.

## 43.2 Ce que le certificat du fournisseur prouve

Un fournisseur affiche vingt certifications. Elles attestent *sa* partie. Pour la vôtre, elles ne prouvent rien. Une application non conforme hébergée chez un fournisseur certifié reste non conforme.

On demande donc le **périmètre** du certificat, le nom des services et des régions couverts, la date, et le document qui répartit les responsabilités. Le cours [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) développe cette démarche.

## 43.3 Les données personnelles dans le cloud

Le client reste **responsable de traitement**. Le fournisseur est son **sous-traitant**. Un contrat précise l'objet, la durée, les mesures de sécurité, les sous-traitants ultérieurs, l'aide en cas de demande d'une personne et le sort des données à la fin.

Un transfert hors de l'Union européenne se produit plus souvent qu'on ne le croit. Une donnée stockée à Paris, mais consultée par une équipe de support située en Inde, est transférée. On demande donc aussi *d'où* le support intervient, et si un accès peut être limité à l'Europe.

Vers les États-Unis, le cadre adopté en 2023 autorise les transferts vers les entreprises qui y adhèrent. Le Tribunal de l'Union européenne l'a validé en septembre 2025, et un pourvoi est en cours. Deux cadres antérieurs ont été annulés. Une organisation prudente note donc quels traitements en dépendent, afin de réagir vite si l'histoire se répétait.

## 43.4 Le dossier de preuves

Un auditeur demande : « comment garantissez-vous que les stockages ne sont pas publics ? » Une réponse faible montre une procédure. Une réponse forte montre la règle d'organisation qui l'interdit, le résultat du contrôle de la nuit et l'historique des trois exceptions.

Le cloud rend cette seconde réponse facile, puisque tout est interrogeable. On rassemble les preuves *en continu* plutôt qu'en trois semaines de panique. Une même preuve sert souvent à plusieurs textes : la revue des droits intéresse aussi bien le RGPD que NIS 2, l'ISO 27001 ou un client exigeant.

## 43.5 Une question à la fois

Face à un nouveau texte, on suit toujours le même chemin. Suis-je concerné, et à quel titre ? À partir de quelle date ? Qu'est-ce que je fais déjà ? Que manque-t-il ? Que dois-je demander à mes fournisseurs ? Ces cinq réponses tiennent sur deux pages. Elles évitent deux excès : l'inaction, et l'achat précipité d'un outil « de mise en conformité ».

[^c43-hds]: CMS Francis Lefebvre, *Nouveau référentiel de certification des hébergeurs de données de santé*. https://cms.law/fr/fra/news-information/nouveau-referentiel-de-certification-des-hebergeurs-de-donnees-de-sante-hds
