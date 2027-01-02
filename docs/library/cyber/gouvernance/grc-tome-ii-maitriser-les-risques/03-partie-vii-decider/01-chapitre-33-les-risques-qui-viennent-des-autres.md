---
title: Chapitre 33 — Les risques qui viennent des autres
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VII — Décider
  - index.md
---

Un vendredi de juillet 2024, des millions d'ordinateurs ont affiché un écran bleu. Hôpitaux, aéroports, chaînes de télévision. Aucune attaque. Une mise à jour défectueuse d'un outil de **sécurité**, celui de CrowdStrike. Les entreprises touchées avaient bien choisi leur fournisseur. Elles avaient oublié qu'elles avaient toutes choisi le même[^c33-cs].

![Écran d'information bleu dans la zone des bagages de l'aéroport LaGuardia pendant la panne CrowdStrike](../../../../assets/grc-tome-ii-maitriser-les-risques-crowdstrike-aeroport-laguardia.webp)

*L'aéroport LaGuardia, à New York, le 19 juillet 2024. Photo : Smishra1, CC BY-SA 4.0, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CrowdStrike_BSOD_at_LGA.jpg).*

## 33.1 Quatre sortes de dépendance

**Le fournisseur direct.** Vous le connaissez, vous avez un contrat. **Le fournisseur du fournisseur.** Vous ne le connaissez pas, et il peut vous arrêter. **Le composant.** Une bibliothèque libre, maintenue par deux bénévoles, au cœur de votre produit. **Le commun.** Un grand cloud, un réseau électrique, un service de noms de domaine, un opérateur. Sa panne touche tout le monde en même temps, y compris votre solution de secours.

Le dernier cas est le plus traître. Une société avait deux prestataires de paiement, pour la redondance. Tous deux étaient hébergés dans la même région du même cloud.

## 33.2 Chercher la concentration

On dresse la liste des services vitaux, et l'on remonte la chaîne sur deux niveaux. Puis l'on compte les noms qui reviennent.

| Service | Fournisseur | Derrière lui |
|---|---|---|
| Paiement A | Payfast (fictif) | Cloud X, région Ouest |
| Paiement B | Secupay (fictif) | Cloud X, région Ouest |
| Messagerie | Éditeur Y | Cloud Y |
| Identité | Éditeur Y | Cloud Y |
| Sauvegarde | Coffre Z | Cloud X, région Ouest |

![Cinq services reliés à seulement deux fournisseurs](../../../../assets/grc-tome-ii-maitriser-les-risques-grc-concentration.svg)

*Deux prestataires de paiement, et pourtant une seule panne suffit.*

Deux constats sautent aux yeux. La région Ouest du cloud X arrête les deux paiements et la sauvegarde. L'éditeur Y tient la messagerie **et** l'identité : s'il tombe, on ne peut ni se connecter ni se parler.

La concentration a des avantages : moins de contrats, plus de compétence, de meilleurs prix. On ne la supprime pas partout. On la **décide**, et l'on prépare le jour de panne.

## 33.3 La chaîne logicielle

Un logiciel moderne contient surtout le travail des autres. Attaquer un composant donne accès à tous ceux qui l'utilisent. On a vu des attaquants modifier des mises à jour officielles, reprendre des projets abandonnés ou publier des composants au nom presque identique.

Les réponses tiennent en peu de mots : connaître ses composants, avec une **nomenclature logicielle** ; choisir des projets vivants ; figer les versions ; vérifier l'origine ; corriger vite quand une alerte paraît. Le cours consacré à la chaîne logicielle entre dans la technique.

## 33.4 Le risque politique et économique

Un fournisseur peut être racheté, sanctionné, privé d'exporter, soumis à une nouvelle loi, ou multiplier son prix par quatre. Aucun scanner ne le verra. On ajoute donc trois questions à l'évaluation : de quel droit dépend-il, à qui appartient-il, et que ferions-nous s'il doublait son prix ?

Le cours « Géopolitique du numérique » approfondit la question. Pour la GRC, l'important est d'inscrire le sujet dans le registre comme les autres, avec un propriétaire.

## 33.5 Mesurer la sortie

Une dépendance se juge au **temps de remplacement**. On note, pour chaque service vital, combien de temps on tient sans lui, et combien il en faut pour le remplacer. Quand le second chiffre dépasse le premier, on a trouvé un vrai risque.

| Service | On tient | On remplace en | Écart |
|---|---|---|---|
| Paiement | 4 heures | 1 heure (bascule) | Aucun, si la région est différente |
| Identité | 2 heures | 3 mois | **Majeur** |
| Paie | 20 jours | 2 mois | À préparer |

Pour l'identité, on ne changera pas de fournisseur. On prépare autre chose : deux comptes d'urgence, protégés et testés, un annuaire téléphonique imprimé, une messagerie de secours chez un autre acteur. Coût : trois jours de travail.

[^c33-cs]: Microsoft, [Helping our customers through the CrowdStrike outage](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/), 20 juillet 2024 : environ 8,5 millions d'appareils Windows touchés.
