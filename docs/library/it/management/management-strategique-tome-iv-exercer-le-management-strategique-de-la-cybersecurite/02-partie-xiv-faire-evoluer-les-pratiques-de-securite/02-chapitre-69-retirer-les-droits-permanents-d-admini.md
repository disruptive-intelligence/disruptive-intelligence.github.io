---
title: Chapitre 69 — Retirer les droits permanents d'administration
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

## 69.1 Soixante et un comptes

M37. HELIOMED compte **61 comptes** qui ont en permanence tous les droits sur une partie des systèmes. Quelqu'un qui en vole un possède la maison. Chacun en convient.

Vous annoncez leur suppression. Le soir même, Amélie Roux, administratrice à Nantes, vous écrit : *« Très bien. Qui relance la chaîne de tests à 6 h 40 quand elle se bloque ? Ça arrive deux fois par semaine, et c'est moi. »*

Saviez-vous que cette chaîne se bloquait ?

## 69.2 Un privilège cache un travail

Les droits permanents s'accumulent pour des raisons honnêtes. Une urgence, un projet, un départ. Chacun d'eux répare quelque chose que l'organisation ne sait pas faire autrement. C'est la clôture du chapitre 23 : avant de la retirer, cherchez pourquoi elle est là.

Le principe visé s'appelle **l'absence de privilège permanent** (*zero standing privileges*). On reçoit un droit au moment du besoin (*just in time*), limité à une tâche (*just enough*), et il disparaît ensuite. Un compte volé la nuit ne vaut alors presque rien.

Ce modèle suppose que l'on sache ce que les gens font de leurs droits. Personne ne le savait.

## 69.3 Observer un mois

Pendant trente jours, on enregistre les usages, en l'annonçant.

| Usage constaté | Comptes | Ce que cela veut dire |
|---|---:|---|
| Aucune utilisation | 23 | Retirer, après avoir demandé |
| Une à trois utilisations | 21 | Accès temporaire, sur demande |
| Utilisation régulière | 17 | Étudier un par un |
| **Total** | **61** | |

Attention aux 23 premiers. L'un d'eux ne sert qu'à la clôture annuelle des comptes, en janvier. Un autre appartient à une machine. Trente jours ne montrent pas ce qui arrive une fois par an : on **suspend** avant de supprimer, et l'on prévient.

Pour les 17 réguliers, vous passez une heure avec chacun. Vous découvrez quatre familles de besoins : relancer un service ; installer un logiciel ; lire des journaux ; réparer des droits mal posés. **Trois sur quatre n'exigent pas d'être administrateur.** Il manquait un bouton.

## 69.4 Remplacer avant de retirer

| Besoin | Remplacement | Délai pour la personne |
|---|---|---|
| Relancer la chaîne de tests | Une action préparée, limitée à ce service, tracée | 20 secondes |
| Installer un logiciel connu | Un catalogue en libre-service | 2 min |
| Lire des journaux | Un droit de lecture, permanent et sans danger | Immédiat |
| Acte courant d'administration | Élévation automatique d'une heure, motif en une ligne | 1 à 3 min |
| Acte à risque | Élévation approuvée par une seconde personne | 15 min en journée, 30 la nuit |
| Système en panne, plus rien ne marche | Compte de secours scellé, alerte à l'ouverture | 5 min |

La règle est : **aucun droit n'est retiré avant que son remplacement ait servi trois fois**, par la personne concernée, en situation réelle. Amélie a essayé le bouton trois matins. Le deuxième, il n'a pas marché. On a trouvé pourquoi, et elle a rendu ses droits le vendredi.

La dernière ligne n'est pas négociable non plus, dans l'autre sens. Le jour où le système d'élévation tombe, il faut pouvoir entrer. Et l'on essaie ce compte chaque trimestre, car un secours non essayé est une supposition.

## 69.5 Négocier les exceptions

Certains garderont des droits étendus. Une exception honnête porte cinq informations : *qui, sur quoi, pourquoi, avec quelle compensation, jusqu'à quand*. Elle est signée par le responsable de l'activité, et non par vous.

Deux visions s'affrontent ici. Pour les plus stricts, chaque exception est une brèche, et une règle qui en accepte n'en est plus une. Pour les autres, une règle sans exception sera violée en secret. La pratique donne raison aux seconds, avec une réserve importante : **une exception qui se renouvelle trois fois indique que la règle, ou l'outil, est mal conçu.** Corrigez-les. Sur les neuf exceptions de M37, six ont disparu en quatre mois, parce qu'on a écrit les six automatismes qui manquaient.

Parmi les demandeurs d'exception, il y avait l'équipe de sécurité. Claire a refusé. *« Nous passerons par le même écran que les autres. S'il est insupportable, nous le saurons avant eux. »*

## 69.6 Ce que cela coûte

Au bout de trois mois :

| Mesure | Avant | Après |
|---|---:|---:|
| Comptes disposant de droits permanents | 61 | 7 |
| Délai médian d'une intervention d'exploitation | 18 min | 21 min |
| … du dixième le plus lent | 1 h 10 | **2 h 05** |
| Demandes au support, par semaine | 140 | 171, puis 133 |
| Ouvertures du compte scellé | — | 5, dont 2 par erreur |

