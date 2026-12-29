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

Les serveurs Linux sont souvent moins surveillés que les postes Windows, et portent pourtant les sites web, les bases de données et les hyperviseurs. UAC (*Unix-like Artifacts Collector*) y joue le rôle que KAPE joue sous Windows. Il s'exécute sans installation, depuis un dossier décompressé[^c44-uac] :

```bash
# Triage
sudo ./uac -p ir_triage /mnt/usb

# Mémoire et collecte complète
sudo ./uac -a ./artifacts/memory_dump/avml.yaml -p full /mnt/usb
```


Le résultat est une archive accompagnée d'un journal de collecte. On l'écrit sur un support externe, et non sur le disque à analyser : chaque fichier ajouté peut écraser l'espace d'un fichier effacé que l'on aurait pu récupérer.

Avant même de lancer la collecte, quelques commandes donnent une première impression. Elles montrent qui est connecté, ce qui tourne, ce qui écoute, et ce qui a été programmé pour revenir :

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

Une machine virtuelle est un cadeau pour l'enquête : on peut la figer, mémoire comprise, sans rien exécuter dessus. L'attaquant ne voit rien, et la preuve est plus propre que tout ce qu'un outil installé dans la machine aurait produit.

| Hyperviseur | Geste |
|---|---|
| **VMware** | Instantané **avec la mémoire**, puis copie des fichiers `.vmdk`, `.vmem`, `.vmsn` |
| **Hyper-V** | `Suspend-VM` pour figer, `Checkpoint-VM`, puis `Export-VM` |
| **Cloud public** | Instantané des disques, dans un compte séparé ; groupe de sécurité de quarantaine |

Trois précautions évitent de transformer ce geste en incident supplémentaire :

- Exporter hors de l'hyperviseur : s'il est compromis, l'instantané l'est aussi.
- Vérifier la place : un instantané qui remplit le stockage arrête toutes les machines.
- L'hyperviseur est lui-même une cible. Collecter ses journaux et la liste de ses comptes.

La dernière est essentielle depuis que les groupes de rançongiciel s'attaquent directement aux hyperviseurs. Chiffrer un seul serveur VMware ESXi revient à arrêter toutes les machines qu'il héberge, sans avoir à se battre contre un EDR sur chacune d'elles.

## 44.3 Microsoft 365 et Entra ID

Dans le cloud, il n'y a pas de disque à prélever. Les preuves sont des journaux tenus par le fournisseur, et ils **expirent** : quelques jours ou quelques mois selon le journal et la licence. La règle est donc d'exporter d'abord et d'analyser ensuite. Le module libre *Microsoft-Extractor-Suite* rassemble les exports utiles[^c44-mes] :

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


Installer un module n'est pas toujours possible ou souhaitable. Avec le seul module Exchange Online, on peut interroger directement le journal d'audit unifié :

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


Cette boucle a l'air compliquée pour une simple recherche. Elle répond à des limites que l'on découvre sinon trop tard :

- La boucle est nécessaire : une requête renvoie 5 000 lignes au maximum, et une session 50 000. Au-delà, découper la période.
- `ReturnLargeSet` renvoie des lignes **non triées**. Trier après l'export.
- Les heures sont en UTC.

Un export de **5 000 lignes exactement** doit toujours alerter. Ce n'est presque jamais le nombre réel d'événements, c'est la limite de la requête, et l'enquête s'appuierait sur un morceau du journal en le croyant complet.

## 44.4 Pare-feu, VPN et autres équipements

Les équipements réseau n'ont ni EDR ni collecteur universel, et chaque éditeur a ses propres commandes. Les éléments à demander sont en revanche toujours les mêmes :

- [ ] export de la configuration **avant** tout changement ;
- [ ] archive de diagnostic de l'éditeur ;
- [ ] journaux système, d'administration et d'authentification ;
- [ ] sessions ouvertes et comptes locaux ;
- [ ] version exacte du logiciel ;
- [ ] instantané si l'équipement est virtuel ;
- [ ] journaux déjà reçus par le SIEM : l'attaquant ne peut pas les modifier là-bas.

Beaucoup d'équipements perdent leurs journaux au redémarrage. **Exporter avant de mettre à jour.**

Ce conseil va contre l'instinct. Quand une faille critique est annoncée, tout le monde veut installer le correctif dans l'heure, et c'est légitime. Mais l'export prend dix minutes, et il est la seule façon de savoir ensuite si quelqu'un était entré avant la mise à jour.

[^c44-uac]: UAC, [Unix-like Artifacts Collector](https://github.com/tclahr/uac)
[^c44-mes]: Invictus Incident Response, [Microsoft-Extractor-Suite](https://github.com/invictus-ir/Microsoft-Extractor-Suite)

---
