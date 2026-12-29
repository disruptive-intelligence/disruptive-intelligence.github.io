---
title: Chapitre 21 — Exécution et persistence malveillante
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IV — Use cases : scénarios de menace'
  - index.md
---

Une fois entré, l'attaquant doit **exécuter** quelque chose, puis **rester** malgré les redémarrages. Il préfère de plus en plus les outils déjà présents dans Windows, que l'on appelle *LOLBins* : signés par Microsoft et présents partout, ils n'inquiètent aucun antivirus. La détection porte donc moins sur le programme que sur la façon dont il est utilisé.

## 21.1 Exécution suspecte

Trois familles de signaux couvrent l'essentiel. La première est le **PowerShell masqué** : `-EncodedCommand`, `Invoke-Expression` combiné à un téléchargement, `-WindowStyle Hidden`. La deuxième est le détournement d'un **outil de Windows** : `certutil` qui télécharge, `mshta` qui ouvre une adresse web, `regsvr32` qui charge un script distant. La troisième est l'**arbre de processus anormal** : un parent et un enfant qui n'ont rien à faire ensemble.

| Signal | Exemple | Usage légitime possible |
|---|---|---|
| **PowerShell encodé ou masqué** | `-EncodedCommand`, `-WindowStyle Hidden` | Outils de déploiement |
| **Téléchargement puis exécution** | `DownloadString`, `Invoke-Expression` | Scripts d'installation |
| **`certutil`** | `-urlcache -f http…` | Rare |
| **`mshta`** | Adresse web en argument | Très rare |
| **`regsvr32`** | `/s /u /i:http… scrobj.dll` | Presque jamais avec une adresse |
| **`rundll32`** | Sans argument, ou DLL dans `C:\Users\Public` | Presque jamais |
| **`bitsadmin`** | `/transfer` | Anciens scripts |
| **Office qui lance un interpréteur** | `winword.exe` → `cmd.exe` | Macros métier connues |
| **Commande collée par l'utilisateur** | `explorer.exe` → `powershell.exe` | Technique **ClickFix** |

La dernière ligne mérite une explication, car la technique s'est beaucoup répandue. Avec **ClickFix**, un faux message d'erreur ou un faux contrôle « Je ne suis pas un robot » demande à la personne d'appuyer sur Windows + R, puis de coller une commande. C'est l'utilisateur lui-même qui l'exécute. Il n'y a ni pièce jointe ni faille, et la plupart des protections de messagerie n'ont rien à bloquer.

Pour reconnaître une anomalie, il faut connaître la normale. Quatre processus de Windows ont toujours le même parent et le même emplacement :

| Processus | Parent normal | Chemin normal |
|---|---|---|
| `svchost.exe` | `services.exe` | `C:\Windows\System32` |
| `services.exe` | `wininit.exe` | `C:\Windows\System32` |
| `lsass.exe` | `wininit.exe` | `C:\Windows\System32` |
| `explorer.exe` | `userinit.exe`, souvent déjà terminé | `C:\Windows` |

Un `svchost.exe` lancé par `explorer.exe`, ou depuis `Temp`, n'est pas un vrai `svchost`.

De même, un `rundll32.exe` sans argument n'a rien à exécuter : c'est souvent le signe qu'un code a été injecté dedans.

## 21.2 Persistance

Rester sur la machine demande de laisser quelque chose derrière soi, et Windows offre de nombreux endroits pour cela. Les **clés Run** et les **services** sont les plus classiques ; un service dont le programme se trouve dans un dossier temporaire, ou dont le nom semble tapé au hasard, se repère vite. Les **tâches planifiées** demandent de lire leur contenu XML, où se trouve la vraie commande. Les **abonnements WMI** sont les plus discrets, parce que presque personne ne les regarde. Le **détournement de DLL**, enfin, place une bibliothèque malveillante à côté d'un programme légitime, qui la charge à sa place : le processus visible est alors parfaitement signé.

| Mécanisme | Trace | À lire |
|---|---|---|
| **Clés Run, RunOnce** | Sysmon 13 | Programme lancé, compte |
| **Service** | 7045 | Chemin, compte, nom |
| **Tâche planifiée** | 4698, ou journal TaskScheduler (106, 140) | Contenu XML |
| **Abonnement WMI** | Sysmon 19, 20, 21 | Rare et discret : presque toujours suspect |
| **Dossier Démarrage** | Sysmon 11 | Fichier et origine |
| **DLL détournée** | Sysmon 7, DLL non signée à côté d'un programme signé | Chemin |
| **Accès à distance** | Installation d'AnyDesk, ScreenConnect… | Autorisé chez nous ? |

La dernière ligne correspond à une tendance nette. Pourquoi développer une porte dérobée quand un logiciel de prise en main à distance, signé et connu, fait le même travail ? D'où l'intérêt de savoir quels outils sont **autorisés** dans l'organisation : tous les autres deviennent suspects par principe.

Les abonnements WMI se lisent directement sur un poste, sans rien modifier :

```powershell
Get-CimInstance -Namespace root\subscription -ClassName __EventFilter |
    Select-Object Name, Query
Get-CimInstance -Namespace root\subscription -ClassName CommandLineEventConsumer |
    Select-Object Name, CommandLineTemplate
```


Toute persistance trouvée pose deux questions : **qui** l'a créée, et **qu'y a-t-il eu juste avant** ?

## 21.3 Trois vérifications rapides sur un exécutable

Face à un exécutable inconnu, trois questions suffisent souvent à se faire une première idée, avant même d'ouvrir un bac à sable :

| Question | Où | Alarme |
|---|---|---|
| **Où est-il ?** | Chemin | `Temp`, `Public`, `AppData`, `ProgramData`, corbeille |
| **Est-il signé, par qui ?** | EDR, propriétés | Pas de signature, ou éditeur sans rapport avec le nom |
| **Combien de postes l'ont ?** | EDR, SIEM | Un seul |

La troisième est la plus puissante. Un logiciel d'entreprise est installé sur des dizaines ou des centaines de postes. Un fichier qui n'existe que sur **un seul** mérite toujours une explication.

Les deux premières se vérifient sur le poste, sans exécuter le fichier :

```powershell
Get-AuthenticodeSignature 'C:\Users\Public\outil.exe' | Select-Object Status, SignerCertificate
Get-FileHash 'C:\Users\Public\outil.exe' -Algorithm SHA256
```


Une signature valide **ne prouve pas** l'innocence : des certificats sont volés, et des outils d'accès à distance parfaitement signés servent aux attaquants.

## 21.4 Clés de démarrage ajoutées cette semaine

Plutôt que d'attendre une alerte, on peut chercher ce qui a été ajouté récemment aux clés de démarrage de tout le parc. L'idée est la même : ce qui est rare est intéressant.

```text
DeviceRegistryEvents
| where Timestamp > ago(7d)
| where ActionType == "RegistryValueSet"
| where RegistryKey has @"\CurrentVersion\Run"
| summarize Postes=dcount(DeviceName), Premiere=min(Timestamp)
    by RegistryValueName, RegistryValueData, InitiatingProcessFileName
| where Postes <= 3
| order by Premiere desc
```


Le filtre `Postes <= 3` retire les logiciels de l'entreprise, présents partout. Ce qui reste tient en général sur un écran, et se lit en quelques minutes.

---
