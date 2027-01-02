---
title: Chapitre 30 — Du projet au portefeuille
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VII — Gouverner le portefeuille et les fournisseurs
  - index.md
---

## 30.1 Vingt-trois projets, tous prioritaires

M10. Vous demandez à Sonia Weber la liste des projets informatiques en cours. Elle en connaît quinze. Les directions en ajoutent huit. Sur ces vingt-trois projets, dix-neuf portent la mention « priorité haute ». Onze n'ont personne qui puisse dire quel résultat on en attend. Trois sont « presque finis » depuis plus d'un an.

Pierre Vasseur demande : *« Lesquels faut-il accélérer ? »*

Est-ce la bonne question ?

## 30.2 Trois échelles à ne pas confondre

Un **projet** produit un résultat défini, avec un début et une fin : *mettre en service des accès nominatifs.* On le juge sur ce qu'il livre.

Un **programme** réunit des projets, et des changements qui ne sont pas des projets, autour d'un effet commun : *garantir la remise en service sous 24 heures.* Il comprend les accès, les données, l'avenant avec les prestataires, l'accord sur l'astreinte. On le juge sur l'effet, et chacun de ses projets peut réussir pendant qu'il échoue.

Un **portefeuille** est l'ensemble des investissements qu'une organisation a *choisi* de mener avec les moyens dont elle dispose. On le juge sur la cohérence des choix.

La question diffère à chaque niveau. Le chef de projet demande *« livrons-nous comme prévu ? »*. Le responsable de programme, *« obtenons-nous l'effet ? »*. Le responsable du portefeuille, *« est-ce encore ici qu'il faut mettre nos moyens ? »*. Un projet parfaitement tenu peut donc être arrêté pour une raison de portefeuille, et cela ne dit rien de mal de son chef.

Chez HELIOMED, la troisième question n'a pas de propriétaire. Chaque projet a été approuvé isolément, un jour où il semblait raisonnable.

## 30.3 Ce que l'on finance déjà sans le voir

Le portefeuille visible n'est que la partie nouvelle. L'essentiel des moyens part dans ce qui existe. Regardons où va le temps des 34 personnes de la direction des systèmes d'information.

| Usage du temps | Part | Équivalents temps plein |
|---|---:|---:|
| Faire fonctionner l'existant | 52 % | 17,7 |
| Corrections et petites demandes | 17 % | 5,8 |
| Obligations (sécurité, réglementaire, fins de support) | 11 % | 3,7 |
| Transformations | 20 % | 6,8 |
| **Total** | **100 %** | **34** |

Moins de sept personnes pour vingt-trois projets : environ **0,3 personne par projet**. Tous avancent, et aucun n'arrive.

Ce tableau déplace la conversation. On croyait discuter de la liste des projets. On découvre que la ressource la plus importante se trouve dans les deux premières lignes, et que la façon la plus efficace de financer une transformation est souvent d'**éteindre** quelque chose.

Il faut donc compter le **coût complet de possession** (*total cost of ownership*, chapitre 11) de ce que l'on ajoute. Un projet de 200 k€ qui laisse derrière lui 60 k€ d'exploitation par an aura coûté 500 k€ en cinq ans, et pris une fraction d'une personne pour toujours. Chaque lancement réduit la capacité de lancement de l'année suivante.

## 30.4 Équilibrer sans tout noter

Trois façons de choisir s'opposent.

**La note globale.** Chaque projet reçoit des points pour sa valeur, son risque, son alignement. On additionne, on classe, on coupe. La méthode est transparente en apparence. Elle additionne des choses qui ne s'additionnent pas, et chacun apprend vite à rédiger une fiche qui marque. Un projet obligatoire peut se retrouver dix-septième.

**Les enveloppes.** La direction fixe d'abord des parts : tant pour les obligations, tant pour l'entretien, tant pour la croissance, tant pour l'exploration. On compare ensuite à l'intérieur de chaque enveloppe. On évite de mettre en concurrence un correctif de sécurité et une application commerciale. Le risque est que les parts deviennent des droits acquis.

**La conviction du dirigeant.** Il choisit. C'est rapide, parfois excellent, et cela ne s'apprend ni ne se transmet.

La pratique la plus solide combine les deux dernières en les rendant explicites : des enveloppes fixées par la stratégie, puis un débat à l'intérieur de chacune, sur quelques faits. La note chiffrée garde une utilité : elle sert à **repérer les désaccords**. Quand l'usine donne 9 et la finance 2 au même projet, c'est de cet écart qu'il faut parler.

```mermaid
flowchart TD
    A["Tout ce qui est en cours ou demandé"] --> B{"Obligatoire, avec une date<br/>et un texte que l'on peut citer ?"}
    B -- oui --> O["Enveloppe OBLIGATIONS<br/>chercher le moindre coût"]
    B -- non --> C{"Protège-t-il un service<br/>qui existe ?"}
    C -- oui --> E["Enveloppe ENTRETIEN<br/>comparer le coût du retard"]
    C -- non --> D{"L'effet attendu est-il<br/>assez connu pour être chiffré ?"}
    D -- oui --> T["Enveloppe TRANSFORMATION<br/>comparer valeur et spécialistes utilisés"]
    D -- non --> X["Enveloppe EXPLORATION<br/>petite somme, courte durée, seuil d'arrêt"]
```


*La première question réclame un texte précis. C'est elle qui vide le mieux la catégorie « obligatoire ».*

## 30.5 La valeur d'un projet dépend des autres

Dans une liste, chaque projet paraît indépendant. En réalité, quatre liens les unissent.

