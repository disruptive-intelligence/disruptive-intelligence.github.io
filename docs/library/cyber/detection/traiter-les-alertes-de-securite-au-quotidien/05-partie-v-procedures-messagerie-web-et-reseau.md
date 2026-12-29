---
title: 'Partie V — Procédures : messagerie, web et réseau'
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

L'alerte ne vient plus du poste, mais il faut presque toujours y revenir : **qui** a cliqué, et **que** s'est-il passé ensuite ?


## Chapitre 31 — Phishing signalé, personne n'a cliqué

**En bref** : un utilisateur transmet un message douteux. Il a bien réagi. La question est désormais : **qui d'autre l'a reçu ?**

### Vérifier d'abord

1. Répondre tout de suite : « Bien vu, ne cliquez pas, on regarde. » Un signalement sans réponse est le dernier.
2. Récupérer le message d'origine (chapitre 15).
3. Classer : publicité, phishing, malware, arnaque au virement.

### Enquêter

1. Relever expéditeur, adresse de réponse, objet, `Message-ID`, liens, pièces jointes et leur hash.
2. Chercher **tous les destinataires** : même expéditeur, même objet, même lien. Attention, l'objet varie souvent d'un message à l'autre.
3. Chercher les **clics** : proxy, protection des liens, EDR.
4. Chercher les **réponses** envoyées à l'expéditeur.

```kusto
// Qui a cliqué ? (Defender pour Office 365)
UrlClickEvents
| where Timestamp > ago(7d) and Url has "site-suspect.example"
| project Timestamp, AccountUpn, ActionType, IsClickedThrough, Url
```


`ClickAllowed` : la page s'est ouverte. `IsClickedThrough` : l'utilisateur a passé outre l'avertissement.

### Décider

| Constat | Suite |
|---|---|
| Publicité | Clore, expliquer la différence |
| Phishing, aucun clic | Retirer le message de **toutes** les boîtes, bloquer URL et expéditeur |
| Au moins un clic | Chapitre 32 pour chaque personne concernée |
| Pièce jointe ouverte | Chapitre 33 |
| Expéditeur = partenaire réel | Son compte est probablement compromis : le prévenir par téléphone |

### Clore

- [ ] Messages retirés, y compris des dossiers « Éléments supprimés »
- [ ] Liste des destinataires et des clics jointe
- [ ] Filtre signalé à l'éditeur si le message est passé
- [ ] Retour fait à la personne qui a signalé


## Chapitre 32 — L'utilisateur a cliqué, ou saisi son mot de passe

**En bref** : cliquer n'est pas grave en soi. **Saisir** l'est. Si le mot de passe est parti, on agit sur le compte avant d'analyser la page.

### Vérifier d'abord : où s'est-il arrêté ?

| Étape atteinte | Risque | Action immédiate |
|---|---|---|
| Lien ouvert, page fermée | Faible | Vérifier l'absence de téléchargement |
| Identifiant saisi seulement | Faible à moyen | Surveiller le compte |
| **Mot de passe saisi** | Fort | Contenir le compte |
| **Code MFA saisi ou notification validée** | Très fort | Contenir le compte, **session probablement volée** |
| Fichier téléchargé et lancé | Très fort | Chapitre 23 |
| Commande collée | Très fort | Chapitre 26 |

Dans le doute, considérer que le mot de passe a été saisi. Les utilisateurs minimisent, souvent de bonne foi.

### Pourquoi la MFA ne suffit pas toujours

Un phishing **par relais** (*adversary-in-the-middle*, AitM) affiche la vraie page de connexion à travers un serveur intermédiaire.[^c32-t1557] L'utilisateur saisit son mot de passe et son code sur ce relais. L'attaquant récupère le **cookie de session** et entre sans rien ressaisir. Les clés de sécurité et passkeys résistent, car elles sont liées au vrai domaine.

### Contenir le compte

