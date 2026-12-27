---
title: Chapitre 4 — Cartographie de vos surfaces d'attaque personnelles
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie I — Comprendre les risques du quotidien NUMÉRIQUE
  - index.md
---

Votre surface d'attaque est l'ensemble des points par lesquels quelqu'un de malveillant peut vous atteindre. La cartographier est le premier exercice concret du cours.

## Les appareils et les comptes

- **Le téléphone** : le point central.
    - Il réunit l'email, la banque, les codes MFA, les messageries, les photos (dont les captures de documents) et l'historique des déplacements.
    - Le perdre sans préparation est l'un des pires scénarios du quotidien.
- **L'ordinateur** : documents, sessions ouvertes, téléchargements, mots de passe enregistrés dans le navigateur.
- **Le navigateur** : la fenêtre vers tous les services.
    - Cookies de session, extensions, remplissage automatique, notifications de sites.
- **L'email** : le maître de tous les comptes.
    - Qui le contrôle peut réinitialiser les autres mots de passe.
    - Il mérite le mot de passe le plus fort et le MFA le plus solide.
- **Les messageries** (WhatsApp, Signal, Telegram, SMS, iMessage) : elles reçoivent une grande part des arnaques et servent à envoyer documents, photos et codes.
- **Le cloud** (iCloud, Google Drive, OneDrive, Dropbox) : des années de photos, fichiers, contacts et sauvegardes, synchronisés sans qu'on y pense.
- **La banque** : la cible financière directe. Les notifications à chaque opération sont le meilleur système d'alerte.
- **Les réseaux sociaux** : ce qu'on publie, aime, commente ou identifie nourrit l'ingénierie sociale.

**Pourquoi l'email passe avant tout le reste** :

```mermaid
flowchart LR
    A["Attaquant"] --> M["Email maître"]
    M -->|"mot de passe oublié ?"| B["Cloud<br/>photos, sauvegardes"]
    M -->|"mot de passe oublié ?"| C["Réseaux sociaux"]
    M -->|"mot de passe oublié ?"| D["Achats, abonnements"]
    M -->|"code par email"| E["impots.gouv.fr<br/>et FranceConnect"]
    C -->|"messages en votre nom"| F["Vos proches"]
```


## L'identité administrative

- **FranceConnect** n'est pas un compte, mais un mécanisme qui réutilise un compte existant : impots.gouv.fr, Ameli, L'Identité Numérique La Poste, MSA, France Identité, TrustMe ou l'appli carte Vitale.[^q4-fc]
- Si l'un de ces comptes pivots tombe, il ouvre des centaines de services : impôts, droits sociaux, démarches (cf. Ch.32).

## L'environnement

- **Le réseau domestique** : box, Wi-Fi, objets connectés, NAS, imprimantes. Caméras et assistants vocaux sont autant de micros et d'objectifs à protéger.
- **Les déplacements** : Wi-Fi public, QR codes, regards par-dessus l'épaule.
- **Les documents** : ceux qu'on envoie, photographie, scanne ou jette alimentent l'usurpation d'identité.
- **L'entourage** : le maillon qu'on ne contrôle pas.
    - Un proche qui réutilise ses mots de passe ou publie vos photos géolocalisées élargit votre surface.
    - Un ex-conjoint, un colocataire ou un parent contrôlant peut avoir un accès légitime qui devient malveillant (cf. Ch.38).
- **Les fuites chez les autres** : opérateurs, administrations, enseignes. Vous n'y pouvez rien, mais vous pouvez en limiter les effets (cf. Ch.31).

> **🔵 Lina — Épisode 3 :** Lina fait l'exercice de cartographie. Elle réalise que son email principal (Gmail) est le maître de 23 comptes, que son iCloud synchronise automatiquement ses photos (y compris les captures d'écran de conversations médicales sur Doctolib et une photo de son RIB envoyée à un ami), que son mot de passe Netflix est le même que celui de Vinted et de Booking, que sa mère a accès à son compte Amazon via le partage familial, que son profil Instagram est public avec des photos géolocalisées de son appartement, de son bureau, et de ses lieux de vacances, et qu'elle utilise FranceConnect via son compte Ameli sans se souvenir du mot de passe Ameli ni avoir vérifié qu'il était unique. La surface est bien plus grande qu'elle ne le pensait.

[^q4-fc]: FranceConnect, [Comptes disponibles](https://franceconnect.gouv.fr/comptes-disponibles), consulté en décembre 2026.

---

> ### 🟦 Réflexes — Fin de Partie I
>
> **À comprendre** : la cybersécurité du quotidien est une discipline comportementale, pas technique. Les attaquants exploitent des leviers psychologiques universels (urgence, autorité, peur, récompense, familiarité, fatigue). Personne n'est immunisé.
>
> **À appliquer comme état d'esprit** :
> - Méfiance calme — ni paranoïa, ni naïveté
> - Vérifier avant d'agir, surtout quand c'est urgent
> - Comprendre que le confort et la sécurité sont parfois en tension — c'est OK, mais il faut le savoir
>
> **Exercice à faire avant la suite** : la cartographie de votre surface d'attaque (Ch.4). 15 minutes, papier et crayon. Lister les comptes, les appareils, les messageries, les clouds, les réseaux sociaux. C'est la base de tout ce qui suit.

---
