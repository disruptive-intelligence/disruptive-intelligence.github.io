---
title: Chapitre 35 — Cloud personnel et partage familial
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VII — Maison connectée, famille et frontière pro/perso
  - index.md
---

Le cloud personnel est devenu l'armoire de la famille. On y range tout, on n'y retourne presque jamais, et personne ne sait exactement ce qu'il contient ni qui en a la clé. Le chapitre 26 expliquait comment choisir un cloud ; celui-ci s'occupe de celui que vous utilisez déjà.

## 35.1 Ce que le cloud fait sans vous le dire

Il commence par **tout synchroniser**. iCloud, Google Photos ou OneDrive envoient automatiquement les photos, mais aussi les captures de conversations privées, les photos de documents sensibles et les clichés pris par accident. Regarder de temps en temps ce qui y est monté réserve des surprises.

Il **garde ensuite ce que vous supprimez**. Les fichiers effacés restent dans la corbeille 30 jours ou plus. Ils sont récupérables — pratique en cas de suppression accidentelle, mais aussi accessibles à un attaquant qui a accès au compte. Les photos suivent la même règle, dans un dossier « Supprimés récemment ». Pour une suppression réellement immédiate, il faut vider aussi ce dossier.

À l'inverse, il **propage les suppressions**. Effacer une photo sur le téléphone l'efface également dans le cloud. C'est la raison pour laquelle une synchronisation n'est pas une sauvegarde (cf. Ch.9), et beaucoup le découvrent en faisant de la place sur leur téléphone.

Il **garde enfin les vieux liens**. Celui que vous avez créé en 2021 pour un projet ponctuel est probablement encore actif. La majorité des comptes Google Drive / OneDrive contiennent des dizaines de partages oubliés. Tous les 6 mois, lister les partages actifs et révoquer ce qui n'est plus pertinent.

Un lien ouvert à « toute personne ayant le lien » n'a aucun contrôle d'accès. Pour un document sensible, préférer un partage nominatif, limité dans le temps et révocable (cf. Ch.25).

## 35.2 L'erreur classique

Presque tout le monde a un dossier « Administratif » dans son Drive : carte d'identité, passeport, bulletins de salaire, RIB, avis d'imposition. C'est une bonne idée de rangement, et une très mauvaise si le compte a un mot de passe faible et pas de MFA. Un seul accès suffit alors pour obtenir le **kit complet d'usurpation d'identité**, soigneusement classé.

Ces documents ne devraient pas se trouver en clair dans le cloud principal. On peut les placer dans un coffre **Cryptomator**, ou dans le coffre de documents du gestionnaire de mots de passe. On peut aussi leur réserver un cloud séparé, avec un MFA fort. Dans tous les cas, supprimer les copies intermédiaires : la photo prise avec le téléphone, le téléchargement, l'email envoyé à soi-même. Ce sont elles que l'on oublie, et elles annulent tout le reste.

## 35.3 Partage familial

Avec un partage familial Apple ou un groupe familial Google, les achats, les abonnements, la localisation, et parfois les photos deviennent visibles des autres membres. Compartimenter ce qui doit l'être : si la localisation familiale est activée, savoir précisément qui voit quoi. Le partage familial n'est PAS adapté aux relations conflictuelles ou en transition (cf. Ch.38).

L'**organisateur** du groupe dispose de pouvoirs étendus, surtout sur les comptes d'enfants. Il vaut mieux savoir qui l'est, et le décider ensemble, que le découvrir au moment où l'on se sépare.

> **🔵 Lina — Épisode 9 :** Lina partage un dossier Google Drive avec un ami pour un projet associatif. Le lien est en mode « toute personne ayant le lien ». Le dossier contient les documents du projet — mais aussi, dans un sous-dossier qu'elle a oublié, un scan de sa CNI et un RIB qu'elle avait stockés là « temporairement » il y a 6 mois. L'ami transfère le lien par email à 5 autres personnes. Le scan de la CNI de Lina est maintenant accessible à des personnes qu'elle ne connaît pas. La leçon : un dossier partagé doit contenir UNIQUEMENT ce qu'on accepte de voir partagé. Les documents personnels n'y ont pas leur place, même temporairement.

---

<a id="chapitre-36"></a>
