---
title: Chapitre 21 — Investigation des identités hybrides, du cloud et des accès distants
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie V — Investigation réseau et identité
  - index.md
---

*Ce chapitre traite l'investigation au-delà du périmètre AD classique : les environnements hybrides (AD sync avec Entra ID), les services cloud (M365, AWS), et les accès distants (VPN). Il est conçu comme un chapitre de synthèse orienté identité — la question transversale étant : comment l'attaquant a-t-il pivoté entre l'on-premise et le cloud ?*

## 21.1 Investigation des accès VPN

Les logs VPN sont une source critique pour identifier l'accès initial et le mouvement latéral inter-sites. L'indicateur le plus connu est le **voyage impossible** : le même utilisateur à Paris et à Hong Kong à une heure d'intervalle. Il a ses faux positifs (VPN personnel, opérateur mobile, proxy d'entreprise).

L'**origine de la connexion** apprend souvent davantage. Une connexion venue d'un centre de données n'est pas un salarié en déplacement. À l'inverse, un attaquant sérieux loue une adresse résidentielle dans la bonne ville, et l'adresse seule ne suffit plus à l'écarter.

On regarde alors le reste : un **nom de machine inconnu**, un système différent, des horaires inhabituels, ou **deux sessions simultanées** pour un seul compte. Les **comptes rarement actifs** sont à examiner en premier, comme `admin_rh_ext`, du sous-traitant GestPaie dans le cours IR, ou `svc-backup` dans MUSIC BOX.

> **L'équipement VPN est lui-même un suspect.** Les exploits étaient le premier vecteur initial en 2025 (32 % des cas étudiés par Mandiant), et les équipements en bordure de réseau en sont une cible favorite.[^fo-mtrends-2] Un équipement compromis produit des journaux qui ne valent plus rien. Il a rarement un EDR : exporter la configuration, l'image du système et un dump mémoire si l'éditeur le permet, **avant** la mise à jour qui efface tout, puis utiliser l'outil de vérification d'intégrité de l'éditeur.

## 21.2 Investigation Microsoft 365 et Entra ID

Le **Unified Audit Log** (UAL) est la source centrale pour l'investigation M365. Les événements les plus pertinents : `UserLoggedIn` (connexions — corréler avec le Sign-in Log pour la géolocalisation et le device info), `New-InboxRule` et `Set-InboxRule` (règles de forwarding — technique BEC classique), `FileDownloaded` et `FileAccessed` (accès aux fichiers SharePoint/OneDrive), `Add application` et `Consent to application` (app registrations OAuth — technique de persistance cloud), et `Update StsRefreshTokenValidFrom` (révocation de token — une révocation non initiée par l'IT est suspecte). Ajouter `MailItemsAccessed`, qui dit quels messages ont été **lus** : c'est lui qui permet de délimiter ce que l'attaquant a vu. Il peut se présenter par message (*Bind*) ou par dossier synchronisé (*Sync*) ; dans le second cas, considérer tout le dossier comme lu.

Les **Sign-in Logs** d'Entra ID fournissent des détails sur chaque authentification : IP, géolocalisation, device info, résultat de la conditional access policy, et méthode MFA utilisée. Regarder aussi les connexions **non interactives** (renouvellements de jetons), dans un onglet séparé : c'est là que vit un jeton volé.

**Reconnaître un vol de session** (page de phishing relais, ou *AitM*) : la connexion est réussie, **avec** MFA, car la victime l'a validé elle-même. Les indices sont ailleurs : adresse d'hébergeur, appareil non enregistré, puis le **même identifiant de session** utilisé depuis une autre adresse. Une variante, le phishing par code d'appareil, n'imite même aucune page : la victime saisit un code sur le vrai site Microsoft. Le type d'authentification « device code » du journal la trahit.

Quand l'AD on-premise est synchronisé avec Entra ID via **Entra Connect Sync** (ex-Azure AD Connect), une compromission d'un côté peut atteindre l'autre. Mais pas n'importe comment : **le hash NTLM d'un compte ne permet pas de se connecter à Entra ID**, qui ne stocke qu'un dérivé de ce hash. Les vrais ponts sont les suivants :

| Pont | Sens | Trace à chercher |
|---|---|---|
| **Compte de synchronisation AD** (`MSOL_…`) | Serveur Entra Connect → AD | 4662 depuis une autre machine que le serveur de synchronisation |
| **Compte de synchronisation cloud** | Serveur Entra Connect → Entra | Connexion du compte `Sync_…` hors du serveur |
| **Mot de passe en clair cassé** | AD → Entra | Connexion réussie, MFA absent ou relayé |
| **SSO transparent** (`AZUREADSSOACC`) | AD → Entra | Ticket pour ce compte, mot de passe jamais renouvelé |
| **Agent d'authentification directe** | Serveur → Entra | Nouvel agent enregistré, agent modifié |
| **AD FS** (*Golden SAML*) | Serveur → Entra | Connexion fédérée sans événement côté AD FS |
| **PRT ou cookie volé** | Poste → Entra | Session depuis un appareil inattendu |

