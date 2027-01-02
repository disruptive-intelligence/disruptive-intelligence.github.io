---
title: Chapitre 41 — Décider sous incertitude
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - Partie V — Raisonner seul
  - index.md
---

Une analyse ne sert à rien si elle ne débouche pas sur une décision. Ce chapitre traite de la question qui vient après.

## 41.1 Cinq décisions, pas deux

🖼 **SCHÉMA — Les cinq décisions.** De haut en bas, l'engagement augmente et le retour en arrière devient plus difficile. Les trois décisions du milieu couvrent la plupart des situations réelles.

```mermaid
flowchart TB
  D1["Ignorer pour l'instant : aucune dépense, rattrapage possible, à dater"] -->|un signal apparaît| D2["Surveiller : très peu coûteux"]
  D2 -->|la trajectoire devient crédible| D3["Préparer : garder la possibilité d'agir vite"]
  D3 -->|un essai peut lever le doute| D4["Expérimenter : budget et durée bornés"]
  D4 -->|les conditions sont réunies| D5["Agir : engagement élevé"]
  D4 -.->|l'essai déçoit| D2
  D3 -.->|le signal s'éteint| D1
```


Les flèches en pointillé comptent autant que les autres. Redescendre d'une marche après un essai décevant est une décision normale, qu'il faut avoir prévue pour ne pas la vivre comme un échec.



L'erreur la plus fréquente est de poser la question en binaire : y aller ou non. Il existe cinq réponses, et les trois du milieu sont les plus utilisées.

| Décision | Quand | Coût | Ce qu'elle préserve |
|---|---|---|---|
| **Agir** | conditions réunies, avantage à être tôt | élevé, engageant | l'avance |
| **Expérimenter** | incertitude réductible par l'essai | modéré, borné | l'apprentissage |
| **Préparer** | trajectoire crédible, échéance incertaine | faible | la capacité à agir vite |
| **Surveiller** | verrou identifié, signal observable | très faible | l'attention au bon moment |
| **Ignorer pour l'instant** | verrou structurel, pas de signal proche | aucune dépense, mais un rattrapage possible | le temps et l'attention |

**Deux précisions.**

**« Préparer » est la plus sous-utilisée.** Elle consiste à réduire le coût d'une action future sans l'engager : former quelques personnes, cartographier ses dépendances, éviter des choix qui fermeraient des options. Le cas de la migration cryptographique du chapitre 9.7 en est l'exemple type — on ne peut pas attendre le signal pour commencer.

**Les cinq décisions sur un même sujet.** Une entreprise de transport de deux cents camions s'interroge sur les poids lourds électriques. *Agir* reviendrait à en commander cinquante. *Expérimenter*, à en louer deux pendant un an sur une tournée courte, en notant tout. *Préparer*, à demander dès maintenant au gestionnaire du réseau quelle puissance le dépôt pourrait recevoir, puisque la réponse prend parfois des années, et à former un mécanicien à la haute tension. *Surveiller*, à relever chaque semestre le prix des véhicules et celui de l'électricité. *Ignorer*, à écrire « trajets trop longs, réexamen dans trois ans ». L'entreprise raisonnable fera souvent la troisième tout de suite et la deuxième dans six mois. La question « faut-il y aller, oui ou non ? » ne laissait voir aucune des deux.

**« Ignorer pour l'instant » est une décision légitime**, à condition d'être datée et motivée. Ce n'est pas la même chose que de ne pas y avoir pensé.

## 41.2 Le coût de l'erreur dans les deux sens

Toute décision peut se tromper de deux façons, et elles ne coûtent pas la même chose.

**Agir trop tôt** coûte : investissement dans une technologie qui n'aboutit pas, choix d'un standard perdant, engagement dans une base installée qu'il faudra abandonner.

**Agir trop tard** coûte : rattrapage plus cher, dépendance à un fournisseur en position de force, perte d'un marché, incapacité à recruter des compétences devenues rares.

**La question à poser n'est donc pas « quelle est la trajectoire la plus probable ? » mais « laquelle des deux erreurs coûte le plus cher dans mon cas ? »**

**L'assurance incendie.** Votre maison a peut-être une chance sur trois mille de brûler cette année. La trajectoire la plus probable est donc de loin « rien ne se passe ». Vous payez pourtant une prime, et vous avez raison, parce que l'autre erreur vous ruinerait. À l'inverse, vous n'assurez pas votre parapluie, qui a une chance sur deux d'être perdu. La probabilité est mille fois plus forte et la perte est supportable. Transposez cette logique à la technologie et beaucoup de débats se simplifient. Pour un hôpital, sauvegarder ses données hors ligne contre une attaque improbable relève de la maison. Tester le dernier outil de prise de notes relève du parapluie.

