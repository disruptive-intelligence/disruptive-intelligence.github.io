---
title: Chapitre 25 — Investigation des mécanismes de persistance
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VI — Forensic spécialisé
  - index.md
---

Ce chapitre est une référence transversale : l'éradication post-incident (cours IR, Ch.27) nécessite d'avoir identifié TOUS les mécanismes de persistance de l'attaquant. En oublier un seul, c'est le revoir trois semaines plus tard, prévenu et plus discret.

Trois règles guident ce travail. La première est de **collecter avant de supprimer** : le fichier, la clé, le XML de la tâche, avec leur date et leur empreinte. La deuxième est de **supprimer partout en même temps**. Une éradication au fil de l'eau avertit l'attaquant et lui laisse le temps de changer d'accès. La troisième est de **comparer à une référence** : un poste sain du même modèle fait ressortir ce qui est en trop.

**Persistance Windows — registre :** Run/RunOnce, Winlogon (Userinit, Shell), Image File Execution Options (Debugger), AppInit_DLLs, et les clés de registre de services (voir Ch.12 pour le détail). **Persistance Windows — système :** Scheduled Tasks (Event ID 4698, fichiers XML dans `C:\Windows\System32\Tasks\`), services Windows (Event ID 7045, clé registre `HKLM\SYSTEM\CurrentControlSet\Services`), WMI Event Subscriptions (persistance via des événements WMI — très discrète, détectable via `Get-CimInstance -Namespace root/subscription -ClassName __EventConsumer`), DLL hijacking (une DLL malveillante est placée dans un répertoire prioritaire du DLL search order), COM object hijacking (redirection d'un objet COM légitime vers un exécutable malveillant), et Startup folder (`C:\Users\<user>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\`).

**Persistance Linux :** crontab (utilisateur et système), systemd timers, scripts dans `/etc/init.d/`, modification de `.bashrc`/`.profile` (exécution de code au login), SSH authorized_keys (ajout de clé non autorisée — le mécanisme le plus courant), modules noyau malveillants (chargés via insmod), et LD_PRELOAD (injection de bibliothèque partagée). Moins connus : modules PAM modifiés (mot de passe universel), règles udev, générateurs systemd, services au niveau de l'utilisateur, programmes eBPF, scripts de maintenance des paquets.

**Persistance cloud :** app registrations avec secrets (OAuth tokens persistants qui survivent au reset du mot de passe), service principals avec des permissions excessives, et IAM users/roles avec des access keys — tous survivent aux resets de mots de passe des comptes utilisateur classiques. À vérifier aussi : méthode MFA ajoutée par l'attaquant, appareil enregistré, identité fédérée ajoutée à une application, domaine fédéré, règle de transfert, invité externe, rôle AWS qui fait confiance à un compte inconnu.

**De la trace à l'éradication.** Pour chaque mécanisme, il faut savoir comment l'attaquant l'installe, quels artefacts il laisse et comment le retirer complètement.

| Mécanisme | Trace | Éradication |
|---|---|---|
| **Clé Run** | Registre (date de la clé), Sysmon 13 | Supprimer la valeur et le fichier visé |
| **Tâche planifiée** | 4698, XML, `TaskCache` dans SOFTWARE | Supprimer la tâche. Vérifier les tâches sans descripteur de sécurité, invisibles à l'écran |
| **Service** | 7045, 4697, clé `Services` | Supprimer service et binaire |
| **Abonnement WMI** | WMI-Activity 5861, `OBJECTS.DATA` | Supprimer filtre, consommateur **et** liaison |
| **BITS** | Journal Bits-Client | Annuler la tâche de transfert |
| **DLL détournée** | Sysmon 7, DLL non signée près d'un programme signé | Supprimer, corriger le chemin ou le droit d'écriture |
| **Clé SSH** | Date du fichier, auditd | Retirer la clé, renouveler celles du compte |
| **Module PAM modifié** | `rpm -Va`, `debsums` | Réinstaller le serveur |
| **Compte AD, ACL, GPO** | 4720, 5136, ADTimeline | Restaurer les droits, revoir `AdminSDHolder` |
| **Application OAuth** | Journal d'audit Entra | Révoquer le consentement, supprimer les secrets |
| **Clé AWS** | `CreateAccessKey` | Désactiver, révoquer les sessions |

L'outil **Autoruns** (Sysinternals) et les hunts Velociraptor sont les méthodes les plus complètes pour inventorier les points de persistance sur une machine Windows. Les lancer aussi sur une image montée hors ligne : un rootkit ne peut alors rien cacher.

> **Et si l'on ne trouve pas tout ?** Pour un contrôleur de domaine, un hyperviseur ou un équipement réseau compromis, reconstruire est plus sûr que nettoyer.

---
