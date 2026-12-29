---
title: 'Partie VI — Procédures : identité et active directory'
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

Ici, pas de fichier à analyser. L'attaquant se connecte **avec un vrai compte**. Le seul indice est l'écart avec l'habitude.


## Chapitre 36 — Connexion suspecte

**En bref** : voyage impossible, adresse anonyme, nouveau pays, jeton anormal. Beaucoup de faux positifs, mais les vrais sont graves.

### Vérifier d'abord

1. **Réussie ou échouée ?** Une tentative échouée relève du chapitre 38.
2. **Quel mode de validation ?** Mot de passe, MFA validée, ou « **MFA satisfaite par le jeton** » : aucune validation n'a été demandée.
3. **Quel appareil ?** Géré et conforme, ou inconnu.
4. **D'où ?** VPN d'entreprise, opérateur mobile, hébergeur, réseau d'anonymisation.

### Faux positif ou compromission ?

| Vers le faux positif | Vers la compromission |
|---|---|
| Sortie d'un VPN connu | IP d'hébergeur ou réseau d'anonymisation |
| Téléphone en itinérance | Navigateur ou système jamais vus |
| Appareil géré, navigateur habituel | Appareil inconnu |
| Géolocalisation approximative d'un opérateur | Activité **simultanée** dans deux pays |
| L'utilisateur confirme son déplacement | Règle de messagerie, MFA ajoutée juste après |

Appeler l'utilisateur **par téléphone** : « Vous êtes-vous connecté à 10 h 12 depuis tel pays ? ».

### Les quatre scénarios à connaître

| Scénario | Signe | Réponse |
|---|---|---|
| **Bombardement MFA** | Dix notifications, puis une acceptée | Mot de passe **déjà volé** : le changer ; activer la correspondance de numéro[^c36-nummatch] |
| **Relais AitM** | Connexion depuis un hébergeur, juste après un clic | Révoquer les sessions, chapitre 32 |
| **Vol de jeton** | Même session, autre adresse, autre navigateur | Révoquer, chercher l'infostealer (chapitre 27) |
| **Code d'appareil** | L'utilisateur a saisi un code sur une **vraie** page Microsoft | Voir ci-dessous |

### Le phishing par code d'appareil

Le *device code* sert à connecter un appareil sans clavier. L'attaquant génère un code, l'envoie sous un prétexte (réunion, document), et l'utilisateur le saisit sur `microsoft.com/devicelogin`, **la vraie page**. Sa connexion ouvre alors la session de l'attaquant. Dans la campagne décrite par Microsoft en avril 2026, l'attaquant enregistrait parfois un appareil dans les dix minutes.[^c36-devcode]

```kusto
// Microsoft Sentinel : connexions par code d'appareil
SigninLogs
| where TimeGenerated > ago(30d) and AuthenticationProtocol == "deviceCode"
| project TimeGenerated, UserPrincipalName, AppDisplayName, IPAddress, Location, ResultType
```


`ResultType` à `0` : connexion réussie. Si ce mode n'est pas utilisé, le **bloquer** par l'accès conditionnel.

### Décider et clore

- **Confirmée par l'utilisateur et cohérente** : vrai positif bénin.
- **Non reconnue** : contenir le compte (chapitre 32), puis contrôler la boîte (chapitre 37).
- **Utilisateur injoignable, signes concordants** : révoquer les sessions sans attendre. Il se reconnectera.

- [ ] Toutes les connexions depuis l'adresse suspecte examinées, **tous comptes confondus**
- [ ] MFA, appareils et applications vérifiés
- [ ] Risque marqué « confirmé » ou « écarté » dans la console : cela améliore les alertes suivantes

[^c36-nummatch]: Microsoft, [How number matching works in multifactor authentication push notifications](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-number-match)
[^c36-devcode]: Microsoft, [Inside an AI-enabled device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2026/04/06/ai-enabled-device-code-phishing-campaign-april-2026/), 6 avril 2026


## Chapitre 37 — Boîte aux lettres compromise

