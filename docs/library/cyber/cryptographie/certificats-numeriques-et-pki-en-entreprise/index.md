---
title: Certificats numériques et PKI en entreprise
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
format: cours
revue: '2026-12-10'
revision: library/revision/cryptographie.md
---

Certificat utilisateur, certificat machine, PKI, TPM, token USB, HSM, signature électronique, clé privée : tous ces termes sont liés, mais ils ne désignent pas la même chose. Certains désignent une identité, d'autres un usage, un moyen de stockage ou un mécanisme de sécurité. Ce cours les remet en ordre, des bases de la cryptographie jusqu'à l'administration d'une PKI Active Directory, avec un regard de cybersécurité : comment ça marche, ce qui casse, ce qu'un attaquant cherche et comment on le détecte.

Le contexte de référence est celui d'une entreprise sous Windows avec Active Directory, Microsoft Entra ID et Intune. Les principes valent pour n'importe quel environnement.

---

## Sommaire

- [Partie I — Les fondations](01-partie-i-les-fondations/index.md)
    - [Chapitre 1 — Le problème que résout un certificat](01-partie-i-les-fondations/01-chapitre-1-le-probleme-que-resout-un-certificat.md)
    - [Chapitre 2 — La clé publique et la clé privée](01-partie-i-les-fondations/02-chapitre-2-la-cle-publique-et-la-cle-privee.md)
    - [Chapitre 3 — Hachage, signature et chiffrement](01-partie-i-les-fondations/03-chapitre-3-hachage-signature-et-chiffrement.md)
    - [Chapitre 4 — Les quatre questions à se poser devant un certificat](01-partie-i-les-fondations/04-chapitre-4-les-quatre-questions-a-se-poser-devant.md)
- [Partie II — Les types de certificats](02-partie-ii-les-types-de-certificats/index.md)
    - [Chapitre 5 — Certificat machine et certificat utilisateur](02-partie-ii-les-types-de-certificats/01-chapitre-5-certificat-machine-et-certificat-utilis.md)
    - [Chapitre 6 — Certificats d'authentification, de signature et de chiffrement](02-partie-ii-les-types-de-certificats/02-chapitre-6-certificats-d-authentification-de-signa.md)
    - [Chapitre 7 — Le certificat serveur TLS et le mTLS](02-partie-ii-les-types-de-certificats/03-chapitre-7-le-certificat-serveur-tls-et-le-mtls.md)
    - [Chapitre 8 — Les autres types de certificats](02-partie-ii-les-types-de-certificats/04-chapitre-8-les-autres-types-de-certificats.md)
- [Partie III — Protéger la clé privée](03-partie-iii-proteger-la-cle-privee.md)
- [Partie IV — La PKI et le cycle de vie des certificats](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/index.md)
    - [Chapitre 15 — L'architecture d'une PKI](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/01-chapitre-15-l-architecture-d-une-pki.md)
    - [Chapitre 16 — Valider un certificat : ce que fait le système](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/02-chapitre-16-valider-un-certificat-ce-que-fait-le-s.md)
    - [Chapitre 17 — Demande de certificat et enrôlement](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/03-chapitre-17-demande-de-certificat-et-enrolement.md)
    - [Chapitre 18 — Renouvellement, révocation et expiration](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/04-chapitre-18-renouvellement-revocation-et-expiratio.md)
    - [Chapitre 19 — Lire un certificat X.509](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/05-chapitre-19-lire-un-certificat-x-509.md)
    - [Chapitre 20 — Les formats de fichiers : CER, CRT, PEM, PFX, P12…](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/06-chapitre-20-les-formats-de-fichiers-cer-crt-pem-pf.md)
- [Partie V — Les certificats dans Windows et active directory](05-partie-v-les-certificats-dans-windows-et-active-di/index.md)
    - [Chapitre 21 — Les magasins de certificats (Certificate Stores)](05-partie-v-les-certificats-dans-windows-et-active-di/01-chapitre-21-les-magasins-de-certificats-certificat.md)
    - [Chapitre 22 — CSP, KSP et fournisseurs cryptographiques](05-partie-v-les-certificats-dans-windows-et-active-di/02-chapitre-22-csp-ksp-et-fournisseurs-cryptographiqu.md)
    - [Chapitre 23 — Inspecter et diagnostiquer les certificats sous Windows](05-partie-v-les-certificats-dans-windows-et-active-di/03-chapitre-23-inspecter-et-diagnostiquer-les-certifi.md)
    - [Chapitre 24 — AD CS et les modèles de certificats](05-partie-v-les-certificats-dans-windows-et-active-di/04-chapitre-24-ad-cs-et-les-modeles-de-certificats.md)
    - [Chapitre 25 — La sécurité d'AD CS](05-partie-v-les-certificats-dans-windows-et-active-di/05-chapitre-25-la-securite-d-ad-cs.md)
- [Partie VI — Authentification moderne et signature électronique](06-partie-vi-authentification-moderne-et-signature-el.md)
- [Partie VII — En pratique](07-partie-vii-en-pratique.md)
- [Annexes](08-annexes/index.md)
    - [Annexe A — Glossaire](08-annexes/01-annexe-a-glossaire.md)
    - [Annexe B — Documentation de référence](08-annexes/02-annexe-b-documentation-de-reference.md)
