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

Ce chapitre parle d'argent, et donc aussi de droits. Beaucoup de victimes renoncent à un remboursement auquel elles auraient pu prétendre, simplement parce qu'elles ignorent qu'il existe. Connaître quelques règles change la conversation avec la banque.

## 17.1 Faux sites et faux espaces bancaires

Un **faux site marchand** copie un site légitime sur un domaine proche (`soldes-decathlon.fr` au lieu de `decathlon.fr`). Les photos, les prix barrés et le service client sont là ; seule la livraison ne viendra pas. Plusieurs signaux, réunis, ne trompent guère :

- des prix systématiquement 40 à 70 % sous le marché (« trop beau pour être vrai » est presque toujours vrai) ;
- des mentions légales absentes, un numéro SIRET introuvable ou appartenant à une autre société ;
- un paiement par virement seulement ;
- un site créé il y a quelques semaines, ce que montre une recherche Whois ;
- des avis tous excellents, et tous récents.

Le **faux espace bancaire** est plus dangereux. Un lien mène à une page identique à celle de la banque, et vos identifiants sont rejoués en direct sur le vrai site, pendant que vous patientez devant un écran « vérification en cours ». Le réflexe : ne JAMAIS accéder au site de la banque via un lien, toujours passer par l'application officielle ou un favori.

## 17.2 Fraude à la carte et au compte : vos droits

La **fraude à la carte bancaire** est l'utilisation de votre carte sans votre consentement. On commence par la bloquer dans l'application, ce que la plupart des banques permettent en un geste, puis on fait opposition et l'on conteste par écrit. Si la carte est toujours en votre possession et que la fraude a eu lieu en ligne, la signaler aussi sur **Perceval** (service-public.gouv.fr). Le récépissé appuie la demande de remboursement.[^q17-perceval]

**Ce que dit la loi.** Pour une opération que vous n'avez pas autorisée, la banque rembourse au plus tard le premier jour ouvrable suivant le signalement, sauf si elle soupçonne une fraude de votre part (art. L133-18 du Code monétaire et financier). Elle ne peut refuser qu'en **prouvant** la fraude ou la **négligence grave** (art. L133-19 et L133-23). Avoir validé dans l'application ne suffit pas à soi seul comme preuve.

Les tribunaux ont précisé cette notion, et deux décisions méritent d'être connues :

- Cass. com., 23 octobre 2024, n° 23-16.267 : pas de négligence grave pour un client trompé par l'affichage du numéro de sa banque.
- Cass. com., 4 mars 2026, n° 24-19.588 : le juge doit rechercher si les messages reçus permettaient de suspecter la fraude.

La première protège, la seconde nuance : un client qui a reçu un avertissement très clair et l'a ignoré peut perdre. D'où l'intérêt de garder les messages et de raconter précisément ce qui s'est passé.

**En cas de refus**, envoyer une réclamation écrite. Si la réponse ne vient pas sous 15 jours, 35 au maximum, ou ne convient pas, saisir le **médiateur bancaire**, gratuitement, dans l'année.[^q17-osmp] Le délai pour contester une opération non autorisée est de 13 mois, mais plus c'est tôt, mieux c'est.

## 17.3 3-D Secure et validations

La validation d'un achat en ligne, appelée 3-D Secure, a longtemps été associée à un conseil simple : vérifier que la page se trouve sur le domaine de sa banque. Ce conseil ne tient plus. La page peut afficher un domaine qui **n'est pas celui de votre banque**, mais celui de son prestataire : le domaine seul ne prouve donc rien, ni dans un sens ni dans l'autre.

La validation fiable se fait **dans l'application de la banque**, qui affiche le commerçant et le montant. Il suffit de les lire, vraiment, avant d'appuyer. Et un site qui demande le **code confidentiel à 4 chiffres** de la carte est toujours frauduleux : ce code ne sert qu'au distributeur et au terminal.

## 17.4 Virements et IBAN

Un virement est l'équivalent d'un billet donné de la main à la main : une fois parti, il revient rarement. Depuis octobre 2025, une protection utile existe pourtant. La banque compare le nom saisi et le titulaire de l'IBAN avant un virement dans la zone euro. Si elle signale une différence, **s'arrêter**, même si le destinataire a une explication toute prête.

L'**IBAN modifié** reste l'une des fraudes les plus coûteuses pour un particulier. Un escroc glissé dans un échange d'emails remplace le RIB de l'artisan, du notaire ou de l'agence, au moment exact où l'on attend une facture. Tout nouvel IBAN se confirme donc **de vive voix**, sur un numéro déjà connu. Pour une grosse somme, faire d'abord un petit virement et vérifier qu'il est bien arrivé.

Le **virement instantané** supprime le peu de temps qui restait pour réagir, puisque l'argent part en quelques secondes. Si l'on n'en a pas l'usage, baisser son plafond dans l'application est une précaution simple.

## 17.5 Leboncoin, Vinted, Marketplace

Entre particuliers, la plateforme sert d'arbitre : elle garde l'argent jusqu'à la livraison et tranche les litiges. Presque toutes les arnaques commencent donc par une bonne raison d'en **sortir**.

