---
title: Chapitre 26 — Cloud, documents collaboratifs et stockage
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

*Le cloud n'est pas un disque dur magique. C'est un espace partagé, synchronisé, accessible à distance, qui se configure.*

## 26.1 Quel cloud pour quel usage

| Type de cloud | Usage adapté | Vigilances |
|---------------|--------------|------------|
| **Cloud personnel** (iCloud, Google Drive, OneDrive perso, Dropbox) | Photos personnelles, documents personnels, organisation du foyer | MFA activé, partages révisés, pas de documents d'identité en clair |
| **Cloud familial** (Apple Family, Google Family) | Achats partagés, photos familiales, calendriers | Compartimenter ce qui doit l'être, retirer les ex (cf. Ch.38) |
| **Cloud professionnel** (Microsoft 365 entreprise, Google Workspace, suites métier) | **TOUS** les fichiers professionnels | Outil validé par l'organisation, contrôles DLP, audit possible |
| **Cloud institutionnel** (La Suite numérique, NextCloud d'organisation, plateformes ministérielles) | Données administratives, agents publics | Outil souverain pour les données régulées |

**Le réglage qui change tout** : la **protection avancée des données** d'iCloud étend le chiffrement de bout en bout aux sauvegardes, aux photos et aux fichiers. Même Apple ne peut plus les lire, et ne peut donc plus vous dépanner : il faut un contact ou une clé de récupération.

## 26.2 Documents collaboratifs : qui voit quoi

Un document Google Docs, Word Online ou Notion partagé en édition donne accès à **tout son historique** : paragraphes effacés et commentaires résolus compris. Avant de partager :

- **Droits** : lecture, commentaire ou édition, au plus juste.
- **Destinataires** : relire l'adresse exacte. Une faute de frappe ouvre à un inconnu.
- **Pas de lien public** pour des données identifiables.
- **Document hérité** : en envoyer une **copie** propre, sans l'historique.
- **Départs** : retirer les accès d'un ancien collègue, d'un ex, d'un prestataire.

## 26.3 Chiffrement local pour les documents très sensibles

Pour stocker dans un cloud sans faire entièrement confiance au fournisseur (pièce d'identité numérisée, sauvegarde du gestionnaire), ou pour préparer un envoi :

| Outil | Usage principal | Profil |
|-------|-----------------|--------|
| **Cryptomator** | Coffre chiffré **synchronisé dans un cloud personnel** (iCloud, Drive, Dropbox) — le fournisseur ne voit que du chiffré | Particulier, gratuit, open source, multiplateforme |
| **Zed!** (PRIM'X) | **Conteneur chiffré pour échange** de fichiers sensibles avec destinataires identifiés (par certificat ou mot de passe partagé) | Professionnel / institutionnel, version Q.2023 qualifiée par l'ANSSI ; voir Ch.25.3 |
| **VeraCrypt** | Conteneur ou volume chiffré local, gestion fine, montage à la demande | Profil avancé, gratuit, open source |
| **7z ou ZIP avec mot de passe AES-256** | Protection ponctuelle simple d'un fichier (7-Zip nécessaire chez le destinataire) | Cas occasionnels, moins professionnel |

- **Cryptomator et VeraCrypt** sont des **coffres** : le contenu reste chez vous, éventuellement synchronisé.
- **Zed!** est une **valise** : le contenu part vers un destinataire précis.
- **Mot de passe perdu = contenu perdu.** Aucun support ne peut le retrouver : le ranger dans le gestionnaire.

---

<a id="chapitre-27"></a>
