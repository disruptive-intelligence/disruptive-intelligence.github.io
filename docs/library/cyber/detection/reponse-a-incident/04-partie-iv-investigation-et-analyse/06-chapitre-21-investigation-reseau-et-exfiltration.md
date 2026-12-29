---
title: Chapitre 21 — Investigation réseau et exfiltration
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

## 21.1 Identification des communications C2

| Indice | Où le voir |
|---|---|
| **Rythme régulier** (*beaconing*), même avec une part d'aléa | Proxy, pare-feu, NetFlow |
| **Destination rare** : contactée par une ou deux machines du parc | Proxy, DNS |
| **Domaine récent** | Proxy enrichi, Whois |
| **DNS bavard** : beaucoup de sous-domaines longs vers un même domaine | Journaux DNS |
| **Empreinte TLS** (JA3, JA4) inhabituelle | Sonde réseau |
| **Processus qui n'a rien à faire sur Internet** | EDR, Sysmon 3 |
| **Outil d'accès distant légitime** installé sans demande | EDR, inventaire |

Méthode : partir d'une destination confirmée, lister **toutes** les machines qui l'ont contactée, avec la première et la dernière date.

## 21.2 Identification de l'exfiltration

1. **Trouver la source** : machine qui a envoyé un volume anormal.
2. **Trouver l'outil** : `rclone`, WinSCP, client de stockage en ligne, navigateur. Chercher aussi son fichier de configuration, qui donne parfois la destination.
3. **Trouver ce qui a été préparé** : archives volumineuses, dossiers temporaires, suppression juste après.
4. **Mesurer** avec deux sources indépendantes : pare-feu et SRUM par exemple.
5. **Nommer les données** : partages lus (5140, 5145 si l'audit est actif), dates d'accès, liste de fichiers de l'archive.

- Les services légitimes (S3, OneDrive, Google Drive, Mega) passent les filtres. On les repère au **volume** et à l'**outil**.
- Écrire « au moins 380 Go », jamais « 380 Go et rien d'autre ».
- Si l'on ne peut pas prouver que rien n'est sorti, l'écrire tel quel. La CNIL et les clients poseront la question.

## 21.3 Fil rouge — BLACKTIDE : l'exfiltration

> **🔍 BLACKTIDE — Épisode 21**
>
> Karim analyse les logs proxy (Squid) pour reconstituer l'exfiltration. Il identifie des connexions HTTPS vers `s3.eu-west-1.amazonaws.com` depuis 3 machines internes (DC01, FS01-Lyon, FS01-Fos), totalisant 380 Go sur 7 jours (J-7 à J-0). Le user-agent est `rclone/v1.65.0` — confirmant l'utilisation de rclone, un outil de synchronisation cloud légitime détourné par l'attaquant.
>
> Les données exfiltrées sont identifiées par corrélation avec les logs d'accès aux partages de fichiers (Event ID 5140/5145) : accès massif aux partages `\\FS01-Lyon\R&D`, `\\FS01-Fos\Projets`, et `\\FS01-Lyon\RH` dans les 7 jours précédant l'exfiltration. Le volume se répartit en environ 310 Go de données R&D (formules chimiques, procédés de fabrication, brevets en cours) et 70 Go de données RH (fiches de paie, contrats, données de sécurité sociale de 8 000 employés).
>
> L'espace de stockage se trouve dans la région AWS `eu-west-1` (Irlande). L'identification de son titulaire nécessitera une réquisition judiciaire auprès d'AWS.

---
