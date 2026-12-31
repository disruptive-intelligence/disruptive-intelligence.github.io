---
title: Chapitre 8 — Investigation économique et intérêts
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie II — Recherche documentaire approfondie
  - index.md
---

Un conflit d'intérêts n'est pas une faute. C'est une **situation** : un intérêt personnel pourrait influencer, ou paraître influencer, une décision prise pour autrui. La faute commence quand on la cache, ou quand on décide malgré elle. L'analyste cherche donc des situations à organiser, et non des coupables.

## 8.1 Ce qui constitue un intérêt

| Forme | Exemple | Ce qui le rend important |
|---|---|---|
| Mandat | Président, gérant, administrateur | Pouvoir de décider pour une autre organisation |
| Participation | Actions, parts | Gain si la société réussit |
| Créance | Prêt, somme restant due | Besoin que l'autre puisse payer |
| Rémunération | Conseil, droits d'auteur, licence | Dépendance à un client |
| Promesse | Embauche future, option d'achat | Influence d'un avantage à venir |
| Intérêt indirect | Situation d'un proche, d'une association dirigée | Loyauté partagée |

Les formes les plus discrètes sont souvent les plus actives. Une personne qui a vendu sa société paraît libre. S'il lui reste un **complément de prix** calculé sur les ventes futures, elle a tout intérêt à ce que cette société signe des contrats.

## 8.2 Lire un mandat

On ouvre la fiche de Cobaltine Conseil, puis ses actes. Salomé relève les éléments suivants.

> **DOC-008, extrait du registre.** Cobaltine Conseil, société par actions simplifiée, créée en octobre 2017. Président : Alexandre Martin, né en mai 1992. Changement de président déposé le 18 mars 2024.
>
> **DOC-009, procès-verbal du 15 décembre 2023.** L'assemblée prend acte de la démission de M. Martin, à effet du 31 décembre 2023. Elle nomme son successeur. Le capital comprend cent actions, dont trente appartiennent toujours à M. Martin.

La date déclarée était donc exacte. Le registre a suivi avec retard, ce qui relève de la nouvelle direction. L'écart de trois mois est expliqué par une pièce.

Une autre information apparaît alors, plus importante. Au 31 décembre 2023, Alexandre Martin n'était plus président. Il restait **actionnaire à 30 %**. Or sa déclaration d'intérêts du 20 janvier, DOC-010, dit : « Cobaltine Conseil : plus aucun lien. »

Trois explications sont possibles. Il a cédé ses actions depuis, et la déclaration est exacte. Il les détient encore, et a répondu trop vite. Il les détient, et a voulu le taire. Le registre ne peut pas départager : les cessions d'actions d'une société de ce type n'y sont pas nécessairement déposées. On a donc trouvé une **question**, et non une réponse.

## 8.3 Demander la pièce qui manque

Salomé écrit au candidat : « Le procès-verbal du 15 décembre 2023 mentionne trente actions à votre nom. Votre déclaration indique qu'il n'existe plus de lien. Pouvez-vous m'indiquer ce que sont devenues ces actions ? » Le message cite un fait, sa source, et pose une question ouverte. Il ne contient ni reproche, ni ultimatum.

Le lendemain de l'entretien, Alexandre Martin remet l'acte de cession.

> **DOC-011, 14 février 2025.** Cession de trente actions pour 24 000 euros. L'acquéreur versera en outre, au plus tard le 30 juin de chaque année et jusqu'en 2028, un complément égal à 5 % du chiffre d'affaires de l'exercice précédent, pour les exercices 2025 à 2027.

Le candidat pensait sincèrement ne plus avoir de lien : il ne possède plus rien. Il avait oublié la clause. L'intérêt économique, lui, **dure jusqu'au 30 juin 2028**. Et DOC-012 a montré que Cobaltine travaille avec Orvane.

## 8.4 Mesurer l'intérêt

Un ordre de grandeur aide à raisonner. Supposons un chiffre d'affaires annuel de 600 000 euros. Le complément vaut 30 000 euros par an, soit 90 000 sur trois exercices. Si Orvane confiait à Cobaltine un contrat supplémentaire de 200 000 euros, le candidat recevrait 10 000 euros de plus.

Ce calcul n'accuse personne. Il transforme un malaise vague en une donnée : la décision de choisir Cobaltine peut avoir pour lui un effet financier **direct, chiffrable et limité dans le temps**. Ces trois adjectifs dessinent déjà la solution, un déport jusqu'au 30 juin 2028.

## 8.5 La relation économique entre les organisations

Un intérêt n'est gênant que s'il rencontre le poste. On pose quatre questions, dans l'ordre.

Les deux organisations ont-elles une relation, actuelle ou probable ? La personne interviendrait-elle dans cette relation ? À quel moment : définition du besoin, choix, contrôle de la prestation, paiement ? D'autres personnes décident-elles avec elle ?

| Intérêt | Relation avec Orvane | Rôle du poste | Situation |
|---|---|---|---|
| Cobaltine, complément de prix | Cotraitant depuis mai 2025 | Avis sur les sous-traitants | Conflit réel si rien n'est fait |
| Estuaire Capteurs, 8 % | Aucune, produits compatibles avec les besoins | Définition des besoins techniques | Conflit potentiel |
| Conjoint, chez Fennel Maintenance | Répond à des consultations | Avis possible | Conflit potentiel |

Les mots ont un sens précis. Un conflit est **réel** lorsque l'intérêt et la décision existent en même temps. Il est **potentiel** lorsqu'il suffirait d'un événement prévisible pour qu'ils se rencontrent. Il est **apparent** lorsqu'un observateur raisonnable pourrait douter, même si l'intérêt n'a aucun effet.

## 8.6 Lire des comptes pour une question précise

