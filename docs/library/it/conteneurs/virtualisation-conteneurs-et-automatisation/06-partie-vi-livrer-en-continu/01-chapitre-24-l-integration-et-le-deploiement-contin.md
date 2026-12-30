---
title: Chapitre 24 — L'intégration et le déploiement continus
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie VI — Livrer en continu
  - index.md
---

## 24.1 Pourquoi livrer souvent

L'intuition dit qu'une mise en production est risquée, et qu'il faut donc en faire peu. L'expérience montre le contraire. Une livraison trimestrielle réunit deux cents changements ; si quelque chose casse, on cherche longtemps. Une livraison quotidienne en contient trois ; la cause est évidente, et le retour en arrière immédiat.

Encore faut-il que livrer soit facile. C'est l'objet du **CI/CD**. L'**intégration continue** vérifie automatiquement chaque modification : construction, tests, contrôles. La **livraison continue** prépare une version toujours prête à partir. Le **déploiement continu** la met en production sans intervention humaine. Beaucoup d'organisations s'arrêtent volontairement à la deuxième étape et gardent un bouton à presser.

## 24.2 Anatomie d'un pipeline

Un **pipeline** est une suite d'étapes déclenchée par un événement, le plus souvent un envoi dans Git. Il s'exécute sur une machine appelée **runner**.

```mermaid
flowchart TB
  A["Modification proposée"] --> B["Construire"]
  B --> C["Tester"]
  C --> D["Contrôler la sécurité<br/>secrets, dépendances, image"]
  D --> E["Relecture humaine"]
  E --> F["Fabriquer l'artefact<br/>une seule fois, le signer"]
  F --> G["Déployer en préproduction"]
  G --> H["Vérifier"]
  H --> I["Approuver, puis déployer<br/>en production"]
  I --> J["Surveiller<br/>et revenir en arrière si besoin"]
```


Voici le même principe écrit pour GitLab, en version réduite :

```yaml
stages: [verifier, construire, deployer]

tests:
  stage: verifier
  image: python:3.13-slim
  script:
    - pip install -r requirements.txt
    - pytest

image:
  stage: construire
  script:
    - docker build -t "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA" .
    - docker push "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA"

production:
  stage: deployer
  script:
    - ./deployer.sh "$CI_COMMIT_SHA"
  environment: production
  when: manual
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
```


Trois détails méritent l'attention. L'image porte l'identifiant exact du commit, ce qui permet de savoir ce qui tourne. Elle est fabriquée *une seule fois*, puis promue d'un environnement à l'autre ; on ne la reconstruit pas pour la production. Et `when: manual` conserve une décision humaine.

## 24.3 Que tester, et à quel moment

Le pipeline n'a de valeur que par ses vérifications. On les range de la plus rapide à la plus lente, pour échouer au plus tôt.

Les **tests unitaires** vérifient une petite partie du programme, en quelques secondes. Les **tests d'intégration** vérifient que plusieurs parties fonctionnent ensemble, avec une vraie base de données par exemple. Les **tests de bout en bout** rejouent le parcours d'un utilisateur ; ils sont précieux, lents et fragiles, si bien qu'on en garde peu.

La sécurité s'insère dans la même suite. Une recherche de secrets s'exécute d'abord. Une **analyse statique** lit le code à la recherche de défauts connus. Une **analyse des dépendances** compare les bibliothèques aux vulnérabilités publiées. Une analyse de l'image vérifie ce qu'elle contient. Enfin, une **analyse dynamique** interroge l'application en marche.

L'infrastructure se teste aussi. On contrôle la syntaxe et le style des fichiers, on produit un plan, et l'on vérifie des règles écrites, telles que « aucun stockage n'est public » ou « toute machine porte un propriétaire ». On parle de **politique sous forme de code**. La règle ne dépend plus de la vigilance d'un relecteur fatigué.

Un avertissement pour finir. Un outil qui signale quatre cents problèmes le premier jour sera ignoré dès le deuxième. On commence par bloquer peu de choses, celles qui sont graves et certaines, puis on resserre.

## 24.4 Déployer sans couper

Remplacer brutalement l'ancienne version par la nouvelle fait courir un risque à tout le monde en même temps. Des stratégies plus douces existent :

| Stratégie | Principe | Avantage | Limite |
|---|---|---|---|
| **Progressive**, *rolling* | On remplace les exemplaires un par un | Simple, économe | Deux versions coexistent |
| **Bleu-vert** | Deux environnements complets, on bascule | Retour immédiat | Double des ressources |
| **Canari** | 5 % des utilisateurs d'abord | Limite les dégâts | Demande de bonnes mesures |
| **Drapeau de fonction** | Le code est livré, mais éteint | Sépare livrer et activer | Drapeaux oubliés |

La base de données est le point délicat de toutes ces stratégies. Le programme revient en arrière en une minute ; une colonne supprimée ne revient pas. On procède donc en plusieurs livraisons : ajouter, faire cohabiter, puis supprimer plus tard.

## 24.5 Mesurer

Quatre indicateurs sont devenus une référence dans le domaine : la fréquence des déploiements, le délai entre une modification et sa mise en production, la part des déploiements qui provoquent un incident, et le temps nécessaire pour s'en remettre. Les deux premiers mesurent la vitesse, les deux autres la stabilité. Lus ensemble, ils empêchent de sacrifier l'une à l'autre. Employés pour comparer des personnes, ils perdent tout intérêt, puisque chacun apprend à les embellir.
