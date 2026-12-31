---
title: Chapitre 14 — La sauvegarde vue par l'attaquant
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie IV — Des sauvegardes qui survivent
  - index.md
---

Avant de renforcer une installation, il est utile de la regarder avec les yeux de celui qui veut la détruire. Il ne se demande pas si la copie est complète. Il cherche le chemin le plus court vers le bouton « supprimer ».

## 14.1 Un serveur qui sait tout

Pour copier des machines, un serveur de sauvegarde doit pouvoir s'y connecter. Il conserve donc des identifiants : ceux des hyperviseurs, des bases de données, parfois du domaine. C'est un coffre de mots de passe qui ne dit pas son nom.

Les attaquants l'ont compris. Dans environ 10 % des intrusions étudiées par Mandiant en 2025, ils extraient les identifiants enregistrés par Veeam, souvent à l'aide d'un script public.[^gtig14] Le logiciel n'a rien fait de mal. Il doit pouvoir relire ces secrets pour travailler, et celui qui est administrateur du serveur le peut aussi.

Le serveur de sauvegarde figure ainsi parmi les cibles à double usage : il ouvre des portes à l'aller et ferme l'issue au retour.

## 14.2 Cinq chemins vers la suppression

1. **Le compte du domaine.** Le serveur est membre du domaine, un administrateur du domaine en est donc administrateur. C'est le chemin le plus fréquent.
2. **La faille du logiciel.** Quatre vulnérabilités de Veeam Backup & Replication figurent au catalogue des failles exploitées, et toutes ont servi à des rançongiciels. Veritas Backup Exec en compte trois, dans la même situation.[^kev14] En juin 2026, une nouvelle faille critique, CVE-2026-44963, permettait à un simple utilisateur du domaine d'exécuter du code sur le serveur. Elle ne concernait que les serveurs **rattachés au domaine**.[^veeam]
3. **L'hyperviseur.** Le serveur de sauvegarde est lui-même une machine virtuelle. On efface son disque.
4. **Le stockage.** Le dépôt est un partage réseau accessible en écriture, ou une baie dont l'interface d'administration accepte le mot de passe d'usine.
5. **La matière.** La carte de contrôle du serveur permet de démarrer sur une autre image et de formater les disques.

On se protège des cinq, sinon l'attaquant prendra celui qui reste.

## 14.3 La destruction lente

Il existe une façon plus sournoise de détruire une sauvegarde : la laisser tourner. Un attaquant patient réduit la durée de conservation, exclut discrètement un serveur, ou change la clé de chiffrement et attend que les anciennes copies expirent. Le tableau de bord reste vert pendant toute l'opération.

Le centre britannique de cybersécurité tire de ce scénario une règle intéressante : conserver les sauvegardes selon une **durée fixe**, et non selon un nombre de copies. Avec un nombre, il suffit de lancer trente sauvegardes corrompues en une nuit pour chasser les trente bonnes.[^ncsc14]

[^gtig14]: Google Threat Intelligence Group, [étude citée au chapitre 1](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape).
[^kev14]: CISA, [catalogue des vulnérabilités exploitées](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), version du 30 décembre 2026. Failles de Veeam Backup & Replication : CVE-2022-26500, CVE-2022-26501, CVE-2023-27532 et CVE-2024-40711.
[^veeam]: Veeam, [*KB4696: list of security vulnerabilities*](https://www.veeam.com/kb4696).
[^ncsc14]: NCSC, [*Principles for ransomware-resistant cloud backups*](https://www.ncsc.gov.uk/guidance/principles-for-ransomware-resistant-cloud-backups), 2024.

---
