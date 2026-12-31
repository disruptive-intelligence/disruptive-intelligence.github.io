---
title: Chapitre 15 — Autres TAS
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie III — Techniques analytiques structurées (ch.10-15)
  - index.md
---

Outside-In Thinking, Quadrant Crunching, Red Hat Analysis

## Synopsis

**Outside-In Thinking :** renverser la perspective depuis l'environnement externe. Quels facteurs externes (géopolitiques, technologiques, réglementaires) pourraient changer radicalement notre profil de menace ?

**Quadrant Crunching :** matrice 2×2 de scénarisation prospective. Identifier les deux incertitudes critiques, les croiser, explorer les 4 scénarios résultants.

**Red Hat Analysis :** empathie adversaire immersive. Le red teamer joue littéralement le rôle de l'adversaire avec ses données, contraintes, chaîne de commandement. Plus exigeant que le simple profilage.

Tableau comparatif complet des TAS : quand utiliser, participants, durée, livrables, limites.

## Outside-In : lire le journal avant l'organigramme

Les équipes pensent naturellement depuis l'intérieur : nos serveurs, nos projets, notre budget. L'Outside-In commence par le monde. Une nouvelle loi oblige à publier certains incidents. Un composant n'est plus fabriqué que dans un seul pays. Les assurances changent leurs exclusions. Un concurrent est racheté. Pour chaque évolution, on se demande : si elle continue pendant deux ans, qui aura une nouvelle raison de s'intéresser à nous ?

La séance fonctionne mieux avec des personnes extérieures à la sécurité. L'acheteur, le juriste et le responsable d'une filiale étrangère voient passer des changements que le SOC ne mesurera jamais. Il faut seulement les empêcher de redescendre trop vite vers les solutions.

## Quadrant Crunching : quatre mondes et une décision

On choisit deux incertitudes importantes et indépendantes, puis on les croise. Prenons la disponibilité d'un fournisseur de cloud (stable ou restreinte) et la vitesse des attaques automatisées (lente ou rapide).

| | Attaques lentes | Attaques rapides |
|---|---|---|
| **Cloud disponible** | La situation actuelle : on améliore l'existant | Il faut des décisions automatiques et des droits plus courts |
| **Cloud restreint** | Il faut une solution de remplacement, préparée calmement | Il faut pouvoir couper *et* continuer sans le fournisseur |

L'intérêt n'est pas de deviner la bonne case. On cherche les actions utiles dans plusieurs cases à la fois. Ici, savoir fonctionner trois jours sans l'outil principal est précieux dans trois mondes sur quatre. Cette mesure passe donc devant une autre, brillante, mais valable dans un seul cas.

## Red Hat : endosser le rôle jusqu'au bout

Il ne suffit pas de demander « que ferait l'attaquant ? ». On répond sinon avec nos propres réflexes. Le participant reçoit un dossier : son service, son chef, son objectif du trimestre, son budget, ce qu'il sait de la cible et ce qu'il ignore. Il rédige une note d'une page pour demander l'autorisation d'agir. Cet exercice d'écriture change beaucoup de choses. Il oblige à justifier le choix de la cible, à admettre les risques et à prévoir l'échec.

On découvre souvent que notre entreprise n'est pas la meilleure cible, mais la plus commode. Ou qu'un partenaire de petite taille permettrait d'obtenir la même information sans nous toucher. Rappelez avant de commencer que le rôle est un outil : on imite un raisonnement, on ne caricature ni un pays ni une culture.

## Choisir une technique sans se perdre

Six questions remplacent un long catalogue.

- Tout le monde est d'accord trop vite ? Cherchez un vrai dissident, ou utilisez la **Devil's Advocacy**.
- Deux camps s'opposent depuis des semaines ? Organisez une **Team A / Team B**.
- Un projet va être lancé ? Faites un **pre-mortem**.
- Plusieurs explications sont possibles ? Construisez une **ACH**.
- L'avenir dépend d'un changement précis ? Lancez une analyse **What-If**.
- Vous raisonnez en vase clos ? Commencez par l'**Outside-In** ou une **Red Hat Analysis**.

Une seule technique bien menée suffit généralement. En enchaîner quatre dans la même journée épuise les participants et produit des conclusions que personne n'a eu le temps de peser.

> **🪞 MIRRORGATE — Épisode 15 :** Quadrant Crunching sur l'évolution à 18 mois. Incertitudes : escalade géopolitique × obtention du contrat ESA. Quatre scénarios. Celui « escalade + contrat » multiplie drastiquement le risque d'espionnage et de sabotage. Jamais envisagé formellement.

---
