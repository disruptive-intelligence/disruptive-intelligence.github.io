---
title: 'Partie IV — Procédures : le poste de travail'
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

Onze situations courantes sur un poste. Chaque procédure suppose que les **dix champs** du chapitre 3 sont relevés.


## Chapitre 20 — Trojan bloqué au téléchargement

**En bref** : l'antivirus a arrêté un fichier dans `Downloads` ou dans le cache du navigateur. C'est l'un des cas les plus courants. Sans exécution, l'affaire tient en 15 minutes.

### Vérifier d'abord

1. **Module** : analyse du fichier (rien n'a tourné) ou comportement (il a tourné → chapitre 23).
2. **Action** : supprimé, ou seulement bloqué ?
3. **Chemin** : `Downloads` (l'utilisateur l'a voulu) ou cache du navigateur (simple visite) ?

### Enquêter

1. Relever l'adresse d'origine : `Zone.Identifier`, proxy ou historique du navigateur.
2. Demander à l'utilisateur ce qu'il **cherchait** : logiciel gratuit, facture, vidéo, mise à jour ?
3. Regarder s'il a **réessayé** : même fichier sous un autre nom, autre navigateur, téléphone.
4. Chercher un processus au nom du fichier, et son Prefetch.
5. Chercher le même hash et le même domaine sur le parc.

### Décider

| Constat | Verdict | Suite |
|---|---|---|
| Cache du navigateur, visite seule | Vrai positif contenu | Vider le cache, bloquer le domaine |
| `Downloads`, aucune trace d'exécution | Vrai positif contenu | Supprimer, bloquer le domaine, prévenir l'utilisateur |
| Fichier lancé avant ou malgré l'alerte | Exécution | Chapitre 23 |
| Logiciel légitime de l'éditeur officiel | Faux positif probable | Vérifier la signature, signaler à l'éditeur |

### Clore

- [ ] Fichier absent du disque et de la corbeille
- [ ] Origine notée et bloquée
- [ ] Analyse complète sans résultat
- [ ] Besoin réel de l'utilisateur traité : s'il lui faut ce logiciel, lui donner la bonne source


## Chapitre 21 — Menace trouvée par une analyse planifiée

**En bref** : l'analyse de la nuit trouve un fichier ancien. La question n'est pas « est-il bloqué ? » mais « **depuis combien de temps est-il là, et a-t-il servi ?** ».

### Vérifier d'abord

```powershell
Get-Item 'C:\Users\jdupont\Documents\outil.exe' -Force |
  Select-Object FullName, CreationTime, LastWriteTime, Length
```


- **Date de création** : arrivée sur ce disque. **Date de modification** : souvent plus ancienne, elle suit le fichier.
- **Emplacement** : documents, archive, sauvegarde, point de restauration, ancien profil ?
- Si le fichier est déjà en quarantaine, la console donne sa date de première apparition.

### Enquêter

1. Prefetch, BAM et EDR sur **toute la période** depuis la création.
2. Persistance qui pointe vers ce fichier.
3. Fichiers créés le même jour, dans le même dossier.
4. Pourquoi maintenant ? Une **nouvelle signature** détecte parfois un vieux fichier.

### Décider

| Constat | Verdict |
|---|---|
| Archive jamais ouverte, vieille pièce jointe | Vrai positif dormant : supprimer |
| Copie dans une sauvegarde ou un point de restauration | Vrai positif inactif : noter, purger, **ne pas restaurer** |
| Traces d'exécution anciennes | Incident ancien : chapitre 23, sur toute la période |
| Fichier d'une application métier, présent partout | Faux positif probable après mise à jour des signatures |

### Clore

- [ ] Période de présence écrite dans le ticket
- [ ] Partages et sauvegardes vérifiés
- [ ] Si faux positif de masse : prévenir l'éditeur **avant** que l'application ne tombe partout


## Chapitre 22 — L'antivirus réagit à une clé USB

**En bref** : l'antivirus détecte un ou plusieurs fichiers sur `E:\`. Le fichier compte moins que **la clé** : elle vient de quelque part, et elle ira ailleurs.

### Vérifier d'abord

1. **Faire retirer la clé** et la faire **mettre de côté**. Ni reformatage, ni retour au propriétaire.
2. **D'où vient-elle ?** Personnelle, professionnelle, prestataire, salon, **trouvée** ?
3. **Où a-t-elle été branchée avant ?** Et **après** ?
4. Quelque chose a-t-il été **ouvert**, ou l'antivirus a-t-il réagi dès le branchement ?

### Reconnaître le cas

| Sur la clé | Lecture |
|---|---|
| Vieux fichier infecté au milieu de documents | Contamination ancienne, souvent domestique |
| Dossiers disparus, remplacés par des **raccourcis** du même nom | **Ver USB** : il se propage par le double-clic[^c22-t1091] |
| `autorun.inf` et un exécutable caché | Ver ancien : les Windows récents n'exécutent plus automatiquement le contenu d'une clé |
| Crack, générateur de clés | Chapitre 24 |
| La « clé » se déclare comme un **clavier** et tape toute seule | Attaque matérielle : isoler et escalader |

### Enquêter

Retrouver la clé et l'heure de branchement (console administrateur) :

```powershell
# Périphériques de stockage USB déjà vus par ce poste
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Enum\USBSTOR\*\*' |
  Select-Object FriendlyName, PSChildName

# Branchements : BusType 7 = USB
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Partition/Diagnostic'; Id=1006} |
  ForEach-Object {
    $x = @{}; ([xml]$_.ToXml()).Event.EventData.Data | ForEach-Object { $x[$_.Name] = $_.'#text' }
    [pscustomobject]@{ Heure=$_.TimeCreated; Bus=$x.BusType; Marque=$x.Manufacturer
      Modele=$x.Model; Serie=$x.SerialNumber; Octets=$x.Capacity }
  } | Where-Object Bus -eq 7
```


- Journal : `C:\Windows\System32\winevt\Logs\Microsoft-Windows-Partition%4Diagnostic.evtx`
- Première installation d'un périphérique : `C:\Windows\INF\setupapi.dev.log`
- Si l'audit « Plug and Play » est actif : événement **6416** du journal Security.[^c22-e6416]

Dans Defender XDR :

```kusto
DeviceEvents
| where Timestamp > ago(30d) and ActionType == "UsbDriveMounted"
| extend d = parse_json(AdditionalFields)
| project Timestamp, DeviceName, Lettre=tostring(d.DriveLetter), Produit=tostring(d.ProductName), Serie=tostring(d.SerialNumber)
```


Puis, sur le poste : processus lancés depuis `E:\`, fichiers **copiés** de la clé vers le disque, persistance créée après le branchement.

### Décider

| Constat | Suite |
|---|---|
| Détection au branchement, rien d'ouvert | Vrai positif contenu. Traiter la clé, analyser le poste |
| Fichier ou raccourci **ouvert** | Chapitre 23, isoler |
| Clé **trouvée** ou envoyée par un inconnu | Escalader : possible attaque ciblée, à ne brancher nulle part |
| Même clé vue sur d'autres postes | Traiter chaque poste |

### Que faire de la clé ?

- **Récupérer les documents** : station blanche ou poste dédié hors réseau. Copier **les documents seulement**, jamais les exécutables ni les raccourcis.
- **Ensuite** : effacement complet, ou destruction si l'origine est inconnue.
- **Clé d'un tiers** : prévenir le prestataire ou le partenaire. Son poste est peut-être infecté.

### Clore

- [ ] Clé retirée du service, numéro de série noté
- [ ] Tous les postes où elle a été branchée sont vérifiés
- [ ] Propriétaire prévenu, y compris pour son **ordinateur personnel**
- [ ] Analyse complète du poste sans résultat

[^c22-t1091]: MITRE ATT&CK, [T1091 Replication Through Removable Media](https://attack.mitre.org/techniques/T1091/)
[^c22-e6416]: Microsoft, [6416(S): A new external device was recognized by the system](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-6416)


## Chapitre 23 — Malware exécuté sur le poste

**En bref** : un programme malveillant **a tourné**. On change de régime : contenir d'abord, comprendre ensuite.

### Les dix premières minutes

1. [ ] **Isoler** par l'EDR, sinon câble et Wi-Fi.
2. [ ] Laisser la machine **allumée**, utilisateur à l'écart du clavier.
3. [ ] Noter l'heure, prévenir le responsable.
4. [ ] Déterminer le **compte** : a-t-il des droits d'administrateur, ici ou ailleurs ?
5. [ ] Lancer la recherche du hash et du domaine **sur le parc**.

### Enquêter

| Question | Où regarder |
|---|---|
| Comment est-il arrivé ? | Parent du processus, `Zone.Identifier`, mail, clé |
| Avec quels droits ? | Niveau d'intégrité dans l'EDR, invite UAC acceptée ou non |
| Qu'a-t-il écrit ? | Fichiers du T0 au T0 + 15 minutes |
| Avec qui a-t-il parlé ? | Connexions du processus **et de ses enfants** |
| S'est-il installé ? | Persistance (chapitre 9) |
| A-t-il touché aux mots de passe ? | Accès aux fichiers du navigateur, à LSASS (chapitres 27 et 40) |
| Est-il allé ailleurs ? | Connexions SMB, RDP, WinRM sortantes (chapitre 41) |

### Décider

| Constat | Suite |
|---|---|
| Exécution stoppée immédiatement, aucun enfant, aucune connexion | Mineur. Nettoyage prouvé ou réinstallation |
| Connexion vers l'extérieur établie | Considérer les identifiants de l'utilisateur comme volés |
| Droits administrateur obtenus | Réinstaller, traiter les comptes administrateurs passés par ce poste |
| Autre machine touchée | **Incident** : [Réponse à incident](../reponse-a-incident/index.md) |

### Contenir et nettoyer

1. Bloquer hash, domaine et URL.
2. Réinitialiser le mot de passe et révoquer les sessions de l'utilisateur, **depuis un autre poste**.
3. Collecter (chapitre 8).
4. Réinstaller à partir d'une image saine. Restaurer **les données**, pas les programmes.
5. Surveiller le poste et le compte pendant deux semaines.


## Chapitre 24 — Crack, logiciel indésirable, outil de piratage

**En bref** : `PUA`, `HackTool`, `Keygen`, `RiskWare`. Souvent banal, parfois la porte d'entrée d'un infostealer.

### Trois familles, trois traitements

| Famille | Exemples | Traitement |
|---|---|---|
| **Indésirable** (PUA) | Barre d'outils, faux optimiseur, navigateur modifié | Désinstaller, nettoyer le navigateur |
| **Crack** | Activateur de logiciel, générateur de clés | Traiter comme un **malware probable** : chercher un infostealer |
| **Outil offensif ou d'administration** | Scanner réseau, extraction de mots de passe, exécution à distance | Qui, pourquoi, avec quel accord ? |

### Vérifier d'abord

1. Installé, ou seulement téléchargé ?
2. Lancé avec des **droits administrateur** ? Un crack les demande presque toujours.
3. L'utilisateur a-t-il **désactivé l'antivirus** ou ajouté une exclusion ? C'est une consigne courante des sites de cracks (chapitre 30).

### Décider

| Constat | Suite |
|---|---|
| PUA installé avec un logiciel gratuit | Désinstaller, vérifier extensions et page d'accueil |
| Crack exécuté | Chapitre 27 : comptes compris |
| Outil d'attaque sur le poste d'un **administrateur** qui le confirme et le justifie | Vrai positif bénin, autorisation à formaliser |
| Outil d'attaque sur un poste **sans rapport**, ou explication absente | **Incident** : escalader |

### Clore

- [ ] Logiciel désinstallé, tâches et clés `Run` supprimées
- [ ] Exclusions de l'antivirus vérifiées
- [ ] Alternative légitime proposée, règle rappelée sans humilier
- [ ] Pour un outil toléré : autorisation écrite, limitée à un poste et à une personne


## Chapitre 25 — PowerShell, Office ou outil Windows détourné

**En bref** : l'alerte ne montre pas de fichier, mais **une commande**. Le programme est légitime, c'est l'usage qui est jugé.

### Vérifier d'abord

1. **Le parent** : Office, navigateur, `wscript.exe` : mauvais signe. Outil de déploiement, agent de supervision : probablement normal.
2. **La ligne complète**, décodée si besoin (chapitre 18).
3. **Le compte** : utilisateur, administrateur, `SYSTEM`.
4. **La répétition** : même commande, tous les jours à la même heure, sur 300 postes ? C'est probablement une tâche planifiée légitime.

### Enquêter

| Parent | Enfant | Première hypothèse |
|---|---|---|
| `winword.exe`, `excel.exe` | `cmd`, `powershell`, `mshta`, `rundll32` | Document piégé → chapitre 33 |
| `explorer.exe` | `powershell`, `mshta`, `msiexec` avec adresse web | ClickFix → chapitre 26 |
| `chrome.exe`, `msedge.exe` | `wscript`, `mshta` | Fausse mise à jour téléchargée |
| `svchost.exe` (planificateur) | `powershell -enc` | Persistance, ou script d'exploitation mal écrit |
| `w3wp.exe`, `java.exe`, `sqlservr.exe` | `cmd`, `powershell`, `whoami` | Serveur compromis → escalader |

### Décider

| Constat | Verdict |
|---|---|
| Script interne, auteur identifié, chemin protégé en écriture | Vrai positif bénin : ajuster la règle sur ce script précis |
| Commande encodée **sans** téléchargement ni masquage, issue d'un outil de gestion | Souvent bénin : à confirmer avec l'équipe concernée |
| Téléchargement + exécution en mémoire | Vrai positif : isoler, chapitre 23 |
| Personne ne reconnaît le script | Traiter comme malveillant |

### Clore

- [ ] Commande décodée et jointe au ticket
- [ ] Événements 4104 relus autour du T0
- [ ] Si script légitime : demander sa signature et la suppression du `-enc`


## Chapitre 26 — ClickFix : l'utilisateur a collé une commande

**En bref** : une fausse vérification « je ne suis pas un robot » demande d'appuyer sur `Win+R`, `Ctrl+V`, `Entrée`. L'utilisateur lance lui-même le malware : aucune pièce jointe, aucun fichier téléchargé par le navigateur.[^c26-clickfix]

![Exemple de page ClickFix : une fausse vérification demande d'ouvrir la fenêtre Exécuter, de coller et de valider](../../../assets/traiter-les-alertes-de-securite-au-quotidien-clickfix-exemple.webp)

*Une page ClickFix : la commande a été placée dans le presse-papiers à l'insu de l'utilisateur. Image : contributeurs de Wikimedia Commons, domaine public, https://commons.wikimedia.org/wiki/File:ClickFix_Example_English.png*

### Les variantes

| Variante | Geste demandé | Trace |
|---|---|---|
| **Exécuter** | `Win+R`, coller | Clé `RunMRU` |
| **Terminal** | `Win+X` puis `I`, coller[^c26-terminal] | Processus et journal PowerShell |
| **FileFix** | Coller dans la barre d'adresse de l'Explorateur | Clé `TypedPaths` |

### Vérifier d'abord

Lire ce que l'utilisateur a collé, **pour chaque profil ouvert** (console administrateur) :

```powershell
$sids = (Get-ChildItem Registry::HKEY_USERS -ErrorAction SilentlyContinue |
  Where-Object Name -match 'S-1-(5-21|12-1)-[\d-]+$').PSChildName
foreach ($sid in $sids) { foreach ($cle in 'RunMRU','TypedPaths') {
  Get-ItemProperty "Registry::HKEY_USERS\$sid\Software\Microsoft\Windows\CurrentVersion\Explorer\$cle" -ErrorAction SilentlyContinue |
    Select-Object @{n='SID';e={$sid}}, @{n='Cle';e={$cle}}, * -ExcludeProperty PS* } }
```


Une clé `RunMRU` vide n'innocente personne : elle n'est pas remplie si l'exécution échoue,[^c26-clickfix] et elle ne couvre pas les autres variantes.

Signe typique : la commande se termine par un commentaire rassurant (`# Vérification reCAPTCHA n° 4821`), seule partie visible dans la petite fenêtre.

### Enquêter

1. `explorer.exe` (ou `WindowsTerminal.exe`) → `powershell`, `mshta`, `msiexec`, `curl`.
2. Adresse contactée, fichier écrit, processus suivant.
3. **Exclusions Defender** ajoutées, **tâche planifiée** créée : deux étapes observées dans une campagne de 2026.[^c26-terminal]
4. Accès aux données du navigateur : l'infostealer est une suite fréquente.
5. **Site d'origine** : historique du navigateur et proxy. C'est souvent un site légitime piraté.

### Décider

| Constat | Suite |
|---|---|
| Page vue, rien collé | Bloquer le site, féliciter pour le signalement |
| Collé, bloqué par l'antivirus, aucun enfant | Vrai positif contenu, contrôle renforcé |
| Collé et exécuté | **Isoler**, puis chapitre 27 : comptes de l'utilisateur considérés comme volés |

### Clore

- [ ] Commande décodée, domaines bloqués
- [ ] Autres visiteurs du même site recherchés dans le proxy
- [ ] Poste réinstallé s'il y a eu exécution
- [ ] Message aux utilisateurs : « **aucun site ne demande de coller une commande** »

[^c26-clickfix]: Microsoft Threat Intelligence, [Think before you Click(Fix): Analyzing the ClickFix social engineering technique](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/), 21 août 2025
[^c26-terminal]: The Hacker News, d'après Microsoft, [Microsoft Reveals ClickFix Campaign Using Windows Terminal to Deploy Lumma Stealer](https://thehackernews.com/2026/03/microsoft-reveals-clickfix-campaign.html), mars 2026


## Chapitre 27 — Infostealer : le vol de mots de passe et de cookies

**En bref** : le poste n'est que le début. **Les comptes** sont la vraie victime, et chaque minute compte.

### Deux portes d'entrée

| Cas | Signal | Priorité |
|---|---|---|
| **Alerte interne** | Antivirus, EDR ou proxy sur un poste | Figer le poste, puis réinitialiser les comptes |
| **Signalement externe** | Identifiants vus en vente, message d'un CERT ou d'un prestataire | Relever les traces de connexion, puis réinitialiser |

Les fiches réflexes du CERT-FR de décembre 2026 distinguent ces deux cas.[^c27-rfxinfo]

### Vérifier d'abord

- Processus **autre que le navigateur** qui lit ces fichiers :

```text
%LOCALAPPDATA%\Google\Chrome\User Data\Default\Login Data
%LOCALAPPDATA%\Google\Chrome\User Data\Default\Network\Cookies
%LOCALAPPDATA%\Microsoft\Edge\User Data\Default\Login Data
%APPDATA%\Mozilla\Firefox\Profiles\*\logins.json
```


- Archive créée dans `Temp`, puis envoi vers un domaine récent ou une messagerie instantanée.
- Fichier qui s'efface juste après : l'alerte arrive, le poste paraît sain.

### Contenir : le poste **et** les comptes

1. [ ] **Isoler** le poste sans le réinstaller : il reste une preuve jusqu'à la clôture.
2. [ ] **Lister les comptes** : tous ceux ouverts sur ce poste depuis le dernier redémarrage, plus ceux enregistrés dans les navigateurs.
3. [ ] **Révoquer sessions, jetons et cookies.**
4. [ ] **Changer les mots de passe** depuis un poste sain.
5. [ ] **Contrôler la MFA** : méthode ou appareil ajouté ?
6. [ ] Remplacer clés SSH, certificats, jetons d'API, mots de passe d'applications présents sur le poste.
7. [ ] Prévenir l'utilisateur pour ses **comptes personnels** : banque, messagerie, réseaux sociaux.

!!! warning "Deux erreurs qui annulent tout"
    Changer le mot de passe **sur le poste infecté** donne le nouveau à l'attaquant. Changer le mot de passe **sans révoquer les sessions** laisse le cookie volé utilisable.

### Chercher l'usage frauduleux

- Connexions du compte depuis un pays, un réseau ou un navigateur inhabituel **après** le vol.
- Accès VPN, règle de messagerie créée, application autorisée (chapitres 36 et 37).
- Applications qui gèrent leur propre session : elle se ferme **dans l'application elle-même**.[^c27-revoke]

### Clore

- [ ] Liste des comptes traités jointe au ticket
- [ ] Aucune connexion suspecte sur 30 jours, ou incident ouvert
- [ ] Poste réinstallé
- [ ] Synchronisation du navigateur avec un compte personnel examinée : elle emporte les mots de passe d'entreprise à la maison

[^c27-rfxinfo]: CERT-FR, fiches réflexes *Infostealer*, 11 décembre 2026 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-001/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-002/)
[^c27-revoke]: Microsoft, [Revoke user access in an emergency in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)


