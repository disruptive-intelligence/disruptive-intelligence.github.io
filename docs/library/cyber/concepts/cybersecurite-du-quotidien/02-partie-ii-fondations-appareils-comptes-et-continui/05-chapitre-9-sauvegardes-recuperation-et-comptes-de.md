---
title: Chapitre 9 — Sauvegardes, récupération et comptes de secours
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

Tout ce qui précède vise à éviter l'incident. Ce chapitre part de l'hypothèse inverse : un jour, un appareil tombera en panne, sera volé ou sera chiffré par un rançongiciel. La question devient alors de savoir ce qu'il vous restera, et comment vous rentrerez dans vos comptes.

## 9.1 La règle 3-2-1 à la maison

La règle professionnelle s'adapte très bien au grand public : **3** copies des données importantes, sur **2** supports différents, dont **1** hors ligne. À la maison, cela donne l'original, un cloud, et un disque externe **débranché** le reste du temps.

Le mot « débranché » compte. Un disque laissé en permanence sur l'ordinateur sera chiffré en même temps que lui. De la même façon, **synchroniser n'est pas sauvegarder** : un fichier supprimé ou chiffré par un rançongiciel l'est aussi dans le cloud, quelques secondes plus tard. Vérifier la durée de la corbeille et de l'historique des versions permet de savoir combien de temps il reste pour revenir en arrière.

Une fois par an, **tester** : restaurer une photo et un document. Une sauvegarde jamais testée est une hypothèse. Et **chiffrer** le disque externe, car s'il est volé, il contient toute votre vie administrative.

Tout ne mérite pas la même attention. Un film se retélécharge, une photo de famille non. **À sauvegarder en priorité** :

- les photos irremplaçables ;
- les pièces d'identité numérisées, utiles en cas de vol des originaux ;
- les documents administratifs et fiscaux : avis d'imposition, contrats, bulletins de salaire ;
- l'export chiffré du gestionnaire de mots de passe ;
- les codes de récupération MFA.

## 9.2 Les accès de secours

Les **codes de récupération** : à chaque activation de MFA, les imprimer ou les noter sur papier, et les stocker dans un lieu sûr (un tiroir à la maison, un coffre, chez un proche de confiance). Ne PAS les stocker uniquement dans le téléphone — c'est le téléphone qu'on perd. Ne PAS les stocker uniquement dans le cloud — c'est lui qui se ferme si le MFA bloque.

L'**email maître** : l'email principal est le compte le plus critique — c'est lui qui reçoit les réinitialisations de mot de passe de tous les autres comptes. Il doit avoir le mot de passe le plus fort (unique, long, stocké dans le gestionnaire), le MFA le plus robuste (passkey, clé physique ou application de codes, PAS le SMS), et un email de récupération secondaire qui n'est PAS le même email (chez un fournisseur différent — si Gmail est compromis, une adresse chez Proton ou Outlook permet de reprendre le contrôle).

Cette adresse de récupération doit être protégée aussi sérieusement que la première. Une vieille boîte oubliée, au mot de passe de 2012, est une porte dérobée vers tout le reste. Elle peut aussi disparaître : Google peut supprimer un compte personnel inactif depuis 2 ans. Il faut donc s'y connecter de temps en temps.[^q9-inact]

L'**appareil de secours** : avoir un second appareil (un ancien téléphone ou une tablette, encore à jour) avec l'app du gestionnaire de mots de passe et les apps d'authentification MFA configurées. En cas de perte du téléphone principal, la reprise est immédiate — pas besoin d'attendre une nouvelle SIM ou de retrouver des codes de récupération.

[^q9-inact]: Google, [Règles relatives aux comptes Google inactifs](https://support.google.com/accounts/answer/12418290?hl=fr).

---

<a id="chapitre-10"></a>
