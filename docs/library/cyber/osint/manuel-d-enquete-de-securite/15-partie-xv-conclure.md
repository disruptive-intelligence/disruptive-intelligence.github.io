---
title: Partie XV — Conclure
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - index.md
---

## Chapitre 79 — Jusqu'où peut-on affirmer ?

L'enquête a produit un tas d'éléments, quelques certitudes et des zones d'ombre. Il faut maintenant formuler une conclusion qui dise exactement ce que l'on sait, sans une once de plus.

### 79.1 Trois niveaux

Un fait est **établi** lorsque plusieurs éléments indépendants et solides le montrent, et qu'aucune explication raisonnable ne s'y oppose. Il est **probable** lorsque l'ensemble le soutient, mais qu'il reste une lacune que l'on sait décrire. Il est **non établi** lorsque les éléments manquent. « Non établi » ne veut pas dire « faux ». On écrit la différence en toutes lettres.

On applique ces niveaux **fait par fait**. Dans une même affaire, la fuite peut être établie, le chemin probable et l'auteur inconnu. Un rapport qui donne une seule note à l'ensemble oblige le lecteur à deviner.

### 79.2 L'épreuve de la contradiction

Avant d'écrire, on confie le dossier à une personne qui n'a pas participé à l'enquête. Sa mission est de démolir la conclusion. Quel élément, s'il tombait, ferait tout tomber ? Quelle explication innocente n'a pas été examinée ? Quel témoin aurait dû être entendu ? Le cours [Red teaming analytique](../../cti/red-teaming-analytique/index.md) fournit des techniques pour cet exercice, désagréable et précieux.

### 79.3 La conclusion d'Arvel

L'équipe écrit : « Il est **établi** qu'un tiers a accédé à la boîte de Mme Ferrand et mis en place un transfert automatique, actif de mars à octobre. Il est **établi** que l'offre finale du 9 octobre est sortie par ce chemin. Il est **probable** que les deux offres précédentes soient sorties de la même manière : la règle était active, mais les journaux de cette période ont été effacés. L'identité de l'auteur **n'est pas établie**. **Aucun élément** ne met en cause M. Aubrac ni un autre salarié. Rien ne permet d'affirmer que le concurrent a commandé cet accès. »

Cette dernière phrase est celle que le directeur aura le plus de mal à lire. Le concurrent a profité de l'information ; il a pu l'acheter à un intermédiaire, la recevoir sans en demander l'origine, ou l'avoir commandée. Ces trois possibilités n'ont pas les mêmes conséquences et relèvent désormais de la justice.

### 79.4 Dire que l'on n'a pas trouvé

Une enquête peut s'achever sans réponse. C'est un résultat, à condition d'expliquer ce qui a été cherché, ce qui a manqué et ce qui permettrait un jour de reprendre. « Les journaux d'août avaient été effacés avant notre saisine ; quatre personnes entendues ne se souviennent pas de la réunion ; aucun élément ne permet de départager les deux hypothèses restantes. »

La tentation est grande de transformer cette phrase en une conclusion plus satisfaisante. Le commanditaire a payé, l'équipe est fatiguée, et une personne antipathique ferait un coupable commode. C'est à ce moment précis que se mesure la valeur d'un enquêteur.


## Chapitre 80 — Écrire le rapport

Le rapport est la seule partie de l'enquête que la plupart des gens verront. Il doit pouvoir être lu en dix minutes par un dirigeant, et vérifié ligne à ligne par un avocat hostile.

### 80.1 L'ordre

On commence par une **synthèse** d'une page : la question, la réponse, le degré de certitude, ce qui est urgent. Viennent ensuite le mandat, la méthode et ses limites, les faits dans l'ordre chronologique avec le numéro des pièces, les explications des personnes, l'analyse des hypothèses, les conclusions et les recommandations. Les pièces figurent en annexe avec leur inventaire.

### 80.2 Le style

Des phrases courtes, une idée à la fois, le passé composé, le nom de celui qui agit. « M. X a ouvert le fichier à 9 h 12 (pièce 14) » vaut mieux que « il a été constaté une consultation frauduleuse ». On supprime les adverbes : *manifestement*, *clairement* et *évidemment* signalent presque toujours que la démonstration manque.

On garde ce qui dérange. Un élément favorable à la personne mise en cause, absent du rapport et découvert plus tard, détruit la crédibilité de tout le travail.

