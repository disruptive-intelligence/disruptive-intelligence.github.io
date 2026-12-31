---
title: Chapitre 9 — L'adversaire adaptatif
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie II — Penser comme l'adversaire
  - index.md
---

## Synopsis

L'adversaire n'est pas statique — il apprend, s'adapte, réagit aux défenses.

Le cycle OODA de l'adversaire (Observe-Orient-Decide-Act). Quand il est détecté ou bloqué, il recommence le cycle : observe la réaction du défenseur, réévalue, adapte.

Les patterns d'adaptation : pivot de vecteur (phishing bloqué → exploitation), pivot d'infrastructure (C2 saisi → C2 alternatif), pivot de cible (cible durcie → sous-traitant), escalade (détection → destruction pour effacer les traces), abandon/retour (éradiqué → revient 6 mois plus tard).

L'exercice **« Et alors ? » (So What?)** : pour chaque mesure défensive envisagée, itérer la question sur 3-5 tours. Révèle les hypothèses fragiles.

## Dessiner la boucle

```mermaid
flowchart TB
    A["Observer<br/>« Mon accès ne répond plus »"] --> B["S'orienter<br/>« Panne ou découverte ? »"]
    B --> C["Décider<br/>« J'attends, je change de voie ou je détruis »"]
    C --> D["Agir<br/>nouvelle tentative"]
    D --> A
```


Le défenseur possède une influence sur la deuxième case. Lorsqu'un accès disparaît, l'attaquant se demande s'il a été découvert. Une coupure isolée et banale peut passer pour une panne ; la fermeture brutale de tous les accès annonce la découverte. Aucune des deux solutions n'est toujours meilleure. La première permet d'observer encore un peu, la seconde retire toute possibilité de réagir. Le plus mauvais choix consiste à fermer les accès un par un, sur plusieurs jours, sans avoir décidé ce que l'on souhaitait lui faire croire.

## Ce que chaque adaptation nous apprend

Un changement de méthode est aussi une information. Si l'attaquant abandonne l'hameçonnage après l'installation des clés d'accès et commence à téléphoner au support informatique, la mesure a réussi. Elle a en même temps désigné la prochaine cible. Notez donc, dans les bilans, non seulement « attaque bloquée », mais aussi « voici ce qui lui reste ». Cette seconde ligne nourrit directement l'exercice « Et alors ? ».

Fixez une limite à cet exercice. Après trois ou quatre tours, chaque réponse devient plus chère pour l'adversaire et moins probable. Arrêtez-vous lorsque l'option restante dépasse ses moyens, ou lorsque votre organisation accepte clairement le risque. Sans ce point d'arrêt, le jeu démontre seulement qu'un attaquant imaginaire gagne toujours, ce que l'on savait avant de commencer.

## L'automatisation accélère la boucle

Les agents d'IA changent surtout le rythme. Une opération qui demandait à une personne de lire un résultat, de réfléchir et de lancer l'étape suivante peut s'enchaîner en quelques minutes. Vos hypothèses de temps doivent donc être revues. Un plan qui prévoit une réunion de qualification le lendemain matin repose peut-être sur la vitesse d'un attaquant de 2020. Lors de l'atelier, refaites le même scénario en divisant par cinq tous les délais de l'adversaire, et observez quelle étape du plan casse en premier.

> **🪞 MIRRORGATE — Épisode 9 :** Atelier « Et alors ? » sur les mesures post-incident. Tour 1 : « On a patché Ivanti. » — « L'adversaire revient par un 0-day. » Tour 2 : « On monitore les équipements de bordure. » — « Il passe par un sous-traitant. » Tour 3 : « On impose des exigences cyber aux sous-traitants. » — « Il compromet le fournisseur du sous-traitant. » Diane conclut : « Chaque mesure réduit le risque. Aucune ne l'élimine. Le red teaming sert à identifier quels risques résiduels vous acceptez consciemment — et lesquels vous ignorez inconsciemment. »

---
