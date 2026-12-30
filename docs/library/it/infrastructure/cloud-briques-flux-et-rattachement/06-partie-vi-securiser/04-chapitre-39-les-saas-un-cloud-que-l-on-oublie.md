---
title: Chapitre 39 — Les SaaS, un cloud que l'on oublie
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VI — Sécuriser
  - index.md
---

## 39.1 Combien en avez-vous ?

La réponse donnée par une direction informatique est presque toujours trop basse. Les équipes s'inscrivent seules, avec une adresse professionnelle et une carte bancaire. Les relevés de dépenses, les courriels de bienvenue et les journaux du proxy révèlent la réalité. HELIOMED en annonçait trente. Elle en a trouvé cent douze.

L'interdiction pousse au secret. On propose plutôt un chemin court : une page pour déclarer un outil, une réponse en cinq jours, et des critères connus.

## 39.2 Les réglages par défaut

Un SaaS est livré pour être *facile*, pas pour être sûr. On examine le partage public de documents, l'invitation d'externes, la création d'applications tierces, la durée des sessions, l'export massif et la conservation des journaux. Sur certains services, les journaux de sécurité sont réservés aux abonnements supérieurs. Il vaut mieux le découvrir avant l'achat.

## 39.3 Le consentement

« Cette application souhaite lire votre messagerie et vos fichiers. » L'utilisateur clique sur « Accepter ». Il vient de donner un **jeton** durable à un tiers. Changer son mot de passe n'y changera rien, et le second facteur n'a pas été contourné : il n'a simplement pas été concerné.

On interdit aux utilisateurs d'accorder seuls des droits étendus, on examine les demandes, et l'on révoque les applications inutilisées. Cette liste, dans la plupart des tenants, n'a jamais été lue par personne.

## 39.4 Le départ d'un outil

Un SaaS abandonné garde vos données, vos comptes et ses accès vers vos autres services. On ferme donc proprement : exporter, révoquer les jetons, supprimer les données, obtenir une confirmation et arrêter le paiement.

## 39.5 Un outil acheté, du début à la fin

L'équipe commerciale veut un outil de signature électronique. Voici comment HELIOMED traite désormais cette demande.

*Jour 1.* Une page recueille l'usage, les données concernées et le nombre d'utilisateurs. *Jour 2.* La sécurité examine la fédération, les journaux, les sous-traitants et les incidents connus. *Jour 3.* Le délégué à la protection des données vérifie la localisation et le contrat. *Jour 5.* La réponse arrive : oui, avec deux conditions.

L'outil est relié à l'annuaire avant la première signature. Le partage externe est limité. Une personne de l'équipe commerciale est responsable, et non l'informatique. Une date de revue est inscrite au contrat, trois mois avant son renouvellement automatique.

Cette rapidité a un effet inattendu. Les équipes demandent, puisque demander est devenu plus simple que de se cacher.

## 39.6 Les liens entre outils

Le danger des SaaS tient moins à chacun qu'à leurs *connexions*. L'outil de signature accède au stockage de documents. L'assistant de réunion lit les agendas. Le tableau de bord aspire les ventes. On finit avec une toile de jetons durables, que l'affaire Salesloft Drift a révélée au grand jour.

On dessine cette toile une fois par an. Pour chaque lien, on note le sens, les droits, la date et le dernier usage. On retire d'abord ceux qui ne servent plus. On réduit ensuite ceux qui lisent « tout » alors qu'un dossier suffirait.

## 39.7 Surveiller l'usage

Un éditeur de SaaS fournit, dans le meilleur des cas, un journal des connexions, des exports et des changements de réglage. On envoie au moins ces trois catégories vers l'outil de détection. L'événement le plus révélateur est l'**export massif**, surtout la nuit, depuis un nouvel appareil, ou dans le mois qui précède un départ.
