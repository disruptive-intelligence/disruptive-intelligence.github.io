---
title: Annexes
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - index.md
---

## Annexe A — Où trouver quoi

Cette carte résume le cours. On y entre par la question, et non par le nom de l'artefact.

| Question | Premier artefact | Confirmation | Chapitre |
|---|---|---|---|
| Ce fichier était-il là ? | MFT | Amcache, ShimCache | 8, 10 |
| D'où vient-il ? | Marque du web | Historique du navigateur | 8, 11 |
| A-t-il été lancé ? | Prefetch | UserAssist, BAM, PCA, 4688 | 10 |
| Combien de fois ? | Prefetch | UserAssist | 10 |
| Par quel compte ? | BAM, 4688 | UserAssist, SRUM | 10 |
| Avec quelle commande ? | 4688, Sysmon 1 | Historique PowerShell, 4104, RunMRU | 10, 12 |
| Quels documents ont été ouverts ? | Raccourcis | Jump Lists, RecentDocs | 11 |
| Quels dossiers ont été vus ? | ShellBags | Jump Lists de l'explorateur | 11 |
| Quelle clé USB ? | USBSTOR | `setupapi.dev.log`, raccourcis | 11 |
| Quel volume est parti ? | SRUM | Journaux du réseau | 10 |
| Qui s'est connecté ? | 4624 | Journaux du Bureau à distance | 12, 15 |
| Peut-il revenir ? | Autoruns | Tâches, services, comptes | 13 |
| A-t-on effacé quelque chose ? | 1102, 104 | USN, numéros manquants | 8, 16 |
| Que se passait-il à l'instant T ? | Image mémoire | Relevé d'état | 6, 14 |


## Annexe B — Emplacements des fichiers

| Artefact | Emplacement |
|---|---|
| MFT | `C:\$MFT` |
| Journal USN | `C:\$Extend\$UsnJrnl`, flux `$J` |
| Ruches de la machine | `C:\Windows\System32\config\` |
| Ruches de l'utilisateur | `C:\Users\<compte>\NTUSER.DAT` et `AppData\Local\Microsoft\Windows\UsrClass.dat` |
| Amcache et bases d'inventaire | `C:\Windows\appcompat\Programs\` |
| PCA | `C:\Windows\appcompat\pca\` |
| Prefetch | `C:\Windows\Prefetch\` |
| SRUM | `C:\Windows\System32\sru\SRUDB.dat` |
| Journaux d'événements | `C:\Windows\System32\winevt\Logs\` |
| Tâches planifiées | `C:\Windows\System32\Tasks\` |
| Raccourcis et Jump Lists | `AppData\Roaming\Microsoft\Windows\Recent\` |
| Historique PowerShell | `AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\` |
| Dossier Démarrage | `AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup` |
| Corbeille | `C:\$Recycle.Bin\<SID>\` |
| Périphériques | `C:\Windows\INF\setupapi.dev.log` |
| Dépôt WMI | `C:\Windows\System32\wbem\Repository\` |


## Annexe C — Événements utiles, par question

| Question | Événements |
|---|---|
| Qui s'est connecté, et comment ? | 4624, 4625, 4634, 4647, 4648, 4672 |
| Depuis où, par le Bureau à distance ? | 1149, puis 21, 22, 23, 24, 25 |
| Quels programmes ont été lancés ? | 4688, Sysmon 1 |
| Quel programme a parlé au réseau ? | Sysmon 3 et 22 |
| Quel fichier a été créé, ou vieilli ? | Sysmon 11 et 2 |
| Quelle clé de registre a changé ? | Sysmon 12, 13 et 14 |
| Quel script a été exécuté ? | 4104 |
| Quel compte a été créé ou modifié ? | 4720, 4722, 4724, 4726, 4732, 4738 |
| Quelle tâche a été créée ? | 4698 ; dans TaskScheduler : 106, 140, 141, 200 |
| Quel service a été installé ? | 7045, 4697 |
| La machine était-elle allumée ? | 6005, 6006, 6008, 1074 |
| L'antivirus a-t-il réagi ou été modifié ? | 1116, 1117, 5001, 5007 |
| Un journal a-t-il été effacé ? | 1102, 104 |


## Annexe D — Modèles à recopier

### Journal d'enquête

```text
Affaire :                         Enquêteur :
Machine (nom, série) :            Demandeur et référence du mandat :
Fuseau de la machine :            Écart d'horloge mesuré :
Chiffrement :                     Clé de récupération obtenue (oui / non) :

