---
title: Chapitre 21 — Restaurer une forêt, pas à pas
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie V — Reconstruire l'identité
  - index.md
---

La procédure officielle de Microsoft occupe une trentaine de pages.[^init21] Ce chapitre en donne le fil, pour que l'on comprenne pourquoi chaque étape existe. Le jour venu, on suivra le texte de l'éditeur, imprimé, en cochant.

## 21.1 L'idée générale

On ne restaure pas tous les contrôleurs. On en restaure **un seul par domaine**, en partant du domaine racine. On en fait l'unique référence, on efface le souvenir de tous les autres, on change les secrets. Puis on crée des contrôleurs **neufs**, qui se remplissent à partir de lui.

```mermaid
flowchart TB
    A["Choisir une sauvegarde<br/>antérieure à l'intrusion"] --> B["Restaurer un contrôleur<br/>sur un réseau isolé"]
    B --> C["Le déclarer seule référence<br/>rôles, stratégies, noms"]
    C --> D["Effacer les autres<br/>de l'annuaire"]
    D --> E["Protéger les identifiants<br/>réserve de RID"]
    E --> F["Changer les secrets<br/>krbtgt, administrateurs, machine"]
    F --> G["Vérifier et nettoyer"]
    G --> H["Sauvegarder aussitôt"]
    H --> I["Installer des contrôleurs neufs"]
```


## 21.2 Isoler et restaurer

La première machine se restaure **débranchée** du réseau de production. Une carte virtuelle reliée à un réseau fermé convient. Si un ancien contrôleur est encore vivant quelque part et qu'ils se voient, il lui enverra tout ce que l'on cherche à éliminer.

On démarre en mode de restauration, avec le fameux mot de passe DSRM, puis on restaure l'état du système. L'option finale déclare que le dossier des stratégies de cette machine fait autorité. On ne l'utilise que sur ce premier contrôleur.

```powershell
wbadmin get versions -backupTarget:E:
wbadmin start systemstaterecovery -version:12/02/2026-01:00 -backupTarget:E: -authsysvol -quiet
```


## 21.3 Devenir la seule référence

Certains rôles n'existent qu'en un exemplaire : cinq en tout, dont l'attribution des identifiants. Le contrôleur restauré doit se les approprier de force, puisque les anciens titulaires ne répondront plus.

```powershell
Move-ADDirectoryServerOperationMasterRole -Identity DC1 -Force `
  -OperationMasterRole SchemaMaster, DomainNamingMaster, PDCEmulator, RIDMaster, InfrastructureMaster
```


On supprime ensuite de l'annuaire les objets des autres contrôleurs. La console moderne nettoie leurs traces en même temps. On retire aussi leurs enregistrements du service de noms, faute de quoi les postes perdront des minutes à chercher des serveurs disparus.

## 21.4 La réserve d'identifiants

Voici l'étape la moins intuitive. Chaque compte reçoit un numéro unique. Les contrôleurs piochent ces numéros dans une réserve, par lots. La sauvegarde date, disons, de mardi. Entre mardi et vendredi, on a créé un compte pour une nouvelle salariée, et des droits lui ont été donnés sur un dossier. Après la restauration, l'annuaire a oublié ce compte et s'apprête à redonner son numéro au prochain arrivant. Celui-ci hériterait sans le savoir des droits de la salariée.

On augmente donc la réserve de 100 000, pour sauter par-dessus tous les numéros qui ont pu servir, et l'on invalide le lot en cours. Microsoft fournit la procédure et le script.[^rid]

## 21.5 Changer les secrets

Un attaquant qui a copié la base détient toutes les empreintes. On renouvelle, dans cet ordre, le mot de passe de l'ordinateur du contrôleur, deux fois, celui du compte `krbtgt`, deux fois, puis ceux de tous les comptes d'administration.

Pourquoi **deux fois** ? Le compte `krbtgt` signe les tickets de tout le domaine, et l'annuaire accepte sa valeur actuelle et la précédente. Un seul changement laisse l'ancienne valide, donc aussi les faux tickets fabriqués avec elle. Sur un domaine en service, Microsoft recommande d'attendre au moins dix heures entre les deux, durée de vie habituelle d'un ticket, pour ne pas déconnecter tout le monde.[^krb] Pendant une restauration, sur un contrôleur isolé et sans utilisateur, cette précaution n'a plus d'objet.

Viennent ensuite les relations d'approbation, les comptes de service, les comptes de service administrés, dont la clé racine a pu être volée, et le mot de passe DSRM. Enfin, tous les utilisateurs, ce qui s'organise comme une opération à part entière : on ne fait pas changer 1 400 mots de passe par téléphone.

## 21.6 Vérifier, copier, multiplier

On contrôle la santé de l'annuaire avec les outils habituels, puis on effectue immédiatement une **sauvegarde** de cet état. Beaucoup l'oublient, et un incident au milieu de l'étape suivante les ramène trois jours en arrière.

```powershell
dcdiag /v /c /f:dcdiag.txt
repadmin /viewlist *
nltest /dclist:troisrives.lan
Get-WinEvent -LogName 'Directory Service' -MaxEvents 50 | Where-Object LevelDisplayName -ne 'Information'
```


Alors seulement, on installe des serveurs neufs et on les promeut contrôleurs. Ils se remplissent à partir de la référence. À partir du troisième, on respire.

[^init21]: Microsoft, [*Active Directory Forest Recovery Guide*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide). Les étapes de ce chapitre suivent la page *Perform initial recovery*.
[^rid]: Microsoft, [*Raise the value of available RID pools*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-raise-rid-pool) et [*Invalidate the current RID pool*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-invaildate-rid-pool).
[^krb]: Microsoft, [*Reset the krbtgt password*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password).

---
