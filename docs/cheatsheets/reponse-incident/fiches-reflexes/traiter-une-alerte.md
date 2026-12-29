---
title: "Traiter une alerte (antivirus, EDR, messagerie, identité)"
cours:
  - library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/index.md
besoin: "Traiter une alerte de l'antivirus, de l'EDR ou de la messagerie"
---
# Traiter une alerte

Du premier regard à la clôture. Objectif : un premier avis en **10 à 15 minutes**.

```
Relever → Réelle ? → Exécutée ? → Active ? → Ailleurs ? → Agir → Clore
```

## 1. Relever les dix champs

- [ ] Date et heure, avec le fuseau (console souvent en UTC)
- [ ] Machine : poste, serveur, contrôleur de domaine
- [ ] Utilisateur : standard, administrateur, compte de service
- [ ] Nom de la détection
- [ ] Module : fichier, comportement, réseau, script
- [ ] Chemin complet
- [ ] SHA-256
- [ ] Processus à l'origine et ligne de commande
- [ ] Action prise : quarantaine, bloqué, **laissé**, échec
- [ ] Première apparition, nombre de machines

## 2. Répondre aux quatre questions

| Question | Non | Oui, ou doute |
|---|---|---|
| **Réelle ?** | Faux positif prouvé : corriger la détection | Continuer |
| **Exécutée ?** | Supprimer, trouver l'origine, clore | Enquêter |
| **Encore active ?** | Continuer | **Isoler**, bloquer le compte |
| **Présente ailleurs ?** | Nettoyer ou réinstaller | **Escalader** |

!!! warning "Bloqué ne veut pas dire terminé"
    Une alerte de comportement, de script ou de réseau prouve qu'un programme **tournait**. *Left alone*,
    *No action* et *Allow* veulent dire que **rien n'a été fait**.

## 3. Trouver le premier geste

### Sur le poste

| Alerte | Premier geste | Question décisive | Procédure |
|---|---|---|---|
| Trojan bloqué dans `Downloads` | Relever l'adresse d'origine | A-t-il été lancé ? | [Ch. 20](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-20-trojan-bloque-au-telechargement) |
| Fichier trouvé par l'analyse de nuit | Regarder la date de création | A-t-il servi depuis ? | [Ch. 21](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-21-menace-trouvee-par-une-analyse-planifiee) |
| Clé USB | Faire retirer et garder la clé | Où a-t-elle été branchée ? | [Ch. 22](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-22-lantivirus-reagit-a-une-cle-usb) |
| Malware exécuté | **Isoler** | Quel compte, quels droits ? | [Ch. 23](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-23-malware-execute-sur-le-poste) |
| Crack, PUA | Installé ou seulement téléchargé ? | L'antivirus a-t-il été coupé ? | [Ch. 24](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-24-crack-logiciel-indesirable-outil-de-piratage) |
| PowerShell, Office, LOLBin | Lire le **parent** | Qui a écrit ce script ? | [Ch. 25](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-25-powershell-office-ou-outil-windows-detourne) |
| ClickFix | **Isoler** si exécuté | Qu'a-t-il collé ? | [Ch. 26](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-26-clickfix-lutilisateur-a-colle-une-commande) |
| Infostealer | **Isoler et révoquer** | Quels comptes sur ce poste ? | [Ch. 27](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-27-infostealer-le-vol-de-mots-de-passe-et-de-cookies) |
| Outil d'accès distant | Session en cours ? | Est-il autorisé ? | [Ch. 28](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-28-outil-dacces-distant-et-faux-support) |
| Rançongiciel | **Appeler et couper** | Les sauvegardes sont-elles protégées ? | [Ch. 29](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-29-rancongiciel-les-premieres-minutes) |
| Antivirus coupé, agent muet | Machine active ailleurs ? | Qui l'a coupé ? | [Ch. 30](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/04-partie-iv-procedures-le-poste-de-travail.md#chapitre-30-protection-desactivee-exclusion-ajoutee-agent-muet) |

### Messagerie, web, réseau

| Alerte | Premier geste | Question décisive | Procédure |
|---|---|---|---|
| Phishing signalé | Remercier, récupérer le `.eml` | Qui d'autre l'a reçu ? | [Ch. 31](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-31-phishing-signale-personne-na-clique) |
| Mot de passe saisi | **Révoquer et réinitialiser** | La MFA a-t-elle été validée ? | [Ch. 32](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-32-lutilisateur-a-clique-ou-saisi-son-mot-de-passe) |
| Pièce jointe ouverte | Chercher les processus enfants | A-t-elle lancé quelque chose ? | [Ch. 33](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-33-piece-jointe-ouverte) |
| Domaine ou C2 bloqué | Trouver le **processus** | Réessaie-t-il ? | [Ch. 34](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-34-domaine-malveillant-ou-c2-bloque) |
| Transfert inhabituel | Rester neutre, qualifier les données | Humain ou outil ? | [Ch. 35](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-35-transfert-de-donnees-inhabituel) |

