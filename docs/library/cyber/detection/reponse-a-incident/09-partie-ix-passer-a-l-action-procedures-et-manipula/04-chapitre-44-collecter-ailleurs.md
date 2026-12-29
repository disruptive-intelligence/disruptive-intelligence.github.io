---
title: Chapitre 44 — Collecter ailleurs
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

Linux, machines virtuelles, Microsoft 365, équipements

## 44.1 Linux et macOS avec UAC

UAC s'exécute sans installation, depuis un dossier décompressé[^c44-uac] :

```bash
# Triage
sudo ./uac -p ir_triage /mnt/usb

# Mémoire et collecte complète
sudo ./uac -a ./artifacts/memory_dump/avml.yaml -p full /mnt/usb
```


- Le résultat est une archive, avec un journal de collecte.
- Écrire sur un support externe, pas sur le disque à analyser.

**À regarder tout de suite, sans outil :**

```bash
date -u; uptime; who -a
ps auxf
ss -tupan
last -Faiwx | head -50
systemctl list-timers --all
ls -la /etc/cron.* /var/spool/cron 2>/dev/null
find /etc/systemd /usr/lib/systemd -name '*.service' -mtime -30
find /home /root -name authorized_keys -exec ls -la {} \;
cat /etc/ld.so.preload 2>/dev/null
# Programmes dont le fichier a été effacé mais qui tournent encore
sudo ls -l /proc/*/exe 2>/dev/null | grep deleted
```


Un programme « deleted » qui tourne encore peut être copié depuis `/proc/<numéro>/exe` tant que la machine reste allumée.

## 44.2 Machines virtuelles

| Hyperviseur | Geste |
|---|---|
| **VMware** | Instantané **avec la mémoire**, puis copie des fichiers `.vmdk`, `.vmem`, `.vmsn` |
| **Hyper-V** | `Suspend-VM` pour figer, `Checkpoint-VM`, puis `Export-VM` |
| **Cloud public** | Instantané des disques, dans un compte séparé ; groupe de sécurité de quarantaine |

- Exporter hors de l'hyperviseur : s'il est compromis, l'instantané l'est aussi.
- Vérifier la place : un instantané qui remplit le stockage arrête toutes les machines.
- L'hyperviseur est lui-même une cible. Collecter ses journaux et la liste de ses comptes.

## 44.3 Microsoft 365 et Entra ID

**Exporter d'abord, analyser ensuite** : ces journaux expirent. Le module libre *Microsoft-Extractor-Suite* rassemble les exports utiles[^c44-mes] :

```powershell
Install-Module -Name Microsoft-Extractor-Suite -Scope CurrentUser
Import-Module Microsoft-Extractor-Suite

Connect-M365
Get-UAL -UserIds compte@exemple.fr -StartDate 2026-02-01 -EndDate 2026-03-14
Get-MailboxRules -UserIds compte@exemple.fr
Get-TransportRules

# Partie Entra ID, après connexion à Microsoft Graph
Get-GraphEntraSignInLogs
Get-GraphEntraAuditLogs
Get-OAuthPermissionsGraph
```


Sans module, avec Exchange Online :

```powershell
Connect-ExchangeOnline
$id = [guid]::NewGuid().ToString()
do {
  $lot = Search-UnifiedAuditLog -StartDate 2026-02-01 -EndDate 2026-03-14 `
    -UserIds compte@exemple.fr -SessionId $id `
    -SessionCommand ReturnLargeSet -ResultSize 5000
  $lot | Export-Csv .\ual.csv -Append -NoTypeInformation -Encoding utf8
} while ($lot)
```


- La boucle est nécessaire : une requête renvoie 5 000 lignes au maximum, et une session 50 000. Au-delà, découper la période.
- `ReturnLargeSet` renvoie des lignes **non triées**. Trier après l'export.
- Les heures sont en UTC.

## 44.4 Pare-feu, VPN et autres équipements

- [ ] export de la configuration **avant** tout changement ;
- [ ] archive de diagnostic de l'éditeur ;
- [ ] journaux système, d'administration et d'authentification ;
- [ ] sessions ouvertes et comptes locaux ;
- [ ] version exacte du logiciel ;
- [ ] instantané si l'équipement est virtuel ;
- [ ] journaux déjà reçus par le SIEM : l'attaquant ne peut pas les modifier là-bas.

Beaucoup d'équipements perdent leurs journaux au redémarrage. **Exporter avant de mettre à jour.**

[^c44-uac]: UAC, [Unix-like Artifacts Collector](https://github.com/tclahr/uac)
[^c44-mes]: Invictus Incident Response, [Microsoft-Extractor-Suite](https://github.com/invictus-ir/Microsoft-Extractor-Suite)

---
