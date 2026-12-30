---
title: Partie VIII — Application et synthèse
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - index.md
---

*Cette partie est un atelier de synthèse : 4 cas complets qui appliquent l'intégralité de la méthodologie forensic sur des types d'incidents distincts. Chaque cas suit le processus complet : identification → préservation → acquisition → analyse → rapport.*

---


## Chapitre 30 — Cas complet : compromission Windows avec mouvement latéral et exfiltration

Synthèse du fil rouge MUSIC BOX sous forme de cas autonome. Du spearphishing initial (J-60) au rapport final, en passant par le dump RAM, le triage KAPE, l'image disque, l'analyse mémoire (process hollowing, credentials en mémoire), l'analyse des artefacts d'exécution (Prefetch, Amcache, SRUM confirmant l'exfiltration), la détection du mouvement latéral (PsExec traces, RDP traces, SSH vers le serveur Linux), l'investigation AD (Kerberoasting, DCSync), la détection de l'anti-forensics (timestomping, log clearing), et la production du rapport pour le juge et le COMEX. La timeline unifiée de 60 jours est le livrable central.

| Jour | Fait | Sources |
|---|---|---|
| **J-60** (5 janv.) | Mail piégé, macro, RAT | PST, Prefetch de `certutil`, proxy |
| **J-46** | WDigest réactivé | Date de la clé de registre, seule |
| **J-45** (20 janv.) | Mimikatz, Kerberoasting | Prefetch, 4769 |
| **J-30** (4 févr.) | `svc-backup` utilisé, compte admin créé, clé SSH | 4624, ADTimeline, `authorized_keys` |
| **J-20** (14 févr.) | Boîte mail consultée avec un cookie volé | Audit Microsoft 365, connexions Entra ID |
| **J-14** (20 févr.) | PsExec sur DC01, DCSync | 7045, 4662 relié au 4624 |
| **J-12 à J-1** | 180 Go sortis par `rclone` | SRUM, proxy |
| **J-1** (5 mars) | Journal de DC01 effacé | 1102, SIEM |
| **J** (6 mars) | Alerte EDR | EDR |

Chaque ligne s'appuie sur au moins deux sources, sauf J-46 et l'alerte de l'EDR. Le rapport le dit : la réactivation de WDigest est **probable** à cette date, pas établie.

**Réponses aux questions de départ.** L'attaquant est entré par une pièce jointe piégée, puis a volé un compte de service trop puissant au mot de passe faible. Il a sorti environ 180 Go du poste, plus les 347 objets lus directement dans l'espace S3. L'enquête décrit une infrastructure et un outillage, mais ne désigne aucun groupe avec certitude.

Est-il encore présent ? Aucune trace n'a été trouvée après confinement. Il faut toutefois renouveler `krbtgt`, les comptes de service et les clés AWS avant d'affirmer quoi que ce soit.

**Ce qui n'a pas pu être établi** figure aussi dans le rapport : les connexions Entra ID d'avant J-30, effacées par la rétention, le contenu exact des archives envoyées, et l'usage éventuel d'un Golden Ticket.

**Les trois leçons.** Le SIEM a sauvé l'enquête quand le journal du contrôleur a été effacé. Le compte de service était administrateur du domaine sans raison. Et un envoi de 15 Go par soir vers un stockage inconnu n'a déclenché aucune alerte pendant douze jours.


## Chapitre 31 — Cas complet : investigation insider threat

Un chercheur senior de NovaPharma annonce son départ pour un concurrent. Trois semaines après son départ, un audit DLP révèle : 45 Go de documentation de recherche copiée sur une clé USB personnelle dans les 10 jours précédant le départ, et un upload de 12 Go vers un compte Google Drive personnel depuis le réseau d'entreprise.

> **Première urgence : le poste.** Trois semaines après un départ, il est souvent déjà réinstallé pour un autre. Bonne pratique à écrire dans la procédure de départ : garder le disque des postes sensibles 90 jours avant toute réattribution.

L'investigation forensic du poste (Windows 11) utilise les artefacts USB (registre USBSTOR, SetupAPI logs — identification du modèle et du numéro de série de la clé USB, dates de connexion), les ShellBags (navigation dans les dossiers de recherche confidentielle), les LNK files (fichiers ouverts depuis la clé USB), le navigateur Chrome (historique de connexion à Google Drive, volumes uploadés — confirmés par les logs proxy), et le SRUM (confirmation du volume de données transférées par Chrome vers Google Drive).

| Question | Artefact | Ce que cela ne prouve pas |
|---|---|---|
| Quelle clé USB ? | USBSTOR, `setupapi.dev.log`, numéro de série | Que la clé lui appartient |
| Quels fichiers y ont été ouverts ? | LNK et Jump Lists avec numéro de volume | Que tous ont été **copiés** : Windows ne journalise pas la copie par défaut |
| Combien ? | Alerte DLP, SRUM pour le réseau | Le contenu des 45 Go sans la clé |
| Vers quel compte Google ? | Profil Chrome, proxy avec inspection | Ce qui en a été fait ensuite |
| Était-ce lui ? | Session, badge, horaires, autres activités | Rien isolément |

**L'hypothèse innocente doit être testée** : sauvegarde demandée par le service, télétravail, consigne de transmission du dossier. La chercher sérieusement protège aussi l'entreprise.

**Le cadre juridique** change avec le départ du salarié. Puisqu'**il a quitté l'entreprise**, une sanction disciplinaire n'est plus possible. Restent l'action civile (confidentialité, non-concurrence, secret des affaires) et la plainte. Les **qualifications possibles**, à choisir par l'avocat, vont de la divulgation d'un secret de fabrication (article L. 1227-1 du Code du travail) à l'abus de confiance ou à l'extraction frauduleuse de données (article 323-3 du Code pénal).

La **preuve** suppose une charte sur les clés USB, des salariés informés et une collecte ciblée. Le compte Google personnel ne se consulte **jamais**, même si la session est restée ouverte. Côté **RGPD**, si des données de patients d'essais cliniques sont dans la copie, c'est une violation à évaluer sous 72 heures.

Des **mesures rapides** existent aussi : le juge peut autoriser, sans prévenir l'autre partie, un commissaire de justice à rechercher les fichiers chez l'ancien salarié (article 145 du Code de procédure civile).

**Un seul rapport de faits**, complété si besoin par une note courte pour la DRH et une pour l'avocat. Deux versions du même rapport finissent par se contredire, et la partie adverse n'a plus qu'à lire les différences.


## Chapitre 32 — Cas complet : investigation serveur Linux compromis

Un serveur web exposé sur Internet (Ubuntu 22.04, Apache, application PHP interne) est compromis via une vulnérabilité d'injection SQL dans l'application. L'attaquant a obtenu un shell via un webshell PHP, escaladé ses privilèges via un exploit kernel local, et déployé un cryptominer.

> **Le cryptomineur est peut-être le deuxième visiteur.** C'est le locataire bruyant : il attire l'attention parce qu'il consomme le processeur. La même faille a pu servir avant lui, à quelqu'un de plus discret. L'enquête ne s'arrête pas à la première explication.

L'investigation Linux : logs Apache (identification de la requête d'injection SQL initiale, accès au webshell), auth.log (tentatives de su, sudo, escalade de privilèges), bash_history (commandes de l'attaquant — reconnaissance, téléchargement du cryptominer, installation du crontab de persistance), crontab (le cryptominer est relancé toutes les 5 minutes), analyse du webshell PHP (code obfusqué, capacités de commande), et analyse du binaire cryptominer (IoC, pool de mining, wallet — pour estimer les revenus de l'attaquant).

