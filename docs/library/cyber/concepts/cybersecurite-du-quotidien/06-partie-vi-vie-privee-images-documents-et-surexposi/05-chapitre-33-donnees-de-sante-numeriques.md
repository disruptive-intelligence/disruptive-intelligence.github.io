---
title: Chapitre 33 — Données de santé numériques
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VI — VIE privée, images, documents et surexposition
  - index.md
---

*Les données de santé touchent à l'intime, intéressent les escrocs et ne se changent pas comme un mot de passe.*

Elles sont aussi réparties entre une dizaine d'acteurs, du laboratoire à la montre connectée, et chacun applique ses propres règles. Savoir où elles se trouvent est déjà la moitié du travail.

## 33.1 Les comptes concernés

**Doctolib / Maiia / Qare / autres** : prises de rendez-vous, téléconsultations, accès parfois aux comptes-rendus. Données stockées : motifs de consultation, historique de rendez-vous, parfois ordonnances et résultats. Sécurisation : mot de passe unique, double authentification, vigilance phishing (« votre rendez-vous est confirmé, accédez à votre dossier »).

**Mon espace santé** (dossier médical national, lancé en 2022) : carnet de santé numérique, ordonnances, comptes-rendus d'hospitalisation, résultats d'analyses. On y accède avec des identifiants propres ou par FranceConnect, et sa sécurité dépend alors de celle du compte utilisé (cf. Ch.32). Trois fonctions méritent d'être connues : on peut **masquer un document**, bloquer un professionnel, et consulter l'**historique des accès**.

**Espaces des mutuelles** : remboursements complémentaires, contrats, déclarations. La santé et l'argent y sont réunis, ce qui en fait une cible de choix.

**Applications de santé et de bien-être** : Apple Santé, Samsung Health, Fitbit, Garmin, Withings, MyFitnessPal, Strava (course/vélo), Clue / Flo (cycles menstruels). Elles collectent des volumes considérables de données sur le corps et les habitudes. Ces entreprises ne sont pas tenues au secret médical, et selon leurs réglages, elles partagent beaucoup.

## 33.2 Les risques

L'**usurpation médicale** : un attaquant utilise les droits Sécu de la victime pour se faire soigner ou obtenir des médicaments (notamment des médicaments destinés à la revente). La victime découvre des consultations, ordonnances ou actes qu'elle n'a pas effectués sur son relevé Ameli. Le danger n'est pas seulement financier : son dossier contient désormais de faux antécédents, sur lesquels un médecin pourrait un jour s'appuyer.

La **fuite de données médicales** : les hôpitaux, les laboratoires et leurs prestataires sont régulièrement victimes de rançongiciels, et des dossiers se retrouvent alors en ligne. Le particulier n'y peut rien en amont. Il doit en revanche s'attendre à des messages très ciblés dans les mois qui suivent (cf. Ch.31.3).

Les **photos d'analyses, ordonnances, comptes-rendus envoyées par messagerie** : un classique. Une analyse de sang envoyée à un proche par WhatsApp, une ordonnance photographiée et envoyée par SMS pour le pharmacien, un compte-rendu d'imagerie envoyé par email — ce sont des données sensibles qui sortent du circuit de santé, et restent dans plusieurs téléphones pendant des années. Le réflexe : utiliser Mon espace santé (qui comporte une messagerie avec les professionnels), Doctolib (messagerie sécurisée avec le médecin), ou un canal chiffré (Signal) si nécessaire.

Les **questions à une IA** sont la version récente du même problème. Décrire ses symptômes avec son nom et ses résultats d'analyse, c'est confier un dossier médical à un tiers (cf. Ch.27). Rien n'empêche de poser une question générale, sans nom ni document.

Les **applis grand public** posent une question de **politique de données** : qui est l'éditeur, où sont stockées les données (Europe ou hors Europe), avec qui sont-elles partagées, sont-elles utilisées pour de la publicité ciblée ? Pour une appli de cycles menstruels par exemple, la sensibilité est très forte — dans certains pays, ces données peuvent avoir des conséquences juridiques. Préférer les applications qui stockent **sur l'appareil**, sans rien transmettre à l'éditeur, ou à défaut un éditeur européen dont la politique est claire.

## 33.3 Les bonnes pratiques

Une vérification rapide de ces points suffit pour l'année :

- [ ] Mot de passe unique et double authentification sur chaque compte de santé.
- [ ] Compte utilisé pour FranceConnect sécurisé (cf. Ch.32).
- [ ] Échanges avec le médecin par la messagerie de Mon espace santé ou de Doctolib ; à défaut, Signal.
- [ ] Contrôle des remboursements Ameli tous les trois mois.
- [ ] Historique des accès de Mon espace santé consulté une fois par an.
- [ ] Applications de santé : politique de données lue, partage social coupé.
- [ ] Codes de récupération rangés hors du téléphone.

---

<a id="chapitre-34"></a>
