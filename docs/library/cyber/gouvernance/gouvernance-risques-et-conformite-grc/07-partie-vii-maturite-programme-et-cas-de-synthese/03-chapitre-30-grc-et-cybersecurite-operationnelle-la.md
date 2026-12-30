---
title: 'Chapitre 30 — GRC et cybersécurité opérationnelle : la convergence'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

*Ce chapitre relie la GRC à la sécurité technique, et donc ce cours aux autres cours de la bibliothèque.*

## 30.1 Du renseignement vers l'analyse de risques

Les sources de risque de l'atelier 2 d'EBIOS RM sont, pour les attaques ciblées, les acteurs étudiés dans le cours APT. Le renseignement sur la menace rend l'analyse concrète.

Comparez deux formulations. « Un attaquant sophistiqué cible nos données de santé » est vrai partout et n'aide personne. « Un groupe d'attaquants connu pour viser des éditeurs de logiciels de santé exploite d'abord une vulnérabilité web, puis se déplace vers les bases de données » donne à l'équipe trois choses à vérifier dès demain. L'exemple est hypothétique, mais la méthode est générale : on décrit des techniques observées, on cite la source et sa date, et l'on évite d'affirmer qu'un groupe précis vise l'entreprise quand rien ne l'établit.

## 30.2 Du SOC vers les indicateurs

Le temps moyen de détection, le temps moyen de réponse, le taux de faux positifs et la couverture des techniques ATT&CK sont des indicateurs opérationnels qui remontent, une fois traduits, dans le tableau de bord de la direction (Ch.9). Un RSSI qui annonce « notre temps moyen de détection est passé de 48 heures à 4 heures grâce à l'investissement décidé l'an dernier » parle la langue du résultat et rend compte de l'argent confié.

Le mouvement inverse compte tout autant. L'analyse de risques dit au SOC ce qu'il doit surveiller en priorité. Si SS1 passe par un administrateur piégé, les règles de détection commencent par les comptes à privilèges. Chaque scénario critique devrait correspondre à au moins une détection testée.

## 30.3 De l'incident vers la revue des risques

Chaque incident met à jour le registre des risques. Un scénario s'est réalisé, le plan de traitement est ajusté, les mesures sont renforcées, et la revue de direction suivante en tire les leçons. Les tests d'intrusion et les vulnérabilités récurrentes jouent le même rôle, sans les dégâts.

## 30.4 Une réunion mensuelle qui suffit à relier le tout

La convergence n'exige ni outil ni réorganisation. Une heure par mois suffit, avec le RSSI, le SOC, l'exploitation et le responsable des vulnérabilités, autour de quatre questions : qu'avons-nous vu ce mois-ci, qu'est-ce qui a changé dans la menace, qu'est-ce qui a changé chez nous, et quel risque du registre devons-nous réévaluer ? Un compte rendu d'une page part au comité de sécurité. En un an, ce rendez-vous fait plus pour la cohérence de l'ensemble qu'une cartographie complète des processus.

---