## Chapitre 28 — Outil d'accès distant et faux support

**En bref** : AnyDesk, TeamViewer, ScreenConnect, Assistance rapide (*Quick Assist*), Atera… L'outil est légitime, signé, et l'antivirus se tait. Microsoft place l'agent d'administration à distance **non autorisé** parmi les signes intermédiaires les plus fiables d'une intrusion menée par un humain.[^c28-mddr]

### Vérifier d'abord

1. Cet outil est-il **autorisé** dans l'organisation ? Il faut une liste, tenue à jour.
2. **Qui l'a installé**, et à la demande de qui ?
3. Une session est-elle **en cours** ? Si oui, isoler immédiatement.
4. L'utilisateur a-t-il reçu un **appel** du « support », ou une avalanche de spams juste avant ?

### Le scénario du faux support

```text
Des centaines de mails en quelques minutes
   → appel ou message : « ici le support, on va régler ça »
   → l'utilisateur ouvre l'Assistance rapide ou installe un outil
   → l'attaquant prend la main, lance ses commandes
   → vol d'identifiants, puis mouvement vers les serveurs
```


### Enquêter

- Service installé : événement **7045** du journal `C:\Windows\System32\winevt\Logs\System.evtx`.
- Heure de début et de fin de session : journaux de l'outil, souvent dans `C:\ProgramData\<outil>` ou `%APPDATA%\<outil>`.
- **Tout** ce qui a été lancé pendant la session.
- Fichiers copiés dans un sens ou dans l'autre.
- Même outil ailleurs sur le parc. Le projet LOLRMM recense noms, domaines et traces de ces outils.[^c28-lolrmm]

