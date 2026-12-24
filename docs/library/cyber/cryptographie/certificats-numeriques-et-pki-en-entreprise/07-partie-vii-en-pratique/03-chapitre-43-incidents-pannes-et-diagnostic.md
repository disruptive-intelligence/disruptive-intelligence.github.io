---
title: Chapitre 43 — Incidents, pannes et diagnostic
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

## Ce qui se passe en cas d'incident

| Événement | Conséquence habituelle |
|---|---|
| Perte du token USB | Révocation des certificats concernés et remplacement du token |
| Oubli du PIN | Procédure de déblocage (PUK) ou de réinitialisation selon le matériel |
| PIN erroné trop souvent | Blocage du token ou verrouillage temporaire du TPM |
| Réinstallation de Windows | Perte possible des clés logicielles ou TPM et de leurs références |
| Effacement du TPM | Perte d'accès aux clés et aux données protégées (BitLocker en récupération) |
| Changement de carte mère | Réenrôlement nécessaire pour les clés non migrables |
| Départ d'un collaborateur | Désactivation du compte et révocation selon la politique |
| Expiration d'un certificat serveur | Erreurs de connexion ou interruption de service |
| Expiration d'une CRL | Certificats invérifiables : refus d'authentification en chaîne |
| Compromission d'une clé privée | Révocation (motif *Key Compromise*) et génération d'une nouvelle paire de clés |
| Compromission d'une AC | Remise en cause de la confiance dans tout ou partie de la PKI : révocation de l'AC, retrait de NTAuth, réémission de tous ses certificats. Les certificats fabriqués par l'attaquant n'apparaissent dans aucun journal de l'AC (chapitre 36) |
| Retrait d'une autorité publique par les navigateurs | Certificats refusés du jour au lendemain, bien avant leur expiration : changer de fournisseur en urgence |
| Perte d'une clé de chiffrement | Données irrécupérables sans archivage |

!!! warning "Ne jamais effacer un TPM pour un simple problème de certificat"
    Effacer le TPM détruit toutes les clés qu'il protège. Sans avoir évalué les conséquences (BitLocker, Windows Hello,
    autres certificats) et vérifié la disponibilité de la clé de récupération BitLocker, c'est remplacer une panne par
    une autre.

## Les erreurs les plus fréquentes

| Problème | Cause potentielle | Première vérification |
|---|---|---|
| Certificate Expired | Certificat expiré | Dates dans l'onglet *Général* ; horloge du poste |
| Certificate Revoked | Certificat révoqué | Statut dans `certsrv.msc` ; motif de révocation |
| Untrusted Root | Autorité racine non approuvée | Racine présente dans `Root` (GPO appliquée ?) |
| Incomplete Chain | Autorité intermédiaire manquante | Le serveur envoie-t-il l'intermédiaire ? AIA joignable ? |
| Private Key Not Found | Clé privée absente ou référence inaccessible | `HasPrivateKey`, token branché, TPM fonctionnel |
| Key Not Exportable | Clé configurée comme non exportable | Normal : réémettre un certificat sur le nouveau poste |
| Wrong EKU | Usage applicatif incompatible | EKU attendu par l'application |
| Name Mismatch | Le nom du serveur ne correspond pas au SAN | Nom utilisé dans l'adresse (alias DNS, adresse IP, nom court) |
| Revocation Offline | Service de révocation injoignable | `certutil -verify -urlfetch` ; proxy, pare-feu, serveur de CRL |
| Access Denied | Permissions insuffisantes sur la clé privée | Compte du service autorisé sur la clé (*Gérer les clés privées*) |
| Smart Card Not Detected | Token, lecteur ou pilote indisponible | Service *Carte à puce*, minidriver, `certutil -scinfo` |
| PIN Blocked | Code PIN bloqué | Procédure PUK du support |
| Mapping Failure | Association certificat/compte incorrecte | Événements 39, 40, 41 du KDC ; extension SID |
| Enrollment Failed | Modèle, droits, communication ou politique | Modèle publié ? droit *Inscription* ? AC joignable ? |
| Mapping Failure après une mise à jour | AC absente de NTAuth, ou certificat sans extension SID (Intune, PKI tierce) | Événement 45 du KDC ; profil SCEP |
| Panne mTLS juste après un renouvellement | Le nouveau certificat public n'a plus l'EKU *Client Authentication* | Comparer l'EKU de l'ancien et du nouveau |
| Refusé par un navigateur, accepté par un autre | Magasins de racines et listes de révocation différents | Détail de l'erreur ; clé de l'AC en P-256 ? |

## Diagnostic pas à pas

La plupart des pannes se résolvent en remontant le chemin de validation du chapitre 26, dans l'ordre :

1. **Le certificat est-il là ?** Bon magasin (utilisateur ou ordinateur), bonne empreinte.
2. **A-t-il sa clé privée ?** `HasPrivateKey`, fournisseur disponible, token branché.
3. **Est-il dans sa période de validité ?** Et l'horloge du poste est-elle juste ?
4. **La chaîne est-elle complète et approuvée ?** Onglet *Chemin d'accès de certification*.
5. **La révocation est-elle vérifiable ?** `certutil -verify -urlfetch`.
6. **Les usages et le nom conviennent-ils à l'application ?** EKU, SAN.
7. **L'application a-t-elle le droit d'utiliser la clé ?** Compte de service, permissions.
8. **Le compte est-il bien associé ?** Mapping AD, journaux du KDC.

Le journal CAPI2 (chapitre 34) donne la cause exacte quand le message de l'application reste vague.

## Check-list de diagnostic

- [ ] Le certificat est dans le bon magasin Windows.
- [ ] Il est dans sa période de validité, et l'horloge du poste est juste.
- [ ] La clé privée associée est présente et accessible.
- [ ] L'autorité racine est approuvée.
- [ ] La chaîne de certification est complète.
- [ ] Le certificat n'est pas révoqué et son statut est vérifiable.
- [ ] Les Key Usage et EKU sont compatibles avec l'application.
- [ ] Le Subject ou le SAN correspond à l'identité attendue.
- [ ] Le fournisseur cryptographique est disponible.
- [ ] Le TPM ou le token fonctionne correctement.
- [ ] L'application possède les droits d'utilisation de la clé.
- [ ] L'association avec le compte AD est correcte, si nécessaire.