**Ordre de travail :**

1. **À chaud** : processus et connexions, `/proc/<pid>/exe`, dump mémoire, collecte UAC, puis snapshot si c'est une VM.
2. **Dater le webshell** : date de changement (`ctime`) plutôt que de modification, que l'attaquant peut choisir. Puis chercher dans les logs Apache la **première** requête vers ce fichier, et ce que la même adresse a fait avant.
3. **Relier les comptes** : tout ce que fait le webshell est exécuté par `www-data`. Le passage à `root` laisse souvent des erreurs noyau dans `kern.log`.
4. **Évaluer la base de données** : quelles tables l'application pouvait-elle lire ? C'est la question de la CNIL, plus importante que le mineur.
5. **Regarder autour** : clés SSH, secrets de l'application, accès au réseau interne.

> Les logs web n'enregistrent pas le **corps** des requêtes POST. On sait que le webshell a été appelé 214 fois, pas ce qui lui a été demandé.

Spécificités : pas d'EDR sur le serveur (l'investigation repose entièrement sur les logs système et les artefacts du système de fichiers), logs limités (auth.log ne garde que quatre fichiers après rotation, soit environ un mois ; les plus anciens sont perdus), et reconstruction à partir d'artefacts fragiles (l'attaquant a supprimé son bash_history, mais des fragments sont récupérés dans le swap par recherche de strings).

