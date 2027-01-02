---
title: Chapitre 96 — Les audits techniques et la qualification PASSI
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XV — Contrôler et auditer
  - index.md
---

Le rapport du test d'intrusion fait 140 pages. Le premier constat, critique, tient au fait que le compte « test » a pour mot de passe « test ». Le RSSI est gêné. L'auditeur, non : il le voit trois fois par mois. La vraie question est de savoir ce que l'on fera mardi.

## 96.1 Cinq portes d'entrée

| Type d'audit | Ce que l'on regarde | À choisir quand |
|---|---|---|
| **Architecture** | Les plans, les flux, les cloisonnements | Avant de construire |
| **Configuration** | Les réglages réels face à un modèle | Après l'installation, puis chaque année |
| **Code source** | Le programme lui-même | Application sensible ou développée en interne |
| **Test d'intrusion** | Ce qu'un attaquant peut obtenir | Le socle est en place |
| **Organisationnel et physique** | Les règles, les gens, les locaux | À tout moment |

Ce sont aussi les cinq activités que peut couvrir la qualification **PASSI** de l'ANSSI. Le référentiel en vigueur est la version 2.2[^c96-passi]. Un prestataire peut n'être qualifié que pour certaines. On le vérifie sur la décision.

Le scan de vulnérabilités n'apparaît pas dans la liste. C'est un outil, pas un audit. Il trouve des portes connues. Il ne comprend pas qu'un patient peut voir le dossier d'un autre en changeant un chiffre.

## 96.2 Boîte noire, grise, blanche

En **boîte noire**, l'auditeur ne sait rien. C'est réaliste, et l'on paie du temps de découverte. En **boîte grise**, il reçoit un compte ordinaire : on regarde ce qu'un client ou un salarié malveillant peut faire. En **boîte blanche**, il a les plans et le code, et il va beaucoup plus loin en moins de temps.

Pour une première fois, la boîte grise offre en général le meilleur rapport entre le prix et l'enseignement.

## 96.3 Préparer

La **convention d'audit** fixe les cibles, les exclusions, les horaires, les méthodes interdites, les contacts d'urgence, le traitement des données découvertes et la destruction à la fin. Elle est signée par quelqu'un qui a le droit d'autoriser. Si un hébergeur est concerné, on vérifie ses règles (section 88.2).

On prépare aussi ce que l'on veut **apprendre**. « Testez notre site » donne un rapport générique. « Un client peut-il voir les données d'un autre ? Un prestataire peut-il atteindre la paie ? » donne deux réponses.

Pour un système régulé, on peut avoir l'obligation de recourir à un prestataire qualifié. Ailleurs, c'est un bon critère, pas le seul. On lit un exemple de rapport, on demande qui viendra, on parle dix minutes avec cette personne.

## 96.4 Pendant

On reste joignable. On ne prévient pas l'équipe de surveillance si l'on veut mesurer sa réaction, mais on prévient son responsable. Une découverte critique se signale **immédiatement**, sans attendre le rapport. Et l'on ne corrige pas en secret pendant le test, car on fausserait le résultat et l'on casserait la relation.

## 96.5 Lire le rapport

On commence par la synthèse, puis les scénarios, puis les constats. Trois pièges guettent.

**La note hors contexte.** Une faille « critique » sur une machine isolée peut attendre. Une faille « moyenne » sur la page de connexion, non. **Le détail qui cache la cause.** Dix-sept serveurs mal réglés relèvent d'un seul problème, l'absence de modèle. **L'absence de trouvaille.** « Aucune faille critique » signifie que ces auditeurs, en huit jours, avec ces limites, n'en ont pas trouvé.

On transforme ensuite : un responsable, une date, une cause commune. On prévoit un **contre-audit** sur les points graves. Sans lui, on suppose.

## 96.6 Le programme de récompense

Un **bug bounty** rémunère des chercheurs qui signalent des failles. C'est utile quand le socle est solide et que l'on sait traiter vite les signalements. Sinon, on paie pour recevoir des problèmes que l'on connaît déjà. On commence par une adresse de contact et une règle claire, gratuites toutes les deux.

[^c96-passi]: ANSSI, [référentiels d'exigences pour la qualification](https://cyber.gouv.fr/referentiels-dexigences-pour-la-qualification) ; PASSI, [version 2.2 du 1er août 2024](https://cyber.gouv.fr/sites/default/files/document/PASSI_Referentiel-exigences_v2.2.pdf).