**En bref** : l'attaquant lit, attend et répond à la place de la victime. Son objectif est souvent un **virement**.

### Les signes

- Règle qui déplace des messages vers « Flux RSS », « Archive » ou un dossier au nom bizarre.
- Règle qui supprime les messages contenant « facture », « virement », « piratage ».
- Transfert automatique vers une adresse externe.
- Contacts qui reçoivent des messages que la victime n'a pas écrits.
- Messages envoyés introuvables dans « Éléments envoyés ».

### Enquêter

```powershell
# Exchange Online PowerShell, lecture seule
Get-InboxRule -Mailbox jean.dupont@entreprise.example -IncludeHidden |
  Select-Object Name, Enabled, From, SubjectContainsWords, MoveToFolder, ForwardTo, RedirectTo, DeleteMessage
Get-Mailbox jean.dupont@entreprise.example | Select-Object Forwarding*Address, DeliverTo*
```


Puis :

1. **Applications autorisées** par l'utilisateur : une application tierce garde l'accès après un changement de mot de passe.
2. **Délégations** sur la boîte.
3. **Messages envoyés** depuis la première connexion suspecte.
4. **Fils de discussion** contenant un RIB, une facture, un contrat.

### Contenir

1. [ ] Bloquer, révoquer, réinitialiser (chapitre 32).
2. [ ] Supprimer règles, transferts, délégations et applications illégitimes. **En garder une copie avant.**
3. [ ] Supprimer les méthodes MFA et appareils inconnus, réenregistrer la MFA.
4. [ ] Mettre les adresses de l'attaquant en **détection** plutôt qu'en blocage : le CERT-FR le recommande pour repérer d'autres comptes touchés.[^c37-rfxmsg]
5. [ ] **Appeler** la comptabilité et les contacts visés. Si un virement est parti, prévenir la **banque** immédiatement.

### Clore

- [ ] Période de compromission établie
- [ ] Destinataires des messages frauduleux prévenus
- [ ] Données personnelles exposées évaluées avec le délégué à la protection des données
- [ ] Transfert automatique vers l'extérieur interdit pour tous

[^c37-rfxmsg]: CERT-FR, fiches réflexes *Compromission d'un compte de messagerie*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-003/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-004/)


## Chapitre 38 — Échecs d'authentification en rafale

**En bref** : cinquante échecs, un compte verrouillé. Souvent un **vieux mot de passe enregistré** quelque part, parfois une attaque. La forme de la rafale fait la différence.

### Reconnaître la forme

| Forme | Signature | Nom |
|---|---|---|
| 1 compte, beaucoup d'essais | Même `TargetUserName` | **Force brute** |
| **Beaucoup de comptes**, 1 ou 2 essais chacun | Même source | **Pulvérisation** (*password spraying*) |
| Beaucoup de comptes, couples différents | Sources variées | **Bourrage d'identifiants** (*credential stuffing*) |
| 1 compte, échecs **réguliers**, même machine | Toutes les 5 minutes | Service, tâche ou téléphone avec un **ancien mot de passe** |

Dans le cloud, la pulvérisation représente plus de 99 % des tentatives d'accès initial relevées par Microsoft.[^c38-mddr]

### Lire l'échec

Événement **4625**, journal `C:\Windows\System32\winevt\Logs\Security.evtx`. Le champ `SubStatus` donne la raison.[^c38-e4625]

| Code | Sens | Lecture |
|---|---|---|
| `0xC0000064` | Compte inexistant | En série : quelqu'un **devine** des noms |
| `0xC000006A` | Mauvais mot de passe | Le compte existe |
| `0xC0000234` | Compte verrouillé | Chercher la source avec 4740 |
| `0xC0000072` | Compte désactivé | Ancien salarié, ou attaquant avec une vieille liste |
| `0xC0000193` | Compte expiré | Souvent un prestataire |
| `0xC000006F` | Hors des horaires autorisés | À recouper |

