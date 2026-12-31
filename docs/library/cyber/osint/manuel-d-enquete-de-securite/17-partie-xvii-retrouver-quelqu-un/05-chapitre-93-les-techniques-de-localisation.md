---
title: Chapitre 93 — Les techniques de localisation
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVII — Retrouver quelqu'un
  - index.md
---

précision, erreurs et droit

Au cinéma, un point rouge clignote sur une carte. Dans la réalité, on obtient une zone, une heure approximative et un objet. **On ne localise presque jamais une personne : on localise un téléphone, une carte ou une voiture.**

## 93.1 Ce que chaque trace dit vraiment

| Trace | Ce qu'elle établit | Ordre de grandeur | L'erreur à éviter |
|---|---|---|---|
| Antenne de téléphonie | Un appareil était dans la zone couverte | De quelques centaines de mètres en ville à une vingtaine de kilomètres en zone isolée | Lire l'adresse de l'antenne comme celle de la personne |
| Satellites (GPS) | Position d'un appareil à l'air libre | Quelques mètres | Oublier les immeubles, les tunnels et l'heure du relevé |
| Wi-Fi, Bluetooth | Proximité d'une borne ou d'un autre appareil | Quelques dizaines de mètres | Une borne peut avoir déménagé |
| Adresse IP | Un abonnement ou un réseau | Une ville, parfois fausse | Confondre l'utilisateur, l'abonné et un réseau privé virtuel |
| Paiement par carte | Une carte a servi dans un commerce | Un lieu précis | L'heure d'enregistrement peut être décalée ; la carte peut être prêtée |
| Lecture de plaque | Un véhicule est passé | Un point précis | Le conducteur est inconnu ; une plaque se copie |
| Caméra | Une silhouette, un trajet | Un point précis | Horloge mal réglée, ressemblance |
| Photographie | Un lieu et parfois une heure | Variable | La date de publication n'est pas celle de la prise de vue |

Les chiffres sur les antennes viennent d'une question écrite à l'Assemblée nationale sur les appels d'urgence.[^t4-aml-an] On retient l'ordre de grandeur, qui varie avec le relief et le réseau.

La dernière ligne relève des sources ouvertes. Elle consiste à reconnaître un lieu à partir d'indices visibles : relief, panneaux, architecture, ombres. Le cours [OSINT — cours complet](../../osint-cours-complet/index.md) lui consacre un chapitre. On l'applique à un **événement** ou à une image à vérifier, et non aux vacances d'un particulier.

## 93.2 Combiner des traces

Une trace seule trompe. Trois traces indépendantes, ordonnées dans le temps, racontent un déplacement.

Un appareil capte l'antenne A à 9 h 12, une carte est utilisée à la gare à 9 h 31, une caméra montre un manteau bleu sur le quai à 9 h 38. L'ensemble devient plausible. On contrôle encore trois points. Les horloges sont-elles accordées ? Le trajet est-il **possible** dans le temps donné ? Existe-t-il une trace incompatible, par exemple un appel passé ailleurs à 9 h 33 ?

On rédige ensuite prudemment : « L'appareil et la carte de M. X se trouvaient à la gare vers 9 h 30. La personne visible à 9 h 38 lui ressemble. » On n'écrit pas « M. X a pris le train ».

## 93.3 Quand l'État peut localiser

**Pour une urgence.** Quand on appelle les secours, un téléphone récent peut transmettre automatiquement sa position, si le centre d'appel est équipé. Le système s'appelle *Advanced Mobile Location*.[^t4-aml]

**Pour une enquête judiciaire.** La loi permet de suivre en temps réel un téléphone, un véhicule ou un objet. Le régime issu de la réforme de 2019 en donne la logique.[^t4-geo] La mesure est possible pour un crime ou un délit puni d'au moins trois ans d'emprisonnement, et pour rechercher une personne disparue ou en fuite. Le procureur peut l'autoriser pour **huit jours**, ou **quinze** pour les faits les plus graves, une disparition ou une fuite. Au-delà, il faut un juge, mois par mois. Dans une information judiciaire, le juge d'instruction autorise quatre mois, renouvelables. L'ensemble ne dépasse pas un an, ou deux pour la criminalité organisée. Chaque décision est motivée par des faits.

**Pour le renseignement.** La loi distingue la géolocalisation d'un téléphone par l'opérateur, la pose d'une **balise**, et l'appareil qui imite une antenne pour identifier les téléphones proches.[^t4-cnctr] Chacune suppose l'autorisation décrite au chapitre 26. En 2025, les services ont formulé 2 317 demandes de balisage et 678 demandes concernant ces fausses antennes.

## 93.4 Quand un particulier localise

Enregistrer ou transmettre la position d'une personne **sans son consentement** est un délit. L'article 226-1 du code pénal prévoit un an d'emprisonnement et 45 000 euros d'amende, et deux ans et 60 000 euros lorsque l'auteur est le conjoint ou le partenaire. Une balise dans un sac, une application cachée dans un téléphone ou un traceur sous une voiture entrent dans ce cadre. Un enquêteur privé n'a aucun droit supplémentaire. Le consentement doit être réel : un partage de position accepté par peur n'en est pas un.

Révéler où se trouve une personne dans le but de l'exposer à un risque est également puni par l'article 223-1-1 du même code.

Un employeur peut équiper des véhicules, pour un motif précis, après information des salariés et dans les limites fixées par la CNIL. Il ne suit pas quelqu'un en dehors de son temps de travail.

## 93.5 Exercice

**Mission.** Dans un dossier fictif, un enquêteur écrit : « À 22 h 04, le suspect était au 14, rue des Tanneurs, comme le prouve son téléphone. » La pièce jointe indique : « 22 h 04, antenne située 14, rue des Tanneurs, secteur nord, rayon estimé 900 m ». Un ticket de caisse porte 21 h 58, à quatre kilomètres, payé avec sa carte. Que corrigez-vous ? Que demandez-vous ?

**Corrigé.** L'adresse est celle de l'**antenne**. On écrit : « À 22 h 04, le téléphone attribué à M. X utilisait une antenne dont le secteur couvre environ 900 mètres au nord de la rue des Tanneurs. » Le ticket pose un second problème : le commerce se trouve à quatre kilomètres de l'antenne, donc à un peu plus de trois kilomètres de la limite du secteur. Parcourir trois kilomètres en six minutes demande une moyenne de **30 km/h** : possible en voiture, impossible à pied. On demande la vérification des deux horloges, la vidéo du commerce, et l'identité de celui qui tenait la carte. Le téléphone et la carte étaient peut-être avec deux personnes différentes.

[^t4-aml-an]: Assemblée nationale, [question écrite n° 26994, 15e législature](https://questions.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE26994.pdf) sur la localisation des appels d'urgence.
[^t4-aml]: European Emergency Number Association, [*Advanced Mobile Location*](https://eena.org/our-work/eena-special-focus/advanced-mobile-location/).
[^t4-geo]: Ministère de la Justice, [circulaire JUSD1915381C](https://www.justice.gouv.fr/sites/default/files/migrations/portail/bo/2019/20190612/JUSD1915381C.pdf) présentant les dispositions de la loi du 23 mars 2019, partie 1.3. À vérifier dans la version en vigueur.
[^t4-cnctr]: CNCTR, [*Les techniques de renseignement*](https://www.cnctr.fr/techniques-de-renseignement), et 10e rapport d'activité 2025.
