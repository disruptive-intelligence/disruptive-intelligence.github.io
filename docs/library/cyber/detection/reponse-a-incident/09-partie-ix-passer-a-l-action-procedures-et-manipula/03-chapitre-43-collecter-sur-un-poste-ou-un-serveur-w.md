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

Collecter consiste à prélever ce qui permettra de comprendre, en modifiant la machine le moins possible et sans avertir l'attaquant. Il n'existe pas de méthode idéale, seulement une méthode adaptée à ce que l'on a sous la main ce jour-là :

| Situation | Méthode |
|---|---|
| EDR présent | Isolation, puis collecte depuis la console. Le plus rapide, sans se connecter à la machine |
| Machine virtuelle | Instantané avec la mémoire, copié hors de l'hyperviseur |
| Beaucoup de machines | Velociraptor ou DFIR-ORC, déployés en masse |
| Une machine, accès physique | Clé préparée : WinPmem, KAPE ou collecteur Velociraptor |
| Rien d'autre | PowerShell et `wevtutil`, déjà présents |

Quand plusieurs options sont possibles, on préfère celle qui n'oblige pas à ouvrir une session. L'EDR collecte à distance, avec son propre agent ; l'hyperviseur fige la machine sans même qu'elle s'en aperçoive.

> **Le compte utilisé compte autant que l'outil.** Se connecter à une machine compromise avec un compte d'administrateur du domaine peut livrer ce compte à l'attaquant. Utiliser un administrateur **local**, propre à la machine (LAPS), ou l'EDR.

## 43.2 Préparer la clé avant l'incident

Une clé se prépare un mardi tranquille. Le soir de l'incident, il faudrait télécharger des outils depuis un réseau peut-être compromis, découvrir que l'antivirus les supprime et chercher un disque assez grand dans une armoire fermée à clé. Tout cela s'évite en une demi-journée de préparation :

- [ ] support rapide, plus grand que la mémoire des serveurs ;
- [ ] outils téléchargés depuis leur site officiel, empreintes notées ;
- [ ] version et date sur l'étiquette ;
- [ ] fiches de preuve imprimées ;
- [ ] essai complet sur un poste et un serveur ;
- [ ] exclusion prévue dans l'EDR, à activer le jour venu seulement.

L'essai sur un **serveur** compte autant que celui sur un poste. C'est là que l'on découvre qu'une capture de 256 Go de mémoire prend beaucoup plus de temps que prévu, ou qu'elle ne tient pas sur la clé.

## 43.3 La mémoire d'abord

La mémoire vive contient ce qui n'existe nulle part ailleurs : le code injecté dans un processus, les connexions en cours, des clés et des commandes que personne n'a écrites sur le disque. Elle disparaît au redémarrage, et elle s'altère à chaque minute. On commence donc par elle, avant tout autre outil :

```powershell
# Invite d'administrateur, depuis la clé
.\winpmem_mini_x64.exe E:\collecte\PC-214_memoire.raw
Get-FileHash E:\collecte\PC-214_memoire.raw -Algorithm SHA256
```


Trois points sont à connaître avant de lancer la commande :

- Le fichier fait la taille de la mémoire vive. Vérifier la place **avant**.
- Un EDR ou l'intégrité de la mémoire de Windows peut bloquer le pilote. Essayer alors DumpIt, ou passer au triage.
- Machine physique, sans outil : la **veille prolongée** écrit la mémoire dans `hiberfil.sys`.

## 43.4 Le triage avec KAPE

Une copie complète du disque prend des heures et n'est pas toujours utile. Le **triage** ne prélève que les fichiers qui répondent aux questions habituelles : registre, journaux d'événements, table des fichiers, traces d'exécution. Quelques centaines de mégaoctets suffisent souvent, et la collecte se compte en minutes. KAPE est l'un des outils les plus utilisés pour cela :

```powershell
.\kape.exe --tsource C: --tdest E:\collecte\PC-214 --target KapeTriage --vhdx PC-214
```


Chaque option a son rôle :

- `--tsource` : le disque à collecter ; `--tdest` : la destination, **externe** ; `--target` : la liste d'artefacts ; `--vhdx` : tout ranger dans un disque virtuel.
- KAPE copie aussi les fichiers verrouillés : registre, journaux, MFT.
- Lire le journal de collecte à la fin : les erreurs y sont listées.

## 43.5 Le triage avec Velociraptor, sans serveur

Velociraptor est surtout connu comme une plateforme d'enquête à l'échelle d'un parc, avec un serveur et des agents. Il sait aussi fonctionner sans rien de tout cela. Le **collecteur hors ligne** est un programme unique, préparé à l'avance, qui contient la liste de ce qu'il doit prélever[^c43-velo] :

1. sur un poste sain, ouvrir l'interface de Velociraptor ;
2. *Server Artifacts*, puis *Build offline collector* ;
3. choisir les artefacts de triage Windows ;
4. régler la sortie : archive zip, **chiffrée** ;
5. copier le programme sur la clé, l'exécuter en administrateur sur la machine ;
6. récupérer l'archive.

Son principal intérêt est humain. Une personne sans compétence particulière peut l'exécuter sur un site distant, pendant que l'équipe reste au téléphone avec elle. Le chiffrement de l'archive permet ensuite de la transporter ou de la transférer sans exposer son contenu.

## 43.6 DFIR-ORC, l'outil de l'ANSSI

L'ANSSI a développé son propre outil de collecte et l'a publié en source ouverte. Il a été pensé pour ses propres interventions, c'est-à-dire pour prélever les mêmes éléments sur plusieurs milliers de machines à la fois : un seul exécutable, avec sa configuration embarquée[^c43-orc].

Cette configuration demande un travail préalable. Il faut décider quels artefacts prélever, quelle taille maximale accepter et où envoyer les résultats, car mille postes qui déposent chacun 500 Mo représentent 500 Go à recevoir. Une fois prête, elle se distribue par stratégie de groupe ou par télédéploiement, **si** ces outils sont encore dignes de confiance. Quand l'attaquant contrôle l'annuaire, on évite de lui confier la collecte.

## 43.7 Sans outil : ce que Windows sait déjà faire

Il arrive que l'on n'ait rien : pas d'EDR, pas de clé préparée, pas le droit d'installer quoi que ce soit. Windows sait tout de même décrire son propre état. Les commandes suivantes le lisent et écrivent uniquement dans le dossier choisi. Elles se lancent dans l'ordre, de ce qui disparaît le plus vite à ce qui reste :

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


La ligne de commande et le parent de chaque processus sont les deux colonnes à regarder en premier. Une connexion ne prend de sens que reliée au processus qui l'a ouverte, d'où la colonne `OwningProcess`, à rapprocher du fichier des processus.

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

On ne découvre pas une archive vide de retour au bureau, à deux cents kilomètres d'une machine qui a été réinstallée entre-temps. Avant de quitter la salle :

- [ ] taille des fichiers cohérente ;
- [ ] les `.evtx` s'ouvrent sur un autre poste ;
- [ ] empreintes calculées ;
- [ ] fiche de preuve remplie ;
- [ ] décalage d'horloge noté.

Le décalage d'horloge est le plus facile à oublier. Il se mesure en comparant l'heure de la machine à une source fiable, un téléphone par exemple. Sept minutes d'écart suffisent à inverser la cause et la conséquence dans une chronologie.

[^c43-velo]: Velociraptor, [Offline Collections](https://docs.velociraptor.app/docs/deployment/offline_collections/)
[^c43-orc]: ANSSI, [DFIR-ORC](https://dfir-orc.github.io/), documentation du projet.

---