### Décider

| Constat | Suite |
|---|---|
| Prestataire connu, intervention prévue | Vrai positif bénin : formaliser, retirer l'outil après usage |
| Installé par l'utilisateur pour son confort | Désinstaller, proposer la solution officielle |
| Session ouverte par un inconnu | **Incident** : isoler, identifiants considérés comme volés, chapitre 23 |
| Présent sur un **serveur** sans demande associée | **Incident majeur** : escalader |

### Clore

- [ ] Outil supprimé, service compris
- [ ] Domaines des outils non autorisés bloqués au proxy
- [ ] Mots de passe de l'utilisateur changés
- [ ] Procédure rappelée : raccrocher, puis rappeler le support par le numéro connu

[^c28-mddr]: Microsoft, [Microsoft Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), p. 44 et suivantes
[^c28-lolrmm]: [Projet LOLRMM](https://lolrmm.io/)


## Chapitre 29 — Rançongiciel : les premières minutes

**En bref** : fichiers renommés, note de rançon, alerte `Ransom`, ou suppression des sauvegardes. **On ne trie plus, on coupe et on appelle.**

### Les signes avant le chiffrement

| Commande ou fait | Intention |
|---|---|
| `vssadmin delete shadows`, `wmic shadowcopy delete` | Supprimer les copies de secours |
| `wbadmin delete catalog`, `bcdedit` avec `recoveryenabled no` | Empêcher la restauration |
| Arrêt en série de services (sauvegarde, bases, antivirus) | Libérer les fichiers |
| Même exécutable poussé sur de nombreuses machines | Déploiement |
| Outil de copie vers le cloud sur un serveur de fichiers | Vol avant chiffrement |

Un seul de ces signes, inexpliqué, sur un serveur suffit à escalader.

### Les quinze premières minutes

1. [ ] **Escalader** au téléphone : responsable sécurité, direction informatique.
2. [ ] **Couper Internet** pour l'organisation, dès que la décision est prise.
3. [ ] **Protéger les sauvegardes** : les déconnecter du réseau.
4. [ ] **Isoler** les machines touchées et les serveurs de fichiers.
5. [ ] **Ne pas éteindre** : pause pour les machines virtuelles, veille prolongée pour les postes.
6. [ ] **Préserver un contrôleur de domaine**.
7. [ ] Garder la **note de rançon** et un fichier chiffré.

Ces priorités suivent les fiches réflexes du CERT-FR sur le chiffrement.[^c29-rfxchiff]

### Trouver la machine source

Sur un partage, les fichiers chiffrés ont un **propriétaire** et une **session** : ils mènent au poste qui chiffre. À lancer sur le serveur de fichiers :

```powershell
Get-SmbSession | Sort-Object NumOpens -Descending |
  Select-Object -First 10 ClientComputerName, ClientUserName, NumOpens
Get-Acl 'D:\Partage\fichier.chiffre' | Select-Object Owner
```


### À ne pas faire

- Contacter l'attaquant ou payer de sa propre initiative.
- Lancer un outil de déchiffrement trouvé au hasard sur Internet.
- Restaurer tant que l'attaquant est encore là.

La suite, y compris la crise, est dans [Réponse à incident](../reponse-a-incident/index.md).

[^c29-rfxchiff]: CERT-FR, fiches réflexes *Chiffrement en cours*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-001/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-002/)


