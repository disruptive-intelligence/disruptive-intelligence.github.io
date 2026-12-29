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

Le navigateur est devenu l'outil le plus utilisé de l'ordinateur : la banque, les emails, les documents et les achats passent tous par lui. Quelques notions suffisent pour comprendre ce qu'un attaquant y cherche, et pour repérer les pages qui mentent.

## 8.1 Sessions et cookies

Lorsque l'on se connecte à un site, il dépose dans le navigateur un **cookie de session**, une sorte de bracelet d'entrée qui évite de redonner son mot de passe à chaque page. Qui vole ce bracelet entre dans le compte **sans mot de passe ni MFA**. C'est précisément ce que cherchent les *infostealers*, et c'est pourquoi un ordinateur infecté compromet même les comptes bien protégés.

Le réflexe est de se déconnecter des comptes sensibles après utilisation (banque, email), et toujours sur un ordinateur partagé. Fermer l'onglet ne suffit pas : la session reste ouverte.

Attention aussi après un piratage. Un changement de mot de passe ne ferme pas toujours les sessions déjà ouvertes ; il faut utiliser en plus « Déconnecter tous les appareils ». Sans cela, l'intrus garde son bracelet.

## 8.2 Mots de passe et extensions

Le navigateur propose de **sauvegarder les mots de passe**. C'est mieux que de réutiliser le même partout, mais moins sûr qu'un gestionnaire dédié : un logiciel malveillant exécuté dans votre session sait souvent les extraire, et quiconque ouvre la session peut les consulter.

Les **extensions** demandent davantage d'attention. Celle qui réclame « lire et modifier toutes vos données sur tous les sites » voit réellement TOUT ce que le navigateur voit : les pages bancaires, les emails, les formulaires de connexion. Il faut donc installer le strict minimum et supprimer les extensions inutilisées. Une extension honnête peut d'ailleurs être revendue, puis devenir malveillante par une simple mise à jour, sans que rien ne le signale.

Une extension fait exception par son utilité : un bloqueur de publicités réputé, comme uBlock Origin ou sa version Lite, réduit l'exposition aux annonces piégées décrites au chapitre 6.

## 8.3 Lire une adresse web

Savoir lire une adresse est la compétence la plus utile de ce chapitre, et elle s'apprend en deux minutes. Il faut d'abord abandonner une vieille idée : **HTTPS ne prouve pas l'honnêteté d'un site.** Il garantit que la connexion est chiffrée, pas que le site est le bon. Les sites d'hameçonnage l'utilisent aussi, et Chrome a retiré l'icône de cadenas pour cette raison.[^q8-lock]

Ce qui compte est **le nom juste avant la première barre oblique**, avec son extension. On le lit de droite à gauche. Tout ce qui se trouve avant peut être inventé par n'importe qui :

- `accounts.google.com` → le domaine est `google.com`, c'est correct ;
- `google-login-secure.com` → le domaine n'a rien à voir avec Google ;
- `ameli.fr.compte-verif.com/…` → le domaine est `compte-verif.com`, c'est un piège.

Le troisième exemple est le plus trompeur, surtout sur un téléphone où la barre d'adresse n'affiche que le début. Se méfier aussi des **résultats sponsorisés** : des escrocs achètent des annonces au nom de services connus. Pour la banque et l'administration, passer par un favori ou l'application.

## 8.4 Pièges d'affichage

Les sites malveillants ne cherchent pas tous à installer quelque chose. Certains se contentent de dessiner une fausse réalité à l'écran.

Les **notifications de sites** en sont un exemple. À la question « Autoriser les notifications ? », refuser systématiquement, sauf pour quelques services utiles. Des sites malveillants s'en servent pour afficher de fausses alertes virus directement sur le bureau, longtemps après que l'on a fermé la page.

La **fausse fenêtre de connexion** est plus élaborée. Un site dessine, à l'intérieur de sa propre page, une fausse fenêtre Google ou Microsoft, avec une fausse barre d'adresse qui affiche la bonne adresse. L'œil n'y voit rien d'anormal. Deux tests la démasquent : essayer de déplacer la fenêtre **hors** du navigateur, car une fausse y reste coincée ; et regarder le gestionnaire de mots de passe, qui ne proposera rien.

Le **faux CAPTCHA**, qui demande de coller une commande, relève de la même famille (cf. Ch.6.3).

## 8.5 Séparer les usages

L'**hygiène par séparation** : utiliser un navigateur ou un profil pour les usages sensibles (banque, email principal, gestionnaire de mots de passe) et un autre pour la navigation courante (recherches, articles, réseaux sociaux). Les sessions, les cookies, et les extensions sont séparés — une extension douteuse installée côté loisirs ne lit pas vos pages bancaires.

Un simple **profil** suffit, inutile d'installer un second navigateur. Il prend une minute à créer, et une couleur différente aide à ne pas les confondre. Cette séparation a une limite : un logiciel malveillant installé sur l'ordinateur voit les deux.

[^q8-lock]: Chromium, [An Update on the Lock Icon](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html), mai 2023.

---

<a id="chapitre-9"></a>
