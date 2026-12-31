---
title: Chapitre 14 — What-If Analysis, indicateurs et signaux d'alerte précoce
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

## Synopsis

Protocole What-If en contexte cyber. Les **I&W (Indicators and Warnings)** : concept issu du renseignement militaire adapté au cyber. Méthodologie de construction d'une matrice I&W.

Application : transformer la CTI passive (« voici les menaces ») en CTI proactive (« voici ce qu'il faut surveiller pour détecter les menaces avant qu'elles ne se matérialisent »).

## Partir d'un changement, non d'une menace

Une analyse What-If commence par une condition modifiée. Et si notre fournisseur d'authentification était indisponible pendant trois jours ? Et si notre pays entrait dans un conflit diplomatique avec celui de notre sous-traitant ? Et si un outil d'IA trouvait en une nuit les failles de notre application la plus ancienne ? On accepte la condition sans discuter sa probabilité, puis on déroule les conséquences.

Cette suspension du doute est volontaire. Tant que l'on débat de la probabilité, on n'examine pas la conséquence. Une fois celle-ci comprise, on revient à la question initiale avec un argument nouveau : l'événement est rare, mais il arrêterait tout, et un remplacement coûte peu.

## Fabriquer de bons indicateurs

Un indicateur utile remplit quatre conditions. Il est **observable** par quelqu'un que l'on peut nommer. Il apparaît **avant** le dommage. Il **distingue** le scénario d'une activité normale. Il déclenche enfin une **action** prévue. « Tension géopolitique croissante » échoue sur les quatre points. « Première connexion d'un compte de maintenance en dehors de la plage du contrat » les satisfait.

| Indicateur | Qui l'observe ? | Seuil | Action |
|---|---|---|---|
| Connexion d'un prestataire hors plage prévue | SOC | Une fois | Appeler le contact du contrat |
| Nouvel appareil pour un compte de maintenance | SOC | Une fois | Suspendre, puis vérifier |
| Incident public chez ce prestataire | Veille | Une annonce | Fermer les accès non essentiels |
| Nom de l'entreprise cité par un vendeur d'accès | CTI | Une mention crédible | Recherche dans les journaux des 90 derniers jours |
| Demande de documents techniques inhabituelle | Métier | Deux demandes | Informer la sûreté |

Le quatrième exemple montre l'intérêt de la méthode : la veille ne se contente plus de raconter le monde, elle déclenche une recherche précise chez nous.

## Le silence aussi est un signal

Prévoyez ce que vous ferez si aucun indicateur n'apparaît. Est-ce parce que rien ne se passe, ou parce que personne ne regarde ? Testez-en un volontairement chaque trimestre. Et relisez la liste après six mois : un indicateur qui sonne chaque semaine sans raison doit être corrigé ou supprimé, faute de quoi il apprendra à tout le monde à ne plus réagir.

> **🪞 MIRRORGATE — Épisode 14 :** Matrice I&W pour le scénario « compromission sous-traitant OT ». 5 indicateurs transmis au SOC : « Si vous voyez 3 sur 5, ça ne veut pas dire qu'on est attaqué — ça veut dire qu'il faut investiguer. »

---
