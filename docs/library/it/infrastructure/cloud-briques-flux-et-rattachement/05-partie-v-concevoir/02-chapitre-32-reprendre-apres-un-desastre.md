---
title: Chapitre 32 — Reprendre après un désastre
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie V — Concevoir
  - index.md
---

## 32.1 Deux chiffres à obtenir du métier

Combien de temps le service peut-il rester arrêté ? C'est l'objectif de délai de reprise, ou **RTO**. Combien de données peut-on perdre, exprimé en temps ? C'est l'objectif de perte, ou **RPO**.

Ces chiffres appartiennent au métier et non à l'informatique. Une direction répond spontanément « zéro et zéro ». On lui présente alors le prix de quatre niveaux, et la conversation devient sérieuse.

## 32.2 Quatre stratégies

**Sauvegarde et restauration.** On ne garde que des copies. En cas de désastre, on recrée tout. Reprise en heures ou en jours, coût minime.

**Veilleuse.** La base est répliquée en permanence, le reste est décrit par du code et éteint. Reprise en dizaines de minutes ou en heures.

**Secours tiède.** Une version réduite fonctionne déjà ailleurs, et l'on augmente sa taille. Reprise en minutes.

**Actif des deux côtés.** Reprise presque immédiate, coût double ou davantage, et complexité redoutable pour les données.

## 32.3 Le piège de la capacité

Le jour où une région entière tombe, des milliers de clients ont la même idée au même moment : créer des machines dans la région voisine. Il peut ne plus y en avoir. Si le service est vital, on *réserve* la capacité à l'avance ou l'on garde un secours déjà allumé.

## 32.4 L'exercice

Un plan jamais essayé est une fiction. Une fois par an, on reconstruit une application dans un compte vide, à partir du code et des sauvegardes, sans aide de ceux qui l'ont écrite. On chronomètre. HELIOMED annonçait quatre heures. Le premier exercice a duré trois jours, à cause d'une clé de chiffrement oubliée et d'un nom de domaine que seule une personne savait modifier. Le quatrième a duré cinq heures.

## 32.5 Fixer les objectifs par service

Une seule réponse pour toute l'entreprise n'a pas de sens. HELIOMED a classé ses services avec les métiers.

| Service | Arrêt acceptable | Perte acceptable | Stratégie |
|---|---|---|---|
| Pilotage de l'usine | 15 minutes | Aucune | Local, redondant sur place |
| Portail client | 4 heures | 15 minutes | Veilleuse dans une autre région |
| Réclamations | 1 jour | 1 heure | Sauvegarde et restauration |
| Intranet | 3 jours | 1 jour | Sauvegarde et restauration |
| Archives de projets | 2 semaines | 1 jour | Stockage froid verrouillé |

La discussion a produit une surprise. Tout le monde plaçait la messagerie en tête. Les ateliers ont répondu qu'ils pouvaient travailler deux jours sans elle, mais pas une heure sans la liste des lots. On avait dimensionné le secours à l'envers.

## 32.6 Revenir à la normale

Les plans décrivent le départ vers le secours, et très rarement le *retour*. Pendant trois jours, le site de secours a reçu de nouvelles données. Il faut les ramener, vérifier que rien ne manque, puis basculer dans l'autre sens. Cette opération est souvent plus délicate que la première, parce que la pression est retombée et que l'on se croit sorti d'affaire.

## 32.7 Un désastre malveillant n'est pas une panne

Après un incendie, on sait que la dernière copie est bonne. Après une intrusion, on ne le sait pas. L'attaquant était peut-être présent depuis deux mois, et la restauration le ramènerait avec les données.

On reconstruit donc les systèmes à partir du code et d'images saines, on ne restaure que les *données*, on les examine, et l'on change tous les secrets avant de rouvrir. Cette reprise est beaucoup plus longue. Le plan doit prévoir les deux scénarios, avec deux durées différentes.
