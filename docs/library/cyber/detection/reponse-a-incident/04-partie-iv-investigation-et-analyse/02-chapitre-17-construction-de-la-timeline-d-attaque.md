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

1. Partir du fait le plus sûr (l'alerte).
2. Chercher **ce qui l'a précédé** : quelle session, depuis quelle machine, avec quel compte ?
3. Recommencer sur la machine précédente, jusqu'à l'entrée.
4. Relire dans l'ordre chronologique et marquer les **trous**.
5. Chercher ce qui comblerait chaque trou.

Une ligne de chronologie utile :

| Heure (UTC) | Machine | Compte | Action | Source | Solidité |
|---|---|---|---|---|---|
| 13/03 21:17:04 | DC01 | `svc_deploy` | Service PSEXESVC installé | System 7045 | Vu |
| 13/03 21:16:58 | DC01 | `svc_deploy` | Connexion réseau depuis FS01 | Security 4624, type 3 | Vu |
| vers 13/03 21:10 | FS01 | inconnu | Outil déposé | Analyste, MFT | Supposé |

## 17.2 Corrélation multi-sources

| Source | Elle dit | Elle ne dit pas |
|---|---|---|
| Journal Windows | PsExec a tourné ici | Qui était derrière le compte |
| VPN | Ce compte est entré de cette adresse | Ce qu'il a fait ensuite |
| Proxy | Des gigaoctets sont partis | Quel processus les a envoyés |
| SRUM | Quel processus a envoyé des données | Vers où |

Outils : le SIEM pour les journaux centralisés, **Hayabusa** ou **Chainsaw** pour une pile de journaux Windows, **Plaso** pour fusionner tous les artefacts d'une machine, **Timesketch** pour travailler à plusieurs. Les commandes sont au chapitre 45.

> **Piège fréquent :** les fuseaux. Un pare-feu en heure locale, un serveur en UTC et un export converti par le tableur donnent une chronologie fausse. Tout convertir en UTC et garder l'heure d'origine dans une colonne.

## 17.3 Mapping ATT&CK

- Noter l'identifiant de technique **quand le fait est établi**, pas avant.
- Il sert à nommer dans le rapport, à trouver la détection manquante, à partager avec d'autres équipes.
- Un outil peut correspondre à plusieurs techniques. Décrire l'action, pas l'outil.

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
