---
title: Chapitre 11 — Construire un coût complet
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

## 11.1 Le devis et la facture

M5. Olivier Sarre a deux devis sur son bureau. Le remplacement complet des outils d'intervention : **1 900 k€**. Une refonte ciblée, qui garde deux outils sur quatre et simplifie le circuit de validation : **310 k€**. L'enveloppe est de 2 000 k€. *« Les deux rentrent »*, dit-il.

Vous avez en tête le chapitre 4 : la moitié des projets informatiques respectent leur budget, un sur dix le double. Vous vous demandez de quel côté se trouvent ces deux-là. Avant de chercher, listez tout ce qu'un devis d'éditeur ne contient pas.

## 11.2 Le coût complet

Le **coût total de possession** (*total cost of ownership*, TCO) additionne tout ce qu'un choix fera dépenser, du premier jour d'étude au dernier jour d'extinction. La notion a été popularisée à la fin des années 1980 par le cabinet Gartner, pour montrer qu'un ordinateur de bureau coûtait bien plus que son prix d'achat.

Le devis décrit ce que le fournisseur facturera. Il est généralement exact. Il ne dit rien de ce que le client dépensera lui-même. Huit familles sont régulièrement oubliées.

**L'intégration.** Un outil d'interventions doit connaître les clients, les contrats, les techniciens et les stocks, qui vivent dans d'autres systèmes. Chaque liaison se construit, se teste, puis se maintient à chaque changement de l'un des deux côtés.

**Les données.** Il faut les nettoyer avant de les reprendre. Chez HELIOMED, 1 au moins des 210 établissements figure sous trois noms différents.

**La coexistence.** Pendant des semaines, l'ancien et le nouveau système tournent ensemble. On paie deux licences et l'on saisit parfois deux fois.

**La formation.** Son prix est celui du formateur *et* celui des heures pendant lesquelles les techniciens ne travaillent pas.

**La baisse temporaire de productivité.** Un technicien expert redevient débutant sur un nouvel écran. Si 62 personnes perdent 10 % de leur temps pendant six semaines, cela représente 62 × 35 × 6 × 0,10 ≈ 1 300 heures. Soit on finance un renfort, soit les délais s'allongent au moment où l'on a promis l'inverse.

**L'indisponibilité.** La bascule arrête le service quelques heures ou quelques jours.

**La réversibilité.** Récupérer ses données dans un format utilisable, et vérifier qu'on sait le faire, a un coût. Le chapitre 34 montre ce que coûte de ne pas l'avoir prévu.

**L'extinction.** L'ancien outil doit être archivé, ses accès fermés, son contrat résilié. Si personne n'en est chargé, on paie les deux pendant des années.

## 11.3 Le dossier d'HELIOMED

Voici ce que donne l'enquête menée avec Sonia Weber, Olivier Sarre et Karim Lebrun.

| Mise en place (k€) | Maintien amélioré | Refonte ciblée | Remplacement complet |
|---|---:|---:|---:|
| Devis du fournisseur | 60 | 310 | 1 900 |
| Interfaces | 15 | 95 | 180 |
| Dispositif d'accès distant | 25 | 65 | *inclus* |
| Données | 5 | 50 | 120 |
| Formation | 15 | 50 | 110 |
| Double fonctionnement | — | 50 | 150 |
| Renfort pendant l'apprentissage | — | 30 | 90 |
| Extinction des anciens outils | — | 15 | 40 |
| Test de sortie | — | 15 | 30 |
| **Total de mise en place** | **120** | **680** | **2 620** |
| *Rapport entre coût complet et devis* | *2,0* | *2,2* | *1,4* |

| Fonctionnement annuel (k€) | Maintien amélioré | Refonte ciblée | Remplacement complet |
|---|---:|---:|---:|
| Abonnements supplémentaires | 30 | 96 | 255 |
| Administration et support | 35 | 48 | 85 |
| Gestion des accès et des traces | 20 | 26 | 30 |
| Formation continue | 5 | 20 | 40 |
| **Total par an** | **90** | **190** | **410** |
| **Coût sur cinq ans** | **570** | **1 630** | **4 670** |

