---
title: Chapitre 30 — Sept façons de se tromper avec des chiffres justes
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VII — Mesurer sans se tromper
  - index.md
---

## 30.1 Transformer la mesure en objectif

L'économiste britannique Charles Goodhart observait en 1975 qu'une régularité statistique tend à s'effondrer dès qu'on s'en sert pour exercer un contrôle. On en retient la formule popularisée par l'anthropologue Marilyn Strathern : quand une mesure devient un objectif, elle cesse d'être une bonne mesure[^c30-good].

L'exemple en sécurité est quotidien. On demande à l'équipe de fermer les alertes en moins de trente minutes. Le délai moyen tombe à vingt. Les alertes sont fermées plus vite parce qu'elles sont moins lues. Personne n'a triché, chacun a fait ce qui était récompensé.

On s'en protège en accouplant deux mesures qui se surveillent. Le délai de traitement va avec la part d'alertes rouvertes ou mal classées dans un échantillon relu. Le nombre de vulnérabilités corrigées va avec l'âge de la plus vieille. On évite aussi d'attacher une prime à un chiffre que la personne évaluée produit elle-même.

![Charles Goodhart lors d'une conférence en 2012](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-30-goodhart.webp)

*L'économiste Charles Goodhart en 2012. Crédit : Jamesfranklingresham, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Charles_Goodhart_delives_the_2012_Long_Finance_conference_keynote_speech.JPG), CC BY-SA 3.0, recadrée.*

## 30.2 La moyenne qui cache

![Délais de correction de vingt serveurs : la moyenne et la réalité](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-30-moyenne.svg)

*Vingt serveurs, délai moyen de 17 jours. Dix-sept sont corrigés en moins d'une semaine ; trois attendent encore.*

Vingt serveurs doivent être corrigés. Dix-sept le sont en quatre jours. Trois attendent 90 jours. La moyenne affiche **17 jours**, un chiffre qui ne décrit aucun serveur. L'attaquant, lui, s'intéresse aux trois derniers.

On remplace la moyenne par deux valeurs. La **médiane**, qui partage le groupe en deux moitiés : ici 4 jours. Et le **90e centile**, la valeur que 90 % des cas ne dépassent pas : ici 90 jours. L'écart entre les deux raconte l'histoire. On ajoute la liste des cas extrêmes, qui permet d'agir.

## 30.3 Le dénominateur oublié

« 98 % des postes sont protégés. » De quels postes ? Ceux que l'outil connaît. Les postes inconnus de l'outil ne figurent ni en haut ni en bas de la fraction. Chez Ardelane, le parc comptait 1 950 machines dans l'outil de protection, 2 140 dans l'annuaire et 2 310 vues sur le réseau. Le taux réel était de 84 %. On écrit donc toujours la source du dénominateur, et l'on compare deux sources au moins une fois par trimestre.

## 30.4 L'amélioration qui n'en est pas une

Le nombre de signalements de courriels suspects double. Mauvaise nouvelle ? Plutôt une bonne, si les salariés ont appris à signaler. Le nombre d'incidents détectés augmente après l'arrivée du prestataire de surveillance. C'était attendu : on allume la lumière et l'on découvre la poussière. Il faut **prévenir la direction avant**, car une explication donnée après ressemble à une excuse.

## 30.5 Les petits nombres

Deux incidents l'an dernier, trois cette année : « +50 % ». Le calcul est exact et n'a aucun sens. Avec si peu d'événements, le hasard explique tout. Au-dessous d'une vingtaine de cas, on raconte les cas et l'on évite les pourcentages.

## 30.6 La note unique

Certains outils résument la sécurité à une note sur cent. Elle est commode pour suivre une tendance dans un même outil. Elle ne permet pas de comparer deux entreprises, et l'on peut gagner douze points sans réduire aucun des trois scénarios. Avant d'en présenter une, on regarde ce qui la fait monter : bien souvent, l'achat d'un module du même éditeur.

## 30.7 La couleur arrangée

Un indicateur vert dont le seuil a été choisi après avoir vu le résultat ne dit rien. Les seuils s'écrivent à l'avance, avec la direction, et se modifient une fois par an. Un tableau entièrement vert pendant un an devrait inquiéter : les seuils sont trop faciles, ou quelqu'un a peur d'annoncer un rouge.

[^c30-good]: [Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law), Wikipédia en anglais, pour l'histoire de la formule ; M. Strathern, « “Improving ratings”: audit in the British University system », *European Review*, 1997.

---
