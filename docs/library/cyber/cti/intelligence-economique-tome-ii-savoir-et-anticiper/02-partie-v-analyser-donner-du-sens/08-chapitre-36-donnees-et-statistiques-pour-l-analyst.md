---
title: Chapitre 36 — Données et statistiques pour l'analyste
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome II, Savoir et anticiper.md
note: Intelligence économique — Tome II, Savoir et anticiper
up:
- - Intelligence économique — Tome II, Savoir et anticiper
  - ../index.md
- - 'Partie V — Analyser : donner du sens'
  - index.md
---

Une note qui contient un chiffre paraît plus sérieuse qu'une note qui n'en contient pas. C'est une bonne raison de s'en méfier. Ce chapitre ne demande aucune connaissance mathématique particulière. Il apprend à trouver des données utiles, à leur poser les bonnes questions et à ne pas leur faire dire ce qu'elles ne disent pas.

## 36.1 Six questions à poser à un chiffre

« Le marché indien des composites croît de 14 % par an. » Avant de recopier la phrase, on demande :

1. **Qui l'a produit**, et qu'y gagne-t-il ? Un cabinet qui vend des études de marché a peu d'intérêt à annoncer un marché stagnant.
2. **Que compte-t-on exactement ?** Des tonnes, des roupies, des roupies corrigées de l'inflation ? Les pales d'éoliennes sont-elles dedans ?
3. **Par rapport à quoi ?** Une hausse de 14 % depuis une année de crise n'est qu'un retour à la normale.
4. **Sur quelle période ?** On peut presque toujours choisir deux dates qui font monter une courbe.
5. **Combien en valeur absolue ?** Doubler de un à deux clients fait 100 % de croissance.
6. **Mesure ou estimation ?** Un chiffre de 2030 est une opinion avec une virgule.

Si l'on ne peut pas répondre à trois de ces questions, on n'utilise pas le chiffre, ou l'on écrit à côté ce que l'on ignore.

## 36.2 Où trouver des données solides

| Besoin | Sources gratuites |
|---|---|
| **Commerce entre pays** | Eurostat (Comext), douanes françaises (lekiosque.finances.gouv.fr), UN Comtrade |
| **Entreprises** | Comptes déposés, INSEE, registres nationaux, rapports annuels |
| **Économie d'un pays** | Banque mondiale, FMI, OCDE, instituts nationaux |
| **Recherche et innovation** | Bases de brevets, OpenAlex pour les publications |
| **Énergie et matières** | Agence internationale de l'énergie, service géologique américain (USGS) |
| **Marchés publics** | TED, data.gouv.fr |

La méthode pour le commerce extérieur mérite un exemple, car elle revient souvent. On trouve d'abord le **code douanier** du produit. Le système harmonisé utilise six chiffres communs à presque tous les pays ; l'Union européenne en ajoute deux, puis davantage. On extrait ensuite les importations du pays visé, par fournisseur, sur cinq à dix ans. On regarde trois choses : le volume total, la part du premier fournisseur, et le **prix moyen au kilo**, qui distingue un fournisseur de masse d'un spécialiste.

Ces données ont des défauts connus. Ce que A déclare vendre à B ne correspond presque jamais à ce que B déclare acheter à A. Les importations sont comptées avec le transport et l'assurance, les exportations sans. Les marchandises qui transitent par un grand port peuvent être attribuées au pays du port, ce que l'on surnomme l'**effet Rotterdam**. Et un pays sur trois seulement déclare ses réexportations.[^ie-reexport] Comparer les deux déclarations, celle du vendeur et celle de l'acheteur, est justement une bonne technique : un écart qui se creuse d'un coup peut signaler un contournement de sanctions ou une fraude, et il mérite une enquête.

## 36.3 Trois erreurs qui coûtent cher

**Confondre ce qui va ensemble et ce qui cause.** Les entreprises qui font de la veille sont plus rentables que les autres. Peut-être grâce à la veille. Peut-être aussi parce qu'une entreprise rentable a les moyens d'en faire. La seconde explication doit être écartée avant d'écrire la première.

