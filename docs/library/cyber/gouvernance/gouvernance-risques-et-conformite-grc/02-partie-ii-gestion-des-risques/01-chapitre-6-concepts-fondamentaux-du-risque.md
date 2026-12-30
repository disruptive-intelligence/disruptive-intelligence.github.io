---
title: Chapitre 6 — Concepts fondamentaux du risque
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie II — Gestion des risques
  - index.md
---

## 6.1 Vocabulaire

Un **actif** est ce que l'on protège : une base de données de patients, une plateforme SaaS, un brevet. Une **menace** est ce qui peut lui arriver : un rançongiciel, un employé malveillant, la compromission d'un sous-traitant. Une **vulnérabilité** est la faiblesse qui rend la menace possible : un correctif manquant, une authentification trop faible, un réseau à plat. Un **risque** combine les trois en un scénario : « un attaquant exploite une vulnérabilité connue et non corrigée du portail, accède à la base et publie les dossiers ». On l'évalue par sa vraisemblance et par son impact.

La formulation fait gagner beaucoup de temps. « Risque : pas de MFA » n'est pas un risque, c'est une vulnérabilité. « Risque : phishing » est une menace. Tant que l'énoncé ne dit pas ce qui arrive à l'activité, la direction ne peut pas se prononcer. Une phrase type aide à ne rien oublier : *en raison de* telle faiblesse, *tel acteur ou événement* pourrait provoquer *telle conséquence pour l'activité*.

Trois autres notions structurent les discussions. Le **risque inhérent**, ou risque brut, est celui qui existe avant toute mesure. Le **risque résiduel** est celui qui demeure une fois les mesures en place, et que la direction doit accepter formellement. L'**appétence au risque** est le niveau que l'organisation est prête à supporter. Elle est fixée par la direction, pas par le RSSI, et gagne à être écrite sous une forme concrète : « nous n'acceptons aucun scénario conduisant à plus de quatre heures d'arrêt du service aux hôpitaux » guide davantage que « appétence faible ».

## 6.2 La formule et la matrice

On résume souvent le risque par une formule : vraisemblance multipliée par impact. L'évaluation peut être **qualitative**, avec des échelles de 1 à 4, ou **quantitative**, en euros, avec une méthode comme FAIR. La première est la plus courante et la plus rapide ; la seconde est la plus convaincante devant un COMEX, au prix d'un travail de collecte de données.

La matrice croise les deux axes et place chaque risque dans une zone :

| Vraisemblance ↓ / Impact → | 1 — Mineur | 2 — Modéré | 3 — Important | 4 — Critique |
|---|:---:|:---:|:---:|:---:|
| **4 — Quasi certain** | Modéré | Élevé | Critique | Critique |
| **3 — Très vraisemblable** | Modéré | Élevé | Élevé | Critique |
| **2 — Vraisemblable** | Faible | Modéré | Élevé | Élevé |
| **1 — Peu vraisemblable** | Faible | Faible | Modéré | Élevé |

Un risque critique appelle un traitement immédiat, un risque élevé un traitement dans les six mois, un risque modéré une surveillance, et un risque faible peut être accepté.

Cette matrice a des limites qu'il faut connaître pour ne pas lui faire dire plus qu'elle ne sait. Les chiffres 1 à 4 sont des rangs et non des mesures : un niveau 4 n'est pas « deux fois plus grave » qu'un niveau 2, et multiplier des rangs n'a pas de sens mathématique strict. Un risque peu vraisemblable mais catastrophique obtient la même note qu'un désagrément quotidien, alors qu'il ne se traite pas du tout de la même façon. C'est pourquoi le tableau ci-dessus n'applique pas une simple multiplication : la dernière colonne ne descend jamais sous « élevé ».

Les échelles doivent être définies avant de noter, avec des repères concrets. Un impact « critique » peut signifier plus de 2 M€ de pertes, plus de 24 heures d'arrêt ou une atteinte à la sécurité d'un patient. Sans ces repères, chacun note selon son tempérament et la matrice mesure l'optimisme des participants.

## 6.3 Traitement du risque

Quatre options s'offrent à l'organisation.

**Réduire** consiste à mettre en place une mesure qui diminue la vraisemblance ou l'impact, par exemple déployer l'authentification multifacteur ou isoler les sauvegardes. **Transférer** revient à partager les conséquences financières avec un assureur ou l'exécution avec un prestataire certifié. On ne transfère jamais la responsabilité : si l'hébergeur perd les données, c'est toujours l'entreprise qui répond devant ses clients et devant la CNIL. **Éviter**, c'est supprimer l'activité qui crée le risque, par exemple ne plus stocker de données de carte bancaire. Cette option est la plus radicale et la plus oubliée, alors qu'elle est parfois la moins chère. **Accepter**, enfin, c'est vivre avec le risque en connaissance de cause.

L'acceptation est la décision la plus importante des quatre. Un risque accepté n'est pas un risque ignoré. Il a été évalué, le coût de son traitement a été pesé, et la direction a décidé par écrit, avec une signature et une date de réexamen, de ne pas le traiter davantage. Le jour où il se réalise, cette trace fait la différence entre un pari malheureux et une négligence.

## 6.4 Le registre des risques

Le registre est un document vivant, revu au moins chaque trimestre. Chaque ligne comporte :

- un identifiant et une description en une phrase ;
- la vraisemblance, l'impact et le niveau qui en découle ;
- l'option de traitement retenue et les mesures associées ;
- le **propriétaire du risque**, qui est un responsable métier ou un membre de la direction, et non le RSSI ;
- le statut : ouvert, en traitement, accepté, clos ;
- le risque résiduel attendu ;
- la date de prochaine revue.

Vingt lignes bien tenues valent mieux que deux cents. Un registre trop long mélange des risques d'entreprise et des anomalies techniques, qui ont leur place dans un outil de tickets. Le bon niveau de détail est celui auquel une décision est possible.

Le registre vit quand il bouge. Si aucun niveau n'a changé depuis un an, soit rien n'a été fait, soit personne ne l'a relu. Trois événements doivent le faire évoluer sans attendre la revue : un incident, un changement important du système d'information, une alerte sur une menace qui vise le secteur.

---
