---
title: Chapitre 14 — Stockage, sauvegardes et résilience technique
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie III — Données, stockage, messagerie et transferts
  - index.md
---

*Le stockage est à la fois une surface d'attaque et le dernier rempart en cas de compromission — les ransomwares ciblent les sauvegardes en priorité.*

## 14.1 Technologies de stockage

**DAS** (Direct Attached Storage — disques locaux, le plus simple). **NAS** (Network Attached Storage — partage de fichiers en réseau via SMB/NFS, accessible depuis le LAN → attaquable depuis le LAN). **SAN** (Storage Area Network — stockage bloc haute performance via Fibre Channel ou iSCSI, normalement isolé du réseau utilisateur — sauf erreur de configuration). **Stockage objet** (S3, Azure Blob, GCS — accès via API REST, scalabilité illimitée, risque de buckets publics).

**RAID** : RAID 1 (mirroring — 2 disques identiques, survit à 1 panne), RAID 5 (parité distribuée — survit à 1 panne, capacité N-1), RAID 10 (mirroring + striping — survit à 1 panne par paire, performance + résilience). Point fondamental : **RAID ≠ sauvegarde**. RAID protège contre la panne matérielle d'un disque. Il ne protège PAS contre le ransomware (qui chiffre les données sur tous les disques du RAID simultanément), la suppression accidentelle, la corruption logique, ou l'exfiltration.

## 14.2 Sauvegardes

**Snapshots vs vraies sauvegardes** : un snapshot est une copie à un instant T dans le même système de stockage — si le stockage est chiffré par un ransomware, les snapshots le sont aussi. Une vraie sauvegarde est une copie sur un système séparé, idéalement hors ligne ou immuable.

La règle **3-2-1** : 3 copies des données, sur 2 supports différents, dont 1 hors site (cloud, bande, datacenter distant). Les **sauvegardes immuables** (WORM — Write Once Read Many) sont le contrôle anti-ransomware le plus critique : même avec un accès admin, l'attaquant ne peut pas modifier ou supprimer les sauvegardes immuables pendant la période de rétention configurée. Le **chiffrement des sauvegardes** est impératif : les sauvegardes contiennent TOUTES les données de l'organisation — si elles ne sont pas chiffrées et qu'un attaquant y accède, c'est une fuite complète.

## 14.3 Erreurs classiques

La sauvegarde sur un **NAS joint au domaine AD** est l'erreur la plus courante et la plus dévastatrice : le ransomware qui compromet le domaine chiffre aussi les sauvegardes. Le **même compte admin partout** (l'admin du domaine est admin du NAS de sauvegarde → pas d'isolation de la chaîne de sauvegarde). **Pas de test de restauration** (le jour J, on découvre que les sauvegardes sont corrompues, incomplètes, ou que la procédure de restauration prend 5 jours au lieu de 48h). Une **rétention incohérente** (30 jours de rétention mais le ransomware était dormant depuis 45 jours → les sauvegardes « propres » n'existent plus). Et **pas de segmentation du stockage** (le réseau de sauvegarde est accessible depuis le réseau utilisateur).

## La restauration se mesure avec une montre

Une sauvegarde réussie affiche une coche verte. Elle ne dit pas combien de temps il faudra pour repartir. Prenons 20 To à restaurer par un lien qui transporte réellement 250 Mo par seconde. Le calcul donne environ 22 heures, uniquement pour la copie. Il faut ajouter la préparation des serveurs, la remise en route de l'annuaire, la vérification des données et les imprévus.

Si la direction pensait redémarrer en quatre heures, la découverte doit avoir lieu maintenant, autour d'une table. On choisit alors ce qui revient d'abord, on accélère certaines sauvegardes, ou l'on change la promesse. Ces deux mesures portent un nom : le **RTO** est le temps d'arrêt acceptable, le **RPO** est la quantité de données que l'on accepte de perdre. Tant qu'elles n'ont pas été comparées à un essai réel, ce sont des souhaits.

![Pile de cartouches de sauvegarde LTO dans leurs boîtiers en plastique](../../../../assets/infrastructure-it-cartouches-lto.webp)

*Une bande rangée sur une étagère ne peut pas être chiffrée à distance. Photo : [Hannes Grobe](https://commons.wikimedia.org/w/index.php?curid=22033197), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

## Restaurer dans un endroit propre

Après une attaque, remettre les machines sauvegardées sur le même réseau peut remettre l'attaquant en place. Il a pu entrer trois semaines plus tôt, et son accès se trouve alors dans la sauvegarde. On prépare donc un environnement séparé, où l'on restaure, examine, corrige et change les secrets avant de rouvrir.

La difficulté est de choisir la date. Trop récente, elle contient l'intrus ; trop ancienne, elle fait perdre du travail. C'est l'enquête qui donne la réponse, et c'est pourquoi l'équipe de restauration et l'équipe d'enquête doivent se parler dès le premier jour. On peut aussi reconstruire les systèmes à neuf et ne reprendre que les données, ce qui est plus long mais plus sûr pour les serveurs les plus sensibles.

## Qui peut supprimer la dernière copie ?

Cette question vaut plus que beaucoup d'audits. Si la réponse est « un administrateur du domaine », alors l'attaquant qui prend le domaine peut le faire aussi. L'immuabilité répond en partie, à condition que son réglage ne puisse pas être raccourci par la même personne, et que l'horloge du système ne puisse pas être avancée pour faire expirer la protection.

L'interface qui gère les sauvegardes mérite la même attention que le contrôleur de domaine. Elle utilise ses propres comptes, hors du domaine, avec une double authentification. Elle possède des accès à presque tous les serveurs, ce qui en fait aussi un excellent moyen de voler des données : au lieu de fouiller cent machines, l'attaquant n'a qu'à restaurer ce qui l'intéresse.

> **🔧 BACKBONE — Épisode 5**
>
> Lucas inspecte les sauvegardes de CargoPlex : NAS Synology joint au domaine AD, accessible en SMB depuis le réseau utilisateur, non chiffré, pas de snapshot immuable, et des tests de restauration jamais réalisés. Le NAS utilise le même compte admin que le domaine. Lucas réalise un test de restauration de l'ERP → échec partiel : les logs de transaction des 3 derniers jours sont absents. En cas de ransomware, les sauvegardes seraient chiffrées en même temps que le reste du SI, et même sans ransomware, la restauration est incomplète.

---
