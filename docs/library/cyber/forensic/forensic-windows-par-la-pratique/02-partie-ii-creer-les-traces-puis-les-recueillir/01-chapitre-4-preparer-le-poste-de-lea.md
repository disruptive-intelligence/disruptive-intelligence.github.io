---
title: Chapitre 4 — Préparer le poste de Léa
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie II — Créer les traces, puis les recueillir
  - index.md
---

## 4.1 Pourquoi un Windows neuf parle peu

Par défaut, Windows enregistre les ouvertures de session, les créations de comptes et l'installation de services. En revanche, il n'enregistre **pas** les programmes lancés, ni la ligne de commande utilisée. C'est un choix de discrétion et de volume, et il explique pourquoi tant d'enquêtes s'arrêtent sur « nous ne savons pas ».

Dans ce laboratoire, on active ces enregistrements. On verra ainsi ce qu'apporte un poste bien configuré. Au chapitre 10, on fera l'exercice inverse : répondre à la même question sans eux, uniquement avec les traces que Windows laisse malgré lui. C'est la situation la plus courante sur le terrain.

## 4.2 Activer la création de processus

L'audit de Windows est découpé en sous-catégories. Celle qui nous intéresse s'appelle « Création du processus ». Son nom change avec la langue du système, mais son identifiant ne change pas : l'utiliser évite les surprises. Dans `POSTE-LEA`, ouvrir PowerShell **en tant qu'administrateur**.

```powershell
# Création de processus : événement 4688
auditpol /set /subcategory:"{0CCE922B-69AE-11D9-BED3-505054503030}" /success:enable

# Ajouter la ligne de commande dans l'événement 4688
$cle = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit'
New-Item $cle -Force | Out-Null
Set-ItemProperty $cle -Name ProcessCreationIncludeCmdLine_Enabled -Value 1 -Type DWord
```


La seconde partie est aussi importante que la première.[^c4-cmd] Sans elle, l'événement dit que `powershell.exe` a été lancé, ce qui n'apprend presque rien. Avec elle, il donne toute la commande.

Un avertissement pour la vraie vie : la ligne de commande peut contenir des mots de passe, quand un administrateur les y écrit. Le journal Security devient alors un document sensible, à protéger en conséquence.

## 4.3 Activer les autres sous-catégories utiles

Trois autres enregistrements serviront dans l'enquête.

```powershell
# Gestion des comptes : 4720 (création), 4726 (suppression)
auditpol /set /subcategory:"{0CCE9235-69AE-11D9-BED3-505054503030}" /success:enable

# Gestion des groupes : 4732 (ajout à un groupe local)
auditpol /set /subcategory:"{0CCE9237-69AE-11D9-BED3-505054503030}" /success:enable

# Autres accès aux objets : 4698 (tâche planifiée créée)
auditpol /set /subcategory:"{0CCE9227-69AE-11D9-BED3-505054503030}" /success:enable

# Contrôler le résultat
auditpol /get /category:*
```


Sur un domaine, ces réglages se font par stratégie de groupe, et une stratégie centrale écrasera ce que l'on tape ici. Dans le laboratoire, la commande suffit.

## 4.4 Activer l'historique de PowerShell

PowerShell est l'outil préféré de nombreux attaquants, parce qu'il est présent partout et très puissant. Il peut enregistrer le contenu des blocs de code exécutés, même quand ils ont été encodés pour être illisibles : c'est la *journalisation des blocs de script*, qui produit l'événement 4104.

```powershell
$cle = 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging'
New-Item $cle -Force | Out-Null
Set-ItemProperty $cle -Name EnableScriptBlockLogging -Value 1 -Type DWord
```


Même sans ce réglage, PowerShell enregistre de lui-même les blocs qu'il juge suspects. On trouve donc parfois des 4104 sur un poste que personne n'a configuré. L'absence totale n'est en revanche pas rassurante.

## 4.5 Réveiller deux journaux

Le journal des tâches planifiées est désactivé par défaut sur les versions récentes de Windows. On l'active, puis on agrandit le journal Security, dont les 20 Mo d'origine se remplissent vite.

```powershell
wevtutil sl Microsoft-Windows-TaskScheduler/Operational /e:true
wevtutil sl Security /ms:209715200
```


Le nombre est exprimé en octets et correspond à 200 Mo. Sur un serveur, on irait plus loin, et surtout on enverrait une copie des journaux vers une autre machine : un attaquant qui efface le journal local ne peut pas effacer celle-là.

## 4.6 Installer Sysmon

**Sysmon** est un composant de Microsoft qui enregistre l'activité avec beaucoup plus de détails : création de processus avec empreinte du fichier, connexions réseau, création de fichiers, requêtes DNS. Longtemps distribué à part, il est désormais inclus dans Windows 11 comme fonctionnalité facultative.[^c4-sysmon] La note [Sysmon et ETW](../../../../it/windows/sysmon-et-etw/index.md) l'explique en profondeur.

```powershell
# Rien ne doit s'afficher : sinon une autre version est déjà installée
Get-Service sysmon*

# Activer la fonctionnalité intégrée
Enable-WindowsOptionalFeature -Online -FeatureName Sysmon
```