Microsoft referme progressivement ces portes : en 2026, la correspondance forcée entre un compte AD et un compte Entra à privilèges a été bloquée, après des travaux montrant comment la détourner.[^fo-syncjack]

**L'ordre des gestes compte.** Révoquer les sessions et bloquer le compte arrête l'attaquant, mais il faut avoir exporté avant : journaux de connexion, règles de messagerie, applications consenties, méthodes MFA enregistrées, appareils ajoutés.

## 21.3 Investigation AWS

Les sources forensic AWS incluent **CloudTrail** (appels API de gestion enregistrés par défaut : `RunInstances` pour les EC2, `CreateUser` pour IAM — avec l'IP source, l'identité appelante, et le timestamp ; les accès aux données comme `GetObject` sur S3 sont des *data events*, à activer explicitement), les **VPC Flow Logs** (métadonnées réseau — source, destination, port, volume, accept/reject), les **S3 Access Logs** (accès aux buckets — qui a accédé à quel objet, quand), et les **EBS Snapshots** (pour la préservation de l'état d'un volume sans arrêter l'instance).

L'investigation AWS se concentre sur les questions d'identité : quel utilisateur IAM ou quel rôle a été utilisé ? depuis quelle IP ? les access keys sont-elles les mêmes que celles présentes sur un serveur compromis ? (corrélation on-premise → cloud). L'historique par défaut de CloudTrail couvre 90 jours d'événements de gestion[^cloudtrail-2] — au-delà, ou pour les *data events*, il faut un trail configuré vers S3 ou CloudWatch, mis en place avant l'incident.

**L'identifiant de clé donne déjà une information.** Une clé qui commence par `AKIA` est **permanente** et appartient à un utilisateur IAM : elle ne s'éteint que si on la désactive. Une clé qui commence par `ASIA` est **temporaire**, issue d'un rôle ou d'une session. Pour savoir qui l'a obtenue, on cherche l'événement `AssumeRole` qui précède. Attention, désactiver la clé permanente **ne coupe pas** les sessions temporaires déjà ouvertes : il faut aussi révoquer les sessions du rôle.

**Actions de l'attaquant à rechercher en premier** : `GetCallerIdentity` (il vérifie ce qu'il a volé), `CreateAccessKey`, `CreateUser`, `UpdateAssumeRolePolicy`, `StopLogging` et `DeleteTrail`, partage de snapshots vers un autre compte.

**Isoler une instance sans la perdre** : retirer l'instance du groupe d'autoscaling, appliquer un groupe de sécurité vide, faire un dump mémoire par l'agent d'administration, puis un snapshot des volumes vers un compte dédié aux preuves. Les disques attachés à l'hôte (*instance store*) disparaissent à l'arrêt.

## 21.4 Fil rouge — MUSIC BOX : le pivot vers le cloud

> **🔬 MUSIC BOX — Épisode 18**
>
> L'investigation cloud confirme l'exfiltration. CloudTrail (trail configuré avec les data events S3) montre 347 appels `GetObject` sur le bucket `projets-molecule-np427` en 5 jours. La chaîne se remonte en deux pas : l'utilisateur IAM `svc-backup`, avec sa clé permanente (`AKIA...`), appelle `AssumeRole` et obtient une session temporaire (`ASIA...`) du rôle `svc-backup-role` ; c'est elle qui lit les objets. La clé permanente est celle du fichier `~/.aws/credentials` du serveur SRV-RD-01.
>
> **C'est un second canal de sortie**, distinct de `rclone`. Sur le poste, 180 Go sont partis vers un espace S3 **de l'attaquant**. Ici, l'attaquant lit directement l'espace S3 **de NovaPharma**, depuis son propre serveur : ni le proxy ni l'EDR ne peuvent le voir. Le champ `bytesTransferredOut` de CloudTrail donne le volume, que le rapport présente à part.
>
> M365 : le UAL montre une connexion au compte `j.mallet@novapharma.com` depuis l'IP C2 `103.xx.xx.xx` à J-20 (cookie de session copié dans le navigateur par le RAT ; mimikatz n'y est pour rien). `MailItemsAccessed` montre l'accès à 15 emails contenant des informations sur la stratégie de brevet de NovaPharma pour la molécule NP-427. Aucune règle de forwarding n'a été créée — l'accès était ponctuel et ciblé.

[^cloudtrail-2]: AWS, [historique des événements CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).
[^fo-mtrends-2]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).
[^fo-syncjack]: Semperis, [SyncJacking](https://www.semperis.com/blog/syncjacking-azure-ad-account-takeover/) ; Petri, [durcissement d'Entra Connect](https://petri.com/microsoft-entra-connect-security-hardening/), 2026.

---
