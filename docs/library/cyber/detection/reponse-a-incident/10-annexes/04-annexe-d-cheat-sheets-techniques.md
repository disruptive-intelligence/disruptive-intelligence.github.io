---
title: Annexe D — Cheat sheets techniques
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

## Event IDs Windows critiques pour l'IR

| Event ID | Source | Signification IR |
|----------|--------|-----------------|
| 4624 | Security | Authentification réussie — types de logon : 2 (interactif), 3 (réseau), 10 (RDP) |
| 4625 | Security | Authentification échouée — volume élevé = brute force ou password spraying |
| 4648 | Security | Logon avec credentials explicites — indicateur de mouvement latéral |
| 4672 | Security | Attribution de privilèges spéciaux — accès administrateur |
| 4688 | Security | Création de processus — nécessite l'activation de la ligne de commande |
| 4698 | Security | Création de tâche planifiée — mécanisme de persistence fréquent |
| 4720 | Security | Création de compte — activité de backdoor account |
| 4728/4732/4756 | Security | Ajout de membre à un groupe de sécurité global, local ou universel |
| 4768 | Security | Demande de ticket initial (TGT) — à rapprocher des 4769 |
| 4769 | Security | Demande de ticket de service — RC4 (0x17) en nombre depuis un compte = Kerberoasting probable |
| 4662 | Security | Opération sur objet AD — avec GUID de réplication = DCSync |
| 5136 | Security | Modification d'objet DS — modification de GPO ou d'attribut AD |
| 5140/5145 | Security | Accès à un partage réseau / vérification d'accès à un fichier partagé |
| 1102 | Security | Journal effacé |
| 7045 | System | Installation de service — persistance, PsExec |
| 4103 | PowerShell | Module logging — commandes exécutées et leurs paramètres |
| 4104 | PowerShell | Script block logging — contenu des scripts PowerShell exécutés |

## Commandes Volatility 3 essentielles

La liste des modules évolue. `vol -h` affiche ceux de la version installée.

```bash
# Processus : liste, arbre, lignes de commande
vol -f memoire.raw windows.pslist
vol -f memoire.raw windows.pstree
vol -f memoire.raw windows.cmdline

# Connexions réseau
vol -f memoire.raw windows.netscan

# Bibliothèques et objets ouverts par un processus
vol -f memoire.raw windows.dlllist --pid 1234
vol -f memoire.raw windows.handles --pid 1234

# Zones mémoire suspectes : à confirmer, les faux positifs sont courants
vol -f memoire.raw windows.malware.malfind

# Empreintes des mots de passe des comptes locaux (preuve sensible)
vol -f memoire.raw windows.registry.hashdump

# Tâches planifiées et services
vol -f memoire.raw windows.registry.scheduled_tasks
vol -f memoire.raw windows.svcscan
```


## Commandes KAPE essentielles

Une commande tient sur **une seule ligne**. Lancer KAPE depuis un support externe, avec une destination externe.

```powershell
# Triage courant
.\kape.exe --tsource C: --tdest E:\collecte\PC-214 --target KapeTriage --vhdx PC-214

# Collecte puis analyse automatique, sur le poste d'analyse
.\kape.exe --tsource F: --tdest E:\collecte\PC-214 --target KapeTriage --mdest E:\analyse\PC-214 --module !EZParser
```


> **Attention :** `--tflush` **vide** le dossier de destination avant de copier. Ne jamais l'utiliser vers un dossier qui contient déjà une collecte.

---
