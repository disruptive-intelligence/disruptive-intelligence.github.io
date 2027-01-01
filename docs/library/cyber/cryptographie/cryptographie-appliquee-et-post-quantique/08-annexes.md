---
title: Annexes
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Annexe A — Choisir en une page

| Besoin | Choix en 2027 | À éviter |
|---|---|---|
| Chiffrer des données | AES-256-GCM, ChaCha20-Poly1305 | ECB, CBC sans sceau, chiffrement maison |
| Chiffrer un disque | AES-XTS par l'outil du système | Déverrouillage sans code sur un portable |
| Empreinte | SHA-256, SHA-384, SHA-3 | MD5, SHA-1 |
| Authentifier un message | HMAC-SHA-256 | Clé collée au message |
| Stocker un mot de passe | Argon2id | SHA-256 simple, MD5 |
| Dériver des clés | HKDF | Tronquer un secret |
| Échange de clé | X25519MLKEM768, ou P-384 avec ML-KEM-1024 | DH ancien, transport de clé par RSA |
| Signature, transition | ECDSA P-384, RSA 3 072 et plus (PSS) | DSA, SHA-1 |
| Signature, cible | ML-DSA-65 ou 87 | Un seul algorithme codé en dur |
| Racine de confiance embarquée | SLH-DSA, LMS ou XMSS en module | Toute signature non remplaçable |
| Hasard | Générateur du système | `random`, horloge, identifiant de machine |


## Annexe B — Auto-évaluation

- [ ] Nous avons un registre des usages cryptographiques, avec des responsables.
- [ ] Il s'appuie sur un balayage, pas seulement sur des déclarations.
- [ ] DSA et les groupes 22, 23 et 24 sont absents de nos réseaux.
- [ ] Nos services exposés acceptent TLS 1.3.
- [ ] Ils négocient un échange hybride avec un navigateur récent.
- [ ] Nous savons quelles données doivent rester secrètes plus de dix ans.
- [ ] Nos tunnels qui les transportent ont une date de passage à l'hybride.
- [ ] Aucune de nos chaînes publiques ne contient d'autorité P-256.
- [ ] Notre autorité interne a un plan de remplacement daté.
- [ ] Les clés SSH ont un propriétaire et une date de création.
- [ ] Les mots de passe sont stockés avec une fonction lente et salée.
- [ ] Les applications utilisent un chiffrement authentifié.
- [ ] Les clés maîtresses sont dans un service ou un module dédié.
- [ ] Une copie de secours de ces clés existe, et a été essayée.
- [ ] Nous savons remplacer une clé en urgence, et l'avons fait en exercice.
- [ ] Nos cahiers des charges exigent le post-quantique, avec des noms de normes.
- [ ] Les fournisseurs critiques ont donné une version et une date.
- [ ] Nous avons testé les grands messages TLS à travers nos équipements réseau.
- [ ] Les équipements incapables de migrer sont isolés et ont une date de fin.
- [ ] La direction connaît l'échéance de fin 2027.


## Annexe C — Atelier : le post-quantique avec OpenSSL

*Durée : une heure. Demande OpenSSL 3.5 ou plus récent (`openssl version`). Les commandes ont été exécutées avec la version 3.5.5, et les résultats indiqués sont ceux obtenus.*

**1. Encapsuler un secret.**

```bash
openssl genpkey -algorithm ML-KEM-768 -out kem.key
openssl pkey -in kem.key -pubout -out kem.pub
openssl pkeyutl -encap -inkey kem.pub -pubin -secret s1.bin -out capsule.bin
openssl pkeyutl -decap -inkey kem.key -in capsule.bin -secret s2.bin
cmp s1.bin s2.bin && echo "secrets identiques"
```


Résultat : `secrets identiques`, un secret de 32 octets, une capsule de 1 088 octets.

**2. Signer et vérifier.**

```bash
echo "Contrat 2026-114" > contrat.txt
openssl genpkey -algorithm ML-DSA-65 -out sig.key
openssl pkey -in sig.key -pubout -out sig.pub
openssl pkeyutl -sign -inkey sig.key -rawin -in contrat.txt -out contrat.sig
openssl pkeyutl -verify -pubin -inkey sig.pub -rawin -in contrat.txt -sigfile contrat.sig
```


Résultat : `Signature Verified Successfully`, pour une signature de 3 309 octets. En remplaçant l'algorithme par `SLH-DSA-SHA2-128s`, elle passe à 7 856 octets. Avec `ED25519`, à 64. On modifie ensuite un caractère du contrat et l'on vérifie que la signature est refusée.

**3. Regarder un site.**

```bash
openssl s_client -connect exemple.fr:443 -groups X25519MLKEM768:X25519 </dev/null 2>/dev/null | grep -iE 'group|signature type|Protocol'
```


La ligne `Negotiated TLS1.3 group` donne l'échange. On recommence avec les services de son organisation. On n'interroge que des services publics ou les siens.

**4. Effacer** les clés de l'atelier.


## Annexe D — Exercices et corrigés

**1.** Une application chiffre des dossiers avec AES-256 en mode CTR. Un auditeur affirme que ce n'est pas suffisant. Pourquoi ?