Trois constats.

Le remplacement complet **ne rentre pas** dans l'enveloppe. À 2 620 k€, il la dépasse de 620 k€. Personne n'a menti : Olivier comparait un devis à un budget.

La refonte ciblée coûte 2,2 fois son devis. Plus l'outil acheté est petit, plus la part du travail interne pèse. Un petit devis appelle davantage de méfiance, non moins.

Sur cinq ans, le fonctionnement dépasse la mise en place dans deux cas sur trois. Or les comités passent l'essentiel de leur temps sur la seconde, parce que c'est elle qui demande une signature.

## 11.4 Qui paie ?

Un coût complet ne suffit pas. Il faut savoir *dans quel budget* tombe chaque ligne, parce qu'une dépense sans budget ne sera pas faite.

| Poste de la refonte | Budget qui le porte | Ce qui se passe si l'on oublie de le dire |
|---|---|---|
| Paramétrage, interfaces | Investissement, DSI | Rien : c'est le poste que tout le monde voit |
| Formation | Ressources humaines, ou services clients ? | Chacun croit que l'autre l'a prévue |
| Renfort | Services clients | Olivier le finance en supprimant une embauche |
| Gestion des accès et des traces | Sécurité | Claire découvre 26 k€ par an après la signature |
| Abonnement à partir de l'an 2 | Services clients | Le budget de l'année suivante est déjà entamé |
| Extinction | Personne | Les anciens outils restent allumés |

L'exercice provoque des discussions désagréables. Mieux vaut les avoir avant la signature. Il révèle aussi un phénomène que l'on retrouvera tout au long du cours : **un projet peut améliorer les comptes d'un service en dégradant ceux d'un autre**, et le second ne sera pas un allié.

## 11.5 Jusqu'où aller ? Deux écoles

Certains financiers refusent d'inclure les salaires des personnes déjà employées. Leur argument est sérieux : ces salaires seront versés avec ou sans le projet, et les compter ferait croire à une dépense supplémentaire. C'est le raisonnement **différentiel**, celui du chapitre 13.

D'autres les incluent toujours. Leur argument est tout aussi sérieux : le temps de Malik Ferhaoui n'est pas gratuit, puisqu'il ne fera pas autre chose. C'est le **coût d'opportunité** (*opportunity cost*) : la valeur de la meilleure chose à laquelle on renonce.

Les deux répondent à des questions différentes. *Combien d'argent faut-il sortir ?* Seulement les dépenses nouvelles. *Ce projet est-il le meilleur usage de nos moyens ?* Il faut alors regarder aussi le temps des équipes. La bonne présentation montre les deux séparément : la refonte demande 680 k€ de dépenses, **et** 340 jours de travail des équipes internes, dont 90 de deux spécialistes que trois autres projets réclament. Additionner les deux en un seul chiffre les rendrait illisibles.

## 11.6 Une méthode : le coût par les événements

Partir d'une liste de postes conduit à recopier celle du projet précédent. Une autre voie consiste à raconter la vie de la solution, événement par événement, et à demander chaque fois : *qui travaille, qui attend, qui facture ?*

```mermaid
flowchart TD
    A["Étudier et choisir"] --> B["Construire et relier"]
    B --> C["Reprendre les données"]
    C --> D["Former et basculer"]
    D --> E["Faire tourner les deux systèmes"]
    E --> F["Exploiter, année après année"]
    F --> G["Faire évoluer, absorber les hausses de prix"]
    G --> H["Sortir : récupérer, archiver, fermer"]
```


*Les devis couvrent surtout la deuxième case. La dernière est celle que l'on découvre le plus tard.*

Pour chaque ligne, notez la **qualité de l'estimation** : *devis signé*, *mesure interne*, *comparaison avec un projet passé* ou *avis*. Un total qui repose aux trois quarts sur des avis doit être présenté comme une fourchette.

