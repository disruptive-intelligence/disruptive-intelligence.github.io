---
title: Chapitre 62 — Faire durer sans figer
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie XII — Évaluer, corriger ou arrêter
  - index.md
---

## 62.1 Un an après

M31. Vous retournez voir l'équipe de Lyon. Le point quotidien a lieu un jour sur deux. Deux techniciens récemment arrivés ne connaissent pas le dossier provisoire. La règle des actes courants n'a pas été revue depuis quatorze mois, et trois exceptions « temporaires » sont toujours là. Bastien n'écrit plus de commentaires : ses après-midi ont été absorbés par les urgences.

Personne n'a décidé cela. Que s'est-il passé ?

## 62.2 L'érosion ordinaire

Un changement s'use pour des raisons simples. Les gens partent, et le savoir avec eux. L'attention se porte ailleurs. Le soutien s'arrête d'un coup. Une petite entorse devient la pratique. Et le contexte bouge : ce qui convenait en M19 ne convient plus.

Le maintien demande donc un travail. Il est moins visible que le lancement, et personne n'a de budget pour lui. L'organisation finance des projets, c'est-à-dire des débuts.

## 62.3 Transférer la responsabilité

Le projet se termine. Chaque élément qui doit vivre reçoit un **propriétaire dans l'organisation ordinaire**, avec du temps et un rendez-vous.

| Ce qui doit vivre | Propriétaire | Rendez-vous | Ce qui arrive sans cela |
|---|---|---|---|
| Règle des actes courants | Claire Nadeau et Olivier Sarre | Tous les six mois | Exceptions empilées |
| Cas d'exercice | Responsable du service | Un nouveau par mois | Exercices périmés |
| Parcours des arrivants | Chefs d'équipe | À chaque embauche | Raccourcis transmis |
| Échanges entre techniciens | Bastien, deux après-midi **protégés** | Chaque semaine | Silence |
| Mesures du chapitre 58 | Un contrôleur de gestion | Trimestre | Retour à « 98 % » |
| Journée sans l'outil | Malik Ferhaoui | Trimestre | Compétence perdue |

Le mot « protégés » a été ajouté à M31. Un temps qui n'est pas défendu par quelqu'un de plus haut placé sera repris par la première urgence.

## 62.4 Trois, six, douze mois

On prévoit trois visites, dès la bascule, avec chacune sa question.

**À trois mois :** *est-ce que cela fonctionne ?* On corrige. Les difficultés sont encore visibles, les gens en parlent volontiers.
**À six mois :** *qu'est-ce qui s'est transformé ?* On cherche les adaptations. Certaines sont des progrès à partager, d'autres des pertes.
**À douze mois :** *en avons-nous encore besoin ?* On rouvre la décision elle-même.

La troisième question manque partout. Une règle créée pour un risque disparu, un rapport que personne ne lit, un point quotidien devenu inutile continuent parce que rien ne les arrête. Un bon changement contient la façon de s'en défaire.

## 62.5 Fidélité ou adaptation ?

Faut-il que la pratique reste identique à ce qui a été conçu ? La recherche sur la mise en œuvre connaît bien ce débat. Ceux qui défendent la **fidélité** craignent qu'à force d'ajustements il ne reste que le nom. Ceux qui défendent l'**adaptation** observent qu'une pratique rigide est abandonnée dès que la situation s'écarte du manuel.

On s'en sort en séparant le **noyau** de la **périphérie**. Le noyau est ce qui produit l'effet, ou protège quelqu'un. Il ne change qu'avec une décision. La périphérie appartient aux équipes.

*Noyau :* identité, trace, question sur l'utilisation de la pompe, une seule personne responsable d'une panne jusqu'au bout. *Périphérie :* l'heure du point, l'ordre des écrans, la forme des commentaires, qui rappelle l'hôpital.

Ce tri s'écrit. Sans lui, un nouveau responsable changera l'identité, parce qu'elle ralentit, et conservera religieusement l'heure du point.

## 62.6 Entretenir la contradiction

