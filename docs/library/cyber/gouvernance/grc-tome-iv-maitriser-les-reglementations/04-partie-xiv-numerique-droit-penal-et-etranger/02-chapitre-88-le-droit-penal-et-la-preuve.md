---
title: Chapitre 88 — Le droit pénal et la preuve
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIV — Numérique, droit pénal et étranger
  - index.md
---

Un technicien talentueux remarque une faille chez un concurrent. Il « vérifie juste », télécharge trois fiches pour prouver ce qu'il avance, et prévient poliment. Il pensait rendre service. Il vient de commettre au moins une infraction.

## 88.1 Les infractions à connaître

Le code pénal protège les **systèmes de traitement automatisé de données**. Peu importe que le système soit mal protégé, que l'on n'ait rien cassé ou que l'intention soit bonne.

| Acte | Article |
|---|---|
| Entrer ou rester sans droit dans un système | 323-1 |
| Entraver ou fausser son fonctionnement | 323-2 |
| Introduire, extraire, copier, transmettre, supprimer ou modifier des données sans droit | 323-3 |
| Détenir ou fournir sans motif légitime un outil conçu pour cela | 323-3-1 |
| Usurper une identité | 226-4-1 |
| Collecter des données personnelles de façon frauduleuse ou déloyale | 226-18 |
| Escroquer, extorquer, faire chanter | 313-1, 312-1, 312-10 |

Les peines ont été relevées en 2023. Elles sont aggravées quand le système traite des données personnelles pour l'État, ou quand l'acte met des vies en danger[^c88-cp].

L'entreprise peut elle aussi être poursuivie, pour ce qu'un dirigeant a fait en son nom. « Aller voir » chez un attaquant ou chez un concurrent n'est pas une option de réponse aux incidents.

## 88.2 Tester légalement

Un test d'intrusion n'est licite que par l'**autorisation** de celui qui a le droit de la donner. Elle se donne par écrit, avant, et elle précise les cibles, les dates, les méthodes exclues, les contacts et le sort des données trouvées. Si le système est hébergé chez un tiers, on vérifie ses conditions. Le client ne peut pas autoriser l'attaque d'une machine qui ne lui appartient pas.

Celui qui découvre une faille par hasard s'arrête au premier constat. Il ne télécharge pas « pour prouver ». Une loi de 2016 permet de signaler à l'ANSSI, de bonne foi et sans publicité ; l'agence protège l'identité de la personne. Ce n'est pas une immunité pour fouiller. Côté entreprise, une **politique de divulgation** publiée explique ce que l'on accepte et comment écrire. Elle transforme une inconnue inquiétante en courriel utile.

## 88.3 Porter plainte, et vite

Une victime assurée contre les cyberattaques doit déposer plainte dans les **72 heures** après avoir eu connaissance de l'atteinte, faute de quoi l'assurance peut ne pas indemniser. L'obligation vise les professionnels et figure à l'article L. 12-10-1 du code des assurances[^c88-lopmi]. Une pré-plainte en ligne ne suffit pas.

![La tour du tribunal de Paris vue depuis le parc des Batignolles](../../../../assets/grc-tome-iv-maitriser-les-reglementations-tribunal-de-paris.webp)

*Le tribunal de Paris. Son parquet compte une section spécialisée dans la cybercriminalité. Photo : Coppertarzan, CC0, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tribunal_de_Paris_seen_from_Batignolles_park.jpg).*

Au-delà de l'assurance, la plainte sert l'enquête, l'aide à démontrer la bonne foi et protège en cas de dommage à des tiers. On la prépare à froid : qui a le pouvoir de représenter la société, où trouver l'extrait d'immatriculation, quel service contacter.

La loi du 23 décembre 2026 a par ailleurs réglé une vieille dispute d'assurance. Quand l'assureur refuse de payer en invoquant une « guerre étrangère », c'est désormais à lui de prouver que la cyberattaque en relève, si le contrat ne couvre pas ce risque[^c88-guerre].

## 88.4 Une preuve solide

Une preuve numérique se copie et se modifie facilement. Sa force tient donc à sa **traçabilité**. Cinq gestes la construisent.

1. **Figer** : ne pas éteindre ni réinstaller avant d'avoir décidé. La mémoire d'une machine s'efface à l'arrêt.
2. **Copier** sans modifier l'original, avec un outil adapté.
3. **Calculer une empreinte** de la copie. Le moindre changement la rendrait différente.
4. **Noter** qui, quand, quoi, comment, à chaque passage de main.
5. **Conserver** dans un endroit fermé, avec un accès limité.

Une capture d'écran prise à la hâte vaut mieux que rien. Un **constat** par commissaire de justice vaut beaucoup plus, notamment pour une page web qui peut disparaître. Le cours de criminalistique numérique de la bibliothèque détaille la partie technique.

## 88.5 Enquêter sans se mettre en faute

L'enquête interne respecte les mêmes règles que les autres traitements. On ne fouille pas une boîte personnelle, on ne piège pas un salarié, on ne publie pas l'adresse d'un suspect. Une adresse de connexion ne désigne pas une personne. Elle désigne un point d'accès. Accuser sur cette seule base est une erreur, et parfois une diffamation.

Le chapitre 73 traite de la surveillance au travail. En cas de doute sérieux visant une personne, on appelle un avocat **avant** d'extraire les données, pas après.

## 88.6 Payer une rançon ?

Aucune règle générale n'interdit en France à une entreprise privée de payer. Les autorités le déconseillent fortement : rien ne garantit la restitution, et l'argent finance l'attaque suivante. Il existe une limite très concrète. Payer un groupe visé par des **sanctions internationales** peut constituer une infraction. La décision appartient à la direction, avec un avocat, l'assureur et les enquêteurs. Jamais à l'équipe technique, à deux heures du matin, avec une carte bancaire.

[^c88-cp]: Code pénal, [articles 323-1 à 323-8](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006149839/), version modifiée par la loi n° 2023-22 du 24 janvier 2023.
[^c88-lopmi]: Direction générale du Trésor, [FAQ sur l'obligation de dépôt de plainte en cas de cyberattaque](https://www.tresor.economie.gouv.fr/Institutionnel/Niveau2/Pages/39db1de3-1230-46a0-8e1b-d38a739e0885/files/9065d98f-099e-4eb4-9ba5-23b68cd50feb).
[^c88-guerre]: Loi n° 2026-1234 du 23 décembre 2026, article 65, modifiant l'article L. 121-8 du code des assurances ([Journal officiel du 24 décembre 2026](https://blog.landot-avocats.net/wp-content/uploads/2026/12/joe_20261224_0300_0004.pdf)).
