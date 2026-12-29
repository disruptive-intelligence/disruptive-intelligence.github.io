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

*Les outils de sécurité eux-mêmes méritent un chapitre. Le meilleur gestionnaire est celui que la personne utilisera réellement, correctement et durablement — pas celui qu'un expert recommanderait dans un monde idéal.*

## 28.1 Quel gestionnaire pour quel profil

Les gestionnaires sérieux offrent tous une protection comparable. La différence se fait surtout sur le confort, le partage en famille et l'endroit où le coffre est stocké :

| Profil | Outil adapté | Pourquoi |
|--------|--------------|----------|
| **Débutant, usage simple** | Gestionnaire intégré (Mots de passe d'Apple, Gestionnaire de mots de passe de Google, Edge) ou Bitwarden gratuit | Déjà installé, gratuit, suffisamment robuste pour un usage standard |
| **Famille** | Bitwarden Families ou 1Password Families | Coffre familial avec partage contrôlé, abonnement modéré |
| **Profil avancé / souveraineté** | KeePassXC (local, open source) | Stockage local maîtrisé, pas de cloud du fournisseur, sauvegarde à organiser soi-même |
| **Comptes très critiques** | Clé physique (YubiKey, SoloKey) + codes de récupération papier | Résistance au phishing, deuxième facteur le plus robuste pour email maître ou compte privilégié |

*Microsoft Authenticator ne remplit plus les mots de passe depuis l'été 2025 : Microsoft renvoie vers le gestionnaire d'Edge.*[^q28-msauth]

Le gestionnaire intégré au téléphone est un excellent début, et il vaut infiniment mieux que la réutilisation. On peut toujours en changer plus tard : l'export et l'import prennent quelques minutes, à condition de supprimer ensuite le fichier exporté, qui contient tous les mots de passe en clair.

## 28.2 Le mot de passe maître

C'est le seul mot de passe à retenir, donc le plus important. Quelques qualités comptent réellement :

- **Aléatoire** : des mots tirés au hasard, pas une phrase qui a du sens pour vous.
- **Long** : 5 mots au hasard au minimum, 7 pour suivre le repère de la CNIL.
- **Unique** : jamais utilisé ailleurs, jamais repris d'un exemple publié.
- **Mémorisé**, avec une copie papier sous enveloppe fermée, en lieu sûr.
- **Protégé par un second facteur** : un gestionnaire en ligne sans MFA repose sur un seul secret.

On entend encore qu'un bon mot de passe doit être compliqué. C'est l'inverse qui est vrai. Un mot de passe court du type `M0t2P@sse!` est plus faible qu'une suite de mots aléatoires, et plus dur à retenir : les outils d'attaque connaissent ces substitutions depuis longtemps.

## 28.3 Le débat TOTP : dans le gestionnaire ou dans une app dédiée ?

Les gestionnaires modernes savent aussi produire les codes à six chiffres du second facteur, et la question divise les spécialistes.

En faveur du gestionnaire : tout est au même endroit, le remplissage est automatique, c'est plus pratique donc plus utilisé.

L'inconvénient : si le gestionnaire est compromis, l'attaquant a à la fois le mot de passe ET le second facteur — le MFA perd son sens.

**Le compromis raisonnable** consiste à traiter différemment les comptes selon ce qu'ils ouvrent :

- **Comptes critiques** (email maître, gestionnaire lui-même, cloud principal, comptes liés à FranceConnect quand c'est possible) : passkey ou clé physique ; sinon une application dédiée (Aegis sur Android ; 2FAS, Ente Auth ou Proton Authenticator sur iOS et Android).
- **Comptes secondaires** : dans le gestionnaire, c'est très bien.
- **Banque française** : le moyen de l'établissement (application, boîtier, biométrie).

## 28.4 Codes de récupération et clés physiques

**Codes de récupération** : à chaque activation de MFA, le service génère des codes à usage unique pour récupérer l'accès en cas de perte du second facteur. Les imprimer ou les noter à la main, et les stocker hors du téléphone (un tiroir à la maison, un coffre, chez un proche de confiance, en double exemplaire). Ne JAMAIS les stocker uniquement dans le gestionnaire de mots de passe (inaccessible si l'on a tout perdu) ou uniquement dans le téléphone.

**Clé physique** (YubiKey, SoloKey, Titan Security Key) : pour les comptes les plus critiques, une clé physique connectée en USB ou en NFC est le second facteur le plus robuste. Elle ne répond qu'au **vrai site**, et une page d'hameçonnage n'en tire donc rien. Elle protège en général l'email maître et le gestionnaire de mots de passe. Quand on choisit cette voie, prendre **toujours deux clés** — une à utiliser, une de secours rangée en lieu sûr. Perdre une clé unique, c'est risquer de perdre l'accès.

## 28.5 Coffre papier minimal

Tout ne doit pas être numérique. Un **coffre papier minimal**, à imprimer et à stocker dans un lieu sûr (chez soi, chez un proche, dans un coffre, chez un notaire), contient :

- Le mot de passe maître du gestionnaire.
- Les codes de récupération MFA des comptes critiques.
- Les numéros d'urgence (SIM, banque, fournisseur d'accès).
- Le mot de sécurité familial (cf. Ch.20).
- Le contact d'une personne de confiance qui sait où trouver l'essentiel.

Une précaution simple : ne pas écrire à côté à quoi servent les codes. Celui qui tomberait dessus par hasard n'en ferait rien. Une enveloppe fermée et datée permet en outre de voir si elle a été ouverte.

L'Annexe J fournit un modèle de fiche d'urgence à imprimer.

[^q28-msauth]: Microsoft, [View or edit your passwords in Microsoft Password Manager](https://support.microsoft.com/en-us/accounts-billing/manage/view-or-edit-your-passwords-in-microsoft-password-manager), page qui remplace l'ancienne aide d'Authenticator.

---
