---
title: Chapitre 15 — Les accès à distance
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie III — Lire les traces
  - index.md
---

## 15.1 Lire des deux côtés

Un attaquant s'arrête rarement au premier poste. Il se sert de ce qu'il y trouve pour atteindre un autre ordinateur, puis un serveur. On parle de **mouvement latéral**. Pour l'enquêteur, chaque déplacement laisse des traces à deux endroits : la machine de départ et celle d'arrivée. La première montre l'intention, la seconde montre l'effet. Il faut lire les deux pour être sûr.

## 15.2 Manipulation : le Bureau à distance

Démarrer les deux VM. Sur `POSTE-LEA`, activer le Bureau à distance dans les paramètres de Windows. Depuis `STATION`, s'y connecter avec le compte `support_lab`, ouvrir le Bloc-notes, puis se déconnecter. Collecter ensuite sur les deux machines.

| Côté | Trace | Ce qu'elle donne |
|---|---|---|
| **Arrivée** (`POSTE-LEA`) | 4624 type 3 puis type 10 | Compte, adresse de la source |
| | `TerminalServices-RemoteConnectionManager` 1149 | Connexion réseau reçue |
| | `TerminalServices-LocalSessionManager` 21, 24, 25 | Session ouverte, déconnectée, reprise |
| | Nouveau profil `C:\Users\support_lab` | Première ouverture de session du compte |
| **Départ** (`STATION`) | `Terminal Server Client\Servers` dans `NTUSER.DAT` | Machine visée et nom de compte |
| | Prefetch de `MSTSC.EXE` | Lancement du client |
| | Cache d'images du client | Fragments de ce qui était affiché |

Deux pièges se présentent. L'événement 1149 dit qu'une connexion a été reçue, pas qu'une session s'est ouverte ; seul le 4624 ou l'événement 21 le confirme.[^c15-4624] Et l'authentification préalable au niveau du réseau explique la présence d'un type 3 avant le type 10 : ce n'est pas une seconde connexion.

L'apparition du dossier de profil est un indice discret et solide. Windows ne le crée qu'à la première session interactive du compte. Sa date de création est donc celle de la première utilisation réelle de `support_lab`.

## 15.3 Les dossiers partagés

Copier un fichier vers `\\POSTE-LEA\C$` depuis la station, avec un compte administrateur, produit sur la machine d'arrivée une ouverture de session de type 3. Si l'audit des partages est activé, les événements **5140** et **5145** donnent le nom du partage, puis celui du fichier.

Par défaut, un compte administrateur **local** ne peut pas utiliser ces partages à distance : Windows lui retire ses droits élevés lors d'une connexion réseau. Si la manipulation échoue avec `support_lab`, c'est cette protection qui agit, et c'est une bonne nouvelle. Ne pas la désactiver sur un vrai poste.

## 15.4 PsExec, WMI et PowerShell à distance

Trois outils d'administration sont massivement détournés. Tous passent par une ouverture de session de type 3, et se distinguent par ce qu'ils lancent ensuite.

| Outil | Trace caractéristique à l'arrivée |
|---|---|
| **PsExec** et ses imitateurs | Service installé (7045), programme déposé dans `C:\Windows` |
| **WMI** | Programme dont le parent est `WmiPrvSE.exe` |
| **PowerShell à distance** | Programme dont le parent est `wsmprovhost.exe`, blocs 4104 |

Le nom du service ou du fichier n'a pas d'importance, puisque l'attaquant le choisit. C'est le **schéma** que l'on cherche : une session réseau, puis dans les secondes qui suivent un service ou un processus lancé avec des droits élevés.

## 15.5 Suivre le fil sur plusieurs machines

Dès que deux machines sont en jeu, on dresse un petit tableau : heure UTC, machine source, machine destination, compte, méthode, preuve. Chaque ligne est un saut. En le lisant de bas en haut, on remonte vers le premier poste touché, celui par lequel tout a commencé.

Le numéro de session n'a de sens que sur une seule machine. Pour relier deux ordinateurs, on utilise l'heure, le compte et l'adresse. D'où l'importance du relevé des horloges : un décalage de quatre minutes suffit à inverser l'ordre des événements.

En environnement de domaine, le contrôleur devient le meilleur témoin, puisqu'il valide la plupart des authentifications. Le cours [Active Directory](../../../../it/active-directory/active-directory/index.md) explique ces mécanismes, et [Investigation numérique (forensic)](../../investigation-numerique-forensic/index.md) leur consacre un chapitre d'enquête.

## 15.6 À retenir

- Le départ montre l'intention, l'arrivée montre l'effet.
- 1149 n'est pas une session ouverte.
- On cherche un schéma, pas un nom de service.
- Entre deux machines, seuls l'heure, le compte et l'adresse font le lien.

[^c15-4624]: Microsoft, [événement 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624).

---