Le **faux vendeur** propose un autre moyen de paiement : « mon lien est plus simple, passons par un virement ». Hors de la plateforme, il n'y a plus de protection. Le **faux acheteur**, lui, vous envoie un lien : « j'ai payé, cliquez ici pour recevoir l'argent ». Or on ne saisit jamais sa carte pour **recevoir** de l'argent. Le **faux transporteur** envoie le même genre de lien au nom d'une société de livraison.

Le **faux trop-perçu** est plus subtil : l'acheteur « paie trop » et demande de lui rendre la différence, puis son propre paiement est annulé. Quant à PayPal, l'option **« entre proches »** n'offre aucune protection à l'acheteur. Un vendeur inconnu qui l'exige « pour éviter les frais » vous demande en fait de renoncer à tout recours.

## 17.6 Manipulations commerciales (*dark patterns*)

Tout n'est pas illégal, mais certaines interfaces sont dessinées pour vous faire prendre une décision que vous n'auriez pas prise. On les appelle des *dark patterns*, et les reconnaître suffit presque à les désamorcer.

Le plus coûteux est l'**abonnement caché** : un essai gratuit de 7 jours bascule en prélèvement automatique de 49,99 € par mois si l'on n'annule pas avant, et l'annulation est volontairement pénible. Viennent ensuite les **cases pré-cochées** (« je souhaite recevoir des offres de nos partenaires »), puis les **faux compteurs d'urgence** : « plus que 2 articles à ce prix ! », « 15 personnes regardent ce produit en ce moment », des chiffres souvent fictifs. Les **bandeaux de cookies** suivent la même logique, avec un « Tout accepter » en gros bouton vert et un refus caché en petit lien gris.

On y retrouve les leviers du chapitre 3, l'urgence et la fatigue surtout, employés cette fois par des entreprises parfaitement légales.

## 17.bis — Abonnements et prélèvements récurrents : reprendre la main

Au-delà des dark patterns à l'inscription, il y a la dérive lente des abonnements. Un foyer moyen accumule des abonnements actifs : streaming vidéo et musique, applications, cloud, presse, salle de sport, box mensuelle, services bancaires, assurances complémentaires. Beaucoup sont oubliés et continuent de prélever — l'essai à 0,99 € de l'an dernier facture aujourd'hui 19,99 €/mois.

**Inventorier** : la liste des prélèvements récurrents est visible dans l'app bancaire (« mandats SEPA », « abonnements »), dans les paramètres de l'App Store / Google Play (achats récurrents), et dans les paramètres PayPal (paiements automatiques). À faire au moins une fois par an — idéalement tous les 6 mois.

**Repérer les pièges fréquents** : essais gratuits qui basculent en payant sans alerte, abonnements à durée minimale (1 an) renouvelés tacitement, augmentations de tarif unilatérales (le service informe, l'utilisateur n'agit pas, le nouveau tarif s'applique), services dont l'annulation nécessite un appel téléphonique ou un courrier recommandé alors que l'inscription se fait en deux clics.

**Le droit de résiliation** : depuis la loi du 16 août 2022 et son décret d'application (juin 2023), tout contrat pouvant être conclu en ligne doit pouvoir être **résilié en ligne**, simplement, par une fonction prévue pour cela.[^q17-resil] Si un service vous demande un courrier recommandé pour résilier alors que vous l'avez souscrit en ligne, c'est non conforme. Les **assurances auto et habitation** sont résiliables à tout moment après un an (loi Hamon). La **complémentaire santé individuelle** l'est également, en vertu d'une loi distincte de 2019.[^q17-mut] Pour les **télécoms**, la résiliation est sans frais une fois la période d'engagement terminée.

**Surveillance bancaire** : activer les notifications de prélèvement dans l'app bancaire (chaque opération déclenche une notification) — ça révèle immédiatement les prélèvements oubliés et les fraudes naissantes.

Face à un **prélèvement inconnu**, deux délais sont à connaître. Un prélèvement que l'on avait **autorisé** est remboursé sur simple demande pendant **8 semaines**, sans justification. Un prélèvement **non autorisé** se conteste pendant **13 mois**.[^q17-osmp2] Dans les deux cas, faire bloquer le créancier par la banque. Beaucoup d'établissements permettent aussi une **liste blanche** : seuls les créanciers que vous avez choisis peuvent prélever.

**Carte virtuelle / éphémère** pour les essais gratuits : Revolut, N26, BoursoBank, Hello bank! et d'autres proposent des cartes virtuelles à usage unique ou plafonnées. Utiliser une carte virtuelle pour les essais gratuits évite un prélèvement surprise. Attention toutefois : la carte bloquée empêche le paiement, **pas la dette**. Il faut quand même résilier.

[^q17-perceval]: Service Public, [Fraude à la carte bancaire (Perceval)](https://www.service-public.gouv.fr/particuliers/vosdroits/R46526).
[^q17-osmp]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), fiches pratiques en annexe.
[^q17-osmp2]: Même rapport de l'Observatoire, fiche consacrée au prélèvement.
[^q17-resil]: DGCCRF, [Résilier ses contrats conclus sur internet est désormais plus facile](https://www.economie.gouv.fr/dgccrf/actualites-dgccrf/resilier-ses-contrats-conclus-sur-internet-est-desormais-plus-facile).
[^q17-mut]: Service Public, [Couverture maladie complémentaire (mutuelle)](https://www.service-public.gouv.fr/particuliers/vosdroits/F20314).

---

<a id="chapitre-18"></a>