| Événement | Où le chercher | Utilité |
|---|---|---|
| **4625** | Machine **visée** | Échec, avec type de connexion et source |
| **4771**, **4776** | Contrôleur de domaine | Échec Kerberos, échec NTLM |
| **4740** | Contrôleur de domaine | Verrouillage, avec la **machine d'origine**[^c38-e4740] |

```powershell
# Sur un contrôleur de domaine : d'où viennent les verrouillages ?
Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4740; StartTime=(Get-Date).AddDays(-1) } |
  Select-Object TimeCreated, @{n='Compte';e={$_.Properties[0].Value}}, @{n='Machine';e={$_.Properties[1].Value}}
```


```text
index=wineventlog EventCode=4625 earliest=-1h
| stats count dc(TargetUserName) as comptes values(SubStatus) as raisons by IpAddress
| where comptes > 10
| sort - comptes
```


### La question qui compte

**Y a-t-il eu une réussite après les échecs ?** Chercher un **4624** depuis la même source, pour l'un des comptes visés.

### Décider

| Constat | Suite |
|---|---|
| Un poste, un utilisateur, juste après un changement de mot de passe | Vrai positif bénin : effacer l'ancien mot de passe enregistré, vérifier le téléphone |
| Compte de service, échecs réguliers | Corriger le service ou la tâche |
| Source **externe**, aucune réussite | Bloquer la source, vérifier la MFA |
| Source **interne**, plusieurs comptes | **Poste probablement compromis** : isoler la source, chapitre 23 |
| Réussite après la rafale | Compte compromis : chapitre 32, puis chapitre 36 |

### Clore

- [ ] Machine ou service à l'origine identifié
- [ ] Aucune réussite, ou compte traité
- [ ] Service exposé sur Internet : a-t-il besoin de l'être ?

[^c38-mddr]: Microsoft, [Microsoft Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), p. 44 et suivantes
[^c38-e4625]: Microsoft, [4625(F): An account failed to log on](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625)
[^c38-e4740]: Microsoft, [4740(S): A user account was locked out](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4740)


## Chapitre 39 — Compte créé ou ajouté à un groupe d'administration

**En bref** : l'action est légitime dans la plupart des cas, et catastrophique dans les autres. La réponse tient en une question : **qui l'a demandée ?**

### Les événements

| Événement | Sens |
|---|---|
| **4720** | Compte créé |
| **4722**, **4724**, **4738** | Activé, mot de passe réinitialisé, modifié |
| **4728**, **4732**, **4756** | Ajout à un groupe global, local, universel[^c39-e4732] |
| **4672** | Ouverture de session avec privilèges spéciaux |

Journal `C:\Windows\System32\winevt\Logs\Security.evtx`, sur le **contrôleur de domaine** pour un compte du domaine, sur la **machine** pour un compte local.

### Vérifier d'abord

1. **Auteur** (`SubjectUserName`), et depuis **quelle machine** s'était-il connecté ?
2. **Cible** et **groupe** : *Admins du domaine*, *Administrateurs de l'entreprise*, *Administrateurs*, *Opérateurs de sauvegarde*, *DnsAdmins*…
3. **Ticket** ou changement correspondant ?
4. **Heure** : ouvrée, ou 3 h du matin ?

### Décider

| Constat | Suite |
|---|---|
| Demande tracée, auteur confirmé **de vive voix** | Vrai positif bénin |
| Ajout temporaire oublié | Retirer, instaurer une date de fin |
| L'administrateur **ne reconnaît pas** l'action | **Incident majeur** : son compte est compromis. Escalader |
| Compte créé, utilisé puis supprimé en quelques minutes | **Incident majeur** |
| Nom qui imite un compte existant (`adm1n`, `svc_backup2`) | Suspect jusqu'à preuve du contraire |

### Clore

- [ ] Appartenance au groupe justifiée ou retirée
- [ ] Toutes les actions de l'auteur dans la même période relues
- [ ] Liste des membres des groupes sensibles comparée à la référence

[^c39-e4732]: Microsoft, [4732(S): A member was added to a security-enabled local group](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4732)


## Chapitre 40 — Vol d'identifiants dans LSASS

