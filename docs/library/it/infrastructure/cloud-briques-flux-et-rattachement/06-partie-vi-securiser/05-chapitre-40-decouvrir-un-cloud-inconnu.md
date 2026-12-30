---
title: Chapitre 40 — Découvrir un cloud inconnu
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VI — Sécuriser
  - index.md
---

## 40.1 Une situation courante

Vous rejoignez un projet, vous auditez une filiale, un prestataire s'en va. On vous remet un accès en lecture et l'on vous demande votre avis. Par où commencer ?

## 40.2 Une demi-journée méthodique

1. **La hiérarchie.** Combien de comptes ? Qui paie ? Y en a-t-il hors de l'organisation ?
2. **La facture.** Les vingt lignes les plus chères décrivent le système plus honnêtement que n'importe quel document.
3. **Les identités.** Qui est administrateur ? Combien de clés permanentes, et de quel âge ?
4. **L'exposition.** Quelles adresses publiques, quels ports, quels stockages publics ?
5. **Les journaux.** Existent-ils, partout, et depuis quand ?
6. **Les données.** Quelles bases, quels stockages, quelle sensibilité ?
7. **Les sauvegardes.** Où, verrouillées ou non, restaurées pour la dernière fois à quelle date ?
8. **Le code.** Quelle part de l'infrastructure est décrite ? Qui possède le dépôt ?

On remet ensuite *une page* : ce que fait le système, les trois risques les plus graves, les trois questions sans réponse. Cette page est plus utile qu'un export de deux cents recommandations.

## 40.3 Les questions qui ouvrent les conversations

Les outils montrent ce qui existe. Seules les personnes savent *pourquoi*. Quelques questions, posées sans jugement, apportent davantage qu'une journée d'inventaire :

- Qu'est-ce que vous n'osez pas toucher ?
- Quel est le dernier incident, et qu'avez-vous changé ensuite ?
- Si cette personne est absente deux semaines, qu'est-ce qui s'arrête ?
- Quelle dépense ne savez-vous pas expliquer ?
- Qu'aimeriez-vous supprimer ?

La première désigne presque toujours la zone la plus fragile. La dernière donne un allié et un premier résultat rapide.

## 40.4 Un exemple de page de synthèse

> **Environnement : filiale Atelier Martin, 3 comptes, 4 200 euros par mois**
>
> **Ce que cela fait.** Un site de commande, une base clients, une copie nocturne vers le siège.
>
> **Trois risques.** 1. La base clients possède une adresse publique, protégée par un seul mot de passe. 2. Deux clés d'accès de 2022 appartiennent à un prestataire parti. 3. Les sauvegardes se trouvent dans le même compte, sans verrou.
>
> **Trois questions sans réponse.** Qui paie le troisième compte ? À quoi sert la machine `srv-old` ? Quelqu'un a-t-il déjà restauré la base ?
>
> **Cette semaine.** Fermer l'adresse publique, désactiver les deux clés, copier la base dans un compte séparé.

Cette page tient en une minute de lecture. Une direction peut décider, une équipe peut agir. L'inventaire détaillé vient en annexe, pour ceux qui en ont besoin.

## 40.5 Ce que l'on ne fait pas

On ne corrige rien pendant la découverte, même une évidence. Un port ouvert peut être utilisé par un partenaire que personne n'a cité. On prévient, on propose, on obtient un accord. L'exception concerne un danger immédiat, avec une décision du responsable, prise en quelques minutes et notée.

On ne copie pas non plus de données « pour vérifier ». L'accès en lecture reçu pour un audit est une responsabilité, et votre propre compte apparaîtra dans le journal comme celui de n'importe qui.

> **À retenir.** La facture pour comprendre, les identités pour s'inquiéter, les journaux pour savoir.
