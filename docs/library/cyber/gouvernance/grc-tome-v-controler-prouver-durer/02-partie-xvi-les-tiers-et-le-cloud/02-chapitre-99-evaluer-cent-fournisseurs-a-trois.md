---
title: Chapitre 99 — Évaluer cent fournisseurs à trois
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XVI — Les tiers et le cloud
  - index.md
---

Il y a 116 fournisseurs, un questionnaire de 240 questions et une personne à mi-temps. Le calcul est vite fait. Ou l'on ment, ou l'on trie.

## 99.1 Partir de la comptabilité

La liste la plus honnête est celle des factures. On y trouve des services que l'informatique ignore : un outil de sondage payé par carte, un consultant qui reçoit chaque mois un export, un logiciel « à l'essai » depuis trois ans. On croise avec les comptes invités, les accès distants et le registre des traitements.

## 99.2 Cinq questions qui suffisent à trier

1. Peut-il nous **arrêter** en moins d'une semaine ?
2. Voit-il des **données** sensibles ou personnelles en nombre ?
3. Entre-t-il dans nos **systèmes** ?
4. Fournit-il quelque chose que nous **revendons** ou intégrons ?
5. Est-il **difficile à remplacer** en trois mois ?

Zéro « oui » : clauses de base, rien d'autre. Un ou deux : évaluation courte. Trois ou plus, ou un seul « oui » très fort à la première question : évaluation complète.

Chez Néoforma, les 116 deviennent 71, 33 et 12. Le travail redevient possible.

## 99.3 Trois évaluations

| | Simple (71) | Courte (33) | Complète (12) |
|---|---|---|---|
| **Contenu** | Clauses standard | 15 questions, 3 preuves | Entretien, preuves, plan de sortie |
| **Temps** | 10 minutes | 2 heures | 2 à 4 jours |
| **Fréquence** | À la signature | Tous les 2 ans | Chaque année |
| **Qui** | Achats | GRC | GRC, métier, technique, juriste |

![Barres : 71 évaluations simples, 33 courtes, 12 complètes](../../../../assets/grc-tome-v-controler-prouver-durer-grc-tri-fournisseurs.svg)

*Le tri rend le travail possible.*

Pour les 33, quinze questions bien choisies valent mieux que deux cents. On demande peu, et l'on demande à **voir**.

## 99.4 Les quinze questions

*Organisation.* Qui est responsable de la sécurité, et peut-on lui parler ? Quel certificat, sur quel périmètre ? *Accès.* Qui accède à nos données, d'où ? La double authentification est-elle imposée à tous ? Combien de jours pour couper l'accès d'un salarié parti ? *Protection.* Comment nos données sont-elles séparées de celles des autres clients ? Quel délai pour corriger une faille critique ? Quand a eu lieu le dernier test d'intrusion, et peut-on lire la synthèse ? *Incidents.* En combien d'heures nous prévenez-vous ? Quel a été votre dernier incident, et qu'avez-vous changé ? *Continuité.* Quand avez-vous restauré pour la dernière fois ? Combien de temps pouvez-vous être arrêtés ? *Chaîne.* Qui sont vos sous-traitants importants ? *Fin.* Dans quel format récupérons-nous nos données, et sous quel délai les effacez-vous ?

La question sur le dernier incident est la plus révélatrice. Celui qui répond avec précision, sans se vanter, a une équipe qui apprend.

## 99.5 Lire les réponses

« Oui » n'est pas une réponse, c'est le début d'une question. « Nos mesures sont conformes aux meilleurs standards » non plus. On cherche une date, un nombre, un nom de document. On note aussi **qui** répond : un commercial, un RSSI, une IA ? Le même paragraphe parfait, reçu de trois fournisseurs différents, donne un indice.

On ne prend pas une note en pourcentage pour une mesure. On conclut par une phrase : « Acceptable pour ce service. Deux réserves : pas de restauration prouvée, prévenir sous 24 heures à inscrire au contrat. À revoir en mars. »

## 99.6 Partager l'effort

Les fournisseurs reçoivent eux aussi des centaines de questionnaires. On accepte leurs documents existants quand ils répondent à la question : rapport SOC 2, déclaration d'applicabilité, questionnaire commun d'une filière. Entre entreprises non concurrentes, on peut organiser un audit partagé. Un fournisseur préfère une bonne visite par an à quarante mauvais formulaires.

## 99.7 Et quand la réponse est mauvaise ?

Quatre issues : renoncer, exiger une correction avant la signature, accepter avec des protections de notre côté, accepter et faire signer le risque. La troisième est sous-utilisée. Le fournisseur n'a pas la double authentification ? On passe par notre portail, on limite les données, on chiffre, on surveille. On ne contrôle pas le fournisseur. On contrôle ce qu'on lui donne.
