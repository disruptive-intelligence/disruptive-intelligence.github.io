---
title: 'Chapitre 16 — Immuable, hors ligne : ce que les mots garantissent'
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie IV — Des sauvegardes qui survivent
  - index.md
---

Le mot « immuable » orne désormais toutes les plaquettes commerciales. Il recouvre des réalités très différentes, et la nuance décide de l'issue.

## 16.1 Trois niveaux d'immuabilité

**L'immuabilité par le logiciel.** L'application refuse de supprimer avant une date. Celui qui contrôle l'application ou la machine qui l'exécute peut la contourner, la réinstaller ou effacer les disques.

**L'immuabilité par le système.** Le fichier porte un attribut que seul l'administrateur du système peut retirer, et les identifiants de cet administrateur ne sont conservés nulle part dans l'infrastructure de sauvegarde. C'est le principe du *dépôt durci* de Veeam : un serveur Linux dont les identifiants n'ont servi qu'une fois, lors de l'installation. Même un serveur de sauvegarde entièrement compromis ne peut plus s'y connecter en administrateur.[^hard] Il reste la carte de contrôle et l'accès physique.

**L'immuabilité par un tiers.** Le stockage appartient à un fournisseur, qui applique un verrou de rétention. En mode dit *conformité*, personne ne peut le lever avant l'échéance, pas même le titulaire du compte. En mode *gouvernance*, un compte disposant du droit adéquat le peut. Le nom se ressemble, la garantie n'a rien à voir.

## 16.2 L'horloge, talon d'Achille

Un verrou fondé sur une date dépend de l'horloge qui la lit. Avancer de trois ans l'heure d'un serveur dont on est administrateur fait expirer d'un coup toutes les protections. Les produits sérieux surveillent les sauts d'horloge. On vérifie que c'est le cas du sien, et que ce serveur prend l'heure d'une source que l'attaquant ne contrôle pas.

## 16.3 Hors ligne

Une copie **hors ligne** est une copie débranchée. Aucune commande ne l'atteint, parce qu'aucun câble ne la relie. L'ANSSI considère que cette solution reste plus robuste qu'un stockage immuable en ligne, et que la bande magnétique en demeure le moyen le plus efficace. Elle admet un compromis : des copies fréquentes sur un stockage immuable, complétées par des copies hors ligne plus espacées.[^bp16]

La bande a mauvaise presse et de bonnes qualités. Elle coûte peu, se transporte, se conserve longtemps et ne craint rien une fois rangée dans une armoire. Son défaut est la lenteur de la relecture, qu'il faut intégrer au calcul du chapitre 7. Dans une structure modeste, deux ou trois disques externes utilisés à tour de rôle, dont un seul est branché à la fois, remplissent la même fonction.

Le piège s'appelle l'habitude. On laisse la bande dans le lecteur, le disque sur l'étagère reste connecté « pour gagner du temps ». Une copie hors ligne se prouve, avec un registre et une vérification de temps en temps par quelqu'un d'autre.

## 16.4 Choisir

| | Résiste à un compte volé | Résiste à un administrateur du serveur | Résiste à la carte de contrôle | Vitesse de reprise |
|---|---|---|---|---|
| Partage réseau | Non | Non | Non | Bonne |
| Immuabilité logicielle | Oui | Non | Non | Bonne |
| Dépôt durci | Oui | En partie | Non | Bonne |
| Stockage objet, mode conformité, compte séparé | Oui | Oui | Oui | Selon la liaison |
| Bande ou disque débranché | Oui | Oui | Oui | Lente |

Aucune ligne ne gagne partout. On combine une copie **rapide**, pour les petits accidents de tous les jours, et une copie **inatteignable**, pour le jour où tout le reste a disparu. L'atelier de l'annexe E permet de vérifier soi-même jusqu'où tient la troisième ligne.

## 16.5 Combien de temps garder

La durée de conservation doit dépasser le temps que l'attaquant peut passer dans le système sans être vu, sinon toutes les copies le contiennent. Quatorze jours ne suffisent pas face à quelqu'un qui attend deux mois. Pour les données, on descend rarement sous trente jours de copies quotidiennes, complétées par des copies mensuelles sur un an. Pour les systèmes de confiance, on garde en plus une référence ancienne, prise juste après l'installation.

[^hard]: Veeam, [*Hardened Repository*](https://helpcenter.veeam.com/docs/vbr/userguide/hardened_repository.html), documentation de la version 13.
[^bp16]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), chapitre 2 et tableau 2.

---
