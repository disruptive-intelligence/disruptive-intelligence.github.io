---
title: Chapitre 28 — Gestionnaires de mots de passe, coffres et clés physiques
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

*Le meilleur gestionnaire est celui que la personne utilisera vraiment, correctement et durablement, pas celui qu'un expert recommande dans un monde idéal.*

## 28.1 Quel gestionnaire pour quel profil

| Profil | Outil adapté | Pourquoi |
|--------|--------------|----------|
| **Débutant, usage simple** | Gestionnaire intégré (Mots de passe d'Apple, Gestionnaire de mots de passe de Google, Edge) ou Bitwarden gratuit | Déjà installé, gratuit, suffisamment robuste pour un usage standard |
| **Famille** | Bitwarden Families ou 1Password Families | Coffre familial avec partage contrôlé, abonnement modéré |
| **Profil avancé / souveraineté** | KeePassXC (local, open source) | Stockage local maîtrisé, pas de cloud du fournisseur, sauvegarde à organiser soi-même |
| **Comptes très critiques** | Clé physique (YubiKey, SoloKey) + codes de récupération papier | Résistance au phishing, deuxième facteur le plus robuste pour email maître ou compte privilégié |

*Microsoft Authenticator ne remplit plus les mots de passe depuis l'été 2025 : Microsoft renvoie vers le gestionnaire d'Edge.*[^q28-msauth]

## 28.2 Le mot de passe maître

Le seul à retenir, donc le plus important :

- **Aléatoire** : des mots tirés au hasard, pas une phrase qui a du sens pour vous.
- **Long** : 5 mots au hasard au minimum, 7 pour suivre le repère de la CNIL.
- **Unique** : jamais utilisé ailleurs, jamais repris d'un exemple publié.
- **Mémorisé**, avec une copie papier sous enveloppe fermée, en lieu sûr.
- **Protégé par un second facteur** : un gestionnaire en ligne sans MFA repose sur un seul secret.

Un mot de passe court et « compliqué » du type `M0t2P@sse!` est plus faible qu'une suite de mots aléatoires, et plus dur à retenir : les outils d'attaque connaissent ces substitutions.

## 28.3 Le débat TOTP : dans le gestionnaire ou dans une app dédiée ?

- **Pour le gestionnaire** : tout est au même endroit, rempli automatiquement, donc réellement utilisé.
- **Contre** : si le coffre est compromis, l'attaquant a les deux facteurs.

**Le compromis raisonnable** :

- **Comptes critiques** (email maître, gestionnaire lui-même, cloud principal, comptes liés à FranceConnect quand c'est possible) : passkey ou clé physique ; sinon une application dédiée (Aegis sur Android ; 2FAS, Ente Auth ou Proton Authenticator sur iOS et Android).
- **Comptes secondaires** : dans le gestionnaire, c'est très bien.
- **Banque française** : le moyen de l'établissement (application, boîtier, biométrie).

## 28.4 Codes de récupération et clés physiques

**Codes de récupération**

- Les imprimer ou les noter, en double, hors du téléphone.
- Jamais **uniquement** dans le gestionnaire (inaccessible si on a tout perdu) ni **uniquement** dans le téléphone.

**Clé physique** (YubiKey, SoloKey, Titan Security Key)

- Branchée en USB ou approchée en NFC, elle ne répond qu'au **vrai site** : une page d'hameçonnage n'en tire rien.
- Usage type : email maître + gestionnaire.
- Toujours en acheter **deux**, les enregistrer toutes les deux, et ranger la seconde ailleurs.

## 28.5 Coffre papier minimal

Tout ne doit pas être numérique. Dans un lieu sûr (chez soi, chez un proche, dans un coffre, chez un notaire) :

- le mot de passe maître du gestionnaire ;
- les codes de récupération des comptes critiques ;
- les numéros d'urgence (SIM, banque, fournisseur d'accès) ;
- le mot de sécurité familial (cf. Ch.20) ;
- le contact d'une personne de confiance.

**Précaution** : ne pas écrire à côté à quoi servent les codes. Une enveloppe fermée et datée permet de voir si elle a été ouverte. L'Annexe J fournit un modèle de fiche.

[^q28-msauth]: Microsoft, [View or edit your passwords in Microsoft Password Manager](https://support.microsoft.com/en-us/accounts-billing/manage/view-or-edit-your-passwords-in-microsoft-password-manager), page qui remplace l'ancienne aide d'Authenticator.

---
