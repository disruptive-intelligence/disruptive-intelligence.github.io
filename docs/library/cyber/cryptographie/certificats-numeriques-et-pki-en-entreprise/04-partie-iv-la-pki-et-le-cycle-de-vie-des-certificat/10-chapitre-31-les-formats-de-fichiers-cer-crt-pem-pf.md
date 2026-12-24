---
title: 'Chapitre 31 — Les formats de fichiers : CER, CRT, PEM, PFX, P12…'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Il faut savoir ce que contient un fichier avant de le manipuler. Deux notions se mélangent : l'**encodage** (binaire DER ou texte PEM) et le **contenu** (certificat seul, chaîne, clé privée).

- **DER** : binaire, illisible dans un éditeur de texte.
- **PEM** : le même contenu encodé en Base64, entouré d'en-têtes lisibles comme `BEGIN CERTIFICATE`. Un fichier PEM dont l'en-tête annonce `BEGIN PRIVATE KEY` ou `BEGIN ENCRYPTED PRIVATE KEY` contient une **clé privée**.

| Extension | Contenu habituel | Peut contenir une clé privée ? |
|---|---|---|
| `.cer` | Certificat public (DER ou PEM) | Non, normalement |
| `.crt` | Certificat public (souvent PEM) | Non, normalement |
| `.der` | Objet encodé en binaire DER, souvent un certificat | Selon l'objet |
| `.pem` | Données cryptographiques encodées en texte | **Oui** |
| `.pfx` | Conteneur PKCS#12 | **Oui** |
| `.p12` | Conteneur PKCS#12 | **Oui** |
| `.p7b` | Certificats et éventuellement chaîne (PKCS#7) | Non |
| `.csr` / `.req` | Demande de certificat | Non |
| `.key` | Fichier de clé, souvent privée | **Oui** |
| `.crl` | Liste de révocation | Non |

Les extensions sont des **conventions** : elles ne garantissent pas le contenu réel d'un fichier. Ouvrir le fichier (`certutil -dump`) reste le seul moyen d'en être sûr.

## CER contre PFX

| | `.cer` | `.pfx` |
|---|---|---|
| Contenu | Certificat public | Certificat public + clé privée possible + chaîne possible |
| Sensibilité | Aucune : à partager pour la vérification ou la distribution de confiance | **Secret** : généralement protégé par un mot de passe |
| Usage | Installer une racine, envoyer son certificat pour recevoir des mails chiffrés | Déplacer un certificat serveur et sa clé vers un autre serveur |

**Un PFX contenant une clé privée doit être traité comme un secret.** Si une autre personne récupère ce fichier et peut l'ouvrir, elle peut usurper l'identité correspondante. Le mot de passe d'un PFX se casse hors ligne s'il est faible. À l'export, choisir **AES256-SHA256** plutôt que *TripleDES-SHA1* si le système de destination le permet, et envoyer le mot de passe par un autre canal. Attention : un PFX qui traîne sur un partage réseau, dans un dépôt Git ou dans une boîte mail est une découverte classique lors des audits et des intrusions.

Une clé TPM ou token générée comme non exportable ne peut pas être incluse dans un PFX par une exportation classique : l'assistant d'export grise l'option « Oui, exporter la clé privée ».

---
