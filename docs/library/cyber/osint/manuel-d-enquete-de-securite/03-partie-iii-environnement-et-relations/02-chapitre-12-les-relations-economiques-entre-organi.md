---
title: Chapitre 12 — Les relations économiques entre organisations
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie III — Environnement et relations
  - index.md
---

Au chapitre 8, on a identifié les intérêts de la personne. On regarde maintenant l'autre côté : les organisations. Deux sociétés peuvent être liées sans que leurs dirigeants se connaissent. Deux dirigeants peuvent être amis sans que leurs sociétés échangent un euro. Mélanger ces deux plans produit des soupçons faciles.

## 12.1 Sept formes de relation

| Relation | Trace habituelle | Force pour l'analyse |
|---|---|---|
| Contrat direct | Commande, facture, contrat | Forte |
| Sous-traitance | Déclaration de sous-traitance, avis d'attribution | Forte |
| Cotraitance | Acte d'engagement d'un groupement | Forte |
| Actionnariat | Statuts, comptes, déclarations | Forte si elle est datée |
| Dirigeant commun | Registre | Moyenne : prouve la personne, pas l'échange |
| Concurrence | Réponses aux mêmes consultations | Moyenne |
| Adresse commune | Registre | Très faible à elle seule |

La dernière ligne trompe souvent. Des centaines de sociétés partagent l'adresse d'un centre d'affaires ou d'un cabinet comptable. Une adresse commune est une raison de **poser une question**, jamais une relation établie.

## 12.2 Interroger sa propre organisation

Salomé envoie au service des achats une demande de quatre lignes.

> « Pouvez-vous m'indiquer si nous avons, depuis le 1er janvier 2022, une relation contractuelle, une consultation en cours ou un projet connu avec les sociétés suivantes : Cobaltine Conseil, Estuaire Capteurs, Fennel Maintenance ? Merci de préciser la nature, la période et l'ordre de grandeur annuel. Cette question s'inscrit dans une revue de conformité et ne préjuge de rien. »

La réponse arrive le lendemain. **Cobaltine** : cotraitante sur un marché portuaire depuis mai 2025, pour environ 180 000 euros par an, jusqu'en mai 2028. **Estuaire** : aucune relation ; un capteur présenté lors d'un salon. **Fennel** : a répondu à deux consultations, une perdue, une en cours d'examen, décision prévue en avril.

Trois informations nouvelles, dont une urgente : la consultation à laquelle participe Fennel se décidera **le mois de la prise de poste**. Aucune recherche en ligne ne l'aurait révélé.

## 12.3 Mesurer une dépendance

Une relation de 180 000 euros par an est-elle importante ? Pour Orvane, non. Pour Cobaltine, si son chiffre d'affaires atteint 600 000 euros, elle en représente **30 %**. L'une peut remplacer l'autre sans difficulté. L'autre ne survivrait peut-être pas à la rupture.

On calcule donc toujours la part de la relation **des deux côtés**. L'asymétrie indique qui a besoin de qui, et donc dans quel sens une pression pourrait s'exercer. Ici, Cobaltine a de bonnes raisons de souhaiter qu'un ancien président conserve de l'influence chez son client. Rien n'indique qu'elle l'ait tenté. La situation mérite seulement d'être organisée.

Le chiffre d'affaires vient des comptes déposés, lorsqu'ils sont publics. Beaucoup de petites sociétés demandent, comme la loi le leur permet, que leurs comptes restent confidentiels. On écrit alors « part inconnue », sans en faire un reproche.

## 12.4 Remonter une chaîne

Une relation peut être indirecte. Estuaire Capteurs ne vend rien à Orvane. Elle pourrait en revanche vendre un composant à un sous-traitant d'Orvane. On remonte la chaîne tant que chaque maillon est **documenté** et que l'influence du poste **demeure**.

Deux maillons suffisent presque toujours. Au troisième, on peut relier n'importe quelle entreprise à n'importe quelle autre. Celui qui présente un schéma à six étapes ne montre pas un risque ; il montre sa patience.

## 12.5 Les liens étrangers

Une société cliente se trouve à l'étranger, un investisseur aussi. Que doit-on en conclure ? Rien, à ce stade. Le commerce international est la règle, et la nationalité d'un partenaire n'est pas un indice de malveillance.

L'analyse devient pertinente lorsqu'un mécanisme précis apparaît : une loi étrangère qui permet d'exiger des données, un contrôle public sur une décision, une technologie soumise à autorisation d'exportation, une sanction internationale. On nomme **le mécanisme**, le texte et sa conséquence. On n'écrit jamais « pays sensible » sans plus d'explication. Le cours [Due diligence](../../../cti/due-diligence/index.md) consacre des chapitres entiers aux sanctions, à la propriété et aux liens avec des États.

## 12.6 Pas à pas : deux sociétés sont-elles en relation ?

La méthode suit cinq marches. On s'arrête dès que la question du mandat a reçu une réponse.

**Première marche, identifier.** On relève le numéro d'immatriculation des deux sociétés. Les noms commerciaux et les marques trompent.

**Deuxième marche, demander chez soi.** Achats, juridique, comptabilité. On demande les fournisseurs directs **et** les sous-traitants déclarés.

**Troisième marche, consulter les annonces publiques.** Marchés, partenariats annoncés, projets financés par des fonds publics. On note le rôle exact de chacun : titulaire, cotraitant, sous-traitant ou simple candidat.

**Quatrième marche, chercher une relation de propriété.** Actes, comptes, communiqués d'acquisition. On date chaque élément.

**Cinquième marche, conclure en une phrase.** « Du … au …, A a fourni … à B, selon … ». Si l'on ne parvient pas à écrire cette phrase, la relation n'est pas établie.

> **Exemple d'une conclusion négative bien écrite.** « Nous n'avons identifié aucune relation contractuelle directe entre Estuaire Capteurs et Orvane depuis le 1er janvier 2022, d'après le service des achats et les annonces publiques consultées le 29 janvier. Une relation par l'intermédiaire d'un sous-traitant non déclaré reste possible. »

La dernière phrase paraît affaiblir le résultat. Elle le rend exact. Elle permettra, si une relation apparaît un jour, de constater que l'analyse avait vu juste sur ses propres limites.

## 12.7 Exercice

**Mission.** Un candidat au poste de directeur logistique, Yanis Colbert, a possédé 40 % de la société Transbrume, vendus en 2024. Voici ce que vous trouvez. 1 : Transbrume et votre entreprise partagent un entrepôt loué au même propriétaire. 2 : Transbrume réalise la moitié de son chiffre d'affaires avec Mérival, votre transporteur principal. 3 : un article dit que Transbrume « travaille avec les grands noms du secteur ». 4 : la vente a été payée intégralement le jour même, selon l'acte remis. Le curriculum vitæ indique pourtant une vente « en 2025 ». Quelles relations retenez-vous et quel risque évaluez-vous ?

**Corrigé.** La première est un fait sans portée : deux locataires n'ont pas de relation entre eux. La deuxième établit une relation indirecte, à deux maillons, qui passe par un partenaire important. La troisième ne contient aucune information. La quatrième est décisive : le candidat n'a plus d'intérêt économique, puisqu'il ne reste ni action, ni somme à recevoir. L'écart d'une année vient peut-être de la publication de la vente ; on lui pose la question, et on retient la date de l'acte.

**Évaluation.** Intérêt actuel : aucun établi. Relation indirecte : établie. Conflit réel : non. Conflit apparent : possible, si un tiers se souvient que Yanis possédait Transbrume. Mesure proportionnée : une déclaration, et une information du directeur des achats pour la première année. Un déport complet serait excessif.
