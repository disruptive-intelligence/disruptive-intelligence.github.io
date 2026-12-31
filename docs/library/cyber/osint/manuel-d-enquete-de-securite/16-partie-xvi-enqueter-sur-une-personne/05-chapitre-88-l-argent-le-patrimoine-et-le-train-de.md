---
title: Chapitre 88 — L'argent, le patrimoine et le train de vie
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVI — Enquêter sur une personne
  - index.md
---

« Il vit au-dessus de ses moyens. » La phrase est facile et souvent fausse. Les services la remplacent par un calcul.

## 88.1 La méthode de la variation du patrimoine

L'idée est simple. Une personne qui s'enrichit de 50 000 euros en un an et en dépense 25 000 a eu besoin de 75 000 euros. Si ses ressources connues s'élèvent à 70 000, il reste 5 000 euros à expliquer.

> **Écart à expliquer = (patrimoine de fin − patrimoine de début) + dépenses − ressources connues**

Le patrimoine se calcule **net** : ce que l'on possède, moins ce que l'on doit.

## 88.2 Un exemple chiffré

Les données suivantes sont inventées. Une enquête judiciaire porte sur Rémi Kerjean, salarié.

| | 1er janvier | 31 décembre |
|---|---:|---:|
| Épargne | 22 000 € | 31 000 € |
| Voiture | 8 000 € | 34 000 € |
| Appartement | 0 € | 210 000 € |
| Dettes | −5 000 € | −165 000 € |
| **Patrimoine net** | **25 000 €** | **110 000 €** |

Le patrimoine a augmenté de 85 000 euros. Les dépenses de l'année sont estimées à 26 400 euros. Il a donc fallu 111 400 euros. Le salaire net après impôt est de 38 600 euros et un notaire a enregistré un don familial de 30 000 euros, soit 68 600 euros de ressources. **Il reste 42 800 euros à expliquer.**

L'enquêteur pressé s'arrête là. Le bon enquêteur vérifie les lignes, en commençant par la plus grosse surprise : la voiture. Le certificat d'immatriculation montre qu'elle appartient à une société de **location**. Rémi Kerjean ne la possède pas. L'ancienne voiture a été reprise pour 8 000 euros, versés comme premier loyer et déjà comptés dans les dépenses. Le patrimoine de fin tombe à 76 000 euros, la variation à 51 000, le besoin à 77 400. **L'écart n'est plus que de 8 800 euros.**

Cette somme se trouve dans la marge d'erreur d'une estimation de dépenses. Une personne peut avoir mangé chez ses parents ou vendu des meubles. Le soupçon de 42 800 euros reposait sur une seule ligne mal lue.

## 88.3 Où les services trouvent les chiffres

| Élément | Source d'un service | Remarque |
|---|---|---|
| Comptes | Fichier national des comptes bancaires, puis réquisition à la banque | Le fichier donne l'existence du compte, pas le solde |
| Assurance-vie | Fichier des contrats d'assurance-vie | Épargne souvent oubliée |
| Immeubles | Publicité foncière, cadastre | Vérifier la part de propriété et l'emprunt |
| Véhicules | Fichier des immatriculations | Distinguer propriétaire et locataire |
| Sociétés | Registre des entreprises, statuts, comptes | Le titre de gérant ne dit rien des parts |
| Dépenses | Relevés, crédits, voyages | Ne pas compter deux fois un achat à crédit |
| Biens à l'étranger | Coopération entre services | Délais longs, réponses inégales |

Un enquêteur privé ne consulte ni comptes, ni crédits, ni immatriculations. Pour une société, il dispose des comptes publiés et des mandats (chapitre 8). Le cours [FININT — investigation financière](../../finint-investigation-financiere/index.md) développe l'analyse des flux.

## 88.4 L'argent des autres

On cherche parfois un bien détenu par un proche ou une société. Trois indices orientent un service : la personne **utilise** le bien, elle le **paie**, elle **décide** de sa vente. Un seul ne suffit pas. Utiliser la voiture de sa sœur est banal. Payer son assurance, l'entretien et le crédit, puis encaisser le prix de vente l'est moins.

Les critères américains d'habilitation prévoient d'ailleurs l'aisance inexpliquée comme signal, et la source légale de revenus comme réponse suffisante. Ils prévoient aussi les accidents de la vie : perte d'emploi, maladie, divorce, escroquerie subie. La dette compte moins que la manière dont la personne s'en occupe.[^t4-sead-f]

## 88.5 Exercice

**Mission.** Reprenez le calcul avec ces données. Patrimoine net de début : 40 000 euros. Patrimoine net de fin : 62 000 euros. Dépenses : 31 000 euros. Salaire net : 36 000 euros. Le dossier contient aussi un virement de 15 000 euros intitulé « remboursement Paul » et une vente de moto de 4 500 euros. La moto figurait au patrimoine de début pour 4 500 euros. Quel est l'écart ? Que faites-vous des deux dernières lignes ?

**Corrigé.** Variation : 22 000. Besoin : 22 000 + 31 000 = 53 000. Salaire : 36 000. Écart brut : **17 000 euros**. La vente de la moto ne compte **pas** comme une ressource nouvelle : un bien compté au départ est devenu de l'argent, déjà pris en compte dans la variation. L'ajouter serait une erreur. Le virement de Paul réduit l'écart à **2 000 euros**, à condition que le prêt soit prouvé et qu'il n'ait pas figuré comme créance dans le patrimoine de début. On demande donc la trace du prêt initial. L'intitulé d'un virement est écrit par celui qui l'envoie : c'est une déclaration.

[^t4-sead-f]: *Security Executive Agent Directive 4*, déjà citée, critère F.
