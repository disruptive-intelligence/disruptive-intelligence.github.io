---
title: Annexes
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

## Annexe A — Le premier geste par type d'alerte

| Alerte | Premier geste | Question décisive | Chapitre |
|---|---|---|---|
| Trojan bloqué dans `Downloads` | Relever l'origine | A-t-il été lancé ? | 20 |
| Fichier trouvé par l'analyse de nuit | Regarder la date de création | A-t-il servi depuis ? | 21 |
| Clé USB | Faire retirer et garder la clé | Où a-t-elle été branchée ? | 22 |
| Malware exécuté | **Isoler** | Quel compte, quels droits ? | 23 |
| Crack, PUA | Installé ou téléchargé ? | L'antivirus a-t-il été coupé ? | 24 |
| PowerShell, Office, LOLBin | Lire le **parent** | Qui a écrit ce script ? | 25 |
| ClickFix | **Isoler** si exécuté | Qu'a-t-il collé ? | 26 |
| Infostealer | **Isoler et révoquer** | Quels comptes sur ce poste ? | 27 |
| Outil d'accès distant | Session en cours ? | Est-il autorisé ? | 28 |
| Rançongiciel | **Appeler et couper** | Les sauvegardes sont-elles protégées ? | 29 |
| Antivirus coupé, agent muet | Machine active ailleurs ? | Qui l'a coupé ? | 30 |
| Phishing signalé | Remercier, récupérer le `.eml` | Qui d'autre l'a reçu ? | 31 |
| Mot de passe saisi | **Révoquer et réinitialiser** | La MFA a-t-elle été validée ? | 32 |
| Pièce jointe ouverte | Chercher les processus enfants | A-t-elle lancé quelque chose ? | 33 |
| Domaine ou C2 bloqué | Trouver le **processus** | Réessaie-t-il ? | 34 |
| Transfert inhabituel | Rester neutre, qualifier les données | Humain ou outil ? | 35 |
| Connexion suspecte | Appeler l'utilisateur | Appareil connu ? | 36 |
| Boîte compromise | **Révoquer**, lire les règles | Un RIB a-t-il circulé ? | 37 |
| Échecs en rafale | Un compte ou plusieurs ? | Une réussite a-t-elle suivi ? | 38 |
| Ajout à un groupe admin | Appeler l'auteur | Qui l'a demandé ? | 39 |
| Accès à LSASS | **Isoler** | Qui s'est connecté ici ? | 40 |
| Mouvement latéral | **Isoler source et cible** | Combien de machines ? | 41 |


## Annexe B — Journaux et événements à connaître

