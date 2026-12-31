---
title: Chapitre 20 — Sauvegarder l'annuaire pour de bon
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie V — Reconstruire l'identité
  - index.md
---

Copier la machine virtuelle d'un contrôleur de domaine chaque nuit donne un sentiment de sécurité. Cela ne remplace pas une vraie sauvegarde de l'annuaire, pour trois raisons.

## 20.1 Pourquoi l'image ne suffit pas

La copie d'un contrôleur réapparaît avec un état ancien de la base. Si d'autres contrôleurs ont continué à vivre, les échanges entre eux deviennent incohérents. Les versions modernes de Windows et d'hyperviseurs détectent ce retour en arrière, à condition que la fonction dite *Generation ID* soit présente des deux côtés.

L'image emporte aussi le système entier, donc les outils que l'attaquant y aurait laissés. Et elle dépend de l'hyperviseur : sans lui, ou avec un autre, elle ne démarre pas.

Microsoft recommande une sauvegarde par un outil qui connaît l'annuaire. L'outil intégré, Windows Server Backup, suffit.[^init20]

## 20.2 Ce que l'on copie, et où

On sauvegarde au moins deux contrôleurs par domaine, dont celui qui détient les rôles principaux, tous les jours, de deux façons. L'**état du système** contient la base, le registre, le dossier des stratégies et les services de certificats s'ils sont présents. La **sauvegarde complète** du serveur permet de repartir sur une machine nue.

```powershell
# Sur un contrôleur de domaine. E: est un disque dédié, exporté ensuite vers l'îlot.
wbadmin start systemstatebackup -backupTarget:E: -quiet

# Sauvegarde complète, avec tout ce qu'il faut pour redémarrer le serveur
wbadmin start backup -allCritical -systemState -backupTarget:E: -quiet

# Vérifier ce qui est disponible
wbadmin get versions -backupTarget:E:
```


La copie rejoint l'îlot de sauvegarde, chiffrée, dans un dépôt réservé. On n'oublie pas qu'elle contient les empreintes de tous les mots de passe. Sa disparition serait un incident grave à elle seule.

Une sauvegarde d'annuaire a une **date de péremption**. Au-delà de la durée de vie des objets supprimés, 180 jours par défaut, elle n'est plus utilisable normalement. Une vieille copie garde un intérêt documentaire, pas opérationnel.

## 20.3 Ce qui n'est pas dans la sauvegarde

Le mot de passe du **mode de restauration**, appelé DSRM, n'est écrit nulle part ailleurs que dans la mémoire de celui qui a installé le serveur, dix ans plus tôt. Sans lui, impossible de lancer la restauration. On le renouvelle, on le range dans l'enveloppe, on l'essaie.

Il faut y joindre un relevé lisible par un humain : noms et adresses des contrôleurs, rôles, sites, relations d'approbation, zones de noms, comptes de service et leurs usages. Quelques commandes l'établissent, et un fichier texte imprimé vaut de l'or le jour où rien ne démarre.

```powershell
# Relevé à imprimer et à ranger dans le classeur de reprise
$sortie = "releve-annuaire-$(Get-Date -Format yyyy-MM-dd).txt"
& {
    Get-ADForest | Format-List Name, ForestMode, RootDomain, Domains, SchemaMaster, DomainNamingMaster
    Get-ADDomain | Format-List DNSRoot, DomainMode, PDCEmulator, RIDMaster, InfrastructureMaster
    Get-ADDomainController -Filter * | Format-Table Name, IPv4Address, Site, IsGlobalCatalog, OperatingSystem -AutoSize
    Get-ADTrust -Filter * | Format-Table Name, Direction, TrustType -AutoSize
    Get-ADServiceAccount -Filter * | Format-Table Name, Enabled -AutoSize
    Get-ADReplicationSubnet -Filter * | Format-Table Name, Site -AutoSize
} | Out-File $sortie -Encoding utf8
```


## 20.4 Un contrôleur en réserve

Certaines organisations conservent un contrôleur supplémentaire dans un site qu'elles isolent, avec une réplication retardée. L'idée est séduisante : une copie presque à jour, en permanence. Elle a deux limites. Un contrôleur retardé reste un contrôleur, que l'attaquant voit dans l'annuaire. Et il réplique, avec retard, tout ce que l'attaquant a changé. Il s'ajoute à une vraie sauvegarde. Il ne la remplace pas.

[^init20]: Microsoft, [*Active Directory Forest Recovery: perform initial recovery*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-perform-initial-recovery).

---
