---
title: Chapitre 20 — Mouvement latéral et escalade de privilèges
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IV — Use cases : scénarios de menace'
  - index.md
---

Un attaquant n'arrive presque jamais directement sur la machine qui l'intéresse. Il entre par un poste ordinaire, puis se déplace de machine en machine en cherchant des comptes de plus en plus puissants. C'est pendant ce déplacement qu'il est le plus visible, à condition de savoir quelle trace laisse chaque technique, et sur quelle machine.

## 20.1 Les traces par technique

**PsExec** installe un service, `PSEXESVC`, sur la machine de destination : l'événement 7045 le signale, accompagné d'un 4624 de type 3 venant de la machine source. Sur cette dernière, le Prefetch garde la trace de `psexec.exe`.

**WMI** est plus discret, car il n'installe rien. On le reconnaît aux processus dont le parent est `wmiprvse.exe` sur la machine de destination, et au journal WMI-Activity/Operational. **PowerShell à distance** fonctionne sur le même principe, sous `wsmprovhost.exe`.

**RDP** laisse un 4624 de type 10 et des événements 21, 22 et 25 dans le canal TerminalServices-LocalSessionManager. Le canal RemoteConnectionManager, lui, contient l'événement 1149. La machine source conserve parfois un cache d'images, qui montre littéralement des morceaux de ce que l'attaquant avait à l'écran.

Les **partages d'administration** (`ADMIN$`, `C$`, `IPC$`) se voient par les événements 5140, et 5145 pour le détail des fichiers.

| Technique | Sur la machine cible | Ailleurs |
|---|---|---|
| **PsExec** | 7045 (`PSEXESVC`), 4624 type 3 | Prefetch de `psexec.exe` sur la source |
| **WMI** | Processus dont le parent est `wmiprvse.exe` | Journal WMI-Activity/Operational |
| **WinRM, PowerShell distant** | Processus sous `wsmprovhost.exe`, 4104 | Port 5985 ou 5986 au pare-feu |
| **RDP** | 4624 type 10 ; 21, 22, 25 dans **LocalSessionManager** ; 1149 dans **RemoteConnectionManager** | Cache d'images RDP sur la source |
| **Partages d'administration** | 5140 et 5145 : `ADMIN$`, `C$`, `IPC$` | Port 445 entre deux postes |
| **Tâche planifiée distante** | 4698, 4624 type 3 juste avant | — |

## 20.2 L'élévation de privilèges et le vol d'identifiants

Se déplacer demande des comptes, et l'attaquant cherche donc à en obtenir de meilleurs. Quatre techniques reviennent sans cesse.

Le **Kerberoasting** demande des tickets pour de nombreux comptes de service, afin de casser leurs mots de passe hors ligne. L'**AS-REP Roasting** vise les comptes pour lesquels la pré-authentification a été désactivée : n'importe qui peut alors demander un élément chiffré avec leur mot de passe. **DCSync** est la plus grave : l'attaquant, qui a déjà des droits élevés, se fait passer pour un contrôleur de domaine et demande une copie des secrets de l'annuaire. Enfin, la **lecture de LSASS** récupère les identifiants gardés en mémoire sur la machine où il se trouve.

| Technique | Trace principale | Détail |
|---|---|---|
| **Kerberoasting** | 4769, beaucoup de services différents | Ch.14 et annexe D |
| **AS-REP Roasting** | 4768, pré-authentification `0` | Ch.14 |
| **DCSync** | 4662, droits de réplication, hors contrôleur | Ch.14 |
| **Lecture de LSASS** | Sysmon 10 vers `lsass.exe` | L'antivirus et l'EDR le font aussi |

DCSync mérite une remarque. La demande de réplication est parfaitement normale entre contrôleurs, et elle se produit toute la journée. Ce n'est pas l'événement qui est anormal, c'est **qui** le provoque : une demande qui ne vient pas d'un contrôleur, ni de l'outil de synchronisation, est une compromission de tout le domaine.

## 20.3 Administrateur ou attaquant ?

La difficulté opérationnelle est de distinguer l'administrateur légitime de l'attaquant. PsExec est utilisé quotidiennement par les équipes informatiques ; l'outil, la commande et l'événement sont les mêmes. **Seul le contexte tranche.** PsExec lancé depuis un poste qui n'est pas celui d'un administrateur, vers un serveur critique, à 3 h du matin, est suspect. PsExec suivi d'un accès à LSASS et d'une rafale de demandes Kerberos n'est plus de l'administration, c'est une chaîne d'attaque.

| Question | Rassurant | Inquiétant |
|---|---|---|
| D'où ? | Poste d'administration connu | Poste d'un service métier |
| Qui ? | Compte d'administration nominatif | Compte ordinaire, compte de service |
| Quand ? | Heures ouvrées, opération annoncée | Nuit, sans ticket |
| Vers quoi ? | Une machine à dépanner | Dix machines en cinq minutes |
| Avec quoi autour ? | Rien | Accès à LSASS, exploration de l'annuaire |

Aucune ligne ne suffit seule : un administrateur travaille parfois la nuit, et un attaquant patient agira à 10 h du matin. C'est l'accumulation qui compte, et le doute se lève par un appel à la personne concernée.

**La règle la plus rentable** : deux postes de travail n'ont presque jamais de raison de se parler en SMB, RDP ou WinRM. Alerter sur ces flux, puis les bloquer.

## 20.4 Mener l'enquête : remonter à la première machine

L'alerte montre rarement le début. Elle se déclenche au troisième ou au quatrième déplacement, quand l'attaquant fait enfin quelque chose de bruyant. Il faut donc remonter la chaîne, une machine à la fois :

1. sur la machine **cible** : quel compte, quelle adresse source (4624) ?
2. sur la machine **source** : qui était connecté, quel processus a lancé la connexion ?
3. cette source a-t-elle elle-même reçu une connexion juste avant ? Si oui, recommencer ;
4. s'arrêter à la machine **sans** connexion entrante suspecte : c'est la porte d'entrée probable.

La dernière étape explique pourquoi la première machine a sa propre importance : c'est là que se trouve la réponse à « comment est-il entré ? ». Tant qu'on ne l'a pas, on ne sait pas quelle porte refermer.

Pour repérer d'un coup les connexions entre postes de travail sur sept jours, dans Defender :

```text
DeviceLogonEvents
| where Timestamp > ago(7d)
| where ActionType == "LogonSuccess" and LogonType in ("Network", "RemoteInteractive")
| where DeviceName startswith "WKS-" and RemoteDeviceName startswith "WKS-"
| summarize Nb=count(), Cibles=dcount(DeviceName), Liste=make_set(DeviceName, 20)
    by RemoteDeviceName, AccountName
| order by Cibles desc
```


Adapter `WKS-` à la façon dont les postes sont nommés chez vous. Un poste qui en atteint plusieurs est à ouvrir en premier.

## 20.5 Quand s'inquiéter vraiment

Certaines situations n'ont presque jamais d'explication innocente, et justifient d'accélérer sans attendre :

- Le même compte ouvre des sessions depuis **deux** machines à la fois.
- Un compte de **service** ouvre une session interactive.
- Un compte d'administration se connecte **depuis** un poste ordinaire.
- La connexion est suivie, dans la minute, d'un service, d'une tâche ou d'un compte créé.

Le troisième point surprend parfois. Un compte d'administration utilisé depuis un poste ordinaire n'est pas forcément une attaque, c'est même souvent une mauvaise habitude. Mais il laisse ses identifiants sur une machine peu protégée, et prépare la prochaine attaque.

---