*Corrigé.* Rien ne détecte une modification. On passe à un mode authentifié, et l'on ajoute l'identifiant du dossier en données associées.

**2.** Un service restaure une machine virtuelle à son état de la veille. Son chiffrement utilise un compteur comme nonce. Quel est le danger ?

*Corrigé.* Le compteur repart en arrière et réutilise des nonces avec la même clé. On change de clé à chaque démarrage, ou l'on utilise un mode tolérant.

**3.** Des sauvegardes sont chiffrées en AES-256. La clé est chiffrée par une clé publique RSA. Sont-elles à l'abri d'un ordinateur quantique ?

*Corrigé.* Non. Celui qui possède une copie casserait l'enveloppe RSA et obtiendrait la clé AES. On réenveloppe avec un mécanisme hybride. Les copies déjà volées restent exposées.

**4.** Votre site négocie `X25519MLKEM768`, et son certificat est en P-256, signé par une autorité RSA. Que faire, et avec quelle urgence ?

*Corrigé.* La confidentialité est déjà couverte. Chrome ne vise que les clés d'**autorités**, donc rien ne casse en mars 2027. Au prochain renouvellement, on choisit P-384 ou RSA 3 072, avant la fin de 2027.

**5.** Un dossier doit rester secret vingt-cinq ans. La migration prendra quatre ans. Vous pensez que l'attaque sera possible dans quinze ans. Que dit l'inégalité de Mosca ?

*Corrigé.* 25 + 4 = 29, supérieur à 15. Les données échangées aujourd'hui sont déjà concernées. On traite l'échange de clé en premier.

**6.** Faut-il remplacer AES-128 partout ?

*Corrigé.* Non. Le NIST le juge acceptable sans date de fin. On choisit AES-256 pour les nouveaux systèmes et les données durables. L'effort va d'abord à l'asymétrique.

**7.** Un fournisseur propose un algorithme « exclusif, inviolable et secret ». Votre réponse ?

*Corrigé.* Refus. Un algorithme secret n'a pas été examiné. On demande une norme, un paramètre et une certification.

**8.** Dans `inventaire.py`, pourquoi le certificat du site public en P-256 et l'échange du VPN en P-256 n'ont-ils pas le même rang ?

*Corrigé.* Le VPN protège la confidentialité de données durables, qui peuvent être récoltées dès maintenant. Le certificat sert à s'authentifier, et une attaque future ne permet pas de se connecter dans le passé.


## Annexe E — Glossaire

| Terme | Sens |
|---|---|
| **AEAD** | Chiffrement qui scelle aussi le message |
| **Agilité cryptographique** | Capacité à changer d'algorithme |
| **Canal auxiliaire** | Fuite par le temps, le courant, le rayonnement |
| **CBOM** | Nomenclature des usages cryptographiques |
| **Confidentialité persistante** | Le vol d'une clé ne révèle pas les échanges passés |
| **Couplage** | Opération sur certaines courbes, utilisée par des preuves avancées |
| **Déprécié, interdit** | Permis à ses risques ; exclu pour une nouvelle protection |
| **HNDL** | Récolter maintenant, déchiffrer plus tard |
| **HSM** | Module matériel qui garde les clés |
| **Hybridation** | Association d'un mécanisme classique et d'un post-quantique |
| **KEM** | Mécanisme qui transmet un secret dans une capsule |
| **Nonce** | Valeur à n'utiliser qu'une fois avec une clé |
| **Réseaux euclidiens** | Famille mathématique de ML-KEM et ML-DSA |
| **Sel, poivre** | Valeur propre à un compte ; secret commun rangé ailleurs |


## Annexe F — Pour aller plus loin

- NIST, [*Transition Timelines*](https://csrc.nist.gov/projects/crypto-transitions/timelines), la page à consulter avant de citer une date.
- NIST, [déclaration commune du 30 décembre 2026](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography).
- ANSSI, [*Règles et recommandations sur les mécanismes cryptographiques*](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), version 3.00.
- ANSSI, [FAQ sur la cryptographie post-quantique](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/).
- NCSC, [*Timelines for migration to post-quantum cryptography*](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines).
- Cloudflare, [*State of the post-quantum Internet*](https://blog.cloudflare.com/pq-2025/).
- Jean-Philippe Aumasson, *Serious Cryptography*, 2ᵉ édition, No Starch Press, 2024.
- [*Cryptopals*](https://cryptopals.com/), des exercices pour comprendre les erreurs en les exploitant soi-même.

Dans la Bibliothèque : [Certificats numériques et PKI en entreprise](../certificats-numeriques-et-pki-en-entreprise/index.md), [Gestion des identités et des accès (IAM)](../../hardening/gestion-des-identites-et-des-acces-iam/index.md), [Chaîne logicielle et CI-CD](../../hardening/chaine-logicielle-et-ci-cd/index.md), [Résilience au rançongiciel](../../gouvernance/resilience-au-rancongiciel/index.md), [Frontières technologiques (vol. 2)](../../../it/prospective/frontieres-technologiques-vol-2/index.md).