1. [ ] **Révoquer les sessions.**
2. [ ] **Réinitialiser le mot de passe.** Pour un compte Active Directory synchronisé avec le cloud, Microsoft conseille de le faire deux fois.[^c32-mailcomp]
3. [ ] **Contrôler les méthodes MFA** et les appareils enregistrés.
4. [ ] **Contrôler la boîte** : règles, transferts, applications (chapitre 37).
5. [ ] Changer ce mot de passe **partout où il sert**.

```powershell
# Microsoft Graph PowerShell : ces commandes MODIFIENT le compte
Update-MgUser -UserId jean.dupont@entreprise.example -AccountEnabled:$false
Revoke-MgUserSignInSession -UserId jean.dupont@entreprise.example
```


Un jeton d'accès déjà émis reste valable **environ une heure** après la révocation.[^c32-revoke]

### Enquêter

1. Connexions du compte **depuis l'heure du clic** : pays, réseau, navigateur, appareil.
2. Actions après la première connexion inconnue : lecture de mails, téléchargement, envoi, partage.
3. Autres personnes ayant ouvert la même adresse.

### Clore

- [ ] Compte réactivé avec nouveau mot de passe et MFA vérifiée
- [ ] Aucune connexion étrangère, ou chapitre 36
- [ ] URL bloquée, messages retirés
- [ ] Utilisateur rassuré : signaler vite est ce qui a limité les dégâts