**Là où la méthode se retourne.** Une fois appris, le coût complet peut servir à tuer n'importe quel projet : il suffit de détailler les coûts de la solution que l'on n'aime pas et de laisser vagues ceux de l'existant. Ne rien faire a aussi un coût complet. Les quatre outils actuels d'Olivier ont des licences, des pannes, un prestataire qui augmente ses tarifs, et un informaticien qui part à la retraite dans deux ans. À précision égale, ou pas du tout. Quant à Atelier Martin, son patron ne remplira jamais ce tableau. Une seule question lui rend l'essentiel du service : *« Et après la première année, je paie quoi, et comment je m'en vais ? »*

## 11.7 Exercice : la messagerie de Rivemont

La ville change de messagerie pour 420 agents. Devis : 38 000 € la première année pour les licences, puis 46 000 € par an. Éléments recueillis : une demi-journée de formation par agent (coût horaire moyen de 29 €, 3,5 heures) ; prestataire de migration, 22 000 € ; ancien contrat à 31 000 € par an, dont le préavis de résiliation est de six mois ; deux techniciens mobilisés 30 jours chacun ; neuf boîtes partagées utilisées par les services sociaux, que la nouvelle solution ne reprend pas automatiquement.

**À produire :** le coût de la première année en dépenses nouvelles, le coût en temps d'agents présenté à part, la question que les pièces ne permettent pas de trancher, et le budget qui portera chaque poste.

??? success "Corrigé"

    *Dépenses nouvelles la première année.* 38 000 + 22 000 = 60 000 €. Si le préavis n'a pas été envoyé à temps, il faut ajouter jusqu'à six mois d'ancien contrat, soit 15 500 €, qui ne sont pas une dépense *nouvelle* mais une économie retardée.

    *Temps d'agents.* 420 × 3,5 = 1 470 heures, soit environ 42 600 € de temps au coût moyen. À présenter à part : aucun chèque ne sera signé. Ajoutez 60 jours de techniciens, avec le nom de ce qu'ils ne feront pas.

    *Question ouverte.* Les neuf boîtes partagées. Que contiennent-elles, qui les lit la nuit ou pendant les congés, et que se passe-t-il pour une famille si un message se perd ? Ce poste ne vaut peut-être que 3 000 €, et c'est lui qui peut faire échouer la bascule.

    *Budgets.* Licences : fonctionnement. Prestataire : à examiner avec la direction des finances. Formation : chaque direction libère ses agents, il faut donc l'accord de chacune.

    À partir de la deuxième année, la nouvelle solution coûte 15 000 € de plus par an que l'ancienne (46 000 − 31 000). On doit pouvoir dire ce que la ville obtient en échange.

    **Erreur fréquente.** Additionner 60 000 et 42 600 pour annoncer « un projet à 102 600 € ». Le conseil municipal demanderait où sont passés les 42 600.

## 11.8 À retenir

Le devis dit ce que le fournisseur facturera. Le coût complet raconte toute la vie de la solution, jusqu'à son extinction, et désigne le budget qui portera chaque poste. L'argent à sortir et le temps à mobiliser se présentent séparément. L'existant doit être chiffré avec la même sévérité que le projet.

**Question de transfert.** Prenez un outil que votre équipe exploite. Pouvez-vous citer le coût annuel complet, et le nom de celui qui paierait son extinction ?

**Pour continuer.** Chapitre 34 pour la sortie d'un contrat, chapitre 39 pour le budget récurrent, chapitre 40 pour l'extinction. [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md) traite l'obsolescence et le remplacement du point de vue technique.

**Bibliographie commentée.** *Évaluation publique :* le rapport de la Cour des comptes de 2020 sur les grands projets numériques de l'État détaille, dossier par dossier, des coûts oubliés au départ ; il rappelle aussi que les administrations connaissaient mal leurs coûts complets. *Étude :* Flyvbjerg et ses coauteurs, cités au chapitre 4, mesurent un écart qui **exclut** déjà la maintenance et l'exploitation.

---