| On évite | On préfère |
|---|---|
| Il ment sur son emploi du temps | Il indique être parti à 18 h ; le portique enregistre une sortie à 18 h 46 (pièce 4) |
| Des téléchargements massifs et suspects | 312 fichiers copiés le 4 mai, contre 9 par jour en moyenne en avril |
| Tout porte à croire que | Trois éléments soutiennent cette hypothèse ; un élément la contredit |
| La victime, le coupable | La personne qui a signalé les faits, la personne mise en cause |

### 80.3 Qui reçoit quoi

Le rapport complet va à un nombre minimal de personnes. Une version sans noms peut servir à ceux qui doivent corriger un processus. La personne qui a signalé et la personne mise en cause sont informées de la **fin** de l'enquête et, dans la mesure du possible, d'une synthèse de ses résultats. Le Défenseur des droits le recommande, et le bon sens aussi : une personne qui ne reçoit rien pense que l'on n'a rien fait.[^ddd-7]

### 80.4 La synthèse d'Arvel

> **Question.** Les prix de trois offres ont-ils été connus d'un tiers avant leur remise, par quel chemin, et ce chemin est-il ouvert ?
>
> **Réponse.** Oui pour la troisième offre (établi). Probablement pour les deux premières. Le chemin est un transfert automatique installé par un tiers dans une boîte de messagerie, à la suite d'un faux message reçu en février. Il a été fermé le 16 octobre.
>
> **Personnes.** Aucun élément ne met en cause un salarié. La titulaire de la boîte a été trompée et a contribué à l'enquête.
>
> **Ce que nous ignorons.** L'identité de l'auteur, le rôle éventuel du concurrent, et la liste complète des messages transférés avant le 13 septembre, faute de journaux.
>
> **Urgent.** Vérifier les deux autres destinataires du faux message, déposer plainte, décider des notifications.
>
> **À corriger.** Second facteur sur la messagerie, blocage des transferts externes, journaux conservés plus longtemps.

Cette page contient vingt fois moins de mots que le dossier. Elle permet pourtant à un dirigeant d'agir dans l'heure, et à un lecteur sceptique de savoir où chercher la faille.