Lorsque les comptes d'une société sont publics, on ne cherche pas à devenir analyste financier. On leur pose quatre questions.

**La société est-elle active ?** Un chiffre d'affaires, des achats et des salaires l'indiquent. Une société sans chiffre d'affaires peut détenir des participations ou être simplement en sommeil.

**Dépend-elle de quelqu'un ?** L'annexe mentionne parfois un client dominant ou une société mère. Sinon, on ne le sait pas.

**Doit-elle de l'argent à ses associés ?** Un **compte courant d'associé** représente une somme que la société doit à l'un d'eux. L'associé a donc intérêt à ce qu'elle se porte bien. Le document ne dit pas toujours lequel.

**A-t-elle distribué des bénéfices ?** Les dividendes apparaissent dans l'affectation du résultat.

| Ce que l'on lit | Ce que cela signifie | Ce que cela ne signifie pas |
|---|---|---|
| Perte de 40 000 euros | L'exercice est déficitaire | Que la société va fermer |
| Capital de 1 000 euros | Apport minimal des associés | Que la société est peu sérieuse |
| Comptes non déposés | Retard, oubli ou confidentialité | Une dissimulation |
| Capitaux propres négatifs | Pertes accumulées | Une insolvabilité immédiate |

## 8.7 Holdings, sociétés civiles et montages ordinaires

Une personne détient ses parts à travers une autre société. Le mot *holding* fait lever des sourcils. Il s'agit pourtant d'une organisation très courante, qui sert à regrouper des participations, à préparer une transmission ou à emprunter. Une société civile immobilière sert à posséder un bien à plusieurs.

Pour l'analyse, une seule chose compte : l'intérêt **remonte-t-il** jusqu'à la personne ? Si elle détient 60 % d'une holding qui possède 50 % d'un fournisseur, elle a un intérêt économique d'environ 30 % dans ce dernier. Son **pouvoir** peut être bien plus important, puisqu'elle contrôle la holding et vote pour toute la participation. On indique donc séparément l'intérêt financier et le pouvoir de décision.

On n'enquête pas sur une société civile immobilière familiale sans rapport avec l'employeur. Elle ne contient qu'une adresse privée et des noms de proches.

## 8.8 L'intérêt qui ne figure nulle part

Les registres montrent des mandats et une partie des participations. Ils ne montrent pas une promesse d'embauche, un prêt entre particuliers, une option d'achat, une commission sur les ventes ou un accord oral. Or ces engagements influencent autant qu'une action.

On ne les trouvera pas en cherchant davantage. On les obtient par une question claire posée à une personne informée. Voilà pourquoi la déclaration d'intérêts est la **source principale** de ce chapitre, et les registres une source de contrôle. Beaucoup d'enquêteurs inversent les deux, et passent des jours à chercher ce qu'une phrase aurait donné.

## 8.9 Ce que l'on ne cherche pas

La recherche économique attire vers le patrimoine : maison, crédits, train de vie. Elle s'arrête avant. Aucune des six questions du mandat ne concerne la fortune du candidat. Un employeur n'a pas à la connaître. La **dépendance économique** qui intéresse le dossier est un engagement en rapport avec le poste, pas la difficulté d'un salarié à finir le mois.

Il existe des situations où l'État examine une fragilité financière, dans le cadre d'une habilitation. Le tome II en parle. Les deux démarches ne se délèguent pas l'une à l'autre.

## 8.10 La déclaration d'intérêts

Un bon formulaire obtient plus d'informations utiles qu'une semaine de recherche. Le sien contient cinq questions.

1. Exercez-vous, ou avez-vous exercé dans les cinq dernières années, un mandat ou une activité de conseil en rapport avec notre secteur ?
2. Détenez-vous une participation dans une société de ce secteur, ou dans un fournisseur, un client ou un concurrent que vous nous connaissez ?
3. Reste-t-il un avantage à venir lié à une activité passée : complément de prix, prime différée, droits, promesse d'embauche ?
4. Avez-vous connaissance d'une autre situation, y compris concernant un proche, susceptible d'influencer vos décisions dans ce poste ? Vous pouvez l'indiquer sans nommer la personne.
5. Qu'est-ce qui a changé depuis votre dernière déclaration ?

La troisième question n'existait pas dans la version remise au candidat. Son oubli vient en partie de là. Salomé la propose dans ses recommandations. **Un écart découvert sert aussi à améliorer le formulaire.**

## 8.11 Exercice

**Mission.** Un acheteur informatique déclare : « J'ai dirigé la société Verdelin jusqu'en 2022. » Vous disposez de quatre pièces. A : le registre indique une cessation de mandat en juin 2022. B : les statuts de 2020 attribuent la moitié des actions à l'acheteur et l'autre moitié à un associé. C : les comptes de 2024 mentionnent un « compte courant d'associé » de 40 000 euros, sans nom. D : le service des achats indique que Verdelin a répondu à une consultation le mois dernier. Que savez-vous, que supposez-vous, que faites-vous ?

**Corrigé.** On sait que le mandat a cessé en 2022 et que la moitié des actions lui appartenait en 2020. On ne sait pas s'il les détient encore. Le compte courant peut lui appartenir, ou appartenir à l'autre associé : l'attribuer serait une faute. La consultation en cours rend la question **urgente**. On demande au candidat ce que sont devenues ses actions et s'il a prêté de l'argent à la société. En attendant la réponse, on suggère qu'il ne participe pas à cette consultation. La mesure est réversible et n'accuse personne.

**Grille.** Distinguer mandat et propriété : 30 %. Ne pas attribuer le compte courant : 25 %. Repérer l'urgence : 20 %. Proposer une mesure provisoire : 15 %. Formuler une question neutre : 10 %.
