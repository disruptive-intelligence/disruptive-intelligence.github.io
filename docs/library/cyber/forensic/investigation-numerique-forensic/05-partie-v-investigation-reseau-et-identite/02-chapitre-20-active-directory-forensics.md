---
title: Chapitre 20 — Active Directory forensics
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie V — Investigation réseau et identité
  - index.md
---

## 20.1 Pourquoi un chapitre dédié à l'AD

Dans la plupart des compromissions Windows, l'objectif stratégique de l'attaquant est le contrôle de l'Active Directory. L'AD gère l'authentification de tous les utilisateurs, les autorisations sur toutes les ressources, le déploiement de logiciel via GPO, et les secrets (hashes NTLM, clés Kerberos). Le forensic AD est donc une composante centrale de presque toute investigation Windows — et pourtant, il est rarement traité comme une discipline à part entière.

Ce chapitre couvre l'investigation AD sous l'angle forensic : quels artefacts analyser, quelles attaques détecter, et comment reconstituer la chronologie de la compromission AD. Il complète le Ch.14 (Event Logs) en se focalisant sur les artefacts spécifiques à l'AD, et le Ch.20 du cours IR (investigation identité) en allant plus en profondeur sur la technique.

## 20.2 Investigation des authentifications

Les Event Logs des DC sont la source primaire. Les patterns à rechercher : authentifications depuis des IP inhabituelles (le compte `svc-backup` se connecte habituellement depuis le serveur de sauvegarde — une connexion depuis un poste de travail est suspecte), authentifications à des heures inhabituelles (un admin qui se connecte à 3h du matin un dimanche), volume anormal d'échecs d'authentification depuis une même source (password spraying), échanges NTLM là où Kerberos est attendu, et authentifications avec des comptes de service utilisés manuellement (les comptes de service ne devraient jamais être utilisés interactivement).

> **Un domaine a plusieurs contrôleurs, et leurs journaux de sécurité ne sont pas répliqués.** Une authentification n'est écrite que sur le contrôleur qui l'a traitée. Collecter le journal d'un seul contrôleur, c'est lire une page sur trois.

L'**ADTimeline** (outil de l'ANSSI)[^adtimeline-2] produit une timeline des modifications AD à partir des métadonnées de réplication — c'est l'outil de référence pour comprendre chronologiquement ce que l'attaquant a fait dans l'AD. Il parse les métadonnées de réplication (attributs `whenChanged`, `whenCreated`, `msDS-ReplAttributeMetaData`) pour reconstruire la séquence des modifications sans dépendre des Event Logs (qui peuvent avoir été effacés).

## 20.3 Investigation Kerberos

**Kerberoasting :** l'attaquant demande des TGS (Ticket Granting Service) pour des comptes de service ayant un SPN (Service Principal Name), puis cracke les tickets offline pour obtenir le mot de passe en clair. Détection forensic : Event ID 4769 avec encryption type 0x17 (RC4) en volume anormal depuis une seule machine. Interprétation : si un seul poste demande des TGS RC4 pour 10+ comptes de service en quelques minutes, c'est du Kerberoasting. Le même volume en AES (0x11 ou 0x12) mérite la même attention : RC4 est désactivé par défaut depuis 2026. L'attaquant a obtenu les tickets et les cracke offline — il n'y aura pas d'autre trace visible tant que le mot de passe n'est pas cracké et utilisé.

**DCSync :** l'attaquant simule un DC pour demander la réplication des hashes NTLM de tous les comptes. Détection forensic : Event ID 4662 avec les GUID de réplication (`1131f6aa-9c07-11d1-f79f-00c04fc2dcd2` pour DS-Replication-Get-Changes, `1131f6ad-9c07-11d1-f79f-00c04fc2dcd2` pour DS-Replication-Get-Changes-All) provenant d'une machine qui n'est PAS un DC. C'est la preuve formelle que l'attaquant a récupéré tous les hashes — y compris le krbtgt.

> **Deux précautions avant d'écrire « DCSync ».** Le 4662 donne le **compte**, pas la machine : retrouver l'adresse par le 4624 qui porte le même identifiant de session. Et le compte de synchronisation d'Entra Connect (`MSOL_…`) réplique légitimement les empreintes : l'exclure par son nom **et** par sa machine habituelle, car un attaquant qui le vole se cache derrière cette exclusion.[^fo-dcsync] Sans l'audit « Accès au service d'annuaire », le 4662 n'existe pas ; le trafic de réplication (DRSUAPI) venant d'une adresse qui n'est pas un contrôleur reste alors la meilleure trace.

```mermaid
flowchart LR
    A["4662 sur le DC<br/>droit de réplication"] -- "même Logon ID" --> B["4624 sur le DC<br/>adresse source"] --> C{"Est-ce<br/>un DC ?"}
    C -- "non" --> D["DCSync"]
    C -- "oui" --> E["Réplication<br/>normale"]
```