*La dépendance* : la garantie de 24 heures attend les données du parc. *Le partage* : deux projets utilisent la même personne. *Le recouvrement* : trois projets construisent chacun un annuaire de clients. *L'usure* : quatre projets changent, le même trimestre, le quotidien des mêmes vingt techniciens.

Le dernier lien est le plus oublié, parce qu'il ne figure dans aucun planning informatique. Dressez une carte simple, avec les équipes en lignes et les trimestres en colonnes, et comptez les changements que chacune reçoit. Chez HELIOMED, les services clients de Lyon en attendaient six au même trimestre. Le chapitre 57 y revient.

## 30.6 Une méthode : la revue de portefeuille en une journée

1. **Inventorier** tout, y compris ce qui se fait sans budget. Cherchez par les personnes : *« À quoi avez-vous passé votre temps ce mois-ci ? »*
2. **Écrire une ligne par projet** : effet attendu, responsable de cet effet, reste à dépenser, spécialistes mobilisés, et **ce qui se passerait si l'on arrêtait demain**.
3. **Trier** selon le schéma.
4. **Arrêter** avant de classer : sans effet connu, sans responsable, sans objet, ou en double.
5. **Confronter** ce qui reste à la capacité réelle (chapitre 31).
6. **Publier** trois listes : ce que l'on fait, ce que l'on ne fait plus, ce que l'on fera plus tard, et à quelle condition.

Résultat pour HELIOMED : sept projets arrêtés, quatre fusionnés en deux, trois terminés en un mois par un effort concentré. Il en reste onze. Les 6,8 personnes disponibles font désormais 0,6 personne par projet. C'est encore trop peu, et le chapitre suivant coupera davantage.

**Là où la méthode se retourne.** La revue de portefeuille suppose que quelqu'un ait l'autorité d'arrêter. Sans elle, la journée produit un tableau de plus et beaucoup d'inquiétude. À Rivemont, chaque projet est porté par un adjoint au maire : en arrêter un est un acte politique, et le tri se prépare dans des conversations individuelles. Chez Atelier Martin, le portefeuille compte trois projets, et le patron les connaît. La seule question utile y est : *lequel as-tu envie de finir ?*

## 30.7 Exercice : neuf lignes

Une mutuelle dispose de 24 mois-personnes de transformation pour l'année à venir.

| Projet | Besoin | Ce que disent les pièces |
|---|---:|---|
| 1. Déclaration réglementaire nouvelle | 5 | Texte et date connus |
| 2. Application mobile | 9 | « Nos concurrents en ont une » |
| 3. Remplacement d'un serveur de messagerie non maintenu | 4 | Fin du support dans sept mois |
| 4. Refonte de l'intranet | 6 | 70 % réalisé, 8 % des salariés l'ouvrent |
| 5. Remboursement automatique des soins simples | 8 | Essai : délai de 6 jours à 1 |
| 6. Entrepôt de données | 10 | « Socle indispensable » ; aucun usage cité |
| 7. Essai d'un assistant pour les conseillers | 2 | Huit semaines, seuil d'arrêt écrit |
| 8. Mise en conformité « RGPD » | 7 | Aucune exigence précise citée |
| 9. Signature électronique | 3 | 2 100 courriers par mois |

**À produire :** un portefeuille tenant dans 24 mois-personnes, et une phrase pour chaque refus.

??? success "Corrigé"

    *Un portefeuille défendable :* 1 (5) + 3 (4) + 5 (8) + 9 (3) + 7 (2) = **22 mois-personnes**. Les deux derniers restent en réserve : remplir à 100 % un plan fait d'estimations garantit de le manquer.

    *Refus.* **2 :** « Revenez avec le besoin d'adhérents que le remboursement rapide ne résout pas déjà. » **4 :** « 70 % réalisé ne change rien : la question est ce que rapportent les six mois restants, et 92 % des salariés ne l'ouvrent pas. » **6 :** « Nous financerons les données dont le projet 5 a besoin, et l'entrepôt se construira usage après usage. » **8 :** « Le sujet est peut-être obligatoire ; la demande ne l'est pas tant qu'elle ne cite aucun manquement. Une semaine d'examen avec la déléguée à la protection des données nous dira quoi faire. »

    La ligne 8 est un piège. L'écarter définitivement serait une faute, puisqu'un vrai manquement peut s'y cacher. L'accepter telle quelle en serait une autre.

    On peut remplacer 9 et 7 par une partie de 2 si l'on apporte la preuve de départs d'adhérents.

    **Erreur fréquente.** Garder l'intranet « parce qu'il est presque fini ». C'est un coût déjà engagé (chapitre 13).

## 30.8 À retenir

Un projet se juge sur son livrable, un programme sur son effet, un portefeuille sur la cohérence de ses choix. L'existant consomme la plus grande part des moyens, et chaque lancement réduit ceux de demain. On fixe des enveloppes, on arrête avant de classer, et l'on publie ce que l'on ne fera pas.

**Question de transfert.** Combien de projets de sécurité sont ouverts chez vous, pour combien de personnes réellement disponibles ?

**Pour continuer.** Chapitre 31 pour la capacité, chapitre 66 pour le portefeuille de sécurité, chapitre 61 pour l'arrêt.

**Bibliographie commentée.** *Cadres de référence :* les guides de gestion de portefeuille du Project Management Institute et d'Axelos décrivent rôles et étapes ; ils supposent une autorité d'arbitrage que beaucoup d'organisations n'ont pas. *Évaluation publique :* la Cour des comptes, *La conduite des grands projets numériques de l'État*, juillet 2020, montre l'intérêt d'un suivi d'ensemble, avec ses limites.

---