Il faut ensuite lui dire quoi enregistrer. Créer le fichier `C:\Sysmon\sysmonconfig.xml` avec ce contenu, volontairement simple :

```xml
<Sysmon schemaversion="4.90">
  <HashAlgorithms>SHA256</HashAlgorithms>
  <EventFiltering>
    <ProcessCreate onmatch="exclude" />
    <NetworkConnect onmatch="exclude" />
    <FileCreate onmatch="exclude" />
    <FileCreateTime onmatch="exclude" />
    <RegistryEvent onmatch="include">
      <TargetObject condition="contains">CurrentVersion\Run</TargetObject>
    </RegistryEvent>
  </EventFiltering>
</Sysmon>
```


Puis l'appliquer.

```powershell
sysmon -i C:\Sysmon\sysmonconfig.xml
```


La logique du fichier surprend au début. `onmatch="exclude"` sans aucune règle signifie « n'exclure rien », donc tout enregistrer. `onmatch="include"` signifie au contraire « n'enregistrer que ce qui correspond ». Sur un vrai parc, tout enregistrer serait intenable ; on partirait d'une configuration publique éprouvée, que l'on adapterait.

## 4.7 Donner un peu de vie à la machine

Une machine neuve et vide ne ressemble à rien de réel, et l'enquête serait trop facile. Prendre dix minutes, connecté avec le compte `lea`, pour l'habiter un peu.

- Créer dans `Documents` un dossier `Contrats` avec trois fichiers texte : `contrat_alpha.txt`, `contrat_beta.txt`, `tarifs_2026.txt`. Y écrire quelques lignes.
- Ouvrir la calculatrice, le Bloc-notes et Paint, puis les fermer.
- Visiter deux ou trois sites avec Edge.
- Ouvrir deux des documents par un double-clic.

## 4.8 Photographier l'état normal

Reconnaître une anomalie suppose de connaître la normale. On relève donc l'état de la machine avant l'attaque : comptes, tâches, services, programmes lancés au démarrage. On appelle cela une **référence**, ou *baseline*. Enregistrer ce script sous le nom `Relever-Etat.ps1` sur le disque `PREUVES`, noté ici `E:`.

```powershell
param([string]$Sortie = "E:\etat_$(Get-Date -Format yyyyMMdd_HHmmss)")
New-Item -ItemType Directory -Force $Sortie | Out-Null
$csv = @{ NoTypeInformation = $true; Encoding = 'UTF8' }

Get-CimInstance Win32_Process |
    Select-Object ProcessId, ParentProcessId, Name, CreationDate, ExecutablePath, CommandLine |
    Export-Csv "$Sortie\processus.csv" @csv
Get-NetTCPConnection |
    Select-Object State, LocalAddress, LocalPort, RemoteAddress, RemotePort, OwningProcess, CreationTime |
    Export-Csv "$Sortie\connexions.csv" @csv
Get-CimInstance Win32_Service |
    Select-Object Name, State, StartMode, StartName, PathName |
    Export-Csv "$Sortie\services.csv" @csv
Get-ScheduledTask | ForEach-Object {
    [pscustomobject]@{ Chemin = $_.TaskPath + $_.TaskName; Etat = $_.State
        Action = ($_.Actions | ForEach-Object { "$($_.Execute) $($_.Arguments)" }) -join ' ; ' }
} | Export-Csv "$Sortie\taches.csv" @csv
Get-LocalUser | Select-Object Name, SID, Enabled, LastLogon, PasswordLastSet |
    Export-Csv "$Sortie\comptes.csv" @csv
Get-LocalGroupMember -SID 'S-1-5-32-544' | Select-Object Name, SID |
    Export-Csv "$Sortie\administrateurs.csv" @csv
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location, User |
    Export-Csv "$Sortie\demarrage.csv" @csv

$empreintes = Get-ChildItem $Sortie -Filter *.csv | Get-FileHash -Algorithm SHA256
$empreintes | Select-Object Hash, Path | Export-Csv "$Sortie\empreintes.csv" @csv
"Etat enregistre dans $Sortie"
```


Le lancer, puis conserver le résultat. On le relancera après l'attaque, et la comparaison des deux dossiers donnera déjà une partie de la réponse.

```powershell
powershell -ExecutionPolicy Bypass -File E:\Relever-Etat.ps1
```


Éteindre la machine et créer un point de contrôle nommé « avant attaque ».

> **Et en entreprise ?** On n'a presque jamais de référence prise juste avant l'incident. On s'en rapproche en comparant avec un poste du même modèle, installé de la même façon. Ce qui existe sur le poste suspect et sur aucun de ses voisins mérite un regard.

## 4.9 À retenir

- Par défaut, Windows n'enregistre pas les programmes lancés.
- Trois réglages changent tout : le 4688 avec la ligne de commande, les blocs PowerShell, Sysmon.
- Une référence de l'état normal transforme la recherche en simple comparaison.

[^c4-cmd]: Microsoft, [Command line process auditing](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/component-updates/command-line-process-auditing).
[^c4-sysmon]: Microsoft, [Sysmon intégré à Windows : vue d'ensemble](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/overview).

---
