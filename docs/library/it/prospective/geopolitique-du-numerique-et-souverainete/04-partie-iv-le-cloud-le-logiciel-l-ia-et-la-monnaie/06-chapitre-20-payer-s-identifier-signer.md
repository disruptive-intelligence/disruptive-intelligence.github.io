---
title: Chapitre 20 — Payer, s'identifier, signer
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie
  - index.md
---

## 20.1 La carte dans la poche

Un paiement par carte traverse quatre acteurs : votre banque, celle du commerçant, un prestataire technique et un **réseau** qui transmet les autorisations et fixe les règles. Dans la zone euro, les réseaux internationaux, Visa et Mastercard en tête, assuraient 61 % des paiements par carte en 2022, et treize pays n'avaient pas d'autre solution[^c20-bce-cartes]. La France possède un réseau national, **CB**, mais beaucoup de cartes récentes et de paiements mobiles ne passent plus par lui.

![Immeuble portant l'enseigne du système de paiement Mir](../../../../assets/geopolitique-du-numerique-et-souverainete-20-mir.webp){ width="620" }

*Le siège, à Moscou, du système national de cartes de paiement, qui gère les cartes Mir. Crédit : Alexander V. Solomin, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:National_payment_card_system_Moscow.jpg), CC BY-SA 4.0.*

En mars 2022, les deux réseaux se retirent de Russie. À l'intérieur du pays, les cartes continuent de fonctionner, parce que Moscou avait construit après 2014 son propre système national de traitement, avec sa carte *Mir*[^c20-cbr-cartes]. À l'étranger, elles s'arrêtent. L'exemple est observé de près par les banquiers centraux, quel que soit leur jugement sur la guerre : **un pays préparé perd l'extérieur, un pays non préparé aurait tout perdu.**

## 20.2 Deux réponses européennes

**Wero** est un service de paiement de compte à compte, porté par un groupe de banques européennes. On paie avec un numéro de téléphone, sans carte, et l'argent arrive en quelques secondes. Il fonctionne entre particuliers et s'étend aux commerces.

**L'euro numérique** serait une monnaie émise directement par la Banque centrale, utilisable par tous, même hors connexion. Le Conseil et le Parlement se sont mis d'accord sur son cadre juridique dans la nuit du 9 au 10 décembre 2026 : gratuit pour les usages de base, plafonné à 3 000 euros par personne. L'adoption formelle est attendue début 2027, un essai suivrait, et la mise en circulation interviendrait vers 2029[^c20-numerama-euro].

Les deux projets n'ont pas la même nature. Le premier est commercial et rapide, le second public et lent. Ils visent ensemble une situation que peu de gens imaginaient avant 2022 : devoir continuer à payer son pain sans réseau américain.

## 20.3 SWIFT, la messagerie des banques

**SWIFT** est une coopérative belge qui transporte les messages entre banques : « virez telle somme à tel compte ». Elle ne déplace pas l'argent. En être exclu revient pourtant à devenir muet. L'Union en a exclu des banques iraniennes en 2012 et russes en 2022. La Chine développe un système parallèle, CIPS, qui grandit sans remplacer SWIFT. C'est le cas d'école du goulet qui s'use : chaque exclusion justifie un peu plus l'existence du concurrent.

## 20.4 Prouver qui l'on est

L'identité numérique est moins visible et tout aussi structurante. Se connecter à un service avec son compte Google ou Apple est commode ; cela donne à cette entreprise le pouvoir de vous couper de vingt services d'un coup. Dans une organisation, le fournisseur d'identité, celui qui vérifie tous les mots de passe, constitue la dépendance la plus critique de toutes, devant la messagerie. S'il s'arrête, personne n'entre nulle part. Le cours [Gestion des identités et des accès (IAM)](../../../../cyber/hardening/gestion-des-identites-et-des-acces-iam/index.md) en montre le fonctionnement.

L'Union impose à chaque État membre de proposer un **portefeuille d'identité numérique** (*EUDI Wallet*), une application qui contient des preuves vérifiables : identité, permis, diplôme. Il sert les citoyens et répond à la même logique : éviter que la preuve d'identité en ligne appartienne à deux fabricants de téléphones. Encore faut-il que l'application tourne sur ces mêmes téléphones, une dépendance que personne n'a levée.

Le refus néerlandais de laisser passer l'hébergeur de DigiD sous contrôle américain (chapitre 4) appartient à cette histoire. L'État a considéré qu'une clé d'identité nationale ne se vendait pas, même à un ami.

## 20.5 Hélianthe compte ses interrupteurs

Yann Kerbrat reprend les sept cas du chapitre 17 et se demande lequel pourrait lui arriver. La messagerie, les fichiers, l'identité et la visioconférence dépendent du même fournisseur : un seul compte d'administration, un seul contrat. Une coupure arrêterait tout en même temps, y compris l'outil prévu pour communiquer pendant une crise. Il inscrit une première décision, qui ne coûte presque rien : un annuaire téléphonique imprimé et un canal de secours chez un autre fournisseur, testé le premier lundi de chaque trimestre.

> **À retenir.** Les paiements reposent sur deux réseaux américains, avec Wero et l'euro numérique comme réponses. SWIFT illustre un levier qui s'émousse à l'usage. Dans une organisation, le fournisseur d'identité est la dépendance à examiner en premier.

[^c20-bce-cartes]: [Banque de France, d'après un rapport de la BCE sur les systèmes de paiement par carte, 28 février 2025](https://www.banque-france.fr/fr/communiques-de-presse/selon-un-rapport-de-la-bce-la-plupart-des-pays-de-lue-sappuient-sur-les-systemes-de-paiement-par).
[^c20-cbr-cartes]: [Banque de Russie, communiqué sur Visa et Mastercard, mars 2022](https://www.cbr.ru/eng/press/event/?id=12748).
[^c20-numerama-euro]: [Numerama, sur l'accord relatif à l'euro numérique, décembre 2026](https://www.numerama.com/tech/2397063-lue-officialise-leuro-numerique-gratuit-utilisable-hors-ligne-et-plafonne-a-3-000-euros.html).

---
