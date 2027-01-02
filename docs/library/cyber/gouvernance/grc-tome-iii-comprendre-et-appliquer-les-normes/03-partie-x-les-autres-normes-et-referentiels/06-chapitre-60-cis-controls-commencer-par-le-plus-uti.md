---
title: 'Chapitre 60 — CIS Controls : commencer par le plus utile'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Un dirigeant demande : « Si vous n'aviez droit qu'à dix choses, lesquelles ? » Beaucoup de référentiels refusent de répondre. Le **Center for Internet Security**, une organisation américaine à but non lucratif, a construit le sien autour de cette question.

## 60.1 Dix-huit contrôles, dans l'ordre

Les **CIS Controls** sont classés par priorité. Les premiers concernent l'inventaire du matériel, l'inventaire des logiciels, puis la protection des données. Ce n'est pas un hasard. Viennent ensuite la configuration, les comptes, les accès, les vulnérabilités, les journaux, la messagerie, les logiciels malveillants, la récupération, le réseau, la formation, les prestataires, les applications, la réponse aux incidents et les tests d'intrusion.

![Barres : 56, 130 puis 153 mesures cumulées](../../../../assets/grc-tome-iii-comprendre-et-appliquer-les-normes-grc-cis.svg)

*Chaque palier contient le précédent.*

La version actuelle, la 8.1, regroupe 153 **mesures de protection**, rattachées chacune à un type d'actif et à une fonction du CSF, dont la gouvernance depuis cette version[^c60-v81].

## 60.2 Trois groupes de mise en œuvre

L'idée la plus précieuse est celle des **groupes de mise en œuvre**, ou IG. Ils tiennent compte de la taille et de l'exposition.

| Groupe | Mesures | Pour qui |
|---|---:|---|
| **IG1** | 56 | Toute organisation. C'est l'hygiène de base |
| **IG2** | 74 de plus | Une entreprise avec une équipe informatique et plusieurs métiers |
| **IG3** | 23 de plus | Une organisation exposée à des attaquants capables et patients |

Les 56 mesures du premier groupe ont été choisies parce qu'une petite structure peut les appliquer avec des produits ordinaires. Elles suffisent à gêner une grande partie des attaques opportunistes.

## 60.3 Les utiliser sans s'y perdre

On commence par évaluer l'IG1, mesure par mesure : en place, partielle, absente. On chiffre l'effort pour les absentes. On présente un pourcentage de couverture, et l'on suit sa progression chaque trimestre. C'est ce qu'a fait Marine, passant de 40 % à 82 % en dix-huit mois.

Un pourcentage trompe quand toutes les lignes pèsent autant. Avoir 90 % de l'IG1 sans sauvegarde protégée reste une situation dangereuse. On donne donc à côté la liste des mesures manquantes que l'on juge critiques.

## 60.4 Ses limites

Les CIS Controls parlent surtout de technique. Ils disent peu de choses sur le droit, les relations avec la direction, la continuité des métiers ou le management. Ils ne se certifient pas comme ISO 27001. On les associe donc volontiers : la norme donne le système, le CIS donne l'ordre des travaux. Des tables de correspondance gratuites relient les deux.

En France, le **guide d'hygiène informatique** de l'ANSSI joue un rôle comparable, avec 42 mesures. Pour une administration ou un prestataire de l'État, il est plus naturel. Choisir l'un ou l'autre a peu d'importance. Commencer, oui.

[^c60-v81]: CIS, [Critical Security Controls Version 8.1](https://www.cisecurity.org/controls/v8-1) et [Implementation Groups](https://www.cisecurity.org/controls/implementation-groups).
