---
title: Chapitre 8 — Navigateur, sessions et hygiène web
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

## 8.1 Sessions et cookies

- Un **cookie de session** garde votre connexion ouverte. Qui le vole entre dans le compte **sans mot de passe ni MFA**. C'est la cible des *infostealers*.
- Se déconnecter des comptes sensibles après usage, toujours sur un ordinateur partagé.
- Un changement de mot de passe ne ferme pas toujours les sessions : utiliser aussi « Déconnecter tous les appareils ».

## 8.2 Mots de passe et extensions

- **Mots de passe dans le navigateur** : mieux que la réutilisation, moins bien qu'un gestionnaire dédié. Un logiciel malveillant exécuté dans votre session sait souvent les extraire.
- **Extensions** : celle qui demande « lire et modifier toutes vos données sur tous les sites » voit vos emails et votre banque.
    - Installer le strict minimum, supprimer le reste.
    - Une extension honnête peut être revendue et devenir malveillante par une mise à jour.
    - Un bloqueur de publicités réputé (uBlock Origin ou sa version Lite) réduit l'exposition aux annonces piégées.

## 8.3 Lire une adresse web

- **HTTPS ne prouve pas l'honnêteté d'un site.** Il garantit que la connexion est chiffrée, pas que le site est le bon. Les sites d'hameçonnage l'utilisent aussi, et Chrome a retiré l'icône de cadenas pour cette raison.[^q8-lock]
- **Ce qui compte est le nom juste avant la première barre oblique**, avec son extension :
    - `accounts.google.com` → domaine `google.com`, correct ;
    - `google-login-secure.com` → domaine inconnu ;
    - `ameli.fr.compte-verif.com/…` → domaine `compte-verif.com`, piège.
- **Résultats sponsorisés** : des escrocs achètent des annonces au nom de services connus. Pour la banque et l'administration, passer par un favori ou l'application.

## 8.4 Pièges d'affichage

- **Notifications de sites** : « Autoriser les notifications ? » → refuser par défaut. Des sites malveillants s'en servent pour afficher de fausses alertes virus sur le bureau.
- **Fausse fenêtre de connexion** : un site dessine, à l'intérieur de sa page, une fausse fenêtre Google ou Microsoft, avec une fausse barre d'adresse.
    - Test : essayer de déplacer la fenêtre **hors** du navigateur. Une fausse y reste coincée.
    - Autre test : le gestionnaire de mots de passe ne propose rien.
- **Faux CAPTCHA** qui demande de coller une commande : cf. Ch.6.3.

## 8.5 Séparer les usages

- Un navigateur ou un **profil** réservé au sensible (banque, email principal, démarches), un autre pour le reste.
- Sessions, cookies et extensions sont séparés : une extension douteuse installée côté loisirs ne lit pas vos pages bancaires.
- Limite : un logiciel malveillant installé sur l'ordinateur voit les deux.

[^q8-lock]: Chromium, [An Update on the Lock Icon](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html), mai 2023.

---

<a id="chapitre-9"></a>
