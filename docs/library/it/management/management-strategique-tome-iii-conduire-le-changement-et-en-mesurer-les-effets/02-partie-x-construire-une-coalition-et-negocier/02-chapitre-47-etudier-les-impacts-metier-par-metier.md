---
title: Chapitre 47 — Étudier les impacts métier par métier
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie X — Construire une coalition et négocier
  - index.md
---

## 47.1 « Impact faible »

M6. Le tableau d'impact fourni par Calyx comporte une ligne par service et une couleur. *Services clients : modéré. Usine : faible. Prestataires : faible. Nuit : non évalué.*

Vous choisissez la ligne la plus rassurante, « usine : faible », et vous passez une matinée avec un technicien de maintenance. Il porte des gants. L'application de validation demande un doigt nu sur un écran.

Que vaut une couleur ?

## 47.2 Regarder le travail, et non le service

Un changement ne touche pas « un service ». Il touche un **métier, dans une situation, à une heure donnée**. On l'examine sous six angles.

| Angle | Question | Salomé, technicienne de nuit | Technicien de Norélis |
|---|---|---|---|
| **Tâches** | Qu'ajoute-t-on ? Que retire-t-on ? | + qualifier, + autoriser ; − appeler Bastien | + 5 min de saisie ; − formulaire papier |
| **Horaires** | Quand le travail se fait-il ? | Pics à 22 h et 5 h | Déplacements allongés en fin de journée |
| **Responsabilités** | De quoi répond-elle maintenant ? | **Décide seule d'ouvrir un accès** | De l'exactitude de la fiche |
| **Objectifs et paie** | Sur quoi est-elle jugée ? | Délai de 24 h | Nombre d'interventions |
| **Contrôle** | Qu'est-ce qui devient visible ? | Chaque geste, à la minute | Ses pauses entre deux sites |
| **Compétences** | Que doit-elle savoir de nouveau ? | Interroger un hôpital, refuser | Peu de chose |

La troisième ligne du tableau de Salomé est un changement de métier. Elle exécutait une décision. Elle la prend. Son salaire, sa fiche de poste et sa formation n'ont pas bougé. Le tableau de Calyx disait « non évalué ».

La quatrième ligne de Norélis contient une contradiction : on lui demande de mieux saisir et on le paie pour aller vite.

## 47.3 Les écarts qui disparaissent dans la moyenne

Cinq situations doivent être regardées séparément, parce que les moyennes les effacent.

**Les sites.** Le même outil arrive à Lyon dans un bureau, à Saint-Étienne dans un atelier bruyant.

**Les statuts.** Un intérimaire, un apprenti, un prestataire n'ont ni les mêmes accès, ni la même formation, ni la même possibilité de se plaindre.

**La nuit et le week-end.** Moins de monde, moins de soutien, davantage de cas étranges.

**Les personnes en situation de handicap.** Un technicien distingue mal le rouge du vert, et toute l'urgence du nouvel écran repose sur ces deux couleurs. Une collègue utilise un lecteur d'écran. L'employeur doit prendre les mesures appropriées pour leur permettre de conserver leur emploi, sauf charge disproportionnée[^c47-handicap]. Le sujet se traite au choix de l'outil. Après, il devient une exception coûteuse et gênante pour la personne.

**Ceux qui arrivent.** Le changement est expliqué à ceux qui sont là. Que trouvera la personne embauchée dans huit mois ?

Cette liste fait souvent naître une objection : *« On ne peut pas concevoir pour chaque cas particulier. »* L'expérience suggère le contraire. Un contraste suffisant, un texte à côté de la couleur et un gros bouton servent au technicien daltonien, à celui qui porte des gants et à tous les autres à 4 heures du matin. Concevoir pour les situations difficiles améliore en général l'ordinaire.

## 47.4 Mesurer la somme, pas chaque changement

Chaque projet évalue ses propres effets et les juge raisonnables. Personne n'additionne. Pour l'équipe de jour de Lyon, le même trimestre contient le nouvel outil, le changement de téléphonie, la réforme des congés, un déménagement d'étage, un nouveau directeur adjoint et l'authentification à deux facteurs.

La dernière ligne vous appartient.

Une **carte de charge de changement** se lit en lignes (équipes) et en colonnes (mois). On y met un point par changement qui modifie un geste quotidien. À partir de trois points dans la même case, quelque chose doit bouger. Le chiffre de trois n'est pas une loi : c'est une alarme pour ouvrir la discussion. Le chapitre 57 la reprend.

## 47.5 Une méthode : l'analyse en trois passages

*Premier passage, sur document.* On liste les métiers, et non les services. Une heure.

*Deuxième passage, sur place.* Pour chaque métier très touché, on suit une personne deux heures et l'on remplit les six angles **avec elle**.