**En bref** : LSASS est le processus qui garde les secrets de connexion en mémoire. Un accès illégitime vise les mots de passe de **tous ceux qui se sont connectés** à la machine.[^c40-t1003]

### Vérifier d'abord

| Fait observé | Lecture |
|---|---|
| Antivirus, EDR, sauvegarde qui lisent LSASS | Bénin fréquent : signature et chemin à contrôler |
| `procdump.exe` ou `rundll32.exe comsvcs.dll` visant LSASS | **Vrai positif** sauf intervention du support documentée |
| Fichier `lsass.dmp`, ou gros fichier `.dmp` dans `Temp` | Vrai positif : le vidage a **réussi** |
| Détection `HackTool` nommée d'après un outil de vol d'identifiants | Vrai positif, sauf test autorisé |
| Gestionnaire des tâches → « Créer un fichier de vidage » | Geste humain : qui, et pourquoi ? |

Le détail des droits d'accès et des journaux est dans la fiche [Repérer un accès à LSASS](../../../../cheatsheets/windows/reperer-une-attaque/reperer-un-acces-a-lsass.md).

### Contenir

1. [ ] **Isoler** la machine.
2. [ ] **Lister les comptes** qui s'y sont connectés (4624, types 2, 10 et 11), administrateurs en premier.
3. [ ] **Réinitialiser** ces comptes, y compris les comptes de service.
4. [ ] Chercher leur utilisation **ailleurs** depuis le T0 (chapitre 41).
5. [ ] **Escalader** : l'attaquant avait déjà des droits d'administrateur sur la machine.

Un compte **administrateur du domaine** dans la liste transforme l'alerte en incident majeur.

### Clore

- [ ] Liste des comptes exposés et réinitialisés jointe
- [ ] Voie d'obtention des droits administrateur trouvée
- [ ] Protection LSA et Credential Guard à l'étude s'ils sont absents

[^c40-t1003]: MITRE ATT&CK, [T1003.001 OS Credential Dumping: LSASS Memory](https://attack.mitre.org/techniques/T1003/001/)


## Chapitre 41 — Mouvement latéral

**En bref** : une machine en administre une autre alors qu'elle ne devrait pas. L'attaque n'est plus « sur un poste », elle est **dans le réseau**.

### Les traces par technique

| Technique | Sur la machine **cible** |
|---|---|
| **PsExec** et services distants | **7045** (service installé) dans `System.evtx`, partage `ADMIN$` (**5140**, **5145**) |
| **WMI** | `wmiprvse.exe` qui lance `cmd` ou `powershell` |
| **WinRM** | `wsmprovhost.exe` avec des enfants, port 5985 ou 5986 |
| **RDP** | **4624 type 10**, port 3389 |
| **Tâche distante** | **4698**, puis processus lancé par le planificateur |
| **Partage SMB** | **4624 type 3**, copie d'un exécutable sur `C$` |

### Vérifier d'abord

1. **Source** : poste d'administration, serveur de déploiement, ou simple poste utilisateur ?
2. **Compte** : habituel pour cet usage ?
3. **Sens** : un **poste vers un poste** est presque toujours anormal.
4. **Nombre de cibles** en peu de temps.

### Décider

| Constat | Suite |
|---|---|
| Outil de gestion connu, depuis son serveur | Vrai positif bénin : règle ajustée sur la source **et** le compte |
| Administrateur depuis son poste de bureau | Bénin, mais mauvaise pratique à corriger |
| Poste utilisateur vers d'autres postes | **Incident** : isoler **source et cible**, escalader |
| Vers un contrôleur de domaine ou les sauvegardes | **Incident majeur**, immédiatement |

### Ce qu'il faut transmettre

```text
Source     PC-042, compte adm-martin, première action 10:14
Cibles     PC-051 (10:16), SRV-FIC01 (10:22)
Technique  Service distant, nom aléatoire, binaire C:\Windows\xxxx.exe
Fait       PC-042 et PC-051 isolés à 10:31, compte désactivé à 10:33
Demande    Décision sur l'isolement de SRV-FIC01
```


---
