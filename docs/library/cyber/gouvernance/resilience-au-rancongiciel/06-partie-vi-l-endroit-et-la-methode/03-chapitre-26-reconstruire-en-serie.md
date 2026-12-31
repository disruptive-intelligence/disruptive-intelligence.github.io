---
title: Chapitre 26 — Reconstruire en série
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie VI — L'endroit et la méthode
  - index.md
---

Réinstaller un serveur est un travail d'artisan. En réinstaller trois cents en est un d'usine. La différence entre les deux ne tient pas au nombre de personnes.

## 26.1 L'image de référence

On prépare une image par famille de système : à jour, durcie, avec l'agent de détection et les réglages de journalisation. Chaque machine neuve en part. L'image est fabriquée à partir du support officiel, dont on a vérifié l'empreinte, et elle est conservée dans le kit débranché. Une image restée modifiable sur un partage de l'ancien réseau n'est plus une source sûre.

## 26.2 Décrire au lieu de cliquer

Lorsque la configuration est écrite dans des fichiers, avec Ansible, Terraform ou des scripts PowerShell, la reconstruction devient une relecture. On relance la description sur une machine vide, et le serveur revient tel qu'il devait être. C'est l'investissement qui réduit le plus la durée calculée au chapitre 7, puisqu'il s'attaque au temps passé sur chaque machine.

On ne convertit pas tout. On commence par le palier vital, une application à la fois, en profitant de chaque changement prévu. Et l'on conserve une copie du dépôt de code **hors ligne**, avec les outils pour l'exécuter. Un dépôt hébergé sur la plateforme qui a disparu rejoint la liste des boucles du chapitre 6.

## 26.3 Les postes de travail

Quelques centaines de postes à réinstaller forment souvent le chantier le plus voyant. On organise une chaîne : réception du poste, étiquette, réinstallation par le réseau ou par clé, contrôle, remise à son utilisateur avec un nouveau mot de passe. Vingt postes par heure sont accessibles avec cinq personnes et des tables. On commence par ceux des métiers vitaux, pas par ceux de la direction.

## 26.4 Ce que l'on ne reconstruit pas

Chaque système qui ne revient pas est un gain. On tient la liste de ce que personne n'a réclamé au bout d'un mois et l'on propose sa suppression définitive. Quant aux applications trop anciennes pour être réinstallées proprement, on les remet en service isolées, pour une durée écrite, avec un responsable qui l'a signée.

---