[^ddd-7]: Défenseur des droits, [*Décision-cadre n° 2025-019*](https://www.defenseurdesdroits.fr/sites/default/files/2025-02/DDD_decision-cadre_enquete-interne_2025-019_0.pdf), 5 février 2025, « Discrimination et harcèlement sexuel dans l'emploi privé et public : recueil du signalement et enquête interne ».


## Chapitre 81 — Décider des suites

L'enquêteur propose, quelqu'un d'autre décide. C'est le moment où l'on est tenté de punir vite pour montrer que l'on a agi, ou de ranger le dossier pour éviter le bruit.

### 81.1 La sanction disciplinaire

Elle doit être juste, proportionnée et prononcée dans les délais. On compare aux sanctions données dans des cas voisins. On respecte la convocation, l'entretien, l'assistance et l'écrit motivé. Devant le juge du travail, si un doute subsiste, il **profite au salarié**. Une faute établie mais mineure n'autorise pas un licenciement parce que l'enquête a coûté cher.

### 81.2 La plainte

On peut déposer plainte auprès de la police, de la gendarmerie ou du procureur. On apporte une chronologie, l'inventaire des pièces, leurs empreintes, les coordonnées des personnes à entendre, et l'on conserve les originaux. On décrit des faits, sans insister pour qu'un nom soit retenu. Accuser quelqu'un d'un fait que l'on sait inexact est un délit. En cas d'attaque informatique, une plainte rapide peut aussi conditionner l'indemnisation d'une assurance ; l'article L. 12-10-1 du code des assurances prévoit un délai de 72 heures après la connaissance de l'atteinte.

### 81.3 Les notifications

On relit la liste : la CNIL, les personnes concernées, l'ANSSI ou une autorité sectorielle, les clients liés par contrat, l'assureur. Chaque obligation a son délai et son critère. On écrit aussi pourquoi l'on n'a **pas** notifié.

### 81.4 Les suites d'Arvel

L'entreprise dépose plainte contre X, prévient le vrai sous-traitant dont le nom a été imité, et examine avec Théo l'obligation de notification, puisque des coordonnées de clients figuraient dans les messages. Elle ne s'adresse pas publiquement au concurrent. Marc reçoit un courrier du directeur, qui reconnaît que son nom a circulé à tort et précise qu'aucun élément ne le met en cause. Il a fallu trois brouillons.


## Chapitre 82 — Réparer

Une enquête laisse un groupe abîmé, même quand elle a réussi. Des collègues se sont soupçonnés. Quelqu'un a témoigné et le regrette. Un manager a découvert qu'il n'avait rien vu.

### 82.1 Les personnes

On rencontre celles qui ont été entendues, sans dévoiler le dossier. On dit que c'est terminé. Pour une personne mise hors de cause, on répare avec la **même énergie** que l'on avait mise à la soupçonner : une explication claire aux gens qui savaient, un retour complet dans ses fonctions, la suppression des traces inutiles. Quelques semaines plus tard, on vérifie que l'ambiance ne l'a pas condamnée malgré tout.

### 82.2 Les causes

On demande ce qui a rendu le fait possible, et l'on cherche au-delà de la personne. Chez Arvel, un double facteur manquait sur la messagerie, les règles de transfert vers l'extérieur étaient autorisées, un signalement avait été clos sans examen et les journaux n'étaient gardés que trente jours. Aucune de ces causes ne se corrige en changeant de commercial.

On choisit trois mesures, pas trente. Chacune a un responsable, une date et une façon de vérifier. Six mois plus tard, on revient voir.

### 82.3 Le retour de l'équipe

L'équipe d'enquête se pose les mêmes questions sur elle-même. Où avons-nous perdu du temps ? Qu'aurions-nous dû préserver plus tôt ? Quelle hypothèse avons-nous oubliée ? Qui avons-nous blessé sans le vouloir ? Les réponses entrent dans la procédure, sans les noms.


## Chapitre 83 — Organiser la fonction

Beaucoup d'organisations découvrent le jour de l'affaire qu'elles n'ont ni procédure, ni enquêteur formé, ni accès à leurs propres journaux. Se préparer demande peu de moyens, à condition de le faire à froid.

### 83.1 Le minimum utile

Une procédure de trois pages explique qui reçoit un signalement, qui ouvre, qui enquête et qui décide, avec un remplaçant pour chaque rôle et une solution si la direction est concernée. Une charte informe les salariés des moyens de contrôle. Une armoire et un espace numérique sont réservés aux dossiers. Une liste donne la durée de conservation des traces et les personnes à appeler. Deux ou trois personnes sont formées à l'entretien. La norme **ISO/TS 37008**, publiée en 2023 et confirmée en 2026, propose un cadre plus complet.[^iso]

### 83.2 S'entraîner

Une fois par an, on joue une affaire inventée pendant une demi-journée. On distribue les rôles, on interrompt l'exercice avec un appel de journaliste ou un disque effacé, et l'on compare les journaux d'enquête. L'entretien s'exerce aussi : à trois, l'un raconte une matinée réelle, l'autre l'interroge avec des questions ouvertes, le troisième compte les interruptions. Le résultat est généralement humiliant et très formateur.

### 83.3 Mesurer sans trahir

On peut suivre le nombre de signalements, le délai avant la première réponse, la durée des enquêtes, la part des affaires où l'auteur du signalement a reçu une information finale, et les mesures correctives réellement appliquées. Une hausse des signalements est souvent une **bonne** nouvelle : les gens osent. On ne fixe jamais d'objectif sur le nombre de sanctions.

### 83.4 Les qualités d'un enquêteur

On les a croisées tout au long de ce manuel : la curiosité, la patience, la rigueur d'écriture, la capacité à écouter un récit qui déplaît. S'il fallait n'en garder qu'une, ce serait celle dont Maud a fait preuve en recevant la première demande : **savoir refuser une conclusion que tout le monde attend.**

### 83.5 Exercice de synthèse

**Mission.** Un rapport conclut : « Il est démontré que Mme Tessandier a transmis le document. » Le dossier contient l'ouverture du document depuis son compte, un courriel envoyé par une autre personne vingt minutes plus tard et son explication : elle avait imprimé le document pour une réunion. L'annexe montre que quatre exemplaires ont été distribués. Corrigez, proposez une décision et dites ce que l'organisation doit réparer.

**Corrigé.** « Mme Tessandier a ouvert et imprimé le document. Quatre exemplaires ont été distribués en réunion. Le document a été transmis à l'extérieur vingt minutes plus tard depuis un autre compte. Aucun élément n'établit que Mme Tessandier ait participé à cette transmission. » Aucune sanction ne peut s'appuyer sur ce dossier à son encontre. On poursuit la vérification du second compte. On corrige la règle sur les impressions. Et l'on répare envers elle : une lettre lui indique clairement que rien ne lui est reproché, et ceux qui avaient entendu le contraire en sont informés.

[^iso]: ISO, [*ISO/TS 37008:2023, Enquêtes internes des organisations — Recommandations*](https://www.iso.org/fr/standard/74094.html).
