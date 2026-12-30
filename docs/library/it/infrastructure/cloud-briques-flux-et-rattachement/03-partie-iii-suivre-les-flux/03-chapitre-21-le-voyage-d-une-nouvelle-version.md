---
title: Chapitre 21 — Le voyage d'une nouvelle version
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie III — Suivre les flux
  - index.md
---

## 21.1 Du poste au service

Une développeuse corrige une faute dans le portail. Elle envoie sa modification dans le dépôt de code. Un *pipeline* démarre : il construit une image, lance les tests, recherche les composants vulnérables, puis dépose l'image dans un registre privé. Après une approbation, il demande au fournisseur de remplacer peu à peu les anciens exemplaires.

```mermaid
flowchart TB
  D["Développeuse"] --> G["Dépôt de code"]
  G --> P["Pipeline<br/>construire, tester, analyser"]
  P --> R["Registre d'images privé"]
  P -->|jeton court, sans clé stockée| API["API du fournisseur"]
  API --> S["Service en production"]
  R --> S
  S --> O["Métriques : retour arrière<br/>si les erreurs augmentent"]
```


## 21.2 La machine la plus puissante de l'entreprise

Le pipeline peut modifier la production sans personne devant l'écran. Il mérite donc la même attention qu'un administrateur. Longtemps, on lui a confié une clé permanente, rangée dans l'outil de développement. Ces clés ont fui par milliers.

La méthode actuelle s'appelle la **fédération d'identité**. L'outil de développement présente un jeton signé qui dit : « je suis le pipeline de tel dépôt, sur telle branche ». Le fournisseur vérifie la signature et remet un accès de quelques minutes. Il n'y a plus rien à voler durablement.

La condition doit être *précise*. Si l'on accepte n'importe quel dépôt de la plateforme de code, alors n'importe qui dans le monde peut demander un accès. Cette erreur a été trouvée chez de vraies entreprises.

## 21.3 Trois façons de remplacer sans couper

Le **remplacement progressif** retire un exemplaire ancien, en ajoute un nouveau, et recommence. Il ne coûte rien, mais les deux versions cohabitent pendant quelques minutes et doivent se comprendre.

Le **bleu-vert** construit un second environnement complet, le teste, puis bascule tout le trafic d'un coup. Le retour arrière est immédiat. On paie les deux environnements pendant l'opération.

Le **canari** envoie d'abord 1 % des visiteurs vers la nouvelle version, observe les erreurs, puis augmente. C'est la méthode la plus prudente, à condition d'avoir assez de visiteurs et de bonnes mesures.

Dans les trois cas, la base de données est le point difficile. Une colonne supprimée ne revient pas. On procède donc en deux livraisons : on ajoute d'abord ce qui est nouveau sans rien retirer, et l'on supprime l'ancien quelques semaines plus tard.

## 21.4 Séparer celui qui propose et celui qui approuve

Le pipeline exécute ce que contient le dépôt. Qui peut écrire dans la branche principale peut donc agir en production. On impose une relecture par une autre personne, on protège aussi les *fichiers du pipeline*, et l'on réserve à une identité distincte le déploiement en production.

HELIOMED avait très bien protégé son application, mais laissé la définition du pipeline modifiable par tous. Une ligne ajoutée à ce fichier aurait suffi à afficher les secrets de production dans un journal d'exécution. Personne n'y avait pensé, puisque « ce n'est que de la configuration ».

## 21.5 Savoir ce qui tourne

Une question simple embarrasse beaucoup d'équipes : *quelle version est en production à cet instant, et qui l'a mise ?* Une bonne chaîne y répond en une minute. Chaque image porte l'identifiant de la modification d'origine, une signature prouve qu'elle vient du pipeline, et la plateforme refuse les autres. Le jour où une bibliothèque se révèle piégée, on sait aussitôt quels services la contiennent.
