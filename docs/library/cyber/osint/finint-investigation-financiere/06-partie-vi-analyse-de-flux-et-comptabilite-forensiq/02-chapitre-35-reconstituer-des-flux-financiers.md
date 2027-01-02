---
title: Chapitre 35 — Reconstituer des flux financiers
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie VI — Analyse de flux et comptabilité forensique
  - index.md
---

## Objectif du chapitre

Passer de la lecture d’un compte isolé à la **reconstitution d’un schéma multi-comptes** — suivre l’argent à travers plusieurs banques, plusieurs juridictions, plusieurs entités, pour comprendre l’organisation d’ensemble.

## Le concept

La reconstitution de flux consiste à **enchaîner les opérations** pour montrer le parcours de la valeur. Elle peut se faire dans deux directions :

- **Forward tracing** : partant d’une opération initiale, suivre où va l’argent.
- **Backward tracing** : partant d’une opération finale, remonter à l’origine.

Idéalement, les deux sont combinées pour valider mutuellement les chaînes.

## L’utilité opérationnelle

Reconstituer les flux permet :

- Identifier l’**origine probable** des fonds (infraction prédécesseur en blanchiment).
- Identifier la **destination finale** (UBO bénéficiaire, intégration dans l’économie légale).
- Identifier les **points de passage critiques** (banques, juridictions, sociétés).
- Identifier les **techniques de layering** (fractionnement, complexification, conversion).
- Quantifier le volume total et le ventiler.

## Méthode — workflow

1. **Identifier les comptes accessibles** : DS, réquisitions, EAR/CRS pour les comptes étrangers (en CRF).
1. **Construire un tableau de flux** : pour chaque opération, donneur, bénéficiaire, montant, devise, date, libellé, rail.
1. **Identifier les liens entre opérations** : opération A débite le compte 1 vers le compte 2, opération B (1-3 jours après) débite le compte 2 vers le compte 3, etc.
1. **Constituer des séquences** : chaîne d’opérations chronologiquement et économiquement liées.
1. **Construire le graphe de flux** : nœuds = comptes (ou entités), arcs = flux pondérés par montant.
1. **Calculer les agrégats** : total entré, total sorti, perte en route (différence = frais ou paiements masqués).

## Walkthrough — séquence de transit

```
Schéma observé (sur 14 mois)

Société Y (Émirats) ──[3,8 M€ via 18 SWIFT MT103]──> SAS A (France)
SAS A (France) ──[3,2 M€ via 24 SCT vers]──> Sociétés liées du groupe
SAS A (France) ──[420 K€ via SCT Inst]──> Comptes personnels (M. X et liés)
SAS A (France) ──[300 K€ via 5 SWIFT MT103]──> Banque privée Suisse (compte K. Haddad présumé)

Détail temporel : entrées concentrées en début de mois, sorties dans les 7 jours.
```


Lecture FININT : le profil est compatible avec un **schéma de transit avec rétention de marge minimale** et **dilution dans le réseau** + **prélèvements personnels**. Le solde net de la SAS reste faible (~100 K€), cohérent avec un compte de passage.

Hypothèses : TBML (probable), corruption avec rétrocommissions (possible), simple optimisation fiscale agressive (peu probable seul à expliquer le schéma).

## L’argent mélangé

Un compte contient 10 000 euros honnêtes. Une fraude en apporte 40 000. Le titulaire en dépense ensuite 25 000. A-t-il dépensé l’argent honnête ou l’argent volé ? Les euros sont identiques, et aucune étiquette ne permet de répondre. Les praticiens emploient donc des **conventions** : premier entré, premier sorti ; répartition proportionnelle ; ou hypothèse que l’argent licite reste jusqu’à la fin. Chacune donne un résultat différent.

Annoncez votre convention et appliquez-la jusqu’au bout. Si le dossier est destiné à la justice, demandez laquelle est admise dans le pays concerné. Une démonstration impeccable avec la mauvaise règle peut être rejetée. Vous pouvez aussi présenter deux calculs et montrer que la conclusion principale ne change pas.

## Accepter les ruptures

Une piste se termine souvent dans un retrait d’espèces, une plateforme étrangère ou un compte collectif. N’inventez pas la suite. Marquez la rupture, le montant et la date, puis cherchez si la même somme réapparaît ailleurs. Une réapparition proche dans le temps constitue un indice. Pour la relier au retrait, il faut encore un déplacement, un témoin, un document ou une répétition très particulière.

## Erreurs fréquentes

- **Ne suivre qu’un sens.** Toujours combiner forward et backward.
- **Ignorer les frais bancaires** : ils peuvent expliquer une partie de la perte en route.
- **Confondre transit et accumulation** : un compte peut être les deux selon les périodes.
- **Sur-attribuer une intention.** Un schéma de transit peut être légitime (intermédiation commerciale réelle).

## Limites

La reconstitution exige l’accès aux relevés détaillés de **chaque compte** dans la chaîne. Sans coopération internationale, des maillons restent inaccessibles, donc des hypothèses non confirmées.

## Lien avec le fil rouge

> **CLEARFLOW — Reconstitution globale**
> 
> Nassim, après 5 semaines, produit une cartographie des flux du dossier Haddad : sur 18 mois, ~22 M€ entrants dans le réseau (origine multi-juridictionnelle), ~16 M€ sortants vers l’étranger, ~6 M€ stationnés ou consommés (dépenses, immobilier, autres). Sur les 22 M€ entrants, l’origine reste partiellement floue : ~12 M€ proviennent de sociétés du même groupe (transit interne sans origine externe identifiée pour cette portion), ~10 M€ proviennent de tiers commerciaux dont la réalité économique reste à confirmer (TBML probable). C’est cette analyse qui structure la note finale.

## Exercice — deux comptes, un seul groupe

Une société fictive possède deux comptes. Les montants sont en euros.

| Mouvement | Compte A | Compte B |
|---|---:|---:|
| Solde de départ | 40 000 | 20 000 |
| Crédit d’un client | + 45 000 | + 15 000 |
| Virement de A vers B | − 30 000 | + 30 000 |
| Paiement d’un fournisseur | − 4 000 | − 12 000 |
| Frais bancaires | − 1 000 | 0 |
| **Solde annoncé** | **50 000** | **53 000** |

1. Les soldes sont-ils justes ?
2. Un premier analyste écrit : « 90 000 € sont entrés sur les comptes. » Que corrigez-vous ?
3. L’hypothèse « le compte B reçoit des fonds d’un tiers inconnu » reposait sur le crédit de 30 000 €. Que devient-elle ?

??? success "Corrigé"
    **1.** A : 40 000 + 45 000 − 30 000 − 4 000 − 1 000 = 50 000. B : 20 000 + 15 000 + 30 000 − 12 000 = 53 000. Ensemble, **103 000 €**.

    **2.** 90 000 € est la somme des crédits **vus sur les relevés**. Le virement interne y figure alors qu’aucun argent nouveau n’est entré. L’apport extérieur est de 45 000 + 15 000 = **60 000 €**. Contrôle : 60 000 au départ + 60 000 entrés − 16 000 aux fournisseurs − 1 000 de frais = 103 000.

    **3.** Elle perd son appui : le « tiers inconnu » est l’autre compte du même groupe. On la retire, et l’on garde la trace de cette correction. Les deux crédits de clients restent à justifier par un contrat ou une facture. Un calcul juste ne dit rien de l’origine des fonds.

## Points clés à retenir

- Forward + backward tracing combinés.
- Tableau de flux structuré, graphe de flux pondéré.
- Quantifier les totaux et les pertes en route.
- Identifier les techniques de layering.

-----