## Chapitre 30 — Protection désactivée, exclusion ajoutée, agent muet

**En bref** : personne ne remarque un antivirus qui se tait. Couper les défenses est pourtant une étape classique d'une attaque.[^c30-t1562]

### Vérifier d'abord

```powershell
Get-MpComputerStatus | Select-Object AMRunningMode, RealTimeProtectionEnabled, IsTamperProtected, AntivirusSignatureLastUpdated
Get-MpPreference | Select-Object ExclusionPath, ExclusionProcess, ExclusionExtension
```


`AMRunningMode` à `Passive Mode` est normal si un autre antivirus est installé et que le poste est géré par Defender for Endpoint. Les exclusions ne s'affichent qu'avec des droits administrateur.

| Événement Defender | Sens |
|---|---|
| **5001** | Protection en temps réel désactivée |
| **5007** | Configuration modifiée : chercher `Exclusions\Paths` |
| **5010**, **5012** | Analyse désactivée |
| **5013** | Protection contre l'altération : modification bloquée |

```powershell
Get-WinEvent -FilterHashtable @{ LogName='Microsoft-Windows-Windows Defender/Operational'; Id=5001,5007,5010,5012,5013 } |
  Where-Object { $_.Id -ne 5007 -or $_.Message -match 'Exclusions' } |
  Select-Object TimeCreated, Id, Message | Format-List
```


