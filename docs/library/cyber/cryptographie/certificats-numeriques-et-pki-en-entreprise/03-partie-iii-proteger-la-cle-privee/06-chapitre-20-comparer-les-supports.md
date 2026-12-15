---
title: Chapitre 20 — Comparer les supports
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

| Critère | Logiciel | TPM | Token USB | Carte à puce | HSM |
|---|---|---|---|---|---|
| Protection matérielle dédiée | Non | Selon implémentation | Oui | Oui | Oui |
| Clé extractible par un administrateur du poste | Possible | Non | Non | Non | Non |
| Transportable indépendamment du PC | Selon export | Non | Oui | Oui | Selon modèle |
| Usage individuel | Oui | Oui | Oui | Oui | Possible via service distant |
| Usage serveur | Oui | Oui | Possible | Rare | Oui |
| Déploiement à grande échelle | Facile | Facile à automatiser | Distribution physique | Distribution physique | Centralisé |
| Coût | Nul | Inclus dans le poste | ~30 à 80 € par utilisateur | Carte + lecteur | Plusieurs milliers à dizaines de milliers d'euros |
| Protection de la clé | Logicielle | Liée à la plateforme | Composant externe | Puce sécurisée | Infrastructure spécialisée |

Le choix dépend du niveau de sécurité recherché, de la portabilité nécessaire et du coût de gestion. Une règle simple :

- **poste de travail et utilisateur courant** : TPM (gratuit, transparent, non copiable) ;
- **administrateurs, signature engageante, utilisateurs nomades multipostes** : token ou carte à puce ;
- **autorités de certification et services de signature** : HSM ;
- **logiciel** : seulement quand rien d'autre n'est possible (serveurs sans TPM, équipements anciens), avec clé non exportable.

Le support se déduit souvent du type de certificat :

| Type de certificat | Support le plus courant | Pourquoi |
|---|---|---|
| Machine, Windows Hello, VPN du poste | TPM | Lié au poste, gratuit, automatisable |
| Authentification et signature d'un agent | Carte agent | Transportable, exigée aux niveaux RGS \*\* et qualifié |
| Confidentialité | Carte, token, TPM ou logiciel, **avec séquestre** | La clé doit pouvoir être recouvrée |
| Administrateur | Carte ou token dédiés | Séparé du compte bureautique |
| Signature qualifiée achetée à un prestataire | Token USB (QSCD) | Exigence eIDAS |
| Smartphone | Puce de sécurité du téléphone, ou carte amovible (téléphone sécurisé) | Pas de lecteur de carte |
| Serveur TLS | Logiciel ou HSM | Volume de connexions, automatisation |
| Cachet, signature de code, AC | HSM (token pour un petit éditeur) | Clé d'organisation, très exposée |
