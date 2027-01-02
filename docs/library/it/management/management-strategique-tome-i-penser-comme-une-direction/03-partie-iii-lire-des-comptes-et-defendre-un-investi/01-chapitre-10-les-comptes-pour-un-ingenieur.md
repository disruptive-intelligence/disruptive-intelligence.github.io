---
title: Chapitre 10 — Les comptes pour un ingénieur
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

## 10.1 « Nous avons gagné huit millions, et il n'y a pas d'argent »

M5. Vous demandez à Karim Lebrun pourquoi l'enveloppe est limitée à deux millions. Vous avez lu dans le rapport annuel que l'entreprise a dégagé **8,25 millions d'euros de bénéfice**. Il ouvre un tableau et vous montre la ligne du bas : sur la même année, l'argent disponible en banque a augmenté de **0,25 million**.

*« Les deux chiffres sont justes, dit-il. Tant que vous ne saurez pas où sont passés les huit autres, vous me présenterez des projets que je devrai refuser. »*

Où sont-ils passés ? Proposez deux explications avant de lire la suite.

## 10.2 Trois photographies d'une même entreprise

Une entreprise se décrit par trois documents. Chacun répond à une question que les deux autres ignorent.

**Le compte de résultat** (*income statement*) répond à : *l'activité de l'année a-t-elle créé ou détruit de la valeur ?* On y inscrit les produits et les charges de la période, qu'ils aient été encaissés ou non.

| Compte de résultat d'HELIOMED (fiction) | M€ |
|---|---:|
| Chiffre d'affaires | 240,0 |
| Achats consommés (composants, matières) | −96,0 |
| Services extérieurs (sous-traitance, loyers, abonnements) | −30,0 |
| Impôts et taxes | −2,0 |
| Frais de personnel | −92,0 |
| **Excédent brut d'exploitation** | **20,0** |
| Amortissements | −8,0 |
| **Résultat d'exploitation** | **12,0** |
| Intérêts d'emprunt | −1,0 |
| Impôt sur les bénéfices (25 %) | −2,75 |
| **Résultat net** | **8,25** |