Les 5007 sont très nombreux en fonctionnement normal : sans filtre sur `Exclusions`, on se noie.

### Agent muet : panne ou sabotage ?

| Vérifier | Panne probable | Sabotage possible |
|---|---|---|
| Machine | Éteinte, en stock, réinstallée | Allumée et active sur le réseau |
| Moment | Après une mise à jour | Juste après une autre alerte |
| Service | Erreur au démarrage | Arrêté, désinstallé, fichier supprimé |
| Autres sources | Aucune activité | Proxy, AD ou SIEM voient encore la machine |
| Pilote | Rien de neuf | Pilote inconnu chargé (Sysmon 6) : pilote vulnérable apporté par l'attaquant[^c30-loldrivers] |

### Décider

| Constat | Suite |
|---|---|
| Stratégie ou migration en cours | Vrai positif bénin, à confirmer avec l'équipe postes |
| L'utilisateur a désactivé pour installer un logiciel | Chapitre 24, puis chapitre 27 |
| Exclusion sur `C:\`, `Temp`, `ProgramData` ou `powershell.exe` sans demande | **Vrai positif** : isoler |
| Agent arrêté et machine toujours active, sans explication | Isoler par le réseau, escalader |

### Clore

- [ ] Protection et signatures rétablies
- [ ] Exclusions illégitimes supprimées
- [ ] Protection contre l'altération active
- [ ] Alerte créée pour les agents muets depuis plus de 48 heures

[^c30-t1562]: MITRE ATT&CK, [T1562.001 Impair Defenses: Disable or Modify Tools](https://attack.mitre.org/techniques/T1562/001/)
[^c30-loldrivers]: [Projet LOLDrivers](https://www.loldrivers.io/)

---