Ces deux questions ont des réponses différentes, et c'est la seconde qui commande la décision. Une trajectoire peu probable mais dont l'occurrence serait catastrophique justifie de préparer ; une trajectoire probable dont le retard coûterait peu justifie d'attendre.

**Un calcul qui change d'avis.** Une administration traite des demandes à la main, pour 18 € l'une. Un outil les traiterait pour 12 €, après 120 000 € d'intégration. Les chiffres sont fictifs.

| Moment | Coût par demande avec l'outil | Volume annuel | Seuil à atteindre en un an | Lecture |
|---|---|---|---|---|
| Première étude | 12 € | 30 000 | 120 000 / (18 − 12) = 20 000 | Rentable dès la première année |
| Six mois plus tard | 9 € | 30 000 | 120 000 / (18 − 9) ≈ 13 334 | Encore mieux |
| Un an plus tard | 9 € | 12 000 | 13 334 | Plus rentable en un an |

L'outil n'a jamais été aussi bon, et la décision s'inverse, parce que la demande a baissé. Elle dépend aussi de l'horizon : sur deux ans, 12 000 demandes par an suffisent de nouveau. Avant de conclure, notez donc quelle condition ferait changer la réponse, et qui la surveille.

## 41.3 Réversibilité, option, engagement

Trois notions qui structurent le choix.

**La réversibilité.** Une décision réversible peut être prise avec moins d'information. Une décision irréversible exige davantage. Beaucoup de choix paraissent réversibles et ne le sont pas : ce qui crée une base installée, forme des équipes ou établit une dépendance est difficile à défaire — chapitre 27.3.

**L'option.** Certaines actions n'engagent pas mais préservent la possibilité d'agir. Elles ont un coût faible et une valeur d'autant plus grande que l'incertitude est forte. Le chapitre 29.4 l'a montré sous l'angle de l'acceptabilité : un déploiement progressif franchit des seuils qu'un déploiement massif ne franchirait pas.

**Combien coûte une porte laissée ouverte ?** Lors de la construction d'un dépôt, faire passer des gaines vides sous la dalle coûte quelques milliers d'euros. Les installer dix ans plus tard, en cassant le sol, en coûte vingt fois plus. Personne ne sait si ces gaines serviront. On les pose quand même, parce que l'on achète une possibilité, et non un équipement. De même, exiger dans un contrat le droit de récupérer ses données dans un format lisible ne coûte presque rien le jour de la signature. Le jour du départ, cette ligne vaut tout le contrat.

**L'engagement.** Certaines décisions valent précisément parce qu'elles sont irréversibles : elles signalent aux autres acteurs, sécurisent une place, déclenchent des investissements complémentaires. **Mais un engagement pris sur une analyse fausse est le plus coûteux des choix.**

## 41.4 Le signal de réexamen daté

C'est le livrable le plus utile de tout ce cours, et le plus rarement produit.

Une décision doit s'accompagner de :

* **un signal observable** — pas « si la technologie progresse », mais un fait constatable ;
* **une date de réexamen** ;
* **la décision alternative** — que fait-on si le signal apparaît ?

**Exemple de formulation :**

> Nous surveillons cette technologie sans investir. Nous réexaminerons si l'une des conditions suivantes est observée : un déploiement en production chez un acteur comparable au nôtre pendant plus de douze mois ; ou l'existence d'une offre assurable. Revue programmée dans dix-huit mois. Si l'un de ces signaux apparaît, nous passons en expérimentation avec un périmètre limité.

**Bons et mauvais signaux.** « Quand le marché sera mûr » est un mauvais signal, car deux personnes ne le verront pas le même jour. « Quand trois de nos cinq fournisseurs le proposeront au catalogue » en est un bon. « Si les coûts baissent » est mauvais. « Si l'offre passe sous 80 centimes par dossier traité, tout compris » est bon. « Quand la réglementation sera claire » est mauvais. « Quand la norme sera citée au *Journal officiel* » est bon. Le test est simple : un collègue qui n'a pas participé à la réunion pourrait-il dire, sans vous appeler, si le signal est apparu ?

**Et qui regarde ?** Un signal sans personne chargée de l'observer n'existe pas. Inscrivez un nom à côté de la date, et prévenez la personne concernée.

Cette formulation tient en quatre lignes. Elle est réfutable, datée, et elle désigne l'action suivante. **C'est ce qu'une analyse technologique doit produire.**

## 41.5 La note d'analyse en une page

Format recommandé, dérivé du protocole du chapitre 40.

