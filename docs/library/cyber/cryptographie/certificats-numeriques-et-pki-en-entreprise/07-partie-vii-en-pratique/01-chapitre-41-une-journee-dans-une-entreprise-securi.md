---
title: Chapitre 41 — Une journée dans une entreprise sécurisée
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

Imaginons une entreprise équipée d'Active Directory, d'Intune, d'une PKI interne, de TPM et de tokens USB.

| Heure | Ce que tu fais | Ce qui se passe côté certificats |
|---|---|---|
| 08 h 00 | Tu allumes ton ordinateur | Le poste présente son **certificat machine** (clé dans le TPM) au commutateur ou à la borne Wi-Fi (802.1X, EAP-TLS) et au VPN machine, avant toute ouverture de session |
| 08 h 05 | Tu ouvres ta session | Ton **PIN Windows Hello** autorise l'usage de ta clé privée dans le TPM ; le contrôleur de domaine présente son certificat Kerberos |
| 08 h 10 | Tu ouvres l'intranet | Le navigateur vérifie le **certificat TLS** du serveur, sa chaîne jusqu'à la racine interne, sa révocation et son nom |
| 09 h 00 | Tu accèdes à une application sensible | L'application exige un **certificat utilisateur** d'authentification (mTLS) |
| 10 h 00 | Tu te connectes à Microsoft 365 | Entra ID t'authentifie (Windows Hello, CBA) et délivre les **jetons** nécessaires à tes applications |
| 11 h 00 | Tu signes un contrat | Tu branches ton **token USB**, saisis ton PIN et utilises ta clé privée de **signature** ; la signature est horodatée |
| 14 h 00 | Tu envoies un mail confidentiel | Outlook chiffre le message avec le **certificat S/MIME** de ton correspondant et le signe avec le tien |
| 15 h 00 | Tu installes un outil validé | Windows vérifie la **signature de code** de l'installateur |
| 16 h 00 | Ton certificat approche de l'expiration | L'**auto-enrollment** demande un nouveau certificat à la PKI, sans action de ta part |

Tu as potentiellement utilisé une dizaine de clés et de certificats différents au cours de la même journée, souvent sans t'en apercevoir. C'est le signe d'une PKI bien intégrée : elle ne se remarque que lorsqu'elle tombe en panne.
