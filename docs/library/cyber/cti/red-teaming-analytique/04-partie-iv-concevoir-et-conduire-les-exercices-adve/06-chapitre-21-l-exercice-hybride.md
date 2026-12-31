---
title: Chapitre 21 — L'exercice hybride
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

## Synopsis

Le format le plus réaliste et le plus complexe : un exercice qui combine la dynamique compétitive du wargame (adaptation Red/Blue) et la discussion structurée du tabletop multi-niveaux (technique + stratégique simultanément).

Mécanique : deux salles (technique et stratégique), deux facilitateurs synchronisés, un canal de communication contrôlé. Le groupe technique reçoit les injects opérationnels, le groupe stratégique reçoit les injects décisionnels. Les deux doivent communiquer — et c'est cette communication que l'exercice teste.

Ce que l'hybride révèle : perte d'information technique → stratégique, traduction technique → décisionnel, décisions nécessitant coordination des deux niveaux, frictions de tempo (le technique trop lent pour le stratégique, ou inversement).

## Observer le voyage d'une information

Le véritable sujet de l'exercice hybride est un trajet. Dans la salle technique, quelqu'un déclare : « Il y a eu une sortie de données depuis le serveur RH. » Le message parvient à la salle stratégique sous la forme : « Problème sur la RH, on regarde. » Dix minutes plus tard, la direction en déduit que la paie est en retard. Personne n'a menti. L'information a perdu, à chaque étape, l'élément qui la rendait importante.

Placez donc un observateur sur le canal lui-même. Il note l'heure d'envoi, l'heure de réception, les mots utilisés et la décision obtenue. En fin de journée, lisez les deux versions côte à côte. Aucun discours sur la communication n'a le même effet.

Un format imposé améliore rapidement la situation. Quatre lignes suffisent : **ce que nous savons**, **ce que nous ne savons pas**, **ce que nous demandons**, **heure du prochain point**. La troisième ligne est décisive. Un message sans demande donne à la direction l'impression qu'elle n'a rien à faire, alors que l'équipe attend une autorisation.

## Deux horloges

Les deux salles ne vivent pas au même rythme. Une analyse technique demande quatre heures ; un journaliste veut une réponse en trente minutes. La tentation consiste à réclamer une certitude que personne ne possède. Apprenez aux deux groupes à travailler avec un degré de confiance : « Nous pensons, avec une confiance modérée, que les données de paie ont été copiées ; confirmation possible vers 18 heures. » La direction peut alors préparer deux messages au lieu d'attendre ou d'inventer.

## Quand renoncer à ce format

L'hybride demande au moins deux animateurs expérimentés et une synchronisation sérieuse. Une organisation qui n'a jamais réalisé d'exercice y perdra surtout son énergie. Commencez par un tabletop technique, puis un tabletop stratégique avec le même scénario. Au bout de six mois, réunissez les deux. Les participants connaîtront leur rôle, et vous pourrez enfin observer ce qui circule entre eux.

> **🪞 MIRRORGATE — Épisode 21 :** Tabletop hybride. Salle A : SOC+CERT+IT. Salle B : COMEX+juridique+communication. Canal unique : talkie-walkie simulant des appels. Tour 4 : le CERT découvre des données de santé exfiltrées. Le RSSI ne transmet pas l'information au COMEX pendant 45 minutes. Quand le DPO l'apprend enfin, le compteur CNIL a déjà commencé. « Dans un incident réel, le DPO l'aurait appris par un article de presse. »

---