Un changement réussi se défend contre ses critiques. Ceux qui l'ont porté ont été promus. Les défauts deviennent difficiles à signaler. Il faut donc **garder un endroit où l'on peut dire que cela ne va plus** : une question rituelle au comité (*« qu'est-ce qui a cessé de fonctionner ? »*), un droit pour tout technicien de demander l'examen d'une règle, une personne extérieure invitée une fois par an.

On parle parfois d'organisation *apprenante*. L'expression promet beaucoup. Un test plus modeste suffit : **citez une règle que vous avez supprimée cette année parce qu'un exécutant a montré qu'elle ne servait pas.** Chez HELIOMED, il y en a deux.

```mermaid
flowchart TD
    B["Bascule"] --> T["3 mois : est-ce que cela fonctionne ?"]
    T --> S["6 mois : qu'est-ce qui s'est transformé ?"]
    S --> N{"Noyau ou périphérie ?"}
    N -- "périphérie" --> L["Laisser, partager les bonnes idées"]
    N -- "noyau" --> D["Rétablir, ou décider de changer"]
    L --> A["12 mois : en avons-nous encore besoin ?"]
    D --> A
    A -- oui --> R["Nouveau rendez-vous dans un an"]
    A -- non --> X["Supprimer, et le dire"]
    R --> A
```


*La boucle finale n'a pas de fin prévue. Elle coûte une demi-journée par an.*

## 62.7 Une méthode : la lettre au successeur

Écrivez deux pages à la personne qui reprendra le service dans trois ans et qui n'aura connu aucun d'entre vous. *Pourquoi nous avons changé. Ce qui ne doit pas bouger, et pourquoi. Ce que vous pouvez modifier demain. Ce que nous avons raté. Ce que nous surveillions. Les trois personnes à qui parler.*

Ce texte vaut mieux que le dossier de projet, que personne ne retrouvera. Il oblige aussi à un aveu, la quatrième rubrique. Celui d'HELIOMED dit : *« Nous avons oublié la nuit, deux fois. »*

**Là où la méthode se retourne.** L'entretien permanent d'un changement peut devenir une bureaucratie qui s'entretient elle-même. Six rendez-vous par trimestre pour une équipe de huit personnes, c'est trop : regroupez-les. Certains changements n'ont pas vocation à durer, comme une procédure de crise. Et chez Atelier Martin, ce qui fait durer est une personne. Quand Martine est partie en retraite, le planning en couleurs a tenu deux semaines. Sa remplaçante a ensuite proposé autre chose, de plus simple. C'était mieux ainsi.

## 62.8 Exercice : la règle des quinze jours

Il y a trois ans, après un incident, une entreprise a décidé que toute nouvelle application serait examinée par la sécurité sous quinze jours. Aujourd'hui : délai réel, 41 jours ; 60 % des demandes concernent des outils déjà examinés ailleurs dans le groupe ; 22 applications ont été installées sans demande ; l'équipe a changé en totalité ; personne ne sait quel incident était à l'origine.

**À produire :** le noyau et la périphérie ; la décision à un, trois et douze mois ; la question à poser d'abord.

??? success "Corrigé"

    *Première question :* quel danger la règle devait-elle éviter ? Cherchez l'incident d'origine, auprès d'anciens salariés ou dans les comptes rendus. Sans lui, on ne peut pas distinguer le noyau.

    *Noyau probable :* aucune donnée sensible ne part dans un outil que personne n'a examiné. *Périphérie :* les quinze jours, le formulaire, l'examen identique pour tous.

    *Un mois.* Accepter sans nouvel examen ce qui a été examiné dans le groupe depuis moins d'un an : 60 % des demandes disparaissent. Inviter les 22 à se déclarer, sans sanction.
    *Trois mois.* Examen proportionné : cinq questions, et un examen complet seulement si l'outil reçoit des données sensibles ou se connecte à un système important.
    *Douze mois.* Mesurer le délai, les installations non déclarées et ce que les examens ont **réellement** empêché. Si la réponse est « rien », reprendre la décision.

    Supprimer la règle tout de suite est imprudent tant que l'incident d'origine reste inconnu (chapitre 23).

    **Erreur fréquente.** Recruter pour revenir à quinze jours.

## 62.9 À retenir

Un changement s'érode par les départs, l'attention qui se déplace et le soutien qui s'arrête. Chaque élément reçoit un propriétaire, un temps protégé et un rendez-vous. À trois, six et douze mois, on pose trois questions différentes, dont la dernière porte sur l'utilité même. On protège le noyau, on libère la périphérie. On garde un endroit où dire que cela ne va plus.

**Question de transfert.** Laquelle de vos règles de sécurité n'a pas été rouverte depuis trois ans ? Qui sait encore pourquoi elle existe ?

**Pour continuer.** Chapitre 65 pour faire vivre un service de sécurité, chapitre 79 pour hériter du travail d'un autre.

**Bibliographie commentée.** *Recherche sur la mise en œuvre :* la théorie de la normalisation (chapitre 44) décrit le travail de maintien. *Étude sur l'adaptation :* S. W. Stirman et ses coauteurs, « The FRAME: An Expanded Framework for Reporting Adaptations and Modifications to Evidence-Based Interventions », [*Implementation Science*, vol. 14, 2019](https://doi.org/10.1186/s13012-019-0898-y), pour décrire une adaptation avec précision.

---