La médiane rassure. La troisième ligne mérite une enquête : certaines interventions sont devenues presque deux fois plus longues. Ce sont celles qui enchaînent quatre ou cinq systèmes, avec une élévation pour chacun. On a créé une élévation **par intervention**, qui ouvre d'un coup les accès nécessaires. Une moyenne aurait caché tout cela.

Le support a connu cinq semaines difficiles. Cette hausse était prévisible, et vous aviez obtenu un renfort. Sans lui, le projet aurait été jugé pendant son pire moment.

```mermaid
flowchart TD
    O["Observer trente jours,<br/>en l'annonçant"] --> U{"Utilisé ?"}
    U -- non --> S["Demander, suspendre,<br/>attendre un cycle annuel"]
    U -- oui --> B["Comprendre le travail derrière"]
    B --> R{"Faut-il vraiment<br/>administrer ?"}
    R -- non --> A["Bouton, catalogue, droit de lecture"]
    R -- oui --> J["Élévation temporaire"]
    A --> T["Essayé trois fois par la personne"]
    J --> T
    T --> E["Retirer le droit permanent"]
    E --> M["Regarder les interventions les plus lentes"]
```


*Le retrait arrive à l'avant-dernière étape. Beaucoup de projets commencent par là.*

## 69.7 Une méthode : la dernière semaine avec filet

Une semaine avant le retrait, la personne travaille **sans** ses droits, tout en sachant qu'elle peut les reprendre d'un geste. On compte combien de fois elle le fait. Zéro : on retire. Plus de deux : on a oublié un besoin, et l'on décale. Cette semaine coûte peu et désarme presque toutes les craintes, puisque c'est la personne elle-même qui démontre qu'elle peut s'en passer.

**Là où la méthode se retourne.** Les **comptes de service**, utilisés par des programmes, ne répondent pas aux questions ; ils sont souvent plus nombreux et plus puissants que ceux des humains. Traitez-les dans un chantier séparé, avec la partie technique de [Gestion des identités et des accès (IAM)](../../../../cyber/hardening/gestion-des-identites-et-des-acces-iam/index.md). Une élévation devenue trop facile recrée un droit permanent : si le motif est « travail » trois cents fois par mois, plus personne ne regarde. Chez Atelier Martin, le neveu du patron était administrateur de tout, depuis son domicile, avec le même mot de passe que pour ses jeux. Le remplacement a été simple : deux comptes, un pour travailler, un pour administrer, et le second noté dans une enveloppe au coffre. Il l'a mal pris, jusqu'à ce que le patron fasse de même.

## 69.8 Exercice : les développeurs

Quarante développeurs sont administrateurs de leur poste. Vous voulez retirer ce droit. Relevé d'un mois : 310 installations, dont 260 portant sur 35 logiciels ; 48 modifications de la configuration réseau pour des tests ; 2 maliciels détectés, arrivés par des outils téléchargés. Leur responsable : « Vous allez nous faire perdre une heure par jour. »

**À produire :** la vérification de sa phrase, la solution et ce que vous mesurez.

??? success "Corrigé"

    *Vérification.* 310 installations pour 40 personnes, c'est moins de huit par mois et par personne. À dix minutes d'attente chacune, cela ferait 1 h 20 par **mois**. À 24 heures d'attente, il aurait raison, et même au-delà. Tout dépend donc du délai, et non du droit lui-même.

    *Solution.* Les 35 logiciels dans un catalogue installable sans demande : 84 % des cas. Pour les 50 autres, élévation d'une heure avec motif, acceptée automatiquement et relue ensuite. Pour les tests réseau, un environnement isolé où le développeur fait ce qu'il veut. Six volontaires pendant deux semaines, avant tous les autres.

    *Mesure.* Délai d'installation au 90ᵉ centile ; nombre d'élévations par motif ; maliciels ; et la question directe, à un mois : « Combien de fois avez-vous été bloqué hier ? »

    Laisser les développeurs administrateurs d'une machine virtuelle isolée, et de rien d'autre, est une variante très raisonnable.

    **Erreur fréquente.** Répondre par les deux maliciels. C'est vrai, et cela ne répond pas à sa crainte.

## 69.9 À retenir

Un droit permanent cache un travail que l'organisation ne sait pas faire autrement. On observe, puis on remplace, puis on retire. Une exception a un propriétaire, une compensation et une fin. Trois renouvellements signalent une mauvaise règle. On regarde les interventions les plus lentes, pas la médiane. L'équipe de sécurité commence par elle-même.

**Question de transfert.** Quel droit possédez-vous encore sans l'avoir utilisé depuis six mois ?

**Pour continuer.** Chapitre 23 sur la clôture, chapitre 70 pour la trajectoire d'ensemble, chapitre 72 pour les accès de maintenance.

**Bibliographie commentée.** *Guide officiel :* ANSSI, [recommandations relatives à l'administration sécurisée des systèmes d'information](https://cyber.gouv.fr/publications/recommandations-relatives-ladministration-securisee-des-si), pour l'architecture. *Référence pratique :* la documentation de Microsoft sur l'élévation temporaire, à lire comme celle d'un fournisseur.

---
