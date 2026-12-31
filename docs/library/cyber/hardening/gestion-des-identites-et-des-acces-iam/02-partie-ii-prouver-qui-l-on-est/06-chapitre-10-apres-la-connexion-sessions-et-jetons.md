---
title: 'Chapitre 10 — Après la connexion : sessions et jetons'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

L'authentification dure quelques secondes, la session des heures ou des semaines. C'est dans cet intervalle que se joue désormais une bonne partie des attaques.

## 10.1 Le bracelet du festival

À l'entrée d'un festival, on contrôle votre billet et votre pièce d'identité, puis on vous met un bracelet. Ensuite, plus personne ne vous demande rien : le bracelet suffit. Un **cookie de session** ou un **jeton** joue ce rôle. Celui qui le présente est réputé avoir été contrôlé.

Un tel jeton est dit *au porteur*. Il fonctionne pour quiconque le détient, sur n'importe quelle machine. Un voleur d'informations installé sur un poste copie en quelques secondes les cookies du navigateur, et l'attaquant les importe dans le sien. Aucun mot de passe demandé, aucun second facteur. Dans les journaux, on voit une session ouverte par le vrai utilisateur, depuis un lieu inhabituel.

## 10.2 Jetons courts, jetons longs

Dans les systèmes modernes, l'application reçoit deux objets. Le **jeton d'accès** ouvre une ressource précise pour une durée brève, souvent une heure. Le **jeton de renouvellement** permet d'en obtenir d'autres sans rappeler l'utilisateur, parfois pendant quatre-vingt-dix jours. Le premier ressemble à un ticket, le second à un abonnement. L'attaquant cherche l'abonnement.

Il faut aussi savoir qu'un jeton d'accès classique est vérifié localement par l'application, à partir de sa signature. Elle ne demande pas au fournisseur d'identité s'il est toujours valable. Désactiver un compte ne coupe donc pas immédiatement les accès en cours : ils vivent jusqu'à l'expiration. Beaucoup d'équipes le découvrent pendant un incident.

## 10.3 Raccourcir, lier, révoquer

**Raccourcir** la durée réduit la fenêtre. L'excès est contre-productif : un utilisateur à qui l'on demande de se reconnecter dix fois par jour tape son mot de passe sans regarder. On module donc selon le risque : longues sessions sur un poste géré et sain, courtes sur un appareil inconnu, réauthentification avant une action sensible.

**Lier** le jeton à l'appareil est la vraie réponse au vol. Le navigateur prouve à chaque renouvellement qu'il détient une clé enfermée dans la puce de la machine. Copié ailleurs, le cookie expire en quelques minutes et ne se renouvelle plus. Google a généralisé ce mécanisme, appelé *Device Bound Session Credentials*, dans Chrome sous Windows au printemps 2026, avec une extension prévue à macOS.[^dbsc] Microsoft propose une protection comparable pour certains jetons de ses applications. Le déploiement est partiel : il faut que le site, le navigateur et la machine s'y prêtent.

**Révoquer** en temps quasi réel suppose que le fournisseur d'identité prévienne les applications. C'est l'objet de l'évaluation continue de l'accès chez Microsoft et, de façon ouverte, du cadre **Shared Signals**, dont trois spécifications sont devenues définitives en septembre 2025.[^ssf] Un service signale à un autre qu'une session doit être coupée ou qu'un appareil n'est plus conforme. Peu d'applications le prennent encore en charge. C'est une bonne question à poser à un éditeur.

## 10.4 Quand l'utilisateur ouvre lui-même la porte

Une famille d'attaques se passe de fausse page. Le **code d'appareil** a été conçu pour connecter une télévision : l'appareil affiche un code, que l'on saisit sur la vraie page du fournisseur depuis son téléphone. Un attaquant lance cette procédure, envoie le code à sa victime sous un prétexte, une réunion ou un document à consulter, et la victime le saisit sur le site **authentique**. Les jetons arrivent chez l'attaquant.

Ce qui était une curiosité en 2024 est devenu une industrie. La plateforme EvilTokens, apparue en février 2026, a servi selon Microsoft à compromettre plus de 12 000 boîtes de réception dans plus de 10 000 organisations.[^eviltokens] En novembre, la société Huntress a observé une campagne qui allait plus loin : avec les jetons obtenus, l'attaquant **enregistrait un faux ordinateur** dans l'annuaire de la victime. Elle en a compté 468, dans 305 organisations. Changer le mot de passe ne suffisait plus, puisque l'appareil restait inscrit.[^huntress-dc]

La parade tient en un réglage, que très peu d'entreprises ont une raison de ne pas appliquer : **bloquer la connexion par code d'appareil** pour tous, sauf les quelques salles de réunion ou outils qui en ont besoin. Il faut y ajouter la restriction de l'enregistrement d'appareils et la surveillance des nouveaux venus.

> **À retenir**
> Une réponse à un compte compromis comporte toujours quatre gestes : changer le secret, **révoquer les sessions**, supprimer les **méthodes et appareils** ajoutés, puis vérifier les **autorisations données à des applications**. S'arrêter au premier laisse l'attaquant chez vous (chapitre 36).

[^dbsc]: Google, [« Protecting cookies with Device Bound Session Credentials »](https://blog.google/security/protecting-cookies-with-device-bound-session-credentials/), avril 2026, et annonce de disponibilité générale sous Windows, mai 2026 ; [second document](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html).
[^ssf]: [OpenID Foundation](https://openid.net/three-shared-signals-final-specifications-approved/), approbation des spécifications finales Shared Signals Framework, CAEP et RISC, septembre 2025.
[^eviltokens]: Microsoft, [« Unmasking EvilTokens »](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing), 22 septembre 2026.
[^huntress-dc]: [Huntress](https://www.huntress.com/blog/device-code-phishing-m365-registrations), enquête sur l'enregistrement d'appareils frauduleux dans Entra ID, novembre 2026.

---
