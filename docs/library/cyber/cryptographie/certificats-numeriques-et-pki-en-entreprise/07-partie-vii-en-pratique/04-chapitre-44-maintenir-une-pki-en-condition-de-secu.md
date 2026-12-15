---
title: Chapitre 44 — Maintenir une PKI en condition de sécurité
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

Une PKI ne se remarque que lorsqu'elle tombe en panne, et ses pannes sont prévisibles : presque toutes sont des **dates d'expiration**. Le [Maintien en condition de sécurité (MCS)](../../../vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) d'une PKI repose sur quelques tâches récurrentes :

| Tâche | Contenu | Fréquence |
|---|---|---|
| Inventaire | AC, modèles publiés, certificats émis, algorithmes, dates d'échéance (certificats **et** CRL) | Continue |
| Supervision des échéances | Alertes à 90, 60 et 30 jours pour les certificats serveur, les AC et les CRL | Continue |
| Republication des CRL de la racine hors ligne | Rallumer la racine, publier sa CRL, la copier sur les CDP | Avant chaque *Next Update* (souvent semestrielle) |
| Revue des modèles et des permissions | Modèles inutiles dépubliés, ESC corrigés, permissions justifiées | Trimestrielle |
| Revue des journaux d'audit | Demandes, refus, révocations, modifications de modèles | Continue, via le SIEM |
| Sauvegarde de l'AC | Base de l'AC, clé (ou sauvegarde du HSM), configuration | Régulière, avec test de restauration |
| Correctifs | Serveurs de l'AC, NDES, répondeurs OCSP, firmware des HSM | Mensuelle |
| Crypto-agilité | Retrait de SHA-1 et des clés trop courtes, préparation post-quantique | Annuelle |
| Renouvellement des AC | Renouveler une AC émettrice bien avant son expiration (elle ne peut pas émettre au-delà de sa propre date) | À mi-vie de l'AC |

Le renouvellement d'une AC se prépare : une AC qui expire dans un an ne peut plus délivrer de certificats d'un an ; une AC racine expirée invalide toute la hiérarchie.

Commandes de supervision vues dans ce cours :

```powershell
# certificats de la machine qui expirent dans les 30 jours
Get-ChildItem Cert:\LocalMachine\My -ExpiringInDays 30
```


```text
pkiview.msc
```