*Troisième passage, en réunion.* On confronte : *voici ce que nous avons compris, qu'est-ce qui est faux ?*

La sortie est une liste courte de **contradictions à résoudre**, et non une carte de couleurs. Chez HELIOMED, il y en a quatre : la responsabilité nouvelle de la nuit sans reconnaissance ; la paie de Norélis ; les gants ; les couleurs seules. Chacune reçoit un responsable. Le reste se corrige en avançant.

```mermaid
flowchart TD
    M["Un métier, une situation, une heure"] --> A["Ce qui s'ajoute"]
    M --> R["Ce qui se retire"]
    A --> C{"Ce que l'on demande<br/>et ce que l'on récompense<br/>vont-ils ensemble ?"}
    R --> C
    C -- non --> X["Contradiction à résoudre<br/>avant la mise en service"]
    C -- oui --> S{"La somme des changements<br/>est-elle tenable ce trimestre ?"}
    S -- non --> Y["Décaler ou supprimer quelque chose"]
    S -- oui --> P["Plan d'accompagnement, chapitre 52"]
```


*On arrive au plan d'accompagnement en dernier. Accompagner une contradiction ne la résout pas.*

**Là où la méthode se retourne.** L'étude d'impact peut devenir un prétexte pour retarder, avec quatre-vingts métiers et un classeur. Limitez-vous à ceux dont une responsabilité, un horaire ou une rémunération change. Elle peut aussi révéler une suppression d'emplois que la direction n'a pas annoncée. Dans ce cas, **arrêtez-vous** : ce n'est pas à vous de l'annoncer dans un entretien, et il y a une procédure. Prévenez Marianne Tissot, et ne mentez pas à la personne : *« Je ne peux pas répondre à cette question, et je vais demander que quelqu'un vous réponde. »*

## 47.6 Exercice : la tournée connectée

Une société de nettoyage donne à 140 agents un téléphone qui enregistre l'entrée et la sortie de chaque salle. Étude d'impact fournie : « Impact faible : deux gestes par salle ». Données : 22 salles par tournée ; 40 % des agents ne lisent pas bien le français ; les badges de salle sont posés à 1,60 m ; trois agents utilisent un fauteuil ou une canne ; on paie la tournée, pas l'heure ; les sous-sols n'ont pas de réseau.

**À produire :** les six angles pour une agente, et les trois contradictions à traiter avant le lancement.

??? success "Corrigé"

    *Tâches :* 44 gestes de plus par tournée. À 20 secondes chacun, cela fait près de **15 minutes**, ce qui n'est pas « faible ». *Horaires :* souvent tôt le matin, personne pour aider. *Responsabilités :* prouver sa présence. *Paie :* la tournée étant payée au forfait, ces 15 minutes sont gratuites pour l'employeur. *Contrôle :* la durée passée dans chaque salle devient visible, y compris les pauses. *Compétences :* lire les messages d'erreur, en français.

    *Contradictions.* 1. Un travail ajouté et non payé, ce qui pose aussi une question de droit. 2. Une preuve de présence impossible à fournir au sous-sol, où l'agente sera réputée absente. 3. Un outil inutilisable par une partie des agents (hauteur, lecture).

    Il faut aussi poser la question que l'étude évite : **à quoi serviront les durées ?** S'il s'agit de prouver au client que la salle a été faite, un seul geste suffit, et l'on n'enregistre pas la durée.

    On peut juger plus urgente la question de la hauteur des badges : elle se règle avec un tournevis.

    **Erreur fréquente.** Proposer un mode d'emploi en plusieurs langues. Il serait utile, et il ne traite aucune des trois contradictions.

## 47.7 À retenir

Un impact se mesure sur un métier, dans une situation, avec six angles. La responsabilité nouvelle et ce que l'on récompense sont les deux plus oubliés. Les moyennes effacent la nuit, les prestataires et les personnes handicapées. Les changements s'additionnent pour ceux qui les reçoivent. Une contradiction se résout, elle ne s'accompagne pas.

**Question de transfert.** Combien de secondes votre dernière mesure de sécurité a-t-elle ajoutées, multipliées par combien de gestes et de personnes ?

**Pour continuer.** Chapitre 50 pour le dialogue social, chapitre 55 pour les fiches de poste, chapitre 57 pour la charge.

**Bibliographie commentée.** *Texte applicable :* code du travail. *Référence d'ergonomie :* Guérin et ses coauteurs, cités au chapitre 20, pour l'observation des situations. *Référentiel :* le RGAA, cité au chapitre 29, donne des critères précis de contraste et de couleur.

[^c47-handicap]: Code du travail, [article L. 5213-6](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033220316), sur les mesures appropriées en faveur des travailleurs handicapés. Vérifiez la version en vigueur.

---
