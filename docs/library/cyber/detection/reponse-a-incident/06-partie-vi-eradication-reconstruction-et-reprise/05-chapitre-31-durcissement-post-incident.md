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

## 31.2 Plan structurel (mois suivants)

- **Administration en niveaux** (*tiering*) : un compte de niveau 0 ne se connecte jamais à un poste de niveau 2.
- **Postes d'administration dédiés** (PAW), sans messagerie ni navigation.
- **Segmentation** réseau, puis filtrage entre serveurs.
- **Détection réseau** sur les segments critiques.
- **Sysmon** ou télémétrie équivalente, collectée au même endroit.
- **Exercices** annuels avec la direction.
- **Contrats** : MFA, délai d'alerte et droit d'audit chez les prestataires.

Les réglages Windows sont détaillés dans [Sécurité système Windows](../../../hardening/securite-systeme-windows/index.md). Trier chaque mesure par **risque réduit**, **effort** et **date**, avec un nom en face.

![Pyramide à trois niveaux : domaine, serveurs, postes, chacun avec ses propres comptes et postes d'administration](../../../../assets/reponse-a-incident-administration-en-niveaux.webp)

*L'administration en niveaux : chaque compte n'administre que son étage, depuis un poste dédié. Schéma : [ANSSI, La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), recadré.*

---