| Source | Chemin | Événements utiles |
|---|---|---|
| **Sécurité** | `C:\Windows\System32\winevt\Logs\Security.evtx` | 4624, 4625, 4672, 4688, 4698, 4720, 4732, 4740, 5140, 1102 |
| **Système** | `C:\Windows\System32\winevt\Logs\System.evtx` | 7045 (service installé), 104 (journal effacé) |
| **Defender** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Windows Defender%4Operational.evtx` | 1116 à 1119, 5001, 5007, 5013 |
| **PowerShell** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-PowerShell%4Operational.evtx` | 4103, 4104 |
| **Sysmon** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Sysmon%4Operational.evtx` | 1, 3, 6, 10, 11, 13, 22 |
| **Disques et USB** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Partition%4Diagnostic.evtx` | 1006 |
| **Tâches planifiées** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-TaskScheduler%4Operational.evtx` | 106 (créée), 200 (lancée). Souvent désactivé |
| **Transferts BITS** | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Bits-Client%4Operational.evtx` | 59 (transfert lancé, avec l'URL) |


## Annexe C — Modèles prêts à copier

### Message à l'utilisateur : poste isolé

```text
Bonjour,
Notre outil de sécurité a détecté une activité anormale sur votre ordinateur.
Par précaution, nous l'avons coupé du réseau à [heure].

Merci de :
 - ne pas l'éteindre et ne rien supprimer ;
 - ne pas brancher de clé USB ;
 - garder votre téléphone à portée : [nom] vous appelle dans [délai].

Vous n'avez rien à craindre. Votre aide est précieuse pour comprendre ce qui s'est passé.
```


### Message à l'utilisateur : signalement de phishing

```text
Bonjour,
Merci pour votre signalement : ce message était bien frauduleux.
Nous l'avons retiré des boîtes et bloqué son lien.
Si vous aviez cliqué ou saisi un mot de passe, appelez-nous tout de suite au [numéro].
```


### Escalade

```text
OBJET      [MAJEUR] Exécution confirmée et connexion externe, PC-042
QUOI       Programme malveillant lancé par l'utilisateur, connexion établie vers [domaine]
DEPUIS     29/12 à 09:38, détecté à 09:40
SUR QUOI   1 poste, compte standard. Recherche sur le parc en cours
DÉJÀ FAIT  Poste isolé 09:48. Compte bloqué 09:52. Journaux collectés
DEMANDE    Analyse du fichier, et accord pour réinitialiser les comptes de service
INCONNU    Données sorties ou non
```


### Demande d'exclusion

```text
OBJET EXCLU    SHA-256 ou éditeur signé (pas un dossier, pas une extension)
POURQUOI       Détection X sur l'application Y, version Z
PREUVE         Signature vérifiée, confirmation de l'éditeur, référence du dossier
PORTÉE         Groupe de postes concerné
FIN            Date de retrait
RESPONSABLE    Nom de la personne qui l'a demandée et de celle qui l'a validée
```



## Annexe D — Actions qui modifient un système

À lancer avec l'accord requis, après collecte des preuves.

| But | Commande |
|---|---|
| Analyse complète Defender | `Start-MpScan -ScanType FullScan` |
| Mettre à jour les signatures | `Update-MpSignature` |
| Lister la quarantaine | `& "$env:ProgramFiles\Windows Defender\MpCmdRun.exe" -Restore -ListAll` |
| Arrêter un processus | `Stop-Process -Id <PID> -Force` |
| Désactiver une tâche | `Disable-ScheduledTask -TaskName '<nom>' -TaskPath '<chemin>'` |
| Couper une carte réseau | `Disable-NetAdapter -Name '<nom>'` |
| Désactiver un compte AD | `Disable-ADAccount -Identity <compte>` |
| Forcer un changement de mot de passe | `Set-ADUser <compte> -ChangePasswordAtLogon $true` |
| Révoquer les sessions Entra ID | `Revoke-MgUserSignInSession -UserId <UPN>` |

Malgré son nom, `-Restore -ListAll` ne fait que lister.


## Annexe E — Glossaire

| Terme | Définition |
|---|---|
| **AitM** | Phishing par relais qui vole la session après la MFA |
| **AMSI** | Interface Windows qui montre les scripts à l'antivirus avant leur exécution |
| **C2** | Serveur de commande de l'attaquant |
| **ClickFix** | Fausse page qui fait coller une commande par l'utilisateur |
| **EDR** | Outil qui enregistre et analyse l'activité d'un poste, et permet d'y répondre |
| **EPP** | Suite de protection du poste, antivirus compris |
| **Infostealer** | Malware qui vole mots de passe et cookies |
| **IPS** | Blocage d'attaques au niveau du réseau |
| **LOLBin** | Programme légitime de Windows détourné |
| **MotW** | Étiquette que Windows pose sur les fichiers venus d'Internet |
| **Persistance** | Mécanisme qui relance un programme après redémarrage |
| **PUA** | Application potentiellement indésirable |
| **RMM** | Outil d'administration et de prise en main à distance |
| **SID** | Identifiant unique d'un compte Windows |
| **T0** | Heure de référence de l'enquête |
| **UAC** | Demande de confirmation avant une action d'administrateur |


## Annexe F — Pour aller plus loin

| Besoin | Cours ou fiche |
|---|---|
| Le métier, le SIEM, les règles | [Analyste SOC](../analyste-soc/index.md) |
| Conduire un incident | [Réponse à incident](../reponse-a-incident/index.md) |
| Exploiter l'EDR en profondeur | [DFIR avec l'EDR](../../forensic/dfir-avec-l-edr/index.md) et [EDR & XDR — détection, analyse et règles](../edr-xdr-detection-analyse-et-regles/index.md) |
| Forensique du poste et de la mémoire | [Investigation numérique (forensic)](../../forensic/investigation-numerique-forensic/index.md) |
| Journaux Windows et Sysmon | [Analyse des journaux d'événements Windows (Event Logs)](../../../it/windows/analyse-des-journaux-d-evenements-windows-event-logs/index.md) et [Sysmon et ETW](../../../it/windows/sysmon-et-etw/index.md) |
| Journaux réseau | [Analyse des journaux réseau (Network Log Analysis)](../../../it/reseau/analyse-des-journaux-reseau-network-log-analysis/index.md) |
| Comprendre la manipulation | [HUMINT & social engineering](../../osint/humint-social-engineering/index.md) |
| Conseils à transmettre aux utilisateurs | [Cybersécurité du quotidien](../../concepts/cybersecurite-du-quotidien/index.md) |
