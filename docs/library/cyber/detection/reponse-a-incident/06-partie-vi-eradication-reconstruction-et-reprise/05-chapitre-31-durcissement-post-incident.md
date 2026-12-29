---
title: Chapitre 31 — Durcissement post-incident
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 31.1 Quick wins (premières semaines)

Les quick wins sont les mesures de durcissement à impact élevé et à déploiement rapide, directement inspirées des failles exploitées pendant l'incident. Segmentation IT/OT renforcée avec pare-feu dédié (pas juste un VLAN taggé — un pare-feu physique entre le réseau IT et le réseau OT, avec filtrage applicatif). MFA obligatoire sur tous les accès externes (VPN, Microsoft 365, portails web) y compris les accès prestataires (la faille GestPaie ne se reproduira pas). LAPS (Local Administrator Password Solution) activé sur tout le parc Windows (mots de passe admin locaux uniques et rotatifs). PowerShell script block logging activé sur TOUS les postes (pas seulement les serveurs). Sauvegardes migrées vers un système immuable, hors du domaine. Comptes break glass créés et stockés en coffre-fort physique. PingCastle exécuté mensuellement avec suivi du score.

Une mesure de durcissement se défend mieux quand on peut dire exactement ce qu'elle aurait changé. Voici celles d'Arvantis, chacune reliée à l'étape de l'attaque qu'elle bloque :

| Mesure | Ce qu'elle bloque dans BLACKTIDE |
|---|---|
| MFA sur **tous** les accès externes, prestataires compris | L'entrée par le compte volé |
| Retrait des droits d'administration du domaine aux comptes de service, mots de passe longs ou comptes gérés (gMSA) | Le Kerberoasting rentable |
| Windows LAPS sur tout le parc | Le rebond de poste en poste |
| Copie de sauvegarde immuable, hors domaine | Le chiffrement des sauvegardes |
| Journalisation PowerShell et ligne de commande partout | L'angle mort des postes |
| EDR sur 100 % du parc, avec protection contre l'arrêt | Les 8 % invisibles |
| Pare-feu entre l'informatique et l'industriel | Le poste d'ingénierie atteint |
| Comptes de secours sous scellé | L'improvisation |
| Blocage des outils d'accès distant et de synchronisation non autorisés | `rclone` |

C'est aussi la bonne façon de les présenter à la direction. « Déployer LAPS » ne parle à personne ; « avec cette mesure, l'attaquant n'aurait pas pu passer du premier poste aux quarante autres » se comprend immédiatement, et se finance.

## 31.2 Plan structurel (mois suivants)

Les mesures structurelles nécessitent un investissement plus significatif. **Administration en niveaux**, ou *tiering* (Tier 0 pour les DC et l'infrastructure de sécurité, Tier 1 pour les serveurs, Tier 2 pour les postes de travail — avec des comptes admin dédiés par tier, jamais réutilisés entre tiers). **Postes d'administration dédiés**, ou PAW, *Privileged Access Workstations*, pour les administrateurs Tier 0 (des postes durcis, non utilisés pour la navigation ou la messagerie). Déploiement NDR pour la visibilité réseau. Upgrade licence M365 vers E5 (rétention UAL étendue). Sysmon déployé sur l'ensemble du parc Windows. Programme d'exercices de crise annuel avec la direction. Revue contractuelle des prestataires (clause MFA obligatoire pour les accès au SI).

![Pyramide à trois niveaux : domaine, serveurs, postes, chacun avec ses propres comptes et postes d'administration](../../../../assets/reponse-a-incident-administration-en-niveaux.webp)

*L'administration en niveaux : chaque compte n'administre que son étage, depuis un poste dédié. Schéma : [ANSSI, La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), recadré.*

Les réglages Windows sont détaillés dans [Sécurité système Windows](../../../hardening/securite-systeme-windows/index.md). Chaque mesure se trie selon trois critères, le **risque réduit**, l'**effort** et la **date**, avec un nom en face. Un plan de trente mesures sans ordre ni responsable s'éteint dès que l'attention retombe, c'est-à-dire en général au bout de six semaines.

---
