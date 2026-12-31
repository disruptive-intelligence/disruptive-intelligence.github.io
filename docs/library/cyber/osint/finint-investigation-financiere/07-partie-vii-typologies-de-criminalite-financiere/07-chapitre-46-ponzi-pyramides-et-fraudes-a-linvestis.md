---
title: Chapitre 46 — Ponzi, pyramides et fraudes à l’investissement
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie VII — Typologies de criminalité financière
  - index.md
---

## Objectif du chapitre

Comprendre les **schémas de fraude à l’investissement** : Ponzi, pyramides, fausses ICO/IDO, fraudes au trading, scams crypto.

## Le concept

**Ponzi (schema)**. Le promoteur attire des investisseurs en promettant des rendements supérieurs au marché. Les « rendements » versés aux premiers investisseurs sont prélevés sur les apports des nouveaux investisseurs (et non sur une activité économique réelle). Le système s’effondre lorsque les retraits dépassent les nouveaux apports.

**Pyramide (MLM frauduleux)**. Variante : les investisseurs sont incités à recruter de nouveaux participants. Le revenu provient principalement du recrutement, pas d’un produit ou service réel.

**Fausses ICO / IDO / TGE** : émissions de tokens crypto sans projet réel, avec promesses irréalistes, abandon après collecte (« rug pull »).

**Scam pig butchering** : combinaison fraude sentimentale + fraude à l’investissement. La victime est manipulée pendant des mois par une fausse relation, puis incitée à « investir » dans une plateforme crypto qui semble fonctionner — jusqu’au retrait final impossible.

**Faux trading** : plateformes simulant un trading rentable, où la victime voit des « gains » virtuels mais ne peut pas retirer.

## L’utilité opérationnelle

Les fraudes à l’investissement représentent des pertes massives pour les victimes (souvent l’épargne d’une vie). En CRF, les signalements convergents permettent de détecter et de signaler tôt.

## Méthode — signaux

- Rendements promis très supérieurs au marché.
- Pression à recruter d’autres investisseurs (pyramide).
- Plateforme inconnue, juridiction obscure.
- Garanties auto-désignées, faux régulateurs.
- Présence de figures publiques (vraies ou usurpées) en endorsement.
- Difficulté ou refus de retrait dès qu’on dépasse certains seuils.
- Cashout difficile sur stablecoins, voire impossible.

## Mini-walkthrough — pig butchering simplifié

Une victime française rencontre sur application de rencontre un faux ami sentimental basé prétendument à Hong Kong. Après plusieurs mois, le contact recommande une « opportunité d’investissement » sur une plateforme crypto. La victime investit 50 K€ qui sont convertis en USDT, transitent par plusieurs adresses, et atteignent rapidement un exchange asiatique non-KYC. Tentative de retrait : refus pour « frais bloquants ».

Lecture FININT : pig butchering quasi-certain. Volet on-chain renvoyé à OSINT Crypto (Athéna ou équivalent). Plainte de la victime sur THESEE, puis regroupement éventuel des dossiers par la section cybercriminalité du parquet de Paris. Le réseau organisé derrière ces opérations est souvent identifié à terme avec coopération internationale (notamment SE Asie).

## Pourquoi les premiers investisseurs défendent l’escroc

Dans une pyramide de Ponzi, certaines personnes gagnent réellement de l’argent au début. Elles reçoivent leurs intérêts, retirent parfois leur mise et recommandent l’offre à leurs proches. Leur sincérité rend le mensonge efficace. Lorsqu’une première critique apparaît, elles expliquent que « le système fonctionne, la preuve, j’ai été payé ». Le paiement ne prouve pourtant pas qu’un investissement existe ; il montre que quelqu’un d’autre vient d’entrer.

L’analyse financière met cette mécanique en évidence. Additionnez les versements des nouveaux participants, les sommes versées aux anciens et les frais. Cherchez ensuite les achats de titres, les ventes ou les revenus annoncés. Si presque tout l’argent redistribué vient des participants, vous tenez le cœur du dossier.

![Courbe des pertes déclarées au FBI, de 17,8 millions de dollars en 2001 à 20,9 milliards en 2025](../../../../assets/finint-investigation-financiere-ic3-pertes-par-an.webp)

*Les pertes déclarées au FBI : 17,8 millions de dollars en 2001, 20,9 milliards en 2025. Attention, l’axe des années n’est pas régulier. Graphique : FBI, [rapport IC3 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), page 4 (recadré).*

## La seconde escroquerie

Les victimes reçoivent souvent, quelques semaines plus tard, l’appel d’un « avocat », d’un « enquêteur » ou d’une prétendue autorité qui promet de récupérer leur argent contre une avance. Le premier groupe a simplement vendu ou réutilisé leurs coordonnées. Avertissez-les dès le premier entretien : aucune autorité ne demande un paiement pour rendre des fonds. Cette phrase, dite à temps, peut éviter une nouvelle perte.

Parlez à la victime avec tact. Dans les escroqueries sentimentales, elle perd à la fois ses économies et une relation à laquelle elle croyait. La honte retarde le signalement. Des questions simples et sans reproche donnent davantage d’informations qu’une leçon de prudence.

## Erreurs fréquentes

- **Sous-estimer la sophistication** des fraudes pig butchering modernes — équipes professionnelles, scripts éprouvés.
- **Blâmer la victime** : la manipulation est efficace même sur des personnes éduquées.

## Limites

Les schémas se passent souvent partiellement à l’étranger ; la coopération internationale est lente. Le volet crypto est renvoyé à OSINT Crypto pour le traitement détaillé.

## Lien avec le fil rouge

> **CLEARFLOW — Hors périmètre principal**
> 
> Le dossier Haddad ne comporte pas de volet Ponzi ou pig butchering identifié. Ce chapitre reste utile à la compréhension du contexte général des typologies modernes.

## Points clés à retenir

- Ponzi, pyramides, fausses ICO, pig butchering : schémas distincts mais structure commune.
- Rendements promis disproportionnés = signal majeur.
- Coopération internationale (notamment SE Asie) lente mais nécessaire.
- Volet crypto traité par OSINT Crypto.

-----
