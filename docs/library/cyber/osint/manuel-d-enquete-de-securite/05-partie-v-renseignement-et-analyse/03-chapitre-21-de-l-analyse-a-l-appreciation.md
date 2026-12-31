---
title: Chapitre 21 — De l'analyse à l'appréciation
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie V — Renseignement et analyse
  - index.md
---

## 21.1 Construire un raisonnement complet

Une appréciation solide relie quatre étages, et le lecteur doit pouvoir descendre de l'un à l'autre : la **conclusion**, le **raisonnement**, les **faits**, les **pièces**.

> **Conclusion.** Un déport est nécessaire sur Cobaltine jusqu'au 30 juin 2028.
>
> **Raisonnement.** M. Martin percevra une somme qui dépend du chiffre d'affaires de cette société. Le poste comporte un avis sur le choix des sous-traitants. Il pourrait donc influencer une décision dont il tirerait profit.
>
> **Faits.** Complément de 5 % jusqu'à l'exercice 2027 ; Cobaltine cotraitante d'Orvane jusqu'en mai 2028 ; avis prévu par la fiche de poste.
>
> **Pièces.** DOC-011 ; DOC-012 ; fiche de poste du 12 décembre 2025.

Si l'on retire une pièce et que la conclusion tient toujours, cette pièce est accessoire. Si la conclusion s'écroule, il faut vérifier cette pièce deux fois. On appelle cela chercher la **poutre** du dossier. Ici, c'est DOC-011.

## 21.2 Dire son degré de certitude

On choisit quelques expressions et l'on s'y tient.

| Expression | Emploi |
|---|---|
| Nous avons établi que | Pièces concordantes, d'origine indépendante ou émanant de l'autorité compétente |
| Il est très probable que | Une explication domine, les autres sont fortement contredites |
| Il est probable que | Plus d'éléments pour que contre |
| Il est possible que | Compatible avec les faits, sans soutien particulier |
| Nous ne pouvons pas déterminer si | Les éléments manquent |

On indique séparément la **confiance** que l'on accorde à son propre jugement, élevée, moyenne ou faible, et la raison. « Il est probable qu'il s'agisse d'un oubli ; notre confiance est moyenne, car cette appréciation repose en partie sur son explication. »

Les mots « semble », « paraît » et « on peut penser que » masquent en général un raisonnement inachevé. On les supprime, puis on regarde ce qu'il reste de la phrase.

## 21.3 Le contradicteur

Avant de conclure, quelqu'un tente de démolir le travail. Ce rôle se confie explicitement, sinon personne n'ose. Bruno Tessier demande à **Inès Aubry**, juriste, de défendre la position contraire.

Elle pose quatre questions. « Pourquoi écrivez-vous "omis" plutôt que "non mentionné" ? » Salomé corrige : le premier mot suggère une faute. « Auriez-vous remarqué cette clause si la société n'avait pas travaillé avec nous ? » Non, et c'est normal : la pertinence dépend du poste. « Que diriez-vous si le candidat était votre ami ? » Le même déport. « Et s'il refusait la mesure ? » Il faudrait alors réorganiser la fonction ou renoncer. La réponse est ajoutée au rapport.

## 21.4 Le dossier à charge et à décharge

On relit la liste des faits en cochant ceux qui sont favorables. S'il n'y en a aucun, le dossier a été mal instruit. Pour Alexandre Martin, on trouve : un diplôme confirmé, trois emplois réels, des autorisations d'activité secondaire présentées, deux intérêts déclarés sans qu'on les demande précisément, une sollicitation rapportée, un acte remis en un jour, un secret professionnel respecté.

Cette liste ne sert pas à adoucir le rapport. Elle fait partie de la vérité.

## 21.5 S'arrêter

Il restera toujours une vérification possible. On revient au mandat et l'on se demande si une information supplémentaire pourrait **changer la décision ou la mesure**. Si la réponse est non, on s'arrête. Les six questions ont une réponse ; aucune recherche n'a rien apporté depuis trois jours ; l'échéance approche. Le 10 février, Salomé clôt la recherche et l'écrit au journal.

## 21.6 Savoir ce que valent ses « probable »

On peut dire « probable » toute sa vie sans jamais vérifier ce que ce mot recouvre. Une méthode simple permet de s'étalonner. Chaque fois que l'on formule une appréciation vérifiable, on note un pourcentage dans un carnet privé, sans aucun nom. « L'école confirmera la date : 95 %. » « L'écart sur la fonction viendra d'un intérim : 60 %. » On revient six mois plus tard et l'on compte.

Si les affirmations notées à 80 % se réalisent huit fois sur dix, le jugement est bien réglé. Si elles se réalisent cinq fois sur dix, on était trop sûr de soi. Presque tous les débutants le sont. La correction est rapide, parce que l'on dispose enfin d'un retour, ce que les dossiers réels offrent rarement.

Le pourcentage reste dans le carnet. Dans le rapport, on emploie les mots du tableau précédent. Écrire « 73 % de chances qu'il s'agisse d'un oubli » donnerait à une impression l'apparence d'une mesure.

## 21.7 Exercice

**Mission.** Lisez cette conclusion : « M. Ravel semble entretenir des liens étroits avec plusieurs sociétés du secteur. Compte tenu de son parcours international et de certaines imprécisions, la prudence recommande d'écarter sa candidature. » Le dossier contient : deux mandats terminés, avec leurs pièces ; un stage à l'étranger de six mois ; une erreur d'un mois dans une date, corrigée par l'intéressé ; une participation de 3 % dans une société sans relation avec l'employeur, déclarée. Une contradiction demeure entre la fin d'un mandat au registre, 2021, et un site ancien qui cite encore M. Ravel comme gérant. Réécrivez.

**Corrigé possible.** « Le parcours de M. Ravel est confirmé (DOC-002 à DOC-006). Ses deux mandats ont pris fin en 2019 et en 2021 ; le site qui le cite encore n'a pas été modifié depuis 2020, selon les archives consultées (DOC-008). Il a déclaré une participation de 3 % dans une société sans relation connue avec nous (DOC-007). Une date erronée d'un mois a été corrigée à notre demande. Nous n'avons identifié aucun élément défavorable en rapport avec le poste. Nous recommandons que la participation soit inscrite au registre des intérêts et revue si une relation commerciale apparaît. Confiance élevée. »

**Ce que l'on évalue.** Le stage à l'étranger a disparu, car aucun mécanisme ne le rend pertinent. « Liens étroits » est devenu trois faits datés. La recommandation a changé de sens. **Le premier texte aurait écarté quelqu'un sans contenir une seule raison.**
