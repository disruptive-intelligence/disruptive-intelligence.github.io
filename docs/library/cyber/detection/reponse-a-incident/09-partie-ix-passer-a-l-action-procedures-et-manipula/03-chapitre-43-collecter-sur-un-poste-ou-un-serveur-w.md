---
title: Chapitre 43 — Collecter sur un poste ou un serveur Windows
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 43.1 Choisir sa méthode

| Situation | Méthode |
|---|---|
| EDR présent | Isolation, puis collecte depuis la console. Le plus rapide, sans se connecter à la machine |
| Machine virtuelle | Instantané avec la mémoire, copié hors de l'hyperviseur |
| Beaucoup de machines | Velociraptor ou DFIR-ORC, déployés en masse |
| Une machine, accès physique | Clé préparée : WinPmem, KAPE ou collecteur Velociraptor |
| Rien d'autre | PowerShell et `wevtutil`, déjà présents |

> **Le compte utilisé compte autant que l'outil.** Se connecter à une machine compromise avec un compte d'administrateur du domaine peut livrer ce compte à l'attaquant. Utiliser un administrateur **local**, propre à la machine (LAPS), ou l'EDR.

## 43.2 Préparer la clé avant l'incident

- [ ] support rapide, plus grand que la mémoire des serveurs ;
- [ ] outils téléchargés depuis leur site officiel, empreintes notées ;
- [ ] version et date sur l'étiquette ;
- [ ] fiches de preuve imprimées ;
- [ ] essai complet sur un poste et un serveur ;
- [ ] exclusion prévue dans l'EDR, à activer le jour venu seulement.

## 43.3 La mémoire d'abord

```powershell
# Invite d'administrateur, depuis la clé
.\winpmem_mini_x64.exe E:\collecte\PC-214_memoire.raw
Get-FileHash E:\collecte\PC-214_memoire.raw -Algorithm SHA256
```


- Le fichier fait la taille de la mémoire vive. Vérifier la place **avant**.
- Un EDR ou l'intégrité de la mémoire de Windows peut bloquer le pilote. Essayer alors DumpIt, ou passer au triage.
- Machine physique, sans outil : la **veille prolongée** écrit la mémoire dans `hiberfil.sys`.

## 43.4 Le triage avec KAPE

```powershell
.\kape.exe --tsource C: --tdest E:\collecte\PC-214 --target KapeTriage --vhdx PC-214
```


- `--tsource` : le disque à collecter ; `--tdest` : la destination, **externe** ; `--target` : la liste d'artefacts ; `--vhdx` : tout ranger dans un disque virtuel.
- KAPE copie aussi les fichiers verrouillés : registre, journaux, MFT.
- Lire le journal de collecte à la fin : les erreurs y sont listées.

## 43.5 Le triage avec Velociraptor, sans serveur

Le **collecteur hors ligne** est un programme unique, préparé à l'avance[^c43-velo] :

1. sur un poste sain, ouvrir l'interface de Velociraptor ;
2. *Server Artifacts*, puis *Build offline collector* ;
3. choisir les artefacts de triage Windows ;
4. régler la sortie : archive zip, **chiffrée** ;
5. copier le programme sur la clé, l'exécuter en administrateur sur la machine ;
6. récupérer l'archive.

Quelqu'un sans compétence particulière peut ainsi collecter sur un site distant.

## 43.6 DFIR-ORC, l'outil de l'ANSSI

- Un seul exécutable, avec sa configuration embarquée, pensé pour être déployé sur un grand parc[^c43-orc].
- La configuration se prépare **avant** : quels artefacts, quelle taille maximale, quelle destination.
- Pratique par stratégie de groupe ou télédéploiement, si ces outils sont encore de confiance.

## 43.7 Sans outil : ce que Windows sait déjà faire

Ces commandes lisent l'état de la machine et écrivent uniquement dans le dossier choisi.

```powershell
$dst = "E:\collecte\$env:COMPUTERNAME"
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Start-Transcript "$dst\session.txt"

# Heure locale et UTC : relever aussi l'heure d'une montre
Get-Date -Format o; [DateTime]::UtcNow.ToString('o')

# Processus, avec parent et ligne de commande
Get-CimInstance Win32_Process |
  Select-Object ProcessId, ParentProcessId, Name, CreationDate, ExecutablePath, CommandLine |
  Export-Csv "$dst\processus.csv" -NoTypeInformation -Encoding utf8

# Connexions, avec le processus responsable
Get-NetTCPConnection |
  Select-Object State, LocalAddress, LocalPort, RemoteAddress, RemotePort, OwningProcess, CreationTime |
  Export-Csv "$dst\connexions.csv" -NoTypeInformation -Encoding utf8

# Noms récemment résolus
Get-DnsClientCache | Select-Object Entry, Name, Data |
  Export-Csv "$dst\cache-dns.csv" -NoTypeInformation -Encoding utf8

# Services, tâches planifiées, programmes au démarrage
Get-CimInstance Win32_Service |
  Select-Object Name, State, StartMode, StartName, PathName |
  Export-Csv "$dst\services.csv" -NoTypeInformation -Encoding utf8
Get-ScheduledTask |
  Select-Object TaskPath, TaskName, State, Author, @{n='Action';e={($_.Actions | ForEach-Object { "$($_.Execute) $($_.Arguments)" }) -join ' | '}} |
  Export-Csv "$dst\taches.csv" -NoTypeInformation -Encoding utf8
Get-CimInstance Win32_StartupCommand |
  Select-Object Name, Command, Location, User |
  Export-Csv "$dst\demarrage.csv" -NoTypeInformation -Encoding utf8

# Comptes locaux et administrateurs (S-1-5-32-544 : valable en toute langue)
Get-LocalUser | Select-Object Name, Enabled, LastLogon, PasswordLastSet |
  Export-Csv "$dst\comptes.csv" -NoTypeInformation -Encoding utf8
Get-LocalGroupMember -SID S-1-5-32-544 | Out-File "$dst\administrateurs.txt"

Stop-Transcript
```


**Puis les journaux** (droits d'administrateur nécessaires pour `Security`) :

```powershell
$journaux = 'Security','System','Application',
  'Microsoft-Windows-PowerShell/Operational',
  'Microsoft-Windows-TaskScheduler/Operational',
  'Microsoft-Windows-TerminalServices-LocalSessionManager/Operational',
  'Microsoft-Windows-Windows Defender/Operational'
foreach ($j in $journaux) {
  wevtutil epl "$j" "$dst\$($j -replace '[\\/]', '_').evtx"
}
Get-ChildItem $dst -File | Get-FileHash -Algorithm SHA256 |
  Export-Csv "$dst.empreintes.csv" -NoTypeInformation -Encoding utf8
```


Limite : ces outils font confiance à Windows. Un attaquant qui a modifié le système peut leur mentir. C'est un **dépannage**, pas une preuve complète.

## 43.8 Contrôler avant de partir

- [ ] taille des fichiers cohérente ;
- [ ] les `.evtx` s'ouvrent sur un autre poste ;
- [ ] empreintes calculées ;
- [ ] fiche de preuve remplie ;
- [ ] décalage d'horloge noté.

[^c43-velo]: Velociraptor, [Offline Collections](https://docs.velociraptor.app/docs/deployment/offline_collections/)
[^c43-orc]: ANSSI, [DFIR-ORC](https://dfir-orc.github.io/), documentation du projet.

---
