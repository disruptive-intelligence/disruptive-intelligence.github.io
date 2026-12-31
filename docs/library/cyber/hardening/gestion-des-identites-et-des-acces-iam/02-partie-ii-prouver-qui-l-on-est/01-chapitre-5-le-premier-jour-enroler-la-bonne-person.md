---
title: 'Chapitre 5 — Le premier jour : enrôler la bonne personne'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

Toute la chaîne repose sur un instant auquel on pense peu : celui où une personne réelle est associée à un compte. Si l'on se trompe à cet instant, la meilleure authentification du monde ne fera que confirmer, chaque jour, l'identité d'un imposteur.

## 5.1 Vérifier une identité

Le NIST distingue trois étapes. La **résolution** consiste à déterminer de quelle personne on parle, sans la confondre avec un homonyme. La **validation** examine les pièces présentées : ce passeport est-il authentique et en cours de validité ? La **vérification** rattache la pièce à celui qui la présente, en comparant un visage, par exemple.

Pour un salarié classique, la rencontre physique réglait la question. L'embauche à distance l'a rouverte. Des travailleurs informatiques nord-coréens se font recruter sous de fausses identités par des entreprises occidentales, avec des complices qui hébergent les ordinateurs fournis par l'employeur. Le phénomène, documenté d'abord aux États-Unis, s'est étendu à l'Europe, et des services de onze pays ont publié en juillet 2026 un avertissement commun recommandant de renforcer la vérification d'identité.[^dprk-it] Le visage affiché pendant l'entretien vidéo peut être modifié en direct, et le vrai diplôme appartenir à quelqu'un d'autre.

Aucun contrôle isolé ne résiste à une fraude organisée. On les combine et on les répartit dans le temps : vérification de la pièce avec un service spécialisé, remise du matériel en main propre ou contre signature à l'adresse déclarée, premier échange en vidéo avec le futur responsable, puis cohérence entre la personne recrutée et celle qui travaille. Les ressources humaines tiennent ici le premier rôle. La sécurité leur apporte une procédure et une liste de signaux, pas une suspicion généralisée.

## 5.2 Remettre le premier moyen d'accès

Le mot de passe provisoire envoyé par courriel la veille, identique pour tous les arrivants, est une vieille habitude qui a ouvert bien des portes. Il existe mieux. Un **code d'accès temporaire**, valable une heure et utilisable une seule fois, permet au nouvel arrivant d'enregistrer lui-même sa méthode d'authentification définitive. Il est remis par le responsable, en personne ou en vidéo. L'utilisateur ne connaît alors jamais de mot de passe, ce qui supprime du même coup la possibilité de se le faire voler.

La remise d'une clé physique ou d'une carte suit la même logique. On enregistre à qui elle a été donnée, on en remet deux aux personnes dont l'activité ne peut pas s'interrompre, et l'on prévoit dès ce jour la procédure de perte.

## 5.3 Le cas des externes

Un prestataire n'appartient pas à l'entreprise, et pourtant il y dispose souvent de droits plus élevés qu'un salarié. Son enrôlement répond à trois règles. Un **parrain interne** est nommé, qui répond de l'accès. Une **date de fin** est obligatoire et ne dépasse pas la durée du contrat. L'identité est **individuelle** : un compte « prestataire-maintenance » utilisé par huit techniciens empêche toute enquête et survit à tous les départs.

Quand la société extérieure dispose de son propre fournisseur d'identité, il est préférable d'accepter ses utilisateurs par fédération plutôt que de leur créer un compte. Le jour où l'un d'eux quitte son employeur, son accès tombe chez vous en même temps que chez elle. On y reviendra au chapitre 16.

## 5.4 Une seule personne, plusieurs casquettes

Un médecin peut être à la fois salarié d'un hôpital, enseignant et chercheur invité. Un ancien stagiaire revient comme intérimaire, puis comme salarié. Un prestataire est aussi actionnaire. Si chaque situation crée une identité, la même personne en possède trois, que rien ne relie, et la séparation des tâches devient aveugle : personne ne verra que l'acheteur et le fournisseur sont le même individu.

L'enrôlement comporte donc une étape de **rapprochement**. Avant de créer une identité, on cherche si elle existe déjà, à partir d'éléments stables. Le nom ne suffit pas, l'adresse électronique non plus. On compare plusieurs éléments et l'on demande une vérification humaine en cas de doute. Le numéro de sécurité sociale, tentant parce qu'il est unique, est réservé par la loi à des usages précis et ne doit pas servir de clé à un annuaire d'entreprise.

L'identité obtenue porte un **identifiant interne**, attribué une fois, qui ne contient aucune information, ne change jamais et n'est jamais réattribué. Tout le reste peut changer autour de lui : le nom, le service, le statut, l'adresse.

[^dprk-it]: [Alerte conjointe du 31 juillet 2026 sur les travailleurs informatiques nord-coréens](https://www.ic3.gov/CSA/2026/260731.pdf), publiée notamment par le FBI.

---