| Section | Contenu | Longueur |
|---|---|---|
| **Objet** | ce dont on parle, à quel niveau d'abstraction, en une phrase sans terme de récit | 1 ligne |
| **État** | échelon de preuve atteint, et ce qui est démontré | 3 lignes |
| **Ce qui bloque** | la condition dominante, et pourquoi | 3 lignes |
| **Ce qui devrait devenir vrai** | formulation conditionnelle, deux ou trois étapes | 4 lignes |
| **Ordres de grandeur** | deux ou trois chiffres qui calibrent le sujet | 3 lignes |
| **Recommandation** | l'une des cinq décisions, avec sa justification | 3 lignes |
| **Signaux et réexamen** | ce qui la ferait changer, et à quelle date | 4 lignes |
| **Ce que j'ignore** | explicite | 2 lignes |

**La dernière section est celle qui donne sa crédibilité au reste.** Une note qui n'énonce aucune incertitude sera lue comme une prise de position ; une note qui délimite précisément son ignorance sera lue comme une analyse.

**Une note remplie, pour servir de modèle.**

> **Assistant d'IA pour le service client : note d'analyse.**
>
> **Question.** Faut-il équiper nos quarante conseillers cette année ?
>
> **De quoi parle-t-on.** D'une aide qui propose une réponse, que le conseiller relit. Il ne s'agit pas d'un robot qui répond seul au client.
>
> **Ce qui est établi.** Lors de notre essai de six semaines, le temps moyen par demande est passé de huit à six minutes. Une proposition sur douze contenait une erreur, repérée par le conseiller dans neuf cas sur dix.
>
> **Ce qui bloque.** Les erreurs non repérées, soit environ une demande sur cent vingt, et l'absence de procédure pour les corriger.
>
> **Décision proposée.** Étendre à dix conseillers pendant quatre mois, sur les demandes simples, avec un contrôle de cinquante réponses par semaine.
>
> **Ce que nous ignorons.** Si l'attention à la relecture se maintient après quelques mois.
>
> **Réexamen.** Le 1er mai. Nous élargissons si les erreurs non repérées tombent sous une sur cinq cents. Nous arrêtons si elles dépassent une sur cent.

Le lecteur pressé comprend la décision en trente secondes. Le lecteur sceptique y trouve les nombres qui lui permettent de la contester. Les deux savent quand on en reparlera. Remarquez aussi que l'enthousiasme et la crainte en sont absents : la note les remplace par un seuil.

## 41.6 Défendre une position sans surjouer la certitude

Trois situations récurrentes.

**« Donnez-nous une réponse simple. »** Le chapitre 4.5 fournit la forme : ce qui est établi, ce qui ne l'est pas, ce qui trancherait, et quand. C'est une réponse simple — elle n'est pas courte, ce qui n'est pas la même chose.

**« Nos concurrents y vont. »** Argument de marché, non technique. La réponse utile est de demander à quel échelon : pilote, production, ou communiqué. Le chapitre 6.2 fournit la grille.

**« Vous exagérez les risques. »** Ne défendez pas l'adjectif, montrez la ligne. « Le risque que je décris concerne une demande sur cent vingt. Si ce taux vous convient, ma réserve tombe. » Votre interlocuteur peut parfaitement l'accepter, et il en a parfois l'autorité. Votre rôle était de lui faire choisir en connaissance de cause, et non de gagner la discussion.

**« Vous étiez contre, et ça a marché. »** Situation inconfortable et normale. La réponse honnête consiste à revenir à l'analyse d'origine : quelle hypothèse était fausse, et ce signal était-il observable à l'époque ? **Une analyse qui s'est trompée mais dont on peut dire pourquoi vaut mieux qu'une analyse qui a eu raison sans raison.** C'est la seule façon d'améliorer une méthode.

🗣 **Vocabulaire de réunion**

| Ce que vous entendez | Ce que cela signifie | La réponse utile |
|---|---|---|
| « Il faut décider maintenant » | pression, rarement fondée | que se passe-t-il si nous décidons dans six mois ? |
| « On ne peut pas rester spectateur » | argument d'image | entre agir et ignorer, il y a préparer et surveiller |
| « C'est stratégique » | affirmation non testable | quel est le coût de l'erreur dans chaque sens ? |
| « On verra bien » | absence de décision déguisée | quel signal, à quelle date, pour quelle action ? |

🎓 **À ce stade, vous savez…** choisir entre cinq décisions plutôt que deux ; raisonner sur le coût de l'erreur dans les deux sens plutôt que sur la probabilité ; distinguer réversibilité, option et engagement ; formuler un signal de réexamen daté ; et produire une note d'analyse d'une page.

---
