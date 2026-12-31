---
title: Chapitre 1 — De l'idée au serveur
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie I — Comprendre la chaîne
  - index.md
---

## 1.1 Un trajet en sept étapes

Une modification de logiciel passe par des lieux différents, tenus par des outils différents. Suivons une correction d'une ligne chez Cadence.

```mermaid
flowchart LR
    A["Poste du<br/>développeur"] --> B["Dépôt<br/>de code"]
    B --> C["Intégration<br/>construire, tester"]
    R["Registres publics<br/>dépendances"] --> C
    O["Modules d'automatisation<br/>de tiers"] --> C
    C --> D["Registre<br/>paquets, images"]
    D --> E["Déploiement"]
    E --> F["Production"]
    F --> G["Clients"]
```


Le développeur écrit sur son **poste**, avec un éditeur, des extensions et, de plus en plus, un assistant qui propose et exécute du code. Il envoie sa modification au **dépôt**, où un collègue la relit. Un système d'**intégration continue** récupère le code, télécharge les dépendances, construit le logiciel et lance les tests. Le résultat, appelé **artefact**, est rangé dans un **registre**. Un mécanisme de **déploiement** l'installe en **production**. Et si Cadence publie une bibliothèque, d'autres entreprises la téléchargent à leur tour, et le trajet recommence chez elles.

L'abréviation CI/CD désigne les étapes centrales : intégration continue (*continuous integration*) et livraison ou déploiement continus (*continuous delivery*, *continuous deployment*).

## 1.2 Une machine qui obéit

La machine d'intégration, nommée *runner* chez GitHub et GitLab, mérite une attention particulière. Elle exécute sans discuter ce que des fichiers lui disent d'exécuter. Elle télécharge des centaines de programmes écrits par des inconnus. Et elle détient, au même moment, les clés pour publier et pour déployer.

Dans aucun autre endroit de l'entreprise on n'accepterait de lancer du code inconnu à côté du trousseau. Ici, c'est le fonctionnement normal, et presque personne ne l'a décidé : cela s'est construit une commodité après l'autre.

## 1.3 Ce que cherche l'attaquant

Une chaîne logicielle intéresse un attaquant pour deux raisons, qu'il faut distinguer.

La première est l'**effet de levier**. En compromettant un fournisseur, il atteint tous ses clients d'un coup, par une mise à jour qu'ils attendent. La seconde est la **récolte de secrets**. Une machine de construction ou un poste de développeur contient des clés d'accès au cloud, des jetons de publication, des clés SSH. Dans les campagnes récentes, la seconde alimente la première : les secrets volés chez l'un servent à piéger les paquets du suivant.

## 1.4 Les mots à connaître

| Terme | Sens |
|---|---|
| **Dépendance directe** | Bibliothèque que l'on a choisie |
| **Dépendance transitive** | Bibliothèque demandée par une autre, sans que l'on s'en aperçoive |
| **Paquet** | Unité de distribution d'une bibliothèque |
| **Registre** | Magasin de paquets ou d'images : npm, PyPI, Maven Central, Docker Hub |
| **Workflow, pipeline** | Fichier qui décrit les étapes automatiques |
| **Artefact** | Résultat d'une construction : paquet, image, exécutable |
| **Provenance** | Déclaration vérifiable de la façon dont un artefact a été produit |

---