[^c32-t1557]: MITRE ATT&CK, [T1557 Adversary-in-the-Middle](https://attack.mitre.org/techniques/T1557/)
[^c32-mailcomp]: Microsoft, [Respond to a compromised email account in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
[^c32-revoke]: Microsoft, [Revoke user access in an emergency in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)


## Chapitre 33 — Pièce jointe ouverte

**En bref** : le document a été ouvert. Reste à savoir s'il s'est contenté de s'afficher ou s'il a **lancé quelque chose**.

### Vérifier d'abord

1. **Type** du fichier (chapitre 16).
2. **Où** a-t-il été ouvert : poste, téléphone, navigateur ? L'aperçu dans un navigateur n'exécute pas les macros.
3. Bandeau jaune ou rouge vu ? Bouton « Activer » cliqué ? Mot de passe saisi ?

### Enquêter

Chercher les **enfants** de l'application, dans les minutes qui suivent l'ouverture :

```kusto
DeviceProcessEvents
| where Timestamp > ago(7d) and DeviceName startswith "PC-042"
| where InitiatingProcessFileName in~ ("winword.exe","excel.exe","powerpnt.exe","outlook.exe","onenote.exe","acrobat.exe","acrord32.exe")
| project Timestamp, InitiatingProcessFileName, FileName, ProcessCommandLine
```


| Pièce | Ce qui trahit l'exécution |
|---|---|
| Document Office | Office lance `cmd`, `powershell`, `mshta`, `rundll32`, `regsvr32` |
| HTML, SVG | Le navigateur ouvre un fichier local, puis une page de connexion |
| Archive avec `.js`, `.vbs` | `explorer.exe` → `wscript.exe` |
| `.lnk` | `explorer.exe` → `cmd` ou `powershell` avec arguments |
| `.iso` | Nouveau lecteur, exécutable lancé depuis `D:\` ou `E:\` |
| PDF | Le lecteur ouvre un lien : suivre la destination |

### Décider

| Constat | Suite |
|---|---|
| Document affiché, aucun enfant, aucune connexion inhabituelle | Vrai positif contenu, supprimer |
| Page de connexion affichée | Chapitre 32 |
| Processus enfant suspect | **Isoler**, chapitre 23 |
| Aucun EDR, doute sur l'activation des macros | Traiter comme exécuté |

### Clore

- [ ] Pièce jointe supprimée du poste **et** des boîtes
- [ ] Autres destinataires interrogés
- [ ] Hash, domaines et expéditeur bloqués


## Chapitre 34 — Domaine malveillant ou C2 bloqué

**En bref** : le proxy, le DNS ou l'IPS a bloqué une destination. La connexion est coupée, mais **quel programme l'a demandée ?** S'il tourne encore, il réessaiera.

### Vérifier d'abord

1. **Sens** : sortant (un poste appelle dehors) ou entrant (Internet frappe à la porte) ?
2. **Première demande** ou bloquée après plusieurs réussites ?
3. **Une fois ou en rafale régulière ?**
4. **Source réelle** : l'IP est-elle celle d'un poste, ou d'un proxy, d'un serveur DNS, d'une passerelle Wi-Fi ?

### Retrouver le processus

| Programme à l'origine | Lecture |
|---|---|
| Navigateur, une seule fois | Publicité, site piraté, clic : chercher la page précédente (*referer*) |
| Navigateur, en continu | Notification web malveillante ou extension : nettoyer le navigateur |
| `svchost.exe` (client DNS) | Intermédiaire : Sysmon 22 ou l'EDR donne le vrai demandeur |
| `powershell`, `rundll32`, programme inconnu | **Malware actif** : isoler, chapitre 23 |

```kusto
DeviceNetworkEvents
| where Timestamp > ago(1d) and RemoteUrl has "domaine-suspect.example"
| project Timestamp, DeviceName, InitiatingProcessFileName, InitiatingProcessCommandLine, ActionType, RemoteIP
```


### Reconnaître un battement

```text
10:00:02  POST  /api/ping   412 octets
10:01:01  POST  /api/ping   412 octets
10:02:03  POST  /api/ping   412 octets      ← même taille, même intervalle, jour et nuit
```


Attention : une mise à jour, une supervision ou une messagerie battent aussi. C'est la **destination inconnue** qui fait la différence. Pour aller plus loin : [Analyse des journaux réseau (Network Log Analysis)](../../../it/reseau/analyse-des-journaux-reseau-network-log-analysis/index.md).

### Alerte IPS entrante

| Question | Si oui |
|---|---|
| Le service visé existe-t-il ici ? | Poursuivre. Sinon : bruit d'Internet, clore |
| Est-il **vulnérable** à cette attaque ? | Vérifier version et correctif : [Vulnerability management & intelligence](../../vulnerabilites/vulnerability-management-intelligence/index.md) |
| Le serveur a-t-il répondu normalement (code 200) ? | Chercher les processus lancés par le service |
| Y a-t-il eu une connexion **sortante** juste après ? | **Exploitation probable** : escalader |

### Clore

- [ ] Processus identifié et traité
- [ ] Autres postes vers la même destination : vérifiés sur 30 jours
- [ ] Domaine bloqué partout : proxy, DNS, EDR, postes nomades compris


## Chapitre 35 — Transfert de données inhabituel

**En bref** : un volume anormal sort, ou un document sensible part vers un service personnel. **Rester neutre** : la plupart des cas sont des maladresses ou des besoins mal couverts.

### Vérifier d'abord

1. **Quoi** : volume, noms, sensibilité des fichiers.
2. **Où** : stockage personnel, messagerie personnelle, clé USB, IP inconnue.
3. **Qui et quand** : l'utilisateur lui-même, à ses heures, ou un compte utilisé la nuit ?
4. **Avec quoi** : navigateur, ou outil de copie en ligne de commande ?

### Décider

| Constat | Hypothèse | Suite |
|---|---|---|
| Sauvegarde, visioconférence, synchronisation | Activité normale | Documenter, ajuster le seuil |
| Envoi vers sa messagerie personnelle pour travailler | Mauvaise pratique | Rappel, solution officielle |
| Copie massive avant un départ | Risque interne | **Ne pas enquêter seul** : hiérarchie, RH, juridique |
| Outil de copie vers un cloud, sur un serveur | Vol avant rançon | **Incident majeur** : chapitre 29 |
| Document interne collé dans un service en ligne | Fuite involontaire | Demander la suppression, évaluer la sensibilité |

### Clore

- [ ] Nature et volume des données écrits
- [ ] Responsable métier et délégué à la protection des données informés si besoin
- [ ] Enquête sur une personne : cadre validé avant toute recherche

---
