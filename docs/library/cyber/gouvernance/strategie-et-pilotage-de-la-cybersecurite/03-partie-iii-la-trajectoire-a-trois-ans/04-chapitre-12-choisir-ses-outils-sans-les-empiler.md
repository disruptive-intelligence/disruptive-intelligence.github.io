---
title: Chapitre 12 — Choisir ses outils sans les empiler
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie III — La trajectoire à trois ans
  - index.md
---

## 12.1 Le poids d'un outil

Un outil de sécurité a un prix d'achat et un coût de vie. Il faut l'installer, le régler, lire ce qu'il produit, le mettre à jour, former les remplaçants, et le surveiller lui-même, puisqu'il dispose souvent de droits très étendus.

Une étude menée par IBM avec l'éditeur Palo Alto Networks auprès de mille dirigeants compte en moyenne 83 solutions de sécurité provenant de 29 fournisseurs dans les organisations interrogées[^c12-ibm]. L'étude sert un argument commercial, puisque les deux sociétés vendent des plateformes regroupées. L'ordre de grandeur reste parlant : personne ne règle correctement 83 produits.

## 12.2 La question avant l'achat

Avant tout achat, Sofia Renard demande de répondre par écrit à cinq questions.

1. Quel scénario ce produit interrompt-il, et à quelle étape ?
2. Un outil que nous possédons déjà le fait-il, même moins bien ?
3. Qui le regardera, combien d'heures par semaine, et que cessera-t-il de faire ?
4. Que retirons-nous en échange ?
5. Comment saurons-nous dans six mois qu'il fonctionne ?

La troisième question élimine la moitié des demandes. Un produit qui génère des alertes sans lecteur dégrade la situation : en cas d'incident, l'enquête montrera que l'alerte existait.

## 12.3 Plateforme unique ou meilleurs outils

Regrouper plusieurs fonctions chez un seul éditeur simplifie la vie d'une petite équipe. Les données se croisent mieux, un seul contrat se négocie, une seule console s'apprend. En contrepartie, on dépend davantage de lui pour les prix, la qualité et la continuité.

Le 19 juillet 2024, une mise à jour défectueuse du logiciel de protection CrowdStrike a bloqué environ 8,5 millions d'ordinateurs Windows dans le monde, d'après l'estimation de Microsoft. L'assureur Parametrix a évalué les pertes directes des cinq cents plus grandes entreprises américaines à 5,4 milliards de dollars, Microsoft exclu[^c12-crowd]. Aucun attaquant n'était en cause. L'outil chargé de protéger avait, par construction, le pouvoir de tout arrêter.

L'enseignement porte sur l'exploitation plus que sur la marque. On demande à chaque éditeur comment déployer ses mises à jour par vagues, en commençant par quelques postes. On prévoit comment redémarrer si l'outil de protection est lui-même la panne. Et l'on garde au moins une fonction vitale, la sauvegarde par exemple, hors du fournisseur principal.

![Écrans bleus à l'aéroport LaGuardia le 19 juillet 2024](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-12-panne-crowdstrike.webp)

*À l'aéroport LaGuardia de New York, le 19 juillet 2024. L'outil de protection était la cause de la panne. Crédit : Smishra1, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CrowdStrike_BSOD_at_LGA.jpg), CC BY-SA 4.0.*

## 12.4 Prévoir la sortie à l'entrée

Un contrat se quitte un jour. On vérifie avant de signer que l'on peut récupérer ses données et ses règles dans un format lisible, combien de temps prend la migration, et ce que devient le prix au renouvellement. La stratégie doit contenir pour chaque outil majeur une phrase : « si ce fournisseur disparaît ou triple son prix, nous ferons ceci en tant de mois ».

[^c12-ibm]: IBM, [IBM and Palo Alto Networks find platformization is key to reduce cybersecurity complexity](https://newsroom.ibm.com/2025-01-28-ibm-and-palo-alto-networks-find-platformization-is-key-to-reduce-cybersecurity-complexity), 28 janvier 2025.
[^c12-crowd]: ITPro, [Millions of devices bricked and $5.4 billion in losses](https://www.itpro.com/uk/software/millions-of-devices-bricked-and-dollar54-billion-in-losses-the-cost-of-the-crowdstrike-outage-continues-to-mount), juillet 2024.

---
