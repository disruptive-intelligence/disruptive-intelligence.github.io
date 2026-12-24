---
title: Certificats numériques et PKI en entreprise
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
format: cours
revue: '2026-12-24'
revision: library/revision/cryptographie.md
---

Certificat utilisateur, certificat machine, PKI, TPM, token USB, HSM, signature électronique, clé privée : tous ces termes sont liés, mais ils ne désignent pas la même chose. Certains désignent une identité, d'autres un usage, un moyen de stockage ou un mécanisme de sécurité. Ce cours les remet en ordre, des bases de la cryptographie jusqu'à l'administration d'une PKI Active Directory, avec un regard de cybersécurité : comment ça marche, ce qui casse, ce qu'un attaquant cherche et comment on le détecte. Il passe en revue tous les types de certificats d'une organisation (personnes, équipements, serveurs, cachets, téléphones, opérateurs de l'IGC) et l'organisation d'une IGC : rôles, autorités d'enregistrement déléguées, mandataires, postes d'enregistrement, formulaires. L'annexe C applique le tout aux IGC publiques des ministères économiques et financiers.

Le contexte de référence est celui d'une entreprise sous Windows avec Active Directory, Microsoft Entra ID et Intune. Les principes valent pour n'importe quel environnement.

Les règles, les dates et les tailles de clés sont à jour au **24 décembre 2026**. Le sujet a beaucoup bougé en un mois : le chapitre 3 résume l'alerte de décembre 2026 sur les courbes elliptiques, le chapitre 44 donne le calendrier et l'ordre des actions.

---

## Sommaire

- [Partie I — Les fondations](01-partie-i-les-fondations/index.md)
    - [Chapitre 1 — Le problème que résout un certificat](01-partie-i-les-fondations/01-chapitre-1-le-probleme-que-resout-un-certificat.md)
    - [Chapitre 2 — La clé publique et la clé privée](01-partie-i-les-fondations/02-chapitre-2-la-cle-publique-et-la-cle-privee.md)
    - [Chapitre 3 — Hachage, signature et chiffrement](01-partie-i-les-fondations/03-chapitre-3-hachage-signature-et-chiffrement.md)
    - [Chapitre 4 — Les quatre questions à se poser devant un certificat](01-partie-i-les-fondations/04-chapitre-4-les-quatre-questions-a-se-poser-devant.md)
- [Partie II — Les types de certificats](02-partie-ii-les-types-de-certificats/index.md)
    - [Chapitre 5 — Lire un type de certificat : la grille complète](02-partie-ii-les-types-de-certificats/01-chapitre-5-lire-un-type-de-certificat-la-grille-co.md)
    - [Chapitre 6 — Certificat machine et certificat utilisateur](02-partie-ii-les-types-de-certificats/02-chapitre-6-certificat-machine-et-certificat-utilis.md)
    - [Chapitre 7 — Les certificats de personne](02-partie-ii-les-types-de-certificats/03-chapitre-7-les-certificats-de-personne.md)
    - [Chapitre 8 — Certificats d'authentification, de signature et de chiffrement](02-partie-ii-les-types-de-certificats/04-chapitre-8-certificats-d-authentification-de-signa.md)
    - [Chapitre 9 — Les certificats d'équipement](02-partie-ii-les-types-de-certificats/05-chapitre-9-les-certificats-d-equipement.md)
    - [Chapitre 10 — Le certificat serveur TLS et le mTLS](02-partie-ii-les-types-de-certificats/06-chapitre-10-le-certificat-serveur-tls-et-le-mtls.md)
    - [Chapitre 11 — Cachet, signature de code, horodatage](02-partie-ii-les-types-de-certificats/07-chapitre-11-cachet-signature-de-code-horodatage.md)
    - [Chapitre 12 — Les certificats des téléphones](02-partie-ii-les-types-de-certificats/08-chapitre-12-les-certificats-des-telephones.md)
    - [Chapitre 13 — Les certificats de l'IGC elle-même et les certificats d'opérateur](02-partie-ii-les-types-de-certificats/09-chapitre-13-les-certificats-de-l-igc-elle-meme-et.md)
    - [Chapitre 14 — Vue d'ensemble : tous les types de certificats](02-partie-ii-les-types-de-certificats/10-chapitre-14-vue-d-ensemble-tous-les-types-de-certi.md)
- [Partie III — Protéger la clé privée](03-partie-iii-proteger-la-cle-privee/index.md)
    - [Chapitre 15 — Le certificat logiciel (soft token)](03-partie-iii-proteger-la-cle-privee/01-chapitre-15-le-certificat-logiciel-soft-token.md)
    - [Chapitre 16 — Le TPM (Trusted Platform Module)](03-partie-iii-proteger-la-cle-privee/02-chapitre-16-le-tpm-trusted-platform-module.md)
    - [Chapitre 17 — Le token USB cryptographique et la carte à puce](03-partie-iii-proteger-la-cle-privee/03-chapitre-17-le-token-usb-cryptographique-et-la-car.md)
    - [Chapitre 18 — La carte agent et le cycle de vie d'une carte à puce](03-partie-iii-proteger-la-cle-privee/04-chapitre-18-la-carte-agent-et-le-cycle-de-vie-d-un.md)
    - [Chapitre 19 — Le HSM (Hardware Security Module)](03-partie-iii-proteger-la-cle-privee/05-chapitre-19-le-hsm-hardware-security-module.md)
    - [Chapitre 20 — Comparer les supports](03-partie-iii-proteger-la-cle-privee/06-chapitre-20-comparer-les-supports.md)
    - [Chapitre 21 — Le mot « token » : attention aux différents sens](03-partie-iii-proteger-la-cle-privee/07-chapitre-21-le-mot-token-attention-aux-differents.md)
- [Partie IV — La PKI et le cycle de vie des certificats](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/index.md)
    - [Chapitre 22 — L'architecture d'une PKI](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/01-chapitre-22-l-architecture-d-une-pki.md)
    - [Chapitre 23 — Les rôles et responsabilités dans une IGC](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/02-chapitre-23-les-roles-et-responsabilites-dans-une.md)
    - [Chapitre 24 — AE, AE déléguée, mandataire : qui vérifie l'identité ?](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/03-chapitre-24-ae-ae-deleguee-mandataire-qui-verifie.md)
    - [Chapitre 25 — Le poste d'autorité d'enregistrement déléguée](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/04-chapitre-25-le-poste-d-autorite-d-enregistrement-d.md)
    - [Chapitre 26 — Valider un certificat : ce que fait le système](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/05-chapitre-26-valider-un-certificat-ce-que-fait-le-s.md)
    - [Chapitre 27 — Demande de certificat et enrôlement](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/06-chapitre-27-demande-de-certificat-et-enrolement.md)
    - [Chapitre 28 — Les formulaires et le circuit de demande en entreprise](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/07-chapitre-28-les-formulaires-et-le-circuit-de-deman.md)
    - [Chapitre 29 — Renouvellement, révocation et expiration](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/08-chapitre-29-renouvellement-revocation-et-expiratio.md)
    - [Chapitre 30 — Lire un certificat X.509](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/09-chapitre-30-lire-un-certificat-x-509.md)
    - [Chapitre 31 — Les formats de fichiers : CER, CRT, PEM, PFX, P12…](04-partie-iv-la-pki-et-le-cycle-de-vie-des-certificat/10-chapitre-31-les-formats-de-fichiers-cer-crt-pem-pf.md)
- [Partie V — Les certificats dans Windows et active directory](05-partie-v-les-certificats-dans-windows-et-active-di/index.md)
    - [Chapitre 32 — Les magasins de certificats (Certificate Stores)](05-partie-v-les-certificats-dans-windows-et-active-di/01-chapitre-32-les-magasins-de-certificats-certificat.md)
    - [Chapitre 33 — CSP, KSP et fournisseurs cryptographiques](05-partie-v-les-certificats-dans-windows-et-active-di/02-chapitre-33-csp-ksp-et-fournisseurs-cryptographiqu.md)
    - [Chapitre 34 — Inspecter et diagnostiquer les certificats sous Windows](05-partie-v-les-certificats-dans-windows-et-active-di/03-chapitre-34-inspecter-et-diagnostiquer-les-certifi.md)
    - [Chapitre 35 — AD CS et les modèles de certificats](05-partie-v-les-certificats-dans-windows-et-active-di/04-chapitre-35-ad-cs-et-les-modeles-de-certificats.md)
    - [Chapitre 36 — La sécurité d'AD CS](05-partie-v-les-certificats-dans-windows-et-active-di/05-chapitre-36-la-securite-d-ad-cs.md)
- [Partie VI — AUTHENTIFICATION moderne et SIGNATURE électronique](06-partie-vi-authentification-moderne-et-signature-el/index.md)
    - [Chapitre 37 — Windows Hello for Business](06-partie-vi-authentification-moderne-et-signature-el/01-chapitre-37-windows-hello-for-business.md)
    - [Chapitre 38 — Smart Card Logon, cartes virtuelles et authentification par certificat](06-partie-vi-authentification-moderne-et-signature-el/02-chapitre-38-smart-card-logon-cartes-virtuelles-et.md)
    - [Chapitre 39 — Authentification et autorisation](06-partie-vi-authentification-moderne-et-signature-el/03-chapitre-39-authentification-et-autorisation.md)
    - [Chapitre 40 — La signature électronique et sa valeur juridique](06-partie-vi-authentification-moderne-et-signature-el/04-chapitre-40-la-signature-electronique-et-sa-valeur.md)
- [Partie VII — En pratique](07-partie-vii-en-pratique/index.md)
    - [Chapitre 41 — Une journée dans une entreprise sécurisée](07-partie-vii-en-pratique/01-chapitre-41-une-journee-dans-une-entreprise-securi.md)
    - [Chapitre 42 — Pourquoi plusieurs certificats sur le même poste ?](07-partie-vii-en-pratique/02-chapitre-42-pourquoi-plusieurs-certificats-sur-le.md)
    - [Chapitre 43 — Incidents, pannes et diagnostic](07-partie-vii-en-pratique/03-chapitre-43-incidents-pannes-et-diagnostic.md)
    - [Chapitre 44 — Maintenir une PKI en condition de sécurité](07-partie-vii-en-pratique/04-chapitre-44-maintenir-une-pki-en-condition-de-secu.md)
    - [Chapitre 45 — Les phrases que tu risques d'entendre au travail](07-partie-vii-en-pratique/05-chapitre-45-les-phrases-que-tu-risques-d-entendre.md)
    - [Chapitre 46 — Vérifier ses acquis](07-partie-vii-en-pratique/06-chapitre-46-verifier-ses-acquis.md)
    - [Chapitre 47 — La fiche mémo](07-partie-vii-en-pratique/07-chapitre-47-la-fiche-memo.md)
- [Annexes](08-annexes/index.md)
    - [Annexe A — Glossaire](08-annexes/01-annexe-a-glossaire.md)
    - [Annexe B — Documentation de référence](08-annexes/02-annexe-b-documentation-de-reference.md)
    - [Annexe C — Exemple : les IGC des ministères économiques et financiers](08-annexes/03-annexe-c-exemple-les-igc-des-ministeres-economique.md)
