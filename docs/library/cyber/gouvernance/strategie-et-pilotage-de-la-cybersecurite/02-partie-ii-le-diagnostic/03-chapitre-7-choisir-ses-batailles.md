---
title: Chapitre 7 — Choisir ses batailles
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie II — Le diagnostic
  - index.md
---

## 7.1 Trois scénarios suffisent

Une direction peut garder trois histoires en tête. Au-delà, elle retient qu'il y a beaucoup de risques et laisse l'expert s'en occuper. Les scénarios d'Ardelane sont les suivants.

- **L'arrêt général.** Un groupe criminel entre par un accès distant, prend l'annuaire, efface les sauvegardes et chiffre les serveurs des six sites. Douze jours d'arrêt.
- **La facture détournée.** Un faux changement de coordonnées bancaires, appuyé par une voix imitée au téléphone, détourne un paiement de 600 K€.
- **Les plans copiés.** Un concurrent ou un État récupère les plans de la nouvelle gamme avant sa sortie. Personne ne s'en aperçoit avant deux ans.

Chaque scénario décrit une suite d'événements que l'on peut interrompre à plusieurs endroits. Les chapitres 27 à 30 du cours GRC montrent comment les construire avec la méthode EBIOS RM, et son chapitre 31 comment les chiffrer.

## 7.2 Chercher l'étape commune

Le premier scénario comporte une étape que l'on retrouve dans presque toutes les attaques de ce type : la prise de contrôle de l'annuaire, le système qui gère tous les comptes. Si cette étape échoue, l'attaquant reste sur quelques postes. Un euro dépensé là agit sur toute la suite.

Une stratégie consiste en grande partie à repérer ces points de passage. Trois critères aident. L'étape est-elle **commune** à plusieurs scénarios ? Est-elle **difficile à contourner** ? Peut-on **vérifier** que la protection fonctionne ?

## 7.3 Les bases avant le rare

Les organisations surestiment souvent les attaques sophistiquées, dont elles lisent le récit, et sous-estiment les portes banales. En février 2024, l'entreprise américaine Change Healthcare, qui traite une grande part des paiements de santé du pays, est arrêtée par un rançongiciel. Son dirigeant explique devant le Congrès que les attaquants ont utilisé des identifiants volés sur un portail d'accès à distance dépourvu d'authentification multifacteur[^c7-tc]. La mesure était connue, peu coûteuse et sans doute prévue.

La question utile devient : notre mesure de base est-elle présente **partout**, y compris dans la société rachetée l'an dernier et sur le vieux portail que tout le monde a oublié ? Une protection déployée à 97 % laisse une porte, et les attaquants cherchent précisément les 3 % restants.

## 7.4 Écrire ce que l'on ne fera pas

Choisir, c'est renoncer, et un renoncement doit être écrit. Pour ses trois ans, Ardelane décide de ne pas viser la certification ISO 27001, de ne pas construire de centre de surveillance interne et de ne pas traiter l'espionnage d'État au-delà d'un cloisonnement des plans de conception.

Cette liste protège tout le monde. Elle évite que les sujets reviennent à chaque réunion, et elle fait porter le choix par la direction. Chaque renoncement est accompagné de la condition qui le ferait réexaminer : pour la certification, la demande d'un client représentant plus de 5 % des ventes.

[^c7-tc]: TechCrunch, [Change Healthcare hackers broke in using stolen credentials and no MFA](https://techcrunch.com/2024/04/30/uhg-change-healthcare-ransomware-compromised-credentials-mfa/), 30 avril 2024, d'après le témoignage écrit d'Andrew Witty.

---