Heure UTC | Action | Outil et version | Résultat | Empreinte SHA-256
```


### Fiche de scellé ou de remise

```text
Numéro de pièce :
Description (marque, modèle, numéro de série) :
Empreinte de l'image :
Remis par / à :              Date et heure UTC :          Signatures :
```


### Constatation

```text
Constatation n° :
Observation (ce que montre la trace, sans interprétation) :
Source (fichier, chemin, outil, ligne) :
Heure UTC :
Sources concordantes :
Autres explications examinées :
Conclusion et degré de confiance (établi / probable / possible) :
```



## Annexe E — En cas de problème

**« Le fichier est introuvable » avec `$MFT`.** Le signe dollar a été interprété par PowerShell. Écrire `'C:\$MFT'` entre apostrophes simples, ou protéger le signe avec un accent grave dans des guillemets doubles.

**Un outil Zimmerman ne démarre pas, ou signale une bibliothèque bloquée.** L'archive a été extraite par Windows et les fichiers portent la marque du web. La supprimer avec `Get-ChildItem C:\Outils\EZ -Recurse | Unblock-File`, ou extraire de nouveau avec 7-Zip. Vérifier aussi que .NET 10 est installé.

**Le tableau produit est vide.** Lire d'abord les messages de la console : l'outil indique les fichiers ignorés. Vérifier ensuite que les droits d'administrateur ont été donnés, que le chemin est bon, et que l'outil est à jour. Un format récent lu par un outil ancien donne souvent un résultat vide sans erreur visible.

**La ruche est « sale ».** Les fichiers `.LOG1` et `.LOG2` manquent à côté. Les recopier depuis la collecte.

**Le Prefetch est vide.** Vérifier que le service SysMain fonctionne avec `Get-Service SysMain`, et que l'on n'est pas sur un serveur. Dans une VM neuve, lancer quelques programmes et patienter une dizaine de secondes.

**SRUM ne montre pas le programme.** La base est vidée environ une fois par heure. Laisser la machine allumée plus longtemps avant de collecter.

**L'Amcache ne contient pas le programme.** L'inventaire est en partie fait par une tâche de maintenance. Attendre, redémarrer, puis collecter de nouveau. Penser aux bases `Inventory*.db`.

**Volatility ne trouve pas les symboles.** Donner un accès à Internet le temps du premier lancement, ou télécharger le paquet de symboles depuis le dépôt du projet.

**WinPmem est refusé.** L'intégrité de la mémoire ou l'antivirus bloque le pilote. Utiliser un autre outil, ou capturer depuis l'hyperviseur.

**Les événements 4688 n'ont pas de ligne de commande.** Le réglage n'agit que sur les programmes lancés après son activation. Contrôler la valeur du registre et relancer l'essai.

**Les heures ne correspondent pas.** Un écart d'exactement une ou deux heures est un problème de fuseau. Un écart de quelques minutes est un problème d'horloge.


## Annexe F — Glossaire

- **Artefact** : trace laissée par le fonctionnement normal du système.
- **BAM** : service de Windows qui note la dernière exécution des programmes, par compte.
- **Corroborer** : confirmer un fait par une source indépendante.
- **DFIR** : *Digital Forensics and Incident Response*, l'enquête numérique appliquée à la réponse à incident.
- **Empreinte** : suite de caractères calculée à partir d'un fichier, qui change si le fichier change.
- **Flux secondaire (ADS)** : contenu supplémentaire attaché à un fichier NTFS, invisible dans l'explorateur.
- **Image** : copie complète d'un disque ou de la mémoire dans un fichier.
- **Logon ID** : numéro d'une session Windows, valable jusqu'au redémarrage.
- **Marque du web** : flux `Zone.Identifier` qui indique l'origine d'un téléchargement.
- **MFT** : table principale du système de fichiers NTFS.
- **Mouvement latéral** : passage de l'attaquant d'une machine à une autre.
- **Persistance** : mécanisme qui permet de revenir après un redémarrage.
- **Pivoter** : chercher partout un élément que l'on vient de découvrir.
- **Prefetch** : fichiers créés par Windows pour accélérer le lancement des programmes.
- **Ruche** : fichier contenant une partie du registre.
- **ShellBags** : réglages d'affichage des dossiers, qui prouvent qu'ils ont été ouverts.
- **SID** : identifiant unique d'un compte ou d'un groupe.
- **SRUM** : base de Windows qui mesure la consommation des applications.
- **Timestomping** : falsification des dates d'un fichier.
- **Triage** : collecte rapide des fichiers les plus utiles.
- **USN** : journal des changements du système de fichiers.
- **UTC** : heure de référence mondiale, utilisée dans toute l'enquête.


## Annexe G — Pour aller plus loin

Dans la bibliothèque, [Investigation numérique (forensic)](../investigation-numerique-forensic/index.md) couvre les autres systèmes, le droit et la preuve ; [Réponse à incident sous Windows (Windows Incident Response)](../../../it/windows/reponse-a-incident-sous-windows-windows-incident-response/index.md) donne les gestes à chaud ; [Sysmon et ETW](../../../it/windows/sysmon-et-etw/index.md) approfondit la journalisation ; [Outils de threat hunting](../../detection/outils-de-threat-hunting/index.md) montre comment chercher les mêmes traces sur tout un parc.

En ligne, quatre ressources font référence.

- L'affiche *Windows Forensic Analysis* du SANS, qui classe les artefacts par question : [page de l'affiche](https://www.sans.org/posters/windows-forensic-analysis/).
- La documentation des outils d'Eric Zimmerman et leur journal des modifications : [page des outils](https://ericzimmerman.github.io/) et [modifications](https://ericzimmerman.github.io/changelog/).
- La base ATT&CK du MITRE, pour nommer et classer les techniques : [matrice Windows](https://attack.mitre.org/matrices/enterprise/windows/).
- Les travaux de l'ANSSI, dont l'étude détaillée de l'Amcache et l'outil de collecte [DFIR-ORC](https://github.com/DFIR-ORC/dfir-orc).
