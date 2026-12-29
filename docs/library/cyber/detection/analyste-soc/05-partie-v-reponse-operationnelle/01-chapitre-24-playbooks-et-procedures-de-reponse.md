---
title: Chapitre 24 — Playbooks et procédures de réponse
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie V — Réponse opérationnelle
  - index.md
---

Un playbook est une procédure structurée pour un type d'incident spécifique. Ce n'est pas un script rigide — c'est un guide qui garantit la cohérence entre analystes (deux analystes face au même incident doivent prendre les mêmes actions essentielles), la complétude (aucune étape critique n'est oubliée sous la pression), et la traçabilité (chaque action est documentée dans le ticket).

Structure d'un playbook : conditions de déclenchement (quelle alerte, quelle qualification), étapes de vérification (comment confirmer le VP), actions de confinement (isolation, blocage, reset), actions d'éradication (suppression du malware, nettoyage de la persistence), communication (qui informer, à quel moment, dans quel format), critères d'escalade (quand basculer vers l'IR/CERT), et clôture (documentation, REX, mise à jour des IoC).

L'articulation playbook → SOAR : les étapes automatisables du playbook sont implémentées dans le SOAR (enrichissement automatique, blocage d'IoC, création de ticket) ; les étapes de jugement restent humaines (qualification VP/FP, décision de confinement impactant, escalade).

La forme compte presque autant que le fond. Un playbook est lu à 3 h du matin, par quelqu'un de fatigué qui n'a jamais rencontré ce cas. Il doit donc tenir sur une page :

| Bloc | Contenu |
|---|---|
| **Déclencheur** | Quelle alerte, quelle qualification |
| **Vérifier** | Trois à cinq contrôles, avec les requêtes prêtes |
| **Décider** | Critères clairs : bénin, à contenir, à escalader |
| **Contenir** | Gestes autorisés, et **qui** peut les faire la nuit |
| **Nettoyer** | Ce qu'il faut retirer, ou réinstaller |
| **Prévenir** | Qui, quand, par quel canal |
| **Clore** | Ce qui doit être écrit |

Ce qui sépare un bon playbook d'un document qui dort dans un dossier tient à quelques détails :

- contient les **liens et requêtes**, pas « vérifier les journaux » ;
- dit aussi **quand s'arrêter** ;
- est relu après chaque incident qui l'a utilisé ;
- tient compte des droits réels : une étape que personne n'a le droit d'exécuter ne sert à rien.

Le dernier point est le plus souvent oublié. « Isoler la machine » est une excellente consigne, sauf si l'analyste de nuit n'a pas ce droit et que personne ne répond au téléphone. Un playbook se vérifie donc en l'exécutant pour de faux, une fois, avec les vrais comptes.

Voici à quoi ressemble une page remplie, pour une alerte parmi les plus graves, la **suppression des clichés instantanés** :

| Bloc | Contenu |
|---|---|
| **Déclencheur** | Règle 4 de l'annexe D |
| **Vérifier** | Parent et compte. Logiciel de sauvegarde ? Autres machines, même commande ? Antivirus actif ? Connexion entrante dans l'heure ? |
| **Bénin** | Programme de sauvegarde connu, compte prévu, heure habituelle |
| **Escalader** | Tout autre cas, **sans attendre** la fin de l'analyse |
| **Contenir** | Isoler la machine. Autorisé à l'analyste, jour et nuit, sauf contrôleurs et serveurs listés |
| **Prévenir** | Astreinte, par téléphone. Puis équipe sauvegarde |
| **Clore** | Origine expliquée, ou dossier transmis à la réponse à incident |

On remarque que le cas bénin est décrit avec précision. C'est ce qui permet de clore en deux minutes la sauvegarde de 2 h du matin, et de réagir sans hésiter à tout le reste.

---