**Oublier ceux qui ne sont plus là.** On étudie dix PME qui ont réussi en Inde, et l'on en tire cinq conseils. Il faudrait étudier aussi celles qui ont échoué, qui ont peut-être appliqué les cinq mêmes conseils. C'est le **biais du survivant**.

**Oublier la fréquence de base.** Un outil signale les partenaires frauduleux et se trompe rarement : il repère 90 % des fraudeurs et n'accuse à tort que 5 % des honnêtes. Il vient d'alerter sur une société. Quelle est la probabilité qu'elle soit frauduleuse ?

La réponse dépend d'un chiffre absent de l'énoncé : la proportion de fraudeurs au départ. Supposons qu'elle soit de 1 %. Sur 1 000 sociétés, 10 sont frauduleuses et 9 sont repérées. Mais 990 sont honnêtes, et 5 % d'entre elles, soit une cinquantaine, sont signalées à tort. Sur 59 alertes environ, 9 seulement sont justes : **15 %**. L'alerte multiplie le soupçon par quinze, ce qui est beaucoup, et la société reste probablement honnête. Une alerte déclenche une vérification, pas une conclusion.

## 36.4 Petits nombres, moyennes et fourchettes

En intelligence économique, on travaille rarement sur des milliers de cas. On dispose de six brevets, de quatre recrutements, de trois témoignages. Une variation de deux à quatre peut alors n'être que du hasard. On regarde la durée et la cohérence plutôt que le pourcentage, et l'on écrit « quatre cas contre deux » au lieu de « + 100 % ».

La **moyenne** se laisse entraîner par les extrêmes. Si neuf contrats valent 1 M€ et le dixième 91 M€, la moyenne est de 10 M€ et ne décrit aucun contrat. La **médiane**, qui partage les cas en deux moitiés, vaut 1 M€ et décrit la situation courante. L'écart entre les deux est lui-même une information : tout se joue sur un seul contrat.

Enfin, une estimation se donne en **fourchette**, avec l'hypothèse qui la fait bouger. « Entre 40 et 70 M€, selon que STL renouvelle ou non son parc » est moins élégant que « 55 M€ », et bien plus utile.

## 36.5 Un tableur suffit longtemps

La plupart des analyses de ce cours tiennent dans un tableur, à condition de respecter quatre habitudes : une ligne par fait, une colonne par information ; une colonne « source » et une colonne « date » toujours remplies ; les données brutes dans un onglet que l'on ne modifie jamais ; les hypothèses dans des cases à part, pour pouvoir les changer et voir ce qui bouge.

> **📋 BANYAN — Épisode 4 : les douanes contredisent le rapport**
>
> Un cabinet annonce un marché indien des pièces composites pour turbines de « 900 millions de dollars en 2030 ». Inès ouvre les données douanières. Les importations du code le plus proche plafonnent à quelques dizaines de millions et viennent à 60 % d'un seul pays. Le prix moyen au kilo est élevé : ce sont des pièces de spécialiste.
>
> Elle cherche l'écart. Le chiffre du cabinet inclut les pales d'éoliennes, fabriquées sur place. Sa note dit : « Marché accessible à NovaTech : **40 à 70 M€ sur six ans**, dont 64 M€ pour le seul contrat de STL s'il est attribué. Confiance modérée. »
>
> Jean-Marc Tessier retient autre chose : si STL dit non, il n'y a presque pas de marché.

[^ie-reexport]: OCDE, [The re-export puzzle](https://www.oecd.org/en/blogs/2026/01/the-re-export-puzzle-how-the-oecd-addresses-the-largest-source-of-distortion-in-merchandise-trade-statistics.html), janvier 2026 ; Banque mondiale, [Imports, Exports and Mirror Data with UN Comtrade](https://wits.worldbank.org/wits/witshelp/content/data_retrieval/T/Intro/B2.Imports_Exports_and_Mirror.htm).