### Identité et Active Directory

| Alerte | Premier geste | Question décisive | Procédure |
|---|---|---|---|
| Connexion suspecte | Appeler l'utilisateur | Appareil connu ? | [Ch. 36](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-36-connexion-suspecte) |
| Boîte compromise | **Révoquer**, lire les règles | Un RIB a-t-il circulé ? | [Ch. 37](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-37-boite-aux-lettres-compromise) |
| Échecs en rafale | Un compte ou plusieurs ? | Une réussite a-t-elle suivi ? | [Ch. 38](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-38-echecs-dauthentification-en-rafale) |
| Ajout à un groupe admin | Appeler l'auteur | Qui l'a demandé ? | [Ch. 39](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-39-compte-cree-ou-ajoute-a-un-groupe-dadministration) |
| Accès à LSASS | **Isoler** | Qui s'est connecté ici ? | [Ch. 40](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-40-vol-didentifiants-dans-lsass) |
| Mouvement latéral | **Isoler source et cible** | Combien de machines ? | [Ch. 41](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/06-partie-vi-procedures-identite-et-active-directory.md#chapitre-41-mouvement-lateral) |

## 4. Vérifier sur le poste (sans EDR)

Du T0 − 15 minutes au T0 + 15 minutes, dans une console administrateur.

Détections et actions de Microsoft Defender :

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Windows Defender/Operational'; Id=1116,1117,1118,1119} |
  Select-Object TimeCreated, Id, Message | Format-List
```

Processus en cours, avec parent et ligne de commande :

```powershell
Get-CimInstance Win32_Process | Select-Object CreationDate, ProcessId, ParentProcessId, Name, CommandLine |
  Sort-Object CreationDate -Descending | Out-GridView
```

Trace d'exécution d'un fichier (Prefetch) :

```powershell
Get-ChildItem C:\Windows\Prefetch -Filter '*FACTURE*' | Select-Object Name, CreationTime, LastWriteTime
```

Origine d'un fichier téléchargé :

```powershell
Get-Content .\facture.zip -Stream Zone.Identifier
```

Fichier suspect, mail ou lien à examiner : [Analyser un mail, une pièce jointe ou un lien](analyser-mail-piece-jointe-lien.md).

## 5. Isoler ou non

| Isoler tout de suite | Vérifier d'abord |
|---|---|
| Exécution confirmée d'un malware | Fichier bloqué sans exécution |
| Connexion vers un serveur de commande (C2) | Détection dans le cache du navigateur |
| Chiffrement ou suppression en masse | PUA, publicité |
| Protection désactivée sans explication | Serveur critique : appeler le responsable dans la minute |

- [ ] Par l'EDR, sinon commutateur ou pare-feu, sinon câble **et** Wi-Fi
- [ ] Machine laissée **allumée**
- [ ] Sessions du compte révoquées si un mot de passe ou un cookie a pu partir

## 6. Escalader sans attendre si

- [ ] un serveur, un contrôleur de domaine ou un compte à privilèges est touché ;
- [ ] plusieurs machines montrent la même chose ;
- [ ] une connexion vers un C2 ou une prise de contrôle est confirmée ;
- [ ] des données ont pu sortir, ou il y a chiffrement ;
- [ ] une heure est passée sans réponse claire.

## 7. Clore

- [ ] L'**origine** est connue
- [ ] L'**exécution** est tranchée, preuve à l'appui
- [ ] La **persistance** a été recherchée
- [ ] Le **parc** a été interrogé sur 30 jours
- [ ] Les **comptes** exposés sont traités
- [ ] Le ticket sépare les faits des hypothèses

## Vue d'ensemble : où regarder

| Je cherche | Journal | Événements |
|---|---|---|
| Détection et action de Defender | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Windows Defender%4Operational.evtx` | 1116 à 1119 |
| Protection coupée, exclusion ajoutée | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Windows Defender%4Operational.evtx` | 5001, 5007, 5013 |
| Processus lancé | `C:\Windows\System32\winevt\Logs\Security.evtx` | 4688 |
| Script PowerShell décodé | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-PowerShell%4Operational.evtx` | 4104 |
| Service installé | `C:\Windows\System32\winevt\Logs\System.evtx` | 7045 |
| Clé USB branchée | `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Partition%4Diagnostic.evtx` | 1006 |
| Échec de connexion, verrouillage | `C:\Windows\System32\winevt\Logs\Security.evtx` | 4625, 4740 |
| Ajout à un groupe | `C:\Windows\System32\winevt\Logs\Security.evtx` | 4728, 4732, 4756 |

*D'après mon cours [Traiter les alertes de sécurité au quotidien](../../../library/cyber/detection/traiter-les-alertes-de-securite-au-quotidien/index.md).*
