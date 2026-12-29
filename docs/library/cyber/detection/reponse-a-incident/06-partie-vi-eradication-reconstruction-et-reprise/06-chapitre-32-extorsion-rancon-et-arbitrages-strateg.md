---
title: Chapitre 32 — Extorsion, rançon et arbitrages stratégiques
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 32.1 Le paysage de l'extorsion en 2025-2026

| Forme | Levier |
|---|---|
| **Simple** | Chiffrement |
| **Double** | Chiffrement et menace de publication |
| **Triple** | S'y ajoutent les clients, les salariés ou un déni de service |
| **Vol seul** | Aucune panne, uniquement la menace de publier |

- Au troisième trimestre 2026, **près de 80 %** des incidents suivis par Coveware se sont conclus sans paiement[^c32-cov].
- Le même rapport s'appuie sur la fuite des échanges d'un groupe d'extorsion : la promesse d'effacer les données ne peut pas être vérifiée, et la revente ou une nouvelle demande restent possibles après paiement.

## 32.2 Payer ou ne pas payer : les arguments

Les autorités françaises recommandent de **ne pas payer**.

| Question | Si la réponse est… |
|---|---|
| Peut-on restaurer ? | Oui : l'intérêt du paiement s'effondre |
| Des vies ou la survie de l'organisation sont-elles en jeu ? | Oui : la direction doit être conseillée, vite |
| Paye-t-on pour un outil de déchiffrement ? | Il peut être lent, incomplet ou défectueux |
| Paye-t-on pour le silence ? | Rien ne le garantit, les obligations de notification demeurent |
| Le groupe est-il sous sanctions ? | Le paiement peut être une infraction |
| Que dit l'assurance ? | Clause, accord préalable, plainte sous 72 h |

- Payer n'est pas interdit en soi en France. Les régimes de sanctions et les règles sur le financement du terrorisme s'appliquent.
- **Payer ne supprime pas l'accès** : l'éviction reste à faire.
- La décision revient à la direction, par écrit, avec son conseil juridique.

## 32.3 Si la décision est de payer

1. Prévenir les enquêteurs et l'assureur **avant** tout échange.
2. Passer par un négociateur professionnel. Personne d'interne n'écrit à l'attaquant.
3. Faire vérifier les sanctions européennes et américaines par un juriste.
4. Exiger une preuve : quelques fichiers déchiffrés, une liste des données volées.
5. Tester l'outil reçu sur des **copies**, dans un environnement isolé.
6. Tout conserver : échanges, adresses de portefeuille, montants.

Même sans intention de payer, le site de négociation donne des informations : volume annoncé, échantillons, compte à rebours. Seuls le prestataire ou les enquêteurs s'y connectent.

## 32.4 Gestion de la publication des données

- **Avant** : préparer les messages, la ligne téléphonique, la liste des personnes à prévenir.
- **Surveiller** le site de revendication par un prestataire.
- **Après publication** : faire récupérer et analyser les données dans un cadre validé par le juridique. Télécharger soi-même un fichier volé peut poser un problème de droit et de sécurité.
- **Comparer** à l'estimation de l'enquête, compléter la notification à la CNIL.
- **Changer** tout secret trouvé dans les fichiers publiés : mots de passe, clés, schémas réseau.

## 32.5 Fil rouge — BLACKTIDE : la rançon

> **🔍 BLACKTIDE — Épisode 32**
>
> PhantomCrypt demande 4,2 M€ en Bitcoin, avec un compte à rebours de 10 jours sur le portail de négociation. Le portail est professionnel : chat en direct, FAQ, démo de déchiffrement sur 3 fichiers gratuits.
>
> L'analyse de la direction : les sauvegardes offline (bandes) sont intactes — la production peut reprendre avec 6 jours de perte. Les données R&D exfiltrées (310 Go) seront publiées que la rançon soit payée ou non (pas de garantie de suppression). Les données RH (70 Go) seront publiées aussi. Le coût de la non-reprise est limité (les sauvegardes fonctionnent). Le coût réputationnel de la publication est réel mais gérable.
>
> **Décision : ne pas payer.** Documentée, signée par le CEO. Motifs : sauvegardes exploitables, pas de garantie sur les données, refus éthique de financer le crime. La rançon n'est pas couverte par l'assurance (exclusion contractuelle).
>
> J+11, à la fin du compte à rebours : PhantomCrypt publie les données sur son leak site. Le DPO notifie les 8 000 employés dont les données RH sont concernées. L'image de marque est impactée — 3 articles dans la presse spécialisée, 1 article dans un quotidien national. Le cours de bourse d'Arvantis baisse de 2,3 % avant de se stabiliser.

[^c32-cov]: Coveware, [The Silent Ransom Group leak shows why paying for silence fails](https://coveware.com/2026/10/the-silent-ransom-group-leak-shows-why-paying-for-silence-fails/), 28 octobre 2026. Échantillon : les dossiers traités par cette société.

---