**Golden Ticket :** l'attaquant forge un TGT avec le hash du krbtgt. Détection forensic : anomalies dans les tickets Kerberos — lifetime anormalement long (le Golden Ticket a souvent un lifetime de 10 ans alors que la politique du domaine est de 10 heures), SID qui ne correspond pas à un utilisateur existant, ou tickets de service (4769) sans demande de TGT (4768) correspondante, sur **aucun** contrôleur. La détection est difficile — et les outils récents imitent la durée normale. Après un DCSync confirmé, on n'attend pas la preuve d'un Golden Ticket : le mot de passe de `krbtgt` est changé **deux fois**, en laissant passer la durée de vie d'un ticket entre les deux.

**Les techniques à connaître au-delà du trio classique :**

| Technique | Principe | Où regarder |
|---|---|---|
| **AS-REP Roasting** | Comptes sans pré-authentification | 4768 avec type de pré-authentification 0 |
| **Silver Ticket** | Ticket de service forgé, sans passer par le DC | Serveur visé seulement : 4624 sans 4769 |
| **Diamond Ticket** | Vrai TGT déchiffré, modifié, rechiffré | Un 4768 existe : comparer les groupes du ticket à ceux de l'annuaire |
| **Shadow Credentials** | Clé ajoutée à `msDS-KeyCredentialLink` | 5136, 4768 par certificat |
| **Abus d'AD CS** | Certificat obtenu au nom d'un autre | 4886 et 4887 sur l'autorité, 4768 par certificat |
| **DCShadow** | Faux contrôleur qui pousse des modifications | 4742, 5137, 5141, métadonnées de réplication |

> **Le certificat survit au changement de mot de passe.** Si l'attaquant a pu en demander un, il reste valable jusqu'à son expiration ou sa révocation. La base de l'autorité de certification fait partie des preuves à collecter.

## 20.4 Investigation des modifications AD

Les modifications d'objets AD (comptes créés, groupes modifiés, GPO ajoutées, ACL modifiées) sont enregistrées dans les Event Logs (Event ID 5136 pour les modifications d'attribut via LDAP, Event IDs 4720/4728/4732 pour la gestion des comptes et groupes) et dans les métadonnées de réplication (parsables par ADTimeline).

L'analyse du fichier **ntds.dit** (la base de données AD, stockée sur les DC dans `C:\Windows\NTDS\`) et de la ruche SYSTEM du même contrôleur, avec **secretsdump.py** (Impacket) ou **DSInternals** (PowerShell), permet d'extraire les hashes NTLM de tous les comptes, de vérifier les mots de passe (comparaison avec des dictionnaires pour identifier les mots de passe faibles que l'attaquant a pu craquer), et d'auditer les comptes (date de création, date de dernière connexion, membership des groupes).

**BloodHound** (en mode défensif) peut être utilisé pour visualiser les chemins d'attaque que l'attaquant a pu emprunter : quels comptes avaient des droits sur quels systèmes, quels chemins menaient au Domain Admin, quelles ACL permettaient l'élévation de privilèges. La carte montre des chemins **possibles** aujourd'hui, pas celui qui a été suivi, et l'attaquant a pu modifier les droits entre-temps. C'est un outil offensif (utilisé par les pentesters et les attaquants pour la reconnaissance) qui est aussi un outil défensif puissant pour comprendre comment la compromission a été possible.

## 20.5 Fil rouge — MUSIC BOX : la compromission AD

> **🔬 MUSIC BOX — Épisode 17**
>
> L'investigation AD révèle la séquence complète :
>
> **ADTimeline :** 3 modifications critiques identifiées. (1) J-30 (4 février) : création du compte `svc-monitor-temp` (ajouté au groupe Domain Admins). (2) J-14 : modification de l'attribut `msDS-AllowedToDelegateTo` sur le compte `svc-backup` — délégation Kerberos contrainte ajoutée, permettant l'impersonation d'administrateurs. (3) J-7 : création d'une GPO « Application Update Policy » dans une OU peu surveillée — contenu : script PowerShell de staging de données.
>
> **ntds.dit (secretsdump.py) :** extraction des hashes de tous les comptes. Comparaison **hors ligne** avec la base d'empreintes de Have I Been Pwned, téléchargée, et un dictionnaire : 23 comptes ont des mots de passe faibles (< 12 caractères, mots du dictionnaire). Le compte `svc-backup` avait le mot de passe `NovaPharma2024!` — cracable en 2 heures avec un GPU moderne.

[^adtimeline-2]: ANSSI, [dépôt ADTimeline](https://github.com/ANSSI-FR/ADTimeline).
[^fo-dcsync]: Elastic, [First time seen account performing DCSync](https://www.elastic.co/guide/en/security/current/first-time-seen-account-performing-dcsync.html).

---
