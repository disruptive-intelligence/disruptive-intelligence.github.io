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
| Supervision des échéances | Alertes proportionnées à la durée de vie : 90, 60 et 30 jours pour un certificat d'un an ; au tiers restant pour un certificat court ; un an avant pour une AC | Continue |
| Republication des CRL de la racine hors ligne | Rallumer la racine, publier sa CRL, la copier sur les CDP | Avant chaque *Next Update* (souvent semestrielle) |
| Revue des modèles et des permissions | Modèles inutiles dépubliés, ESC corrigés, permissions justifiées | Trimestrielle |
| Revue des journaux d'audit | Demandes, refus, révocations, modifications de modèles | Continue, via le SIEM |
| Sauvegarde de l'AC | Base de l'AC, clé (ou sauvegarde du HSM), configuration | Régulière, avec test de restauration |
| Correctifs | Serveurs de l'AC, NDES, répondeurs OCSP, firmware des HSM | Mensuelle |
| Crypto-agilité | Retrait de SHA-1, de P-256 et des clés trop courtes ; préparation post-quantique | Chantier ouvert, revu chaque trimestre |
| Veille | Annonces des programmes de racines (Chrome, Microsoft, Mozilla), de l'ANSSI, du CA/Browser Forum | Mensuelle |
| Secure Boot | Postes et serveurs encore sur les certificats de 2011 (chapitre 11) | Jusqu'à extinction |
| Renouvellement des AC | Renouveler une AC émettrice bien avant son expiration (elle ne peut pas émettre au-delà de sa propre date) | À mi-vie de l'AC |

Le renouvellement d'une AC se prépare : une AC qui expire dans un an ne peut plus délivrer de certificats d'un an ; une AC racine expirée invalide toute la hiérarchie.

## Le calendrier à venir

| Date | Échéance | Qui est concerné |
|---|---|---|
| Fin janvier 2027 | Plan de migration mis à jour de Microsoft | Tout parc Windows |
| 10 février 2027 | Let's Encrypt passe à 64 jours | Scripts de renouvellement à intervalle fixe |
| 23 février 2027 | Windows retire les racines publiques P-256 | Sites et logiciels qui en dépendent |
| **15 mars 2027** | TLS public : 100 jours ; plus d'EKU client ; AC P-256 refusées par Chrome et Edge | Tous les certificats publics |
| Fin 2027 | Cible hybride de Microsoft pour ses produits critiques | Compatibilité des clients |
| **Après le 31 décembre 2027** | NIST : P-256 et Ed25519 interdits pour toute nouvelle protection | Modèles, AC et clés encore en 256 bits |
| Après le 31 décembre 2028 | NIST : RSA, P-384 et P-521 dépréciés | Toute la PKI |
| 15 mars 2029 | TLS public : 47 jours | Tout ce qui n'est pas automatisé |
| Fin 2030 | ANSSI et UE : systèmes sensibles migrés | Toute la PKI |
| Après le 31 décembre 2032 | NIST : interdiction générale prévue de RSA et des courbes elliptiques | Équipements à longue durée de vie |
| Fin 2035 | UE : reste de la migration, autant que possible | Systèmes moins exposés |

Le détail et les sources sont aux chapitres 3, 10 et 11. Pour Microsoft, la page dédiée est mise à jour au fil des annonces.[^ms-trust]

## Par où commencer face à l'alerte de décembre 2026

L'ordre compte plus que la vitesse : une autorité faible fragilise tout ce qu'elle signe, un certificat final n'engage que lui.

1. **Inventorier** les AC (algorithme et taille de clé), puis les modèles, puis les certificats émis. Sans oublier les équipements qui ont leur propre autorité : pare-feu d'inspection TLS, VPN, hyperviseurs, MDM.
2. **Côté public** : relever les chaînes qui contiennent une AC P-256 et en changer avant le 23 février 2027.
3. **Côté interne** : si une AC a une clé P-256, construire sa remplaçante en RSA 3072 ou P-384. C'est la priorité.
4. **Arrêter d'émettre** en P-256 : dupliquer les modèles, tester, basculer. Les certificats existants s'éteignent à leur expiration ; inutile de tout révoquer.
5. **Activer l'échange de clés hybride** sur les serveurs exposés en TLS 1.3 : c'est le gain le plus rapide contre la collecte de trafic.
6. **Monter une hiérarchie ML-DSA de test** pour savoir quels équipements suivront.
7. **Écrire l'exigence dans les achats** : post-quantique prévu, date annoncée, mise à jour sans changement de matériel.

Ce qu'il ne faut **pas** faire : révoquer en masse des certificats P-256 encore sains, passer des clés du TPM vers le disque pour gagner en taille, ou renouveler l'AC existante avec un algorithme post-quantique.

Commandes de supervision vues dans ce cours :

```powershell
# certificats de la machine qui expirent dans les 30 jours
Get-ChildItem Cert:\LocalMachine\My -ExpiringInDays 30
```


```text
pkiview.msc
```


[^ms-trust]: Microsoft, [AI-accelerated cryptographic risk](https://www.microsoft.com/en-us/trust-center/security/ai-accelerated-cryptographic-risk).
