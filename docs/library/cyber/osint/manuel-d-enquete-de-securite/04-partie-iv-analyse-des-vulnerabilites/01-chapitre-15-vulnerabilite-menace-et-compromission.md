---
title: Chapitre 15 — Vulnérabilité, menace et compromission
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie IV — Analyse des vulnérabilités
  - index.md
---

## 15.1 Trois mots pour trois réalités

Une **vulnérabilité** est une circonstance qui pourrait donner prise. Une **menace** est quelqu'un qui a l'intention et les moyens de s'en servir. Une **compromission** est un fait : la prise a eu lieu, un secret est sorti, une décision a été faussée.

On peut être vulnérable sans être menacé. On peut être menacé sans céder. L'immense majorité des personnes qui présentent une vulnérabilité ne feront jamais rien contre leur organisation. Un rapport qui écrit « il est compromis » alors qu'il a constaté une vulnérabilité franchit deux marches sans preuve.

Les textes officiels français emploient le mot dans un sens proche. Une instruction des services du Premier ministre sur la protection du secret le rattache à la situation d'une personne qui **amoindrit les garanties** qu'elle présente pour l'accès aux informations.[^t1-v15-igi] Le mot décrit une situation. Il ne décrit pas une nature.

## 15.2 Cinq catégories

| Vulnérabilité potentielle | Exemple de situation à évaluer | Question qui la rend concrète |
|---|---|---|
| Conflit d'intérêts | Une participation déclarée interfère avec les décisions du poste | Quelle décision, et quel gain ? |
| Dépendance économique | Un engagement pertinent rend la personne dépendante d'un tiers | Que perdrait-elle en disant non ? |
| Pressions extérieures | Des sollicitations inhabituelles sont rapportées | Qui demande quoi, et contre quoi ? |
| Exposition informationnelle | Des informations professionnelles sensibles sont accessibles | Que pourrait en faire un tiers ? |
| Défaut de fiabilité documentaire | Des incohérences importantes restent inexpliquées | Peut-on encore se fier aux déclarations utiles au poste ? |

Ces catégories portent toutes sur des **circonstances**. Aucune ne parle de caractère, d'origine, d'opinion ou de santé. Ce n'est pas une omission. Un analyste n'a ni la compétence, ni le droit de poser un diagnostic, et une catégorie « personnalité » absorberait très vite tous les préjugés du service.

## 15.3 Ce que la recherche a montré

Aux États-Unis, deux spécialistes ont étudié des cas de personnes ayant trahi leur organisation. Leur article, publié en 2015 dans une revue de la CIA, décrit un **chemin critique** en quatre éléments : des prédispositions personnelles, des événements difficiles, des comportements préoccupants et, enfin, des **réponses maladroites de l'organisation**.[^t1-v15-cp] Le dernier élément surprend. Un licenciement humiliant, une alerte ignorée, une enquête bâclée figurent parmi les facteurs qui aggravent le risque.

Les auteurs ajoutent deux réserves que les présentations rapides oublient. Le nombre de salariés réunissant tous ces facteurs est très faible. Et une petite minorité seulement des personnes qui présentent des prédispositions commet un acte hostile. Autrement dit, le modèle aide à comprendre une histoire **après coup** et à offrir une aide **à temps**. Il ne permet pas de désigner un futur coupable.

Il faut également se rappeler comment ces études sont construites. On part de coupables, et l'on remonte vers leurs difficultés. On constate que beaucoup avaient connu une crise. Mais combien de personnes connaissent une crise sans jamais trahir ? Presque toutes. Conclure de « les coupables avaient des dettes » à « les endettés sont dangereux » est une erreur de raisonnement, et une injustice.

Pour l'employeur, la leçon pratique tient en une phrase : **parmi les quatre éléments, celui qu'il maîtrise le mieux est sa propre réponse.**

## 15.4 Les facteurs protecteurs

