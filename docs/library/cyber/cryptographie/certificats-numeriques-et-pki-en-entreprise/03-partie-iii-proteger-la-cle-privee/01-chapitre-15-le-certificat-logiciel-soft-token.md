---
title: Chapitre 15 — Le certificat logiciel (soft token)
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie III — Protéger la clé privée
  - index.md
---

La clé privée est stockée et protégée par des mécanismes logiciels sur un ordinateur ou un serveur : sous Windows, dans le profil de l'utilisateur ou de la machine, chiffrée par **DPAPI** (l'API de protection des données de Windows) et protégée par les permissions du système de fichiers.

| Avantages | Inconvénients |
|---|---|
| Simple, gratuit | Protection plus faible face à une compromission du système |
| Déploiement facile et automatisable | Exportable selon la configuration (fichier PFX) |
| Fonctionne sur tous les systèmes | Copie possible par un attaquant administrateur du poste |

Un certificat logiciel peut être configuré avec une clé privée **non exportable**. C'est une protection utile contre l'export accidentel par un utilisateur, mais ce n'est **pas une isolation matérielle** : la clé reste en mémoire et sur le disque, et un attaquant disposant des droits administrateur (ou SYSTEM) peut contourner ce marquage. Seul un composant matériel garantit qu'une clé ne sort pas.

Emplacements des clés logicielles sous Windows (pour comprendre, pas pour y toucher) :

| Type de clé | Emplacement |
|---|---|
| Clés utilisateur (CNG) | `%APPDATA%\Microsoft\Crypto\Keys` |
| Clés utilisateur (CryptoAPI, ancien) | `%APPDATA%\Microsoft\Crypto\RSA\<SID>` |
| Clés machine (CNG) | `C:\ProgramData\Microsoft\Crypto\Keys` |
| Clés machine (CryptoAPI, ancien) | `C:\ProgramData\Microsoft\Crypto\RSA\MachineKeys` |
