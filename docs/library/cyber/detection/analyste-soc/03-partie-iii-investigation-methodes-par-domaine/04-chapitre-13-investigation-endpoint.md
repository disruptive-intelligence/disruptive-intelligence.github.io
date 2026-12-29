---
title: Chapitre 13 — Investigation endpoint
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

*Le chapitre le plus dense de la partie — investigation complète sur un endpoint compromis, pas à pas, avec les requêtes et leurs résultats.*

Le workflow d'investigation endpoint appliqué au fil rouge FALCONWATCH.

**Étape 1 — Lecture de l'alerte EDR :** l'alerte CrowdStrike montre le process tree complet. Karim identifie la chaîne `WINWORD.EXE → cmd.exe → certutil.exe → rundll32.exe`. Chaque processus est examiné : heure, compte, PID, ligne de commande, empreinte, connexions réseau, fichiers créés.

**Étape 2 — Reconstitution de l'arbre complet dans le SIEM.** L'EDR ne montre que ce qui a déclenché son alerte. Une requête sur les événements Sysmon 1 du poste, étendue aux trois derniers jours, donne le reste de l'histoire :

```text
index=sysmon host="WKS-PROD-112" EventCode=1 earliest=-72h
| table _time ParentImage ParentProcessId Image ProcessId User CommandLine
| sort 0 _time
```


Le résultat montre la séquence complète avec les heures, et révèle ce que l'alerte n'avait pas mis en avant : après `rundll32`, un `cmd.exe` lance `whoami /all`, puis `net group "Domain Admins" /domain`. Ce n'est plus un programme qui s'installe, c'est quelqu'un qui explore le réseau et cherche les comptes les plus puissants.

Une précaution technique s'impose ici. Un numéro de processus est **réutilisé** par Windows : le PID 9284 d'aujourd'hui n'est pas forcément celui d'hier. Pour suivre un processus sans erreur sur plusieurs jours, mieux vaut le champ `ProcessGuid` de Sysmon, qui est unique.

**Étape 3 — Analyse des connexions réseau du processus malveillant.** On interroge les événements Sysmon 3 :

```text
index=sysmon host="WKS-PROD-112" EventCode=3 ProcessId=9284
| table _time Image DestinationIp DestinationPort Protocol
| sort 0 _time
```


Résultat : une connexion HTTPS vers `185.xx.xx.xx` toutes les 45 secondes. Aucun humain ne travaille avec cette régularité ; c'est le battement d'un programme qui demande des ordres à son serveur.

**Étape 4 — Recherche des fichiers et de la persistance.** Que laisse l'attaquant derrière lui, et comment compte-t-il revenir après un redémarrage ? Les événements 11 (fichiers créés) et 13 (registre) répondent en partie :

```text
index=sysmon host="WKS-PROD-112" (EventCode=11 OR EventCode=13) earliest=-72h
| table _time EventCode Image TargetFilename TargetObject Details
```


On ajoute les tâches planifiées (4698) et les services (7045) de la même période. Cette étape est tentante à sauter quand le reste paraît clair ; c'est pourtant elle qui évite de rendre à son utilisateur un poste encore piégé.

**Étape 5 — Évaluation de l'étendue.** La compromission est-elle limitée à ce poste ? On cherche d'abord le même fichier ailleurs dans le parc :

```text
index=sysmon EventCode=7 Hashes="*a7f3e2d8*"
| stats count min(_time) as premiere by host
```


Aucun résultat. Il serait facile de s'arrêter là et de conclure à un poste isolé. Karim pose la question autrement et cherche la même **destination** :

```text
index=firewall dest_ip="185.xx.xx.xx"
| stats count min(_time) as premiere by src_ip
| sort - count
```


Deux sources : WKS-PROD-112, déjà connu, et **WKS-IT-045**, le poste d'un administrateur. Le périmètre vient de doubler.

**Leçon de l'étape 5.** L'empreinte ne donnait rien, l'adresse a tout changé. Toujours chercher l'étendue par **plusieurs** critères : empreinte, adresse, domaine, compte, technique.

Le fichier peut avoir été recompilé pour chaque machine, le serveur de commande, lui, est resté le même. Un seul critère négatif ne prouve jamais que l'attaquant n'est pas ailleurs.

Avant de conclure sur un poste, cinq questions doivent avoir une réponse, ou un « je ne sais pas » assumé :

- [ ] Comment l'attaquant est-il entré ?
- [ ] Qu'a-t-il exécuté, et avec quels droits ?
- [ ] Comment reviendrait-il après un redémarrage ?
- [ ] Quels identifiants étaient accessibles sur ce poste ?
- [ ] Quelles autres machines sont liées ?

**Remonter à la vraie origine.** L'arbre des processus ne monte pas toujours jusqu'au point de départ, parce que le premier maillon est parfois un composant normal de Windows. Le dernier parent visible donne alors la piste à suivre :

| Dernier parent visible | Origine probable | Où chercher |
|---|---|---|
| `explorer.exe` | La personne a cliqué, ou collé une commande | Téléchargements, historique du navigateur, clé `RunMRU` |
| `services.exe` | Un service, parfois lancé à distance | 7045, puis 4624 type 3 juste avant |
| `svchost.exe` (Planificateur) | Une tâche planifiée | 4698, journal TaskScheduler |
| `wmiprvse.exe` | Une commande WMI, souvent distante | 4624 type 3, journal WMI-Activity |
| `outlook.exe`, `winword.exe` | Un message ou un document | Passerelle de messagerie, dossier temporaire |

Pour les gestes sur le poste lui-même, voir [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md) et [Réponse à incident sous Windows (Windows Incident Response)](../../../../it/windows/reponse-a-incident-sous-windows-windows-incident-response/index.md).

---