**Conclusion type** : vecteur établi, élévation de privilèges établie, minage établi. Accès à la base : possible, non observé, **non exclu**. Le serveur est reconstruit depuis une source saine, pas nettoyé, et la requête vulnérable corrigée avant la remise en ligne.


## Chapitre 33 — Cas complet : compromission AD et identités hybrides cloud

Un groupe hospitalier français (3 sites, 2 000 utilisateurs, AD synchronisé avec Microsoft 365 via Entra Connect Sync) est victime d'une compromission qui commence par un phishing sur M365 (token volé via un kit AitM — Adversary-in-the-Middle), se poursuit vers l'AD on-premise, puis atteint les données de santé des patients via l'application métier hospitalière.

**Le chemin exact, étape par étape** (un jeton cloud volé n'ouvre pas directement un serveur interne) :

1. La victime est un technicien du support. Sa session volée donne accès au portail VPN, qui fait confiance à Entra ID.
2. Depuis le réseau interne, l'attaquant trouve le serveur Entra Connect, administré avec un compte local partagé, et en devient administrateur.
3. Il en extrait le mot de passe du compte de synchronisation AD, qui a le droit de répliquer les empreintes : c'est un DCSync, avec un compte légitime.
4. Avec l'empreinte de `krbtgt`, il forge un Golden Ticket et ouvre l'application métier.

```mermaid
flowchart LR
    A["Session cloud<br/>volée"] --> B["VPN"] --> C["Serveur<br/>Entra Connect"] --> D["DCSync et<br/>Golden Ticket"] --> E["Dossiers<br/>patients"]
```


L'investigation combine forensic cloud (UAL M365 — identification du phishing initial et du token volé, Sign-in Logs — détection du MFA bypass par le kit AitM), forensic AD (Event Logs DC — DCSync détecté via 4662, Golden Ticket détecté via anomalies Kerberos, ADTimeline — modifications d'objets), et forensic endpoint (analyse du serveur Entra Connect — extraction de la configuration de synchronisation et des credentials stockées par le connecteur).

| Étape | Preuve décisive | Piège |
|---|---|---|
| **Session volée** | Même identifiant de session, deux adresses | MFA « réussi » dans le journal |
| **Entrée VPN** | Journal VPN, nom de machine inconnu | Authentification déléguée : chercher aussi côté Entra |
| **Serveur de synchronisation** | 4624, 4688, accès à la base locale | Serveur souvent exclu de la supervision |
| **DCSync** | 4662 du compte `MSOL_…` relié à une **autre** adresse | Compte exclu des alertes |
| **Golden Ticket** | 4769 sans 4768 | Exige les journaux de **tous** les contrôleurs |
| **Dossiers patients** | Journal d'accès de l'application | Sans lui, impossible de dire quels patients prévenir |

**Reprendre le contrôle dans le bon ordre :** couper la synchronisation, révoquer les sessions cloud, renouveler les comptes de synchronisation, changer `krbtgt` deux fois, reconstruire le serveur Entra Connect, puis rétablir le lien. Traiter un seul des deux mondes laisse l'autre servir de porte de retour.

**Spécificité santé** : l'enquête travaille avec des soins en cours. Isoler un serveur d'imagerie est une décision médicale autant que technique. Un établissement de santé signale aussi l'incident au CERT Santé.

Ce cas illustre la complexité croissante des investigations dans les environnements hybrides : l'attaquant pivote entre le cloud et l'on-premise en exploitant les mécanismes de synchronisation qui, par design, font le pont entre les deux mondes. L'investigation doit couvrir les deux environnements de manière intégrée, pas séparée.

---
