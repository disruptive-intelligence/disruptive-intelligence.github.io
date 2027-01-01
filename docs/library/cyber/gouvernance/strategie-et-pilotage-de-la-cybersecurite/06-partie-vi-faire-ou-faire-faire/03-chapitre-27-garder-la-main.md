---
title: Chapitre 27 — Garder la main
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VI — Faire ou faire faire
  - index.md
---

## 27.1 « Le prestataire m'a confirmé qu'il était prêt »

En avril 2018, la banque britannique TSB déplace les comptes de 5,2 millions de clients vers une nouvelle plateforme informatique, construite par une société sœur, SABIS. Le basculement tourne au désastre : banque en ligne, téléphone et agences sont perturbés pendant des semaines. Les autorités infligeront à la banque 48,65 millions de livres d'amende.

En 2023, le régulateur sanctionne aussi le directeur informatique à titre personnel : 81 620 livres. Sa décision, publique, mérite d'être lue par tout responsable[^c27-pra]. Avant le basculement, il avait certifié au conseil d'administration que le prestataire était prêt. Il s'appuyait sur une lettre du prestataire. Or cette lettre exprimait en partie de « bonnes intentions » et des attentes : ses propres sous-traitants y signalaient des tests non terminés. Il n'avait pas demandé de confirmation à jour. Le document n'avait pas été joint au dossier du conseil. Et des difficultés rencontrées lors d'étapes précédentes auraient dû conduire à réévaluer le prestataire.

La phrase qui lui est reprochée se termine ainsi : « je suis convaincu que l'on peut se fier à cette confirmation ».

## 27.2 La différence entre une promesse et un fait

| Ce que l'on reçoit | Nature | Ce que l'on demande |
|---|---|---|
| « Nous serons prêts » | Intention | La liste de ce qui reste à faire aujourd'hui |
| « Nos sauvegardes sont testées » | Affirmation | Le compte rendu du dernier test, avec la durée |
| « Nous sommes certifiés ISO 27001 » | Fait, d'un certain périmètre | Le certificat et la déclaration d'applicabilité |
| « Nos sous-traitants respectent le contrat » | Présomption | Comment vous le vérifiez, et le dernier écart trouvé |
| « Aucun incident à signaler » | Absence d'information | Combien d'alertes examinées, et la plus sérieuse |

Le « dernier écart trouvé » est la demande la plus éclairante. Un prestataire qui contrôle vraiment ses sous-traitants a des écarts à montrer.

## 27.3 Le service banal qui ouvre la porte

On surveille les prestataires de sécurité et l'on oublie les autres. En juillet 2025, le fabricant américain Clorox a attaqué en justice la société Cognizant, chargée de son assistance téléphonique. Selon la plainte, un attaquant a simplement appelé en se faisant passer pour un salarié, et obtenu de nouveaux mots de passe et la réinitialisation de sa double authentification, sans vérification d'identité. Clorox réclame environ 380 millions de dollars. Cognizant conteste, et répond que son contrat se limitait à l'assistance et ne portait pas sur la cybersécurité[^c27-clorox]. Nous n'avons pas trouvé de décision publiée au 1er janvier 2027.

Quel que soit le jugement, l'affaire pose une question à toute organisation : qui, chez nos prestataires, peut rendre un accès, et comment vérifie-t-il à qui il parle ? Sofia Renard a fait le test, avec l'accord de la direction et du prestataire. Deux appels sur cinq ont abouti. La règle a changé la semaine suivante : rappel sur le numéro connu de l'annuaire, et accord du responsable pour tout compte d'administration.

![Centre d'appels de la police britannique en 1970](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-27-centre-appels.webp)

*Un centre d'appels de la police britannique en 1970. Celui qui répond doit savoir à qui il parle. Crédit : West Midlands Police, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Police_contact_centre_1970.jpg), CC BY-SA 2.0.*

## 27.4 Le rythme d'un suivi sérieux

Chaque semaine, un point opérationnel sur les alertes ouvertes. Chaque mois, les délais tenus et manqués. Chaque trimestre, une épreuve : on simule une attaque discrète et l'on regarde quand le téléphone sonne. Chaque année, une revue du contrat, avec la question de savoir si l'on choisirait encore ce prestataire.

[^c27-pra]: Prudential Regulation Authority, [Final Notice, Mr Carlos Abarca](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-former-tsb-bank-plc-cio.pdf), avril 2023, et [communiqué](https://www.bankofengland.co.uk/news/2023/april/pra-fines-former-cio-of-tsb-bank-plc-for-breach-of-pra-senior-manager-conduct-rules). Amende réduite de 30 % à la suite d'un accord.
[^c27-clorox]: The Register, [$380M lawsuit claims intruder got Clorox's passwords from Cognizant simply by asking](https://www.theregister.com/2025/07/23/lawsuit_clorox_vs_cognizant/), 23 juillet 2025. Ce sont les affirmations d'une partie à un procès.

---
