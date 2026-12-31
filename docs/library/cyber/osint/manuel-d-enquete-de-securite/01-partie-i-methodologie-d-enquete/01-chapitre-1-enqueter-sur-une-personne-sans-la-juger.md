---
title: Chapitre 1 — Enquêter sur une personne sans la juger
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie I — Méthodologie d'enquête
  - index.md
---

Une entreprise s'apprête à confier un poste sensible à quelqu'un. Un laboratoire ouvre ses portes à un partenaire. Une administration doit savoir si une personne peut accéder à certaines informations. Dans les trois cas, la même question se pose : **peut-on lui faire confiance pour cela, et à quelles conditions ?**

L'investigation de sécurité sur une personne physique répond à cette question, et à aucune autre. Elle ne dit pas si quelqu'un est une bonne personne. Elle n'explore pas une vie. Elle vérifie des éléments utiles à une décision précise, puis explique ce qu'ils permettent de conclure.

## 1.1 Trois questions que l'on ne mélange jamais

Tout le manuel repose sur trois questions. On les pose dans l'ordre, et l'on garde les réponses séparées.

**Que savons-nous de cette personne ?** On établit des faits : fonctions exercées, diplômes, mandats, responsabilités, déclarations. Chaque fait a une source et une date.

**Que pouvons-nous établir sur son environnement ?** On cherche à comprendre ses engagements professionnels, ses intérêts économiques et, seulement lorsque c'est nécessaire et autorisé, certaines situations qui impliquent un proche.

**Quels risques ressortent effectivement de ces éléments ?** On se demande si des circonstances documentées peuvent créer un conflit d'intérêts, une pression ou une fragilité **pour les fonctions envisagées**.

La confusion la plus grave consiste à sauter de la première à la troisième. « Cette personne a dirigé une société » est un fait. « Cette personne présente un risque » est un jugement. Entre les deux, il faut une démonstration : quelle société, quel lien avec le poste, quel mécanisme, quelle protection déjà en place ?

> **Exemple.** On apprend qu'une candidate a travaillé deux ans à l'étranger. Première question : le fait est-il établi, à quelles dates, pour quel employeur ? Deuxième question : reste-t-il aujourd'hui un lien professionnel ou financier ? Troisième question : ce lien, s'il existe, concerne-t-il les sujets du poste ? Un analyste pressé aurait écrit « profil international, prudence ». Il n'aurait rien démontré, et il aurait peut-être commis une discrimination.

## 1.2 Six spécialités voisines

Le métier emprunte à plusieurs disciplines. Leurs noms sont souvent donnés en anglais, et il est utile de les distinguer.

| Spécialité | Question centrale | Ce qu'elle apporte ici |
|---|---|---|
| *Person-centric OSINT* | Que disent les sources publiques sur cette personne ? | Des méthodes de recherche et de vérification |
| *Background investigation* | Le parcours déclaré est-il exact ? | Le contrôle des diplômes, des emplois et des mandats |
| *Personnel security vetting* | Peut-on confier cet accès ? | Le lien entre des faits et un poste |
| *Protective intelligence* | Cette personne est-elle menacée ou approchée ? | L'attention portée à celui que l'on protège |
| *Insider threat risk assessment* | Un accès légitime peut-il causer un dommage ? | L'étude des situations, et non des caractères |
| *Counterintelligence risk analysis* | Un tiers pourrait-il l'exploiter ? | La compréhension des approches et des pressions |

La quatrième mérite que l'on s'y arrête. Une enquête bien menée protège aussi la personne concernée. Découvrir qu'elle est approchée par un faux cabinet de conseil, ou que ses publications révèlent trop de détails sur son travail, lui rend service. Présenter l'enquête uniquement comme un filtre est une erreur. Elle prépare aussi une prise de poste.

## 1.3 Ce que ce manuel n'est pas

Les services de l'État disposent de moyens que la loi leur réserve : consultation de fichiers, entretiens menés par leurs agents, techniques de renseignement soumises à un contrôle. Ce premier tome ne prétend pas décrire leurs procédures internes. Il enseigne une démarche fondée sur des sources publiques, des documents remis et des entretiens loyaux. Les règles qui encadrent l'action des services sont présentées dans le tome II, à partir de textes publiés, et ce que l'on sait de leurs méthodes dans le tome IV.

La différence n'est pas un détail de forme. Une entreprise qui imiterait un service de renseignement commettrait plusieurs infractions. Une bonne part de la compétence professionnelle consiste à obtenir un résultat solide **avec les moyens que l'on a le droit d'employer**.

## 1.4 Un fait établi n'est pas une interprétation établie

Voici la règle que l'on retrouvera à chaque chapitre : **une information établie ne rend pas automatiquement certaine l'interprétation que l'on en tire.**

Un mandat social inscrit au registre est un fait documentaire. En déduire que ce mandat crée un risque d'espionnage est une interprétation sans fondement. En déduire qu'il pourrait créer un conflit d'intérêts est une **hypothèse** : elle devient sérieuse si la société travaille avec l'employeur, et disparaît si elle a cessé toute activité.

On prend donc l'habitude d'écrire sur deux lignes. La première énonce ce qui est constaté. La seconde commence par « cela pourrait signifier », et se termine par « à condition que ». Si l'on ne trouve pas quoi mettre après « à condition que », l'interprétation est trop vague pour être vérifiée.

## 1.5 Le coût des deux erreurs

On peut se tromper dans deux directions. Écarter à tort quelqu'un de fiable prive une personne d'un emploi, et une organisation d'une compétence. Accepter à tort une situation dangereuse expose des secrets, de l'argent ou des vies.

Aucune méthode n'annule les deux erreurs à la fois. Plus on devient soupçonneux, plus on écarte d'innocents. Le chapitre 37, dans le tome III, montre, chiffres à l'appui, qu'un « bon » indicateur appliqué à un fait rare désigne surtout des gens honnêtes. Un analyste responsable indique donc toujours ce que vaudrait l'erreur inverse de celle qu'il cherche à éviter.

## 1.6 Exercice

**Mission.** Classez les huit phrases suivantes : fait établi, déclaration, hypothèse ou jugement de valeur. Réécrivez celles qui mélangent plusieurs catégories.

1. « Le registre indique une cessation de mandat déposée le 18 mars. »
2. « Il dit avoir quitté cette société en décembre. »
3. « Il a dissimulé la date réelle de son départ. »
4. « Elle a des liens troubles avec un fournisseur. »
5. « Son conjoint travaille chez un fournisseur, selon sa propre déclaration. »
6. « Elle pourrait se trouver en conflit d'intérêts si elle participait au choix de ce fournisseur. »
7. « C'est quelqu'un de très ambitieux. »
8. « Son profil public cite trois projets dont le nom n'est pas connu du public. »

**Corrigé.** La première est un fait établi : il porte sur le registre, pas sur le départ lui-même. La deuxième est une déclaration. La troisième mêle un écart de dates à une intention ; on écrira « la date déclarée est antérieure de trois mois au dépôt ; l'explication reste à vérifier ». La quatrième est un jugement, sans contenu vérifiable. La cinquième est une déclaration, dont le statut est clairement indiqué. La sixième est une hypothèse correctement formulée, avec sa condition. La septième est un jugement sur le caractère, sans utilité. La huitième contient un fait (« cite trois projets ») et une affirmation à prouver (« pas connu du public »), que l'on vérifie auprès du responsable des projets.

**Ce que l'on évalue.** Séparer le fait de son interprétation vaut la moitié des points. Repérer que la première phrase ne prouve pas la date du départ en vaut un quart. Le reste récompense des réécritures neutres.