Une analyse qui ne contient que des risques est fausse par construction. On recherche avec la même énergie ce qui protège.

| Facteur protecteur | Exemple dans le dossier | Force |
|---|---|---|
| Transparence | Déclaration spontanée de la situation du conjoint | Forte, puisque rien n'obligeait à la connaître |
| Signalement | Sollicitation rapportée sans qu'on l'ait découverte | Forte |
| Procédure | Deux signatures pour le choix d'un sous-traitant | Moyenne à forte, si elle est appliquée |
| Limitation dans le temps | Fin du complément de prix en 2028 | Moyenne |
| Entourage professionnel | Un responsable vers qui se tourner | Moyenne |
| Formation | Sensibilisation aux approches | Faible seule, utile avec les autres |

La transparence mérite sa première place. Une difficulté connue de l'employeur ne permet plus aucun chantage. C'est le **secret** qui donne prise, plus que la situation elle-même.

## 15.5 Du fait au scénario

Pour évaluer une vulnérabilité, on écrit un scénario en cinq éléments. **Qui** pourrait agir ? En s'appuyant sur **quelle** circonstance établie ? Pour obtenir **quoi** ? Par **quel chemin** ? Qu'est-ce qui l'en **empêcherait** ?

> **Scénario plausible.** La direction de Cobaltine demande à son ancien président de recommander sa société pour l'extension du marché portuaire. Il y aurait un intérêt financier direct. Il pourrait agir en rédigeant l'avis technique. Une double validation existe, mais le second lecteur se fie à l'avis.
>
> **Scénario non soutenu.** Un service étranger fait pression sur lui par l'intermédiaire de Cobaltine. Aucun fait du dossier n'indique un lien étranger, une demande ou une pression. Ce scénario n'est pas inscrit au rapport.

Le second scénario n'est pas *impossible*. Presque rien n'est impossible. Il n'est pas **soutenu**, et un rapport n'a pas vocation à dresser la liste de ce que l'on peut imaginer.

## 15.6 Exercice

**Mission.** Quatre notes ont été rédigées sur Léandre Quiroga, technicien de maintenance d'un centre de données fictif. Document 1, son responsable : « Il a demandé deux avances sur salaire cette année. » Document 2, le service du personnel : « Aucune avance enregistrée depuis 2023. » Document 3, une collègue : « Il a l'air épuisé depuis la naissance de ses jumeaux. » Document 4, le journal des accès : « Trois entrées de nuit en novembre, toutes liées à des interventions planifiées. » Quelle vulnérabilité retenez-vous ?

**Corrigé.** Les documents 1 et 2 se contredisent. On demande au responsable d'où il tient l'information : il confondait avec une autre personne. La vulnérabilité économique disparaît, et l'erreur aurait pu suivre Léandre des années. Le document 3 relève de la vie privée et de la santé : il n'entre pas au dossier. Il peut en revanche amener le responsable à proposer un aménagement, hors de toute enquête. Le document 4 est neutre, puisque les entrées correspondent au planning.

**Conclusion attendue.** Aucune vulnérabilité pertinente n'est établie. Facteur protecteur : traçabilité des interventions. **Le piège** consistait à additionner trois éléments faibles, argent, fatigue et accès nocturnes, pour obtenir un portrait inquiétant. Trois fois rien ne fait pas quelque chose.

[^t1-v15-igi]: Services du Premier ministre, [instruction du 1er décembre 2021 sur la protection du secret](https://www.info.gouv.fr/upload/media/content/0001/05/1dbd413d9574bba8df1f282cab4a74f128432209.pdf).
[^t1-v15-cp]: E. Shaw et L. Sellers, [*Application of the Critical-Path Method to Evaluate Insider Risks*](https://www.cia.gov/resources/csi/static/Application-of-Critical-Path-1.pdf), *Studies in Intelligence*, vol. 59, n° 2, juin 2015. L'article porte sur des affaires américaines déjà connues et n'engage que ses auteurs.