L'**excédent brut d'exploitation** (EBE, voisin de l'*EBITDA* anglo-saxon) mesure ce que dégage l'activité avant de tenir compte de l'usure des équipements et du financement. Le **résultat d'exploitation** en déduit l'usure. Il représente ici 5 % du chiffre d'affaires : sur une vente de 100 euros, il en reste 5. Un projet qui coûte 100 000 euros par an consomme donc la marge de deux millions d'euros de ventes. C'est un ordre de grandeur à avoir en tête avant d'entrer dans la salle.

**Le bilan** (*balance sheet*) répond à : *que possède l'entreprise à une date donnée, et avec l'argent de qui ?*

| Actif (ce que l'on possède) | M€ | Passif (d'où vient l'argent) | M€ |
|---|---:|---|---:|
| Immobilisations | 62 | Capitaux propres | 78 |
| Stocks | 38 | Emprunts | 34 |
| Créances clients | 50 | Dettes fournisseurs | 30 |
| Trésorerie | 14 | Dettes fiscales et sociales | 22 |
| **Total** | **164** | **Total** | **164** |

Les deux colonnes sont égales par construction : tout ce que l'on possède a été financé par quelqu'un. Les **immobilisations** sont les biens qui servent plusieurs années, qu'il s'agisse d'une machine ou d'un logiciel. Les **capitaux propres** sont l'argent apporté par les propriétaires et les bénéfices qu'ils y ont laissés.

**Le tableau des flux de trésorerie** (*cash flow statement*) répond à : *l'argent est-il entré ou sorti ?* C'est lui qui répond à votre question.

| Du résultat à la trésorerie | M€ |
|---|---:|
| Résultat net | +8,25 |
| Amortissements (charge qui ne sort pas de la banque) | +8,00 |
| Augmentation des stocks et des créances, nette des dettes | −4,00 |
| Investissements de l'année | −9,00 |
| Remboursement d'emprunts | −3,00 |
| **Variation de la trésorerie** | **+0,25** |

Les huit millions ont servi à financer des stocks plus gros, des clients qui paient tard, des machines et une banque.

## 10.3 Le besoin que personne ne voit

L'avant-dernière cause mérite un nom. Entre le jour où HELIOMED paie ses composants et celui où l'hôpital règle sa pompe, il s'écoule des mois. Cet argent immobilisé s'appelle le **besoin en fonds de roulement** (BFR, *working capital requirement*).

> BFR = stocks + créances clients − dettes envers les fournisseurs, l'État et les salariés
> = 38 + 50 − 30 − 22 = **36 millions d'euros**

Il grossit quand l'entreprise grandit. C'est ce qui arrivait aux abonnements du chapitre 8 : le succès consomme de la trésorerie avant d'en produire. C'est aussi un terrain où un projet numérique peut avoir un effet inattendu. Les créances représentent ici 75 jours de ventes (50 / 240 × 360, en raisonnant hors taxes pour simplifier). Si un meilleur suivi des interventions permettait de facturer une semaine plus tôt, la trésorerie gagnerait, *une seule fois*, environ 240 / 360 × 7 ≈ 4,7 millions. Ce gain n'apparaîtrait nulle part dans le compte de résultat. Il ne se répète pas non plus chaque année, et l'on se gardera de le compter cinq fois.

## 10.4 Suivre un achat du premier au dernier jour

Un euro dépensé peut apparaître dans les comptes de deux façons.

Si ce qu'il achète est consommé dans l'année, comme un salaire, un loyer ou un abonnement, c'est une **charge** : elle réduit tout de suite le résultat. On parle de dépense d'exploitation (*operating expenditure*, **OPEX**).

S'il achète un bien qui servira plusieurs années, c'est une **immobilisation**. Le bien entre au bilan, et son coût est réparti sur sa durée d'utilisation par l'**amortissement** : chaque année, une fraction devient une charge. On parle de dépense d'investissement (*capital expenditure*, **CAPEX**).

L'amortissement ne sort pas d'argent de la banque. L'argent est sorti au moment de l'achat. C'est l'idée que les ingénieurs manquent le plus souvent, parce qu'elle sépare deux choses que le langage courant confond : *quand on paie*, et *quand on constate le coût*.

Prenons la refonte ciblée, que vous construirez en détail au chapitre suivant. Elle demande 520 k€ à la décision, 160 k€ pendant la première année, puis 190 k€ par an de fonctionnement. Une partie des dépenses initiales, 450 k€, peut ici être immobilisée et amortie sur cinq ans, soit 90 k€ par an.

| k€ | Année 0 | An 1 | An 2 | An 3 | An 4 | An 5 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Ce qui sort de la banque** | 520 | 350 | 190 | 190 | 190 | 190 | **1 630** |
| *dont mise en place* | 520 | 160 | | | | | 680 |
| *dont fonctionnement* | | 190 | 190 | 190 | 190 | 190 | 950 |
| **Ce que voit le résultat** | 70 | 440 | 280 | 280 | 280 | 280 | **1 630** |
| *dont charges directes* | 70 | 350 | 190 | 190 | 190 | 190 | 1 180 |
| *dont amortissement* | | 90 | 90 | 90 | 90 | 90 | 450 |

Le total est le même. Seul le calendrier change. Une direction qui surveille son résultat de l'année et une direction qui surveille sa trésorerie ne seront donc pas gênées par le même projet la même année. Demandez toujours laquelle des deux contraintes serre en ce moment.

## 10.5 Abonnement ou investissement : ce que dit la règle française

On entend souvent : « avec le cloud, tout passe en charges ». C'est une simplification. En France, l'Autorité des normes comptables a précisé le traitement des solutions informatiques dans un règlement applicable aux exercices ouverts depuis le 1er janvier 2024[^c10-anc]. En résumé :

- le droit d'accès à un logiciel hébergé chez un fournisseur, payé au fil du temps, est une **charge** ;
- les coûts nécessaires pour mettre la solution en état de fonctionner, comme la configuration ou les interfaces, peuvent être **immobilisés** lorsque les critères du règlement sont remplis ;
- les études préliminaires restent des **charges**, de même que les coûts de changement d'organisation ;
- le simple transfert de données est une **charge**, alors qu'un outil de migration développé spécialement peut être immobilisé.

Voici comment se répartissent les 680 k€ de la refonte, sous réserve de l'avis de l'expert-comptable.

| Poste | k€ | Traitement retenu dans l'exemple |
|---|---:|---|
| Étude préalable | 40 | Charge |
| Paramétrage de la solution | 270 | Immobilisé |
| Interfaces | 95 | Immobilisé |
| Dispositif d'accès distant | 65 | Immobilisé |
| Outil de migration | 20 | Immobilisé |
| Nettoyage et transfert des données | 30 | Charge |
| Formation, double fonctionnement, renfort, extinction, test de sortie | 160 | Charge |
| **Total** | **680** | **450 immobilisés, 230 en charges** |

La moitié « humaine » d'un projet est presque entièrement en charges. Elle pèse donc sur le résultat de l'année, au moment précis où la performance baisse. C'est l'une des raisons pour lesquelles la formation est le premier poste que l'on sacrifie, et c'est rarement dit en ces termes.

## 10.6 Une méthode : suivre un euro

Devant n'importe quelle dépense de projet, posez cinq questions.

1. Quand l'argent quitte-t-il la banque ?
2. Est-ce une charge de l'année ou une immobilisation ?
3. Dans le second cas, sur combien d'années, et pourquoi cette durée ?
4. Sur le budget de quel service ?
5. Que reste-t-il à payer le jour où l'on arrête ?

La cinquième est la plus négligée. Si HELIOMED abandonne la solution au bout de deux ans, 270 k€ n'ont pas encore été amortis (450 − 2 × 90). Il faudra les constater d'un coup en charge. Aucun euro ne sortira de la banque à ce moment-là, et pourtant le directeur qui signera l'arrêt verra son résultat plonger. Le chapitre 61 montrera que bien des projets condamnés survivent pour cette raison.

```mermaid
flowchart TD
    E["Un euro est dépensé"] --> B["La trésorerie baisse<br/>le jour du paiement"]
    E --> Q{"Servira-t-il<br/>plusieurs années ?"}
    Q -- non --> C["Charge<br/>le résultat de l'année baisse d'autant"]
    Q -- oui --> I["Immobilisation<br/>le résultat ne bouge pas encore"]
    I --> A["Amortissement<br/>une part du résultat chaque année"]
    A --> X{"Arrêt avant la fin ?"}
    X -- oui --> Z["Tout le reste passe en charge,<br/>sans nouvelle sortie d'argent"]
```


*Le même euro apparaît à deux endroits et à des dates différentes. Presque tous les malentendus entre un projet et sa direction financière viennent de là.*

**Là où la méthode se retourne.** Chez Atelier Martin, le résultat et l'amortissement intéressent surtout l'expert-comptable, une fois par an. Le patron regarde son compte en banque chaque matin. Une entreprise rentable peut cesser de payer ses salaires parce que deux gros clients règlent en retard. Pour elle, une solution plus chère au total mais étalée en mensualités peut être le bon choix. Dans une commune, c'est encore différent : le budget est voté en deux sections, fonctionnement et investissement, et un abonnement peut être refusé parce qu'il pèse sur la première alors que la seconde dispose de crédits. Le mode de paiement y décide parfois de la solution technique.

## 10.7 Exercice : deux projets, un seul oui

Karim Lebrun doit choisir entre deux projets de sécurité. Coûts sur quatre ans, en k€.

- **Projet P :** achat de 240 k€ à la décision, amorti sur quatre ans ; 20 k€ par an d'entretien.
- **Projet Q :** abonnement de 85 k€ par an, sans achat.

**À produire :** pour chaque année, le montant sorti de la banque et la charge dans le résultat ; puis la réponse à deux situations : *(a)* la trésorerie est tendue cette année ; *(b)* l'entreprise doit présenter un bon résultat les deux prochaines années avant une vente de ses parts.

??? success "Corrigé"

    **Projet P.** Banque : 240 à la décision, puis 20 par an, soit 320 au total. Résultat : 60 d'amortissement + 20 d'entretien = 80 par an, soit 320.
    **Projet Q.** Banque : 85 par an, soit 340. Résultat : 85 par an, soit 340.

    *(a) Trésorerie tendue.* Q évite une sortie de 240 k€ tout de suite. On paie 20 k€ de plus sur quatre ans pour ce confort, ce qui peut se comparer au coût d'un emprunt.

    *(b) Résultat à présenter.* Les deux projets pèsent presque autant (80 contre 85). P est à peine meilleur, et l'argument comptable ne devrait pas décider. En revanche, un acquéreur attentif examinera les engagements : un abonnement de quatre ans non résiliable est une dette qui ne dit pas son nom.

    Retenir P en (a) est défendable si l'entreprise peut emprunter facilement, ou si l'abonnement de Q augmente chaque année sans plafond, ce qu'il faut vérifier au contrat.

    **Erreur fréquente.** Écrire que P coûte 240 k€ la première année *dans le résultat*. C'est l'erreur du § 10.4.

## 10.8 À retenir

Le résultat dit si l'activité crée de la valeur, la trésorerie dit si l'on peut payer, le bilan dit ce que l'on possède et à qui on le doit. Une entreprise peut être bénéficiaire et manquer d'argent. Investissement ou abonnement : le total peut être le même et le calendrier très différent. L'accompagnement humain passe presque toujours en charges, ce qui le rend vulnérable.

**Question de transfert.** Le dernier outil de sécurité acheté autour de vous figure-t-il au bilan ? Que coûterait, dans les comptes, son abandon demain ?

**Pour continuer.** Chapitre 11 pour le contenu des coûts, chapitre 13 pour leur comparaison dans le temps.

**Bibliographie commentée.** *Texte applicable :* règlement ANC n° 2023-05, à lire avec un comptable pour votre cas ; un groupe qui publie en normes internationales suit d'autres règles. *Pour s'exercer :* les comptes annuels de la plupart des sociétés françaises se consultent gratuitement dans l'[Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/), sauf quand elles ont demandé la confidentialité. Prenez celle de votre fournisseur principal.

[^c10-anc]: Autorité des normes comptables, règlement n° 2023-05 du 10 novembre 2023 relatif aux solutions informatiques, modifiant le plan comptable général (articles 611-1 à 611-8). Le texte ne cite pas nommément la formation des utilisateurs dans les passages consultés ; la traiter en charge est l'hypothèse prudente retenue ici.

---
