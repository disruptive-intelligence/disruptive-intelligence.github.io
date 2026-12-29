---
title: Chapitre 17 — Construction de la timeline d'attaque
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

## 17.1 Méthode de reconstruction

La timeline d'attaque est le livrable central de l'investigation IR. Elle reconstitue la séquence complète des actions de l'attaquant, de la compromission initiale au déploiement final, en passant par chaque étape intermédiaire. La méthode est rétrospective : partir de ce qu'on sait (l'alerte qui a déclenché l'IR) et remonter dans le temps, événement par événement, jusqu'au patient zéro.

Pour chaque événement identifié, rechercher l'événement précédent : « PsExec a été exécuté sur DC01 à 22h17 — d'où venait la session ? depuis quel poste ? avec quel compte ? ce compte était-il compromis avant ? comment ? » Remonter de machine en machine, de compte en compte, jusqu'au point d'entrée initial.

Puis reconstruire la séquence dans l'ordre chronologique, en identifiant les phases ATT&CK (voir 17.3).

Les **trous** sont aussi importants que les événements. Entre une connexion VPN le lundi et un outil déposé le jeudi, il s'est forcément passé quelque chose : soit on ne l'a pas encore trouvé, soit la source qui l'aurait montré n'existe pas. Il faut l'écrire dans les deux cas, et chercher ce qui pourrait combler le vide.

Une ligne de chronologie utile comporte toujours les mêmes informations, y compris sa source et sa solidité :

| Heure (UTC) | Machine | Compte | Action | Source | Solidité |
|---|---|---|---|---|---|
| 13/03 21:17:04 | DC01 | `svc_deploy` | Service PSEXESVC installé | System 7045 | Vu |
| 13/03 21:16:58 | DC01 | `svc_deploy` | Connexion réseau depuis FS01 | Security 4624, type 3 | Vu |
| vers 13/03 21:10 | FS01 | inconnu | Outil déposé | Analyste, MFT | Supposé |

## 17.2 Corrélation multi-sources

Les logs d'une seule source ne racontent qu'une partie de l'histoire. L'Event Log Windows montre que PsExec a été exécuté, mais pas d'où venait la connexion. Le log VPN montre qu'un compte s'est connecté depuis l'extérieur, mais pas ce que l'utilisateur a fait ensuite. Le log proxy montre un flux vers AWS S3, mais pas quel processus l'a généré. La corrélation entre sources reconstitue la séquence complète.

Le SRUM, présenté au chapitre 19, comble souvent le dernier manque : il dit quel processus a envoyé des données, mais pas vers où. Associé au proxy, qui dit vers où mais pas quel processus, il donne la réponse complète.

Outils pour la construction de timeline : le SIEM (Splunk, ELK, Sentinel) pour la corrélation des logs centralisés, Plaso/log2timeline pour la construction d'une « Super Timeline » à partir des artefacts forensic d'un endpoint (fusion de la MFT, du Prefetch, des Event Logs, du registre en une seule timeline chronologique), et Timesketch pour la visualisation collaborative de la timeline résultante.

Pour une simple pile de journaux Windows, **Hayabusa** et **Chainsaw** vont beaucoup plus vite que Plaso : ils passent des milliers d'événements au filtre de règles de détection et rendent une première chronologie en quelques minutes. Les commandes sont au chapitre 45.

> **Piège fréquent :** les fuseaux. Un pare-feu en heure locale, un serveur en UTC et un export converti par le tableur donnent une chronologie fausse. Tout convertir en UTC et garder l'heure d'origine dans une colonne.

## 17.3 Mapping ATT&CK

Chaque étape du chemin d'attaque est cartographiée sur la matrice MITRE ATT&CK. Ce mapping remplit trois fonctions : il structure le rapport final (les TTP sont décrites dans un vocabulaire normalisé que les autres équipes de sécurité comprennent), il oriente la remédiation (pour chaque technique utilisée par l'attaquant, quelle détection ou quelle mesure préventive aurait pu la contrer ?), et il facilite le partage avec la communauté (IoC + TTP ATT&CK = renseignement actionnable pour les pairs).

Deux précautions évitent les cartographies décoratives. On note l'identifiant d'une technique **quand le fait est établi**, pas quand on le soupçonne. Et l'on décrit l'action, pas l'outil : PsExec peut servir à exécuter une commande à distance, à transférer un fichier ou à obtenir les droits système, et ce ne sont pas les mêmes techniques.

## 17.4 Fil rouge — BLACKTIDE : la timeline complète

> **🔍 BLACKTIDE — Épisode 17**
>
> Après 36 heures d'investigation, la timeline est reconstituée :
>
> | Date | Action | Technique ATT&CK |
> |------|--------|-------------------|
> | J-35 (6 fév.) | Phishing ciblé sur le DRH de GestPaie — email avec pièce jointe Excel contenant macro VBA | T1566.001 — Spearphishing Attachment |
> | J-35 | Macro exécutée → téléchargement et exécution de Lumma infostealer | T1204.002 — User Execution: Malicious File |
> | J-35 | Lumma collecte credentials navigateur, cookies, credentials VPN Arvantis | T1555 — Credentials from Password Stores |
> | J-28 (13 fév.) | Première connexion VPN au réseau Arvantis avec le compte compromis (`admin_rh_ext`), 20h47 | T1078 — Valid Accounts |
> | J-25 (16 fév.) | Exécution de BloodHound pour reconnaissance AD (détecté rétrospectivement via DNS) | T1087.002 — Account Discovery: Domain Account |
> | J-21 (20 fév.) | Kerberoasting — demande de TGS pour 12 comptes de service avec SPN | T1558.003 — Kerberoasting |
> | J-21 | Crackage offline du hash du compte `svc_deploy` (mot de passe : `Deploy2024!`, 11 caractères) — 4h | T1110.002 — Password Cracking |
> | J-14 (27 fév.) | DCSync sur DC01 — dump de tous les hashes NTLM, y compris krbtgt | T1003.006 — DCSync |
> | J-12 (1er mars) | Création d'un Golden Ticket avec le hash krbtgt | T1558.001 — Golden Ticket |
> | J-12 | Création de 3 comptes admin cachés dans des OU peu surveillées | T1136.002 — Create Account: Domain Account |
> | J-7 (6 mars) | Installation de rclone sur 3 serveurs internes, exfiltration vers AWS S3 | T1567.002 — Exfiltration to Cloud Storage |
> | J-7 à J-0 | Exfiltration progressive : 380 Go de données R&D et RH | T1567.002 — Exfiltration to Cloud Storage |
> | J-0 (13 mars) | Création d'une GPO malveillante « Windows Update Configuration » | T1484.001 — Group Policy Modification |
> | J-0, 22h10 | Déploiement de PhantomCrypt via GPO sur les serveurs de fichiers | T1486 — Data Encrypted for Impact |
> | J-0, 22h17 | Détection EDR — PsExec + désactivation Defender | T1685 — Disable or Modify Tools |

---
