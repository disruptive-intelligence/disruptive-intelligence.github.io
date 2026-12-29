---
title: 'Annexe B — Event IDs Windows : référence rapide'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

Cette table se consulte plus qu'elle ne s'apprend. Les événements marqués « Sysmon » n'existent que si l'outil est installé et configuré pour les enregistrer ; plusieurs événements du journal Security demandent aussi que l'audit correspondant soit activé.

| Event ID | Journal | Description | Ce que le SOC y cherche | Faux positifs courants |
|----------|--------|-------------|-------------------|-------------|
| **4624** | Security | Connexion réussie | Qui, d'où, quel type (3 réseau, 10 RDP) | Comptes de service |
| **4625** | Security | Échec de connexion | Force brute, pulvérisation | Mot de passe périmé dans une application |
| **4634, 4647** | Security | Fermeture de session | Durée de la session | — |
| **4648** | Security | Identifiants explicites | Lien entre deux machines | `runas`, tâches |
| **4662** | Security | Accès à un objet de l'annuaire | DCSync | Contrôleurs, synchronisation Entra |
| **4672** | Security | Privilèges d'administration | Compte ordinaire devenu privilégié | Administrateurs, compte système |
| **4688** | Security | Processus créé | Commande suspecte | Scripts d'administration |
| **4698, 4702** | Security | Tâche planifiée créée, modifiée | Persistance | Outils de déploiement |
| **4720, 4722, 4724** | Security | Compte créé, activé, mot de passe réinitialisé | Persistance | Arrivées, assistance |
| **4728, 4732, 4756** | Security | Ajout à un groupe global, local, universel | Élévation | Demande documentée |
| **4740** | Security | Compte verrouillé | Force brute | Téléphone avec un ancien mot de passe |
| **4768** | Security | Ticket Kerberos initial | AS-REP Roasting (pré-authentification `0`) | Comptes anciens |
| **4769** | Security | Ticket de service | Kerberoasting : beaucoup de services différents | Usage normal |
| **4776** | Security | Validation NTLM | NTLM inattendu | Vieilles applications |
| **5136** | Security | Objet de l'annuaire modifié | Stratégie de groupe piégée | Changement prévu |
| **5140, 5145** | Security | Accès à un partage | `ADMIN$`, `C$` | Déploiement |
| **1102** | Security | Journal effacé | Traces supprimées | Presque aucun |
| **7045** | System | Service installé | PsExec, persistance | Installation de logiciel |
| **104** | System | Autre journal effacé | Traces supprimées | Maintenance |
| **4104** | PowerShell/Operational | Script exécuté, en clair | Commande décodée | Scripts d'administration |
| **21, 22, 24, 25** | TerminalServices-LocalSessionManager | Session RDP ouverte, bureau, déconnexion, reconnexion | Accès distant | Administration |
| **1149** | TerminalServices-RemoteConnectionManager | Connexion RDP arrivée jusqu'à l'authentification | Adresse source | Administration |
| **1116, 1117** | Windows Defender | Menace détectée, action menée | Ce que l'antivirus a fait | Outils d'administration |
| **5001, 5007** | Windows Defender | Protection coupée, réglage modifié | Sabotage, exclusion ajoutée | Stratégie de l'entreprise |
| **1** | Sysmon | Processus créé | Arbre, empreinte, parent | Volume |
| **3** | Sysmon | Connexion réseau | Quel programme parle à qui | Volume |
| **7** | Sysmon | DLL chargée | DLL détournée | DLL légitimes |
| **8** | Sysmon | Fil créé dans un autre processus | Injection | Outils de sécurité |
| **10** | Sysmon | Accès à un processus | Lecture de LSASS | Antivirus, EDR |
| **11** | Sysmon | Fichier créé | Dépôt de malware | Usage normal |
| **13** | Sysmon | Registre modifié | Persistance | Installations |
| **22** | Sysmon | Requête DNS | Domaine par programme | Volume |

---
