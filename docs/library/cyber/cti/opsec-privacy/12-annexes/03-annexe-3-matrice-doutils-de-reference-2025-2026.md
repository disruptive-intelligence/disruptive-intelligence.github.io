---
title: Annexe 3 — Matrice d’outils de référence (2025-2026)
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Annexes
  - index.md
---

## Communication

|Outil             |Type               |Usage                 |Notes                                               |
|------------------|-------------------|----------------------|----------------------------------------------------|
|**Signal**        |Messagerie E2EE    |Quotidien             |Référence. Nom d’utilisateur au lieu du numéro ; surveiller les appareils reliés|
|**SimpleX**       |Messagerie E2EE    |Sources, HVT          |Pas d’identifiant utilisateur global                |
|**Briar**         |Messagerie P2P     |Manifestation, offline|Bluetooth/Tor, Android. En maintenance depuis 07/2026|
|**iMessage**      |E2EE (Apple)       |Quotidien Apple       |Contact Key Verification recommandée                |
|**Matrix/Element**|Fédéré             |Communautés           |E2EE par défaut en privé, métadonnées sur les serveurs|
|**WhatsApp**      |E2EE (Meta)        |Compatibilité large   |Métadonnées chez Meta. Sauvegarde E2EE à activer    |
|**Telegram**      |Pas E2EE par défaut|Diffusion             |Seuls Secret Chats E2EE                             |
|**Session**       |E2EE sans numéro   |À éviter pour l’instant|Pas de forward secrecy en production, financement fragile|

## Email

|Outil                    |Type                       |Notes                             |
|-------------------------|---------------------------|----------------------------------|
|**Proton Mail**          |E2EE entre Proton          |Suisse. Alias SimpleLogin intégrés|
|**Tuta**                 |E2EE complet (objet inclus)|Allemagne. Pas d’IMAP             |
|**Mailbox.org**          |Email propre + PGP         |Allemagne                         |
|**Fastmail**             |Mail propre sans E2EE      |Australie (Five Eyes)             |
|**SimpleLogin / Addy.io**|Alias email                |À ajouter en front de tout        |

## Navigateurs

|Outil                          |Usage                                |
|-------------------------------|-------------------------------------|
|**Tor Browser**                |Anonymat (ne jamais modifier)        |
|**Mullvad Browser**            |Anti-fingerprint quotidien (sans Tor)|
|**Brave**                      |Quotidien Chromium durci             |
|**Firefox + uBlock + arkenfox**|Quotidien Firefox durci (uBlock complet impossible sur Chrome)|
|**LibreWolf**                  |Firefox durci pré-configuré          |
|**Vanadium**                   |Mobile GrapheneOS                    |

## VPN

| Outil                               | Usage principal                                      | Notes                                                                                                                                                    |
| ----------------------------------- | ---------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Mullvad VPN**                     | Privacy quotidienne                                  | Suède. Compte numéroté sans email. Paiement cash/Monero possible. No-log détaillé. WireGuard seul depuis 01/2026. Très bon choix par défaut.                                            |
| **IVPN**                            | Privacy quotidienne                                  | Gibraltar. Audits réguliers. Cure53. Très bon positionnement privacy.                                                                                    |
| **Proton VPN**                      | Privacy + confort                                    | Suisse. Bon compromis grand public, écosystème Proton, plan gratuit sérieux.                                                                             |
| **NymVPN**                          | Métadonnées / mixnet                                 | VPN décentralisé. Fast mode 2-hop, Anonymous mode 5-hop mixnet. Plus ambitieux contre l’analyse de trafic, mais plus jeune et potentiellement plus lent. |
| **AmneziaVPN**                      | Anti-censure / self-host                             | Multi-protocoles. AmneziaWG, XRay Reality, Shadowsocks, OpenVPN over Cloak. Très pertinent contre DPI et blocage VPN.                                    |
| **À éviter pour profils sensibles** | NordVPN/ExpressVPN pour HVT, VPN gratuits, Surfshark | VPN gratuits : revente de données. Grandes marques : propriété complexe, compte et paiement nominatifs.                                                                              |

## Gestionnaires de mots de passe

|Outil          |Notes                                                          |
|---------------|---------------------------------------------------------------|
|**Bitwarden**  |Open source. Audits réguliers. Vaultwarden self-hosted possible|
|**KeePassXC**  |100 % local, sync manuelle                                     |
|**1Password**  |Commercial canadien. UX excellent                              |
|**Proton Pass**|Intégré Proton                                                 |
|**À éviter**   |LastPass (fuites 2022-2023)                                    |

## Clés matérielles

|Outil               |Notes                           |
|--------------------|--------------------------------|
|**YubiKey 5 series**|Référence commerciale           |
|**Nitrokey 3**      |Open source hardware (Allemagne)|
|**SoloKey**         |Open source, développement ralenti|

## Cloud E2EE

|Outil                      |Notes                               |
|---------------------------|------------------------------------|
|**Proton Drive**           |Suisse, E2EE par design             |
|**Tresorit**               |Suisse, pro ; le mieux noté par l’ETH en 2024|
|**Mega**                   |Nouvelle-Zélande ; failles de conception en 2022|
|**Cryptomator**            |Surcouche E2EE sur cloud generaliste|
|**Nextcloud + Cryptomator**|Auto-hébergé                        |

## OS sensible

|Outil         |Usage                        |
|--------------|-----------------------------|
|**Tails**     |Sessions ponctuelles anonymes ; PC seulement, pas de Mac à puce Apple|
|**Whonix**    |Anonymat Tor persistant      |
|**Qubes OS**  |Compartimentation forte      |
|**GrapheneOS**|Mobile durci sur Pixel       |
|**Kicksecure**|Debian durcie au démarrage   |

## Détection / monitoring

|Outil             |Notes                                 |
|------------------|--------------------------------------|
|**MVT**           |Détection Pegasus/Predator post-mortem|
|**iVerify**       |Monitoring iOS/Android au quotidien   |
|**HaveIBeenPwned**|Notifications de fuites               |
|**Exodus Privacy**|Audit trackers d’apps Android         |
|**Rayhunter**     |Détection d’IMSI-catchers sur routeur 4G (EFF)|

## Métadonnées et fichiers

|Outil         |Notes                                 |
|--------------|--------------------------------------|
|**MAT2**      |Crée une copie nettoyée, laisse l’original|
|**ExifTool**  |Référence ; suppression réversible sur PDF|
|**Dangerzone**|Reconstruction PDF propre             |

## Partage de fichiers

|Outil             |Notes                   |
|------------------|------------------------|
|**OnionShare**    |Service onion temporaire|
|**SecureDrop**    |Plateforme rédactions   |
|**GlobaLeaks**    |Équivalent ONG          |
|**CryptPad**      |Suite collaborative E2EE|
|**Bitwarden Send**|Lien temporaire chiffré |

-----
