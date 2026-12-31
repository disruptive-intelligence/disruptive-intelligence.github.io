---
title: Chapitre 87 — L'enquête judiciaire sur une personne
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVI — Enquêter sur une personne
  - index.md
---

Quand une infraction est en cause, l'enquête change de nature. Elle est menée par des officiers et des agents de police judiciaire, sous la direction d'un procureur ou sur délégation d'un juge d'instruction. Ce chapitre décrit la logique de leurs actes, telle que les textes et les services la rendent publique.

> **Attention à la date.** Le code de procédure pénale a été entièrement réécrit par une ordonnance du 19 novembre 2025. Un projet de loi soumis au Sénat en 2026 prévoit sa ratification et permettrait de reporter son entrée en vigueur, au plus tard au 1er septembre 2030.[^t4-pjl] Les numéros d'articles cités ici sont ceux de l'ancien code. On vérifie la version en vigueur avant de s'en servir.

## 87.1 Le cadre commande l'acte

La première question d'un enquêteur n'est pas « que chercher ? », mais « **dans quel cadre suis-je ?** ». Une enquête de flagrance suit un fait qui vient de se produire et donne des pouvoirs immédiats, pour peu de temps. Une enquête préliminaire est plus lente et exige plus souvent l'accord de la personne ou d'un juge. Une information judiciaire est confiée à un juge d'instruction, qui délègue des actes par commission rogatoire. Une recherche des causes d'une disparition possède son propre cadre, sans qu'une infraction soit nécessaire.

Un acte excellent accompli dans le mauvais cadre peut être annulé. C'est la même leçon que celle du mandat, au chapitre 2, avec des conséquences plus lourdes.

## 87.2 Les actes, dans l'ordre où ils se combinent

**Identifier.** Les fichiers viennent en premier. Le traitement d'antécédents judiciaires contient l'identité, l'adresse et les affaires des personnes mises en cause, et des victimes.[^t4-taj] Le fichier des personnes recherchées indique un motif et une **conduite à tenir** en cas de découverte.[^t4-fpr] D'autres fichiers portent sur les véhicules, les empreintes ou les comptes bancaires. Un résultat oriente, il ne conclut pas.

**Requérir.** Une réquisition oblige une banque, un opérateur, un employeur ou une administration à remettre des documents. C'est l'acte le plus fréquent et le plus productif. On le rédige avec précision : quelle donnée, quelle période, quel format. L'accès aux données de connexion est réservé aux infractions d'une certaine gravité et à des cas énumérés par la loi, dont la recherche d'une personne disparue.

**Observer.** Une surveillance physique répond à une question limitée : qui entre, à quelle heure, avec quel véhicule. Elle se fait à plusieurs, avec des relais, un point de départ choisi et un journal minuté. Elle est coûteuse, et on ne la lance pas « pour voir ».

**Entendre.** On entend d'abord ceux qui ont vu, puis ceux qui connaissent, et la personne en cause lorsque l'on a de quoi vérifier ses réponses. Les droits varient selon qu'elle est témoin, suspecte libre ou gardée à vue.

**Chercher sur place.** La perquisition sert à trouver des objets, des documents et des supports numériques. Elle se prépare : que cherche-t-on, où cela peut-il se trouver, qui sait ouvrir ce téléphone ?

**Suivre l'argent.** Depuis la loi du 24 juin 2024, le code précise que les enquêtes patrimoniales font partie des missions de la police judiciaire.[^t4-avoirs] Le chapitre 88 en donne la méthode.

## 87.3 L'enquête à charge et à décharge

Un enquêteur remplit deux colonnes. La première contient ce qui désigne la personne, la seconde ce qui l'écarte. Un magistrat lira les deux. La seconde est plus difficile à remplir, parce que personne n'a envie de détruire la piste sur laquelle il travaille depuis trois semaines. On confie donc sa relecture à un collègue. C'est la méthode des hypothèses concurrentes du chapitre 63, avec une liberté en jeu.

## 87.4 Ce que l'on peut transposer

Un enquêteur privé ne dispose ni des fichiers, ni des réquisitions, ni de la perquisition. Il peut reprendre quatre habitudes : nommer son cadre avant d'agir ; écrire la question de chaque acte ; garder un journal ; remplir les deux colonnes. Et lorsqu'il rencontre une infraction grave, il s'arrête et transmet. Un acte privé maladroit peut prévenir un suspect ou abîmer une preuve que la police aurait obtenue proprement.

## 87.5 Exercice

**Mission.** Classez ces demandes dans l'ordre logique et dites qui peut les faire : obtenir la liste des appels d'un suspect ; comparer sa version à celle d'un témoin ; vérifier son identité ; surveiller son domicile ; demander à la banque les virements d'avril ; relire les éléments à décharge.

**Corrigé.** Identité, virements d'avril, appels, surveillance si les documents laissent une question ouverte, témoin puis suspect, relecture à décharge, qui se fait en réalité **à chaque étape**. Seules la vérification d'identité à partir de documents remis, la comparaison de versions et la relecture sont accessibles à un enquêteur privé. Le piège consiste à commencer par la surveillance, l'acte le plus spectaculaire et le plus cher, quand un relevé bancaire répond en deux jours.

[^t4-pjl]: Sénat, [projet de loi ratifiant l'ordonnance n° 2025-1091 du 19 novembre 2025](https://www.senat.fr/leg/pjl25-604.html), 2026.
[^t4-taj]: CNIL, [*Traitement d'antécédents judiciaires*](https://www.cnil.fr/fr/taj-traitement-dantecedents-judiciaires).
[^t4-fpr]: CNIL, [*Fichier des personnes recherchées*](https://www.cnil.fr/fr/fpr-fichier-des-personnes-recherchees). La CNIL signale que cette page est en cours de mise à jour.
[^t4-avoirs]: Article 17 du code de procédure pénale, modifié par la loi n° 2024-582 du 24 juin 2024 ; voir le [texte adopté par le Sénat](https://www.senat.fr/leg/tas23-126.html).
