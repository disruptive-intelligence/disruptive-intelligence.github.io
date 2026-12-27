---
title: Chapitre 17 — Banque, paiements, e-commerce et marketplaces
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie IV — Communications, arnaques et ingénierie sociale
  - index.md
---

## 17.1 Faux sites et faux espaces bancaires

- **Faux site marchand** : copie d'une enseigne sur un domaine proche (`soldes-decathlon.fr` au lieu de `decathlon.fr`). Signaux :
    - prix 40 à 70 % sous le marché ;
    - mentions légales absentes, SIRET introuvable ou appartenant à une autre société ;
    - paiement par virement seulement ;
    - site créé il y a quelques semaines (vérifiable avec un Whois) ;
    - avis tous excellents et tous récents.
- **Faux espace bancaire** : le lien mène à une copie, vos identifiants sont rejoués en direct sur le vrai site. Réflexe : passer par l'application ou un favori, jamais par un lien.

## 17.2 Fraude à la carte et au compte : vos droits

- **Agir** : bloquer la carte dans l'application, puis faire opposition et contester par écrit.
- **Carte toujours en votre possession, fraude en ligne** : la signaler sur **Perceval** (service-public.gouv.fr). Le récépissé appuie la demande de remboursement.[^q17-perceval]
- **Opération non autorisée** : la banque rembourse au plus tard le premier jour ouvrable suivant le signalement, sauf si elle soupçonne une fraude de votre part (art. L133-18 du Code monétaire et financier).
- **Elle ne peut refuser qu'en prouvant** la fraude ou la **négligence grave** (art. L133-19 et L133-23). Avoir validé dans l'application ne suffit pas à elle seule comme preuve.
    - Cass. com., 23 octobre 2024, n° 23-16.267 : pas de négligence grave pour un client trompé par l'affichage du numéro de sa banque.
    - Cass. com., 4 mars 2026, n° 24-19.588 : le juge doit rechercher si les messages reçus permettaient de suspecter la fraude.
- **En cas de refus** : réclamation écrite, puis **médiateur bancaire** (gratuit) si la réponse ne vient pas sous 15 jours, 35 au maximum, ou ne convient pas. Il se saisit dans l'année.[^q17-osmp]
- **Délai pour contester** une opération non autorisée : 13 mois. Plus c'est tôt, mieux c'est.

## 17.3 3-D Secure et validations

- La page de validation peut afficher un domaine qui **n'est pas celui de votre banque** (celui de son prestataire) : le domaine seul ne prouve donc rien, ni dans un sens ni dans l'autre.
- La validation fiable se fait **dans l'application de la banque**, qui affiche le commerçant et le montant.
- Un site qui demande le **code confidentiel à 4 chiffres** de la carte est toujours frauduleux.

## 17.4 Virements et IBAN

- **Vérification du bénéficiaire** : depuis octobre 2025, la banque compare le nom saisi et le titulaire de l'IBAN avant un virement dans la zone euro. Si elle signale une différence, **s'arrêter**.
- **IBAN modifié** : un escroc glissé dans un échange d'emails remplace le RIB de l'artisan, du notaire ou de l'agence.
    - Confirmer tout nouvel IBAN **de vive voix**, sur un numéro déjà connu.
    - Pour une grosse somme, faire d'abord un petit virement et vérifier sa réception.
- **Virement instantané** : l'argent part en quelques secondes et revient rarement. Baisser le plafond si on n'en a pas l'usage.

## 17.5 Leboncoin, Vinted, Marketplace

- **Faux vendeur** : « passons par un autre moyen de paiement ». Rester **sur la plateforme** : hors d'elle, plus de protection.
- **Faux acheteur** : « j'ai payé, cliquez ici pour recevoir l'argent ». On ne saisit jamais sa carte pour **recevoir** de l'argent.
- **Faux transporteur** : lien de livraison envoyé par message hors plateforme.
- **Faux trop-perçu** : l'acheteur « paie trop » et demande la différence, puis son paiement est annulé.
- **PayPal « entre proches »** : pas de protection de l'acheteur. À réserver aux vrais proches.

## 17.6 Manipulations commerciales (*dark patterns*)

- Essai gratuit qui bascule en abonnement, avec une annulation volontairement pénible.
- Cases pré-cochées.
- Faux compteurs d'urgence : « plus que 2 articles », « 15 personnes regardent ».
- Bandeaux de cookies où « Tout accepter » est énorme et « Refuser » caché.

## 17.bis — Abonnements et prélèvements récurrents : reprendre la main

- **Le problème** : l'essai à 0,99 € de l'an dernier facture 19,99 € par mois, et personne ne s'en souvient.
- **Inventorier**, au moins une fois par an :
    - application bancaire : mandats SEPA, paiements récurrents par carte ;
    - App Store ou Google Play : abonnements ;
    - PayPal : paiements automatiques.
- **Repérer les pièges** :
    - essai qui devient payant sans alerte ;
    - durée minimale d'un an reconduite tacitement ;
    - hausse de tarif annoncée dans un email qu'on ne lit pas ;
    - inscription en deux clics, résiliation par courrier recommandé.
- **Le droit de résilier** :
    - **Contrat pouvant être conclu en ligne** : il doit pouvoir être **résilié en ligne**, simplement, depuis 2023 (loi du 16 août 2022).[^q17-resil]
    - **Assurance auto et habitation** : résiliables à tout moment après un an (loi Hamon).
    - **Complémentaire santé individuelle** : à tout moment après un an également, en vertu d'une loi distincte de 2019.[^q17-mut]
    - **Télécoms** : sans frais une fois la période d'engagement terminée.
- **Prélèvement inconnu** :
    - prélèvement **autorisé** : remboursement sur demande pendant **8 semaines**, sans justification ;
    - prélèvement **non autorisé** : contestation pendant **13 mois** ;[^q17-osmp2]
    - faire bloquer le créancier par la banque. Beaucoup de banques permettent aussi une **liste blanche** : seuls les créanciers choisis peuvent prélever.
- **Notifications** pour chaque opération : elles révèlent les abonnements oubliés et les fraudes naissantes.
- **Carte virtuelle ou éphémère** pour les essais gratuits (proposée par Revolut, N26, BoursoBank, Hello bank! et d'autres).
    - Attention : la carte bloquée empêche le paiement, **pas la dette**. Il faut quand même résilier.

[^q17-perceval]: Service Public, [Fraude à la carte bancaire (Perceval)](https://www.service-public.gouv.fr/particuliers/vosdroits/R46526).
[^q17-osmp]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), fiches pratiques en annexe.
[^q17-osmp2]: Même rapport de l'Observatoire, fiche consacrée au prélèvement.
[^q17-resil]: DGCCRF, [Résilier ses contrats conclus sur internet est désormais plus facile](https://www.economie.gouv.fr/dgccrf/actualites-dgccrf/resilier-ses-contrats-conclus-sur-internet-est-desormais-plus-facile).
[^q17-mut]: Service Public, [Couverture maladie complémentaire (mutuelle)](https://www.service-public.gouv.fr/particuliers/vosdroits/F20314).

---

<a id="chapitre-18"></a>
