---
title: Chapitre 22 — Exfiltration et communication C2
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IV — Use cases : scénarios de menace'
  - index.md
---

Les données volées doivent sortir, et les ordres doivent entrer. Ces deux flux traversent forcément le réseau de l'organisation, ce qui en fait l'une des meilleures occasions de voir un attaquant qui aurait échappé aux outils installés sur les postes.

## 22.1 Exfiltration

Le signal le plus simple est le **volume** : un utilisateur qui envoie 12 Go vers `mega.nz` en 4 heures n'a pas un comportement normal. On additionne les octets sortants par personne et par destination, et l'on compare aux jours précédents. La **destination** donne un second indice, qu'il s'agisse d'un service de partage grand public ou d'un espace de stockage que personne n'utilise dans l'entreprise. L'**outil**, enfin, se reconnaît à son nom, à son empreinte ou à ses arguments : `rclone` est de loin le plus courant.

| Signal | Comment le chercher | Faux positif courant |
|---|---|---|
| **Volume sortant anormal** | Somme des octets envoyés, par personne et par destination | Sauvegarde, visioconférence |
| **Service de partage** | Domaines `mega.nz`, `gofile.io`, espaces de stockage inconnus | Échange métier avec un partenaire |
| **`rclone`, `restic`, WinSCP** | Nom, empreinte, `OriginalFileName`, arguments | Équipe système |
| **Grosse archive créée** | Sysmon 11 : `.7z`, `.rar`, `.zip` volumineux | Livraison de fichiers |
| **Tunnel DNS** | Beaucoup de sous-domaines longs et uniques vers **un** domaine | Antivirus, CDN |

Le **tunnel DNS** est un cas à part. Presque aucun réseau ne bloque les requêtes DNS, et un attaquant peut donc cacher des données dans les noms qu'il demande, morceau par morceau. On ne le voit pas dans le proxy, mais il a une forme reconnaissable : des sous-domaines très longs, tous différents, vers un seul domaine.

```text
index=dns
| rex field=query "(?<domaine>[^.]+\.[^.]+)$"
| eval longueur=len(query)
| stats count dc(query) as uniques avg(longueur) as moyenne by src_ip domaine
| where uniques > 500 AND moyenne > 50
```


L'extraction du domaine est simplifiée : elle se trompe pour les noms en `.co.uk` ou `.gouv.fr`.

Des services de partage disparaissent, d'autres naissent. Mieux vaut alerter sur la **catégorie** du proxy et sur le **volume** que sur une liste figée.

## 22.2 Commande et contrôle (C2)

Un programme malveillant contacte régulièrement son serveur pour demander des ordres. Le **battement** se détecte par une analyse statistique des intervalles : un processus qui contacte la même adresse toutes les 45 secondes, à 5 % près, est un automate. D'autres signaux complètent celui-là, comme un domaine tout récent, un nom fabriqué par un algorithme (`xj7kzp2m9q.xyz`), ou une connexion HTTPS vers une adresse nue, sans nom de domaine.

| Signal | Lecture |
|---|---|
| **Battement régulier** | Calcul de l'intervalle et de sa variation (Ch.15) |
| **Domaine très récent** | Déposé depuis quelques jours, vu sur un seul poste |
| **Domaine aléatoire (DGA)** | Suite de caractères sans sens, beaucoup de réponses `NXDOMAIN` |
| **Connexion à une adresse nue** | HTTPS sans nom de domaine : rare pour un usage humain |
| **Empreinte TLS (JA3, JA4)** | Identifie le logiciel client, même chiffré |
| **Service légitime détourné** | Telegram, Discord, GitHub, tunnels Cloudflare : le domaine est « propre » |

L'**empreinte TLS** mérite un mot. Même chiffrée, une connexion commence par une présentation : le programme annonce les options qu'il connaît, dans un certain ordre. Un outil malveillant ne se présente pas comme Chrome, ce qui permet de le distinguer sans rien déchiffrer. JA3, la première méthode, perd en fiabilité, car les navigateurs récents mélangent volontairement l'ordre de leurs extensions ; **JA4** a été conçu pour y résister.

Le dernier cas du tableau est le plus difficile. Quand l'attaquant passe par Telegram, Discord ou GitHub, le domaine est « propre », connu et autorisé. La bonne question n'est alors plus « ce domaine est-il dangereux ? », mais « **pourquoi ce programme** lui parle-t-il ? ». Un navigateur qui ouvre GitHub est banal ; un `rundll32.exe` qui interroge Telegram ne l'est pas.

## 22.3 Mener l'enquête : quelque chose est-il sorti ?

C'est la question que tout le monde posera, de la direction au service juridique : quelque chose est-il sorti ? On y répond en cinq temps.

1. **Combien ?** Octets **envoyés**, comparés aux 30 derniers jours de la même personne.
2. **Vers où ?** Propriétaire de la destination, déjà utilisée par d'autres ?
3. **Avec quoi ?** Navigateur, client de synchronisation, `rclone`, script ?
4. **Quoi ?** Fichiers lus juste avant (5145, audit du partage), archive créée (Sysmon 11).
5. **Qui ?** La personne, ou quelqu'un avec son compte ?

La réponse doit ensuite être formulée avec soin, parce que chaque phrase demande un niveau de preuve différent :

| Ce que l'on peut dire | Preuve nécessaire |
|---|---|
| « Des données sont sorties » | Volume envoyé, vu par deux sources |
| « Ces fichiers sont sortis » | Liste dans un journal, une archive ou l'audit cloud |
| « Rien n'est sorti » | Presque impossible à prouver : écrire « aucune sortie anormale observée, sur telle période et telles sources » |

La nuance compte : elle décide d'une notification à la CNIL et d'un message aux personnes concernées. Écrire trop peu expose à cacher une fuite réelle ; écrire trop oblige à prévenir des milliers de personnes pour rien.

---
