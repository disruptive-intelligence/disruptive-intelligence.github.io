---
title: Chapitre 3 — Hachage, signature et chiffrement
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie I — Les fondations
  - index.md
---

les briques cryptographiques

Lorsque des collègues parlent de RSA 2048, ECC, SHA-256 ou AES, ils parlent des mécanismes mathématiques utilisés autour des certificats.

## Le hachage (hash)

Un **hash** est une empreinte de taille fixe calculée à partir de données de taille quelconque. Une bonne fonction de hachage a ces propriétés :

- **Déterministe** : les mêmes données donnent toujours la même empreinte.
- **Effet avalanche** : modifier un seul caractère change complètement l'empreinte.
- **Résistante à la préimage** : à partir d'une empreinte, on ne peut pas retrouver les données de départ.
- **Résistante à la seconde préimage** : à partir d'un document donné, on ne peut pas en fabriquer un autre qui ait la même empreinte.
- **Résistante aux collisions** : on ne peut pas trouver deux documents quelconques qui aient la même empreinte. C'est la propriété la plus facile à casser, et la première tombée pour MD5 puis SHA-1.

Pour un certificat, la collision suffit à tricher : un attaquant fait signer un document anodin par l'autorité, puis recopie la signature sur un second document de même empreinte. C'est pour cela que SHA-1 est interdit dans les signatures de certificats, même si personne ne sait « inverser » SHA-1.

![Cinq textes presque identiques donnent cinq empreintes sans rapport](../../../../assets/certificats-numeriques-et-pki-en-entreprise-fonction-hachage.webp)

*L’effet avalanche : une lettre change, toute l’empreinte change. Sa longueur, elle, ne varie pas. Image : Jorge Stolfi, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cryptographic_Hash_Function.svg), domaine public.*

Exemple réel, en SHA-256 : un seul chiffre change, et l'empreinte n'a plus rien à voir.

```text
« Virement de 100 euros à Sophie »  →  e9893d069a382f4d9e2768c86f70b3c5d42bee9905327c8798e3a29880cb4a1d
« Virement de 900 euros à Sophie »  →  c78d058b822d666d8f4e23fb9f58485331b34012e34459b936942dbed2f64430
```


Pour le tester sous Windows :

```powershell
Get-FileHash .\contrat.pdf -Algorithm SHA256
```


**Un hash n'est pas un chiffrement** : il n'existe aucune clé permettant de « déchiffrer » l'empreinte pour retrouver le contenu original.

L'empreinte d'un certificat lui-même s'appelle le **thumbprint** (empreinte numérique) : c'est le hash de tout le certificat. Windows l'affiche en SHA-1 par habitude, ce qui sert seulement d'identifiant, pas de mécanisme de sécurité.

## La signature numérique, étape par étape

On ne signe pas un document entier avec la clé privée (ce serait lent) : on signe son **empreinte**.

```mermaid
flowchart LR
    subgraph Signataire
    D1["Document"] --> H1["Hash SHA-256"] --> S["Calcul de signature<br/>avec la clé PRIVÉE"] --> SIG["Signature"]
    end
    subgraph Vérificateur
    D2["Document reçu"] --> H2["Hash recalculé"]
    SIG --> V["Vérification<br/>avec la clé PUBLIQUE"]
    H2 --> C{"Les deux<br/>correspondent ?"}
    V --> C
    end
```


1. Le signataire calcule l'empreinte du document.
2. Il produit la signature de cette empreinte avec sa clé privée.
3. Il envoie le document, la signature et son certificat.
4. Le destinataire recalcule l'empreinte du document reçu.
5. Il vérifie la signature avec la clé publique contenue dans le certificat.
6. Si les deux correspondent, le document n'a pas été modifié et il a bien été signé avec la clé privée associée au certificat.

![Alice signe avec sa clé privée, Bob vérifie avec la clé publique d’Alice](../../../../assets/certificats-numeriques-et-pki-en-entreprise-signature-cle-privee.webp)

*Alice signe avec sa clé privée ; tous ceux qui ont sa clé publique peuvent vérifier. Image : FlippyFlink, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Private_key_signing.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Il reste ensuite à vérifier que le **certificat** lui-même est digne de confiance (chapitre 26) : une signature mathématiquement correcte faite avec un certificat autosigné par un inconnu ne prouve rien.

Un certificat est lui-même un document signé : l'autorité de certification signe l'empreinte de son contenu avec **sa** clé privée. C'est exactement le même mécanisme.

!!! note "Signer n'est pas « chiffrer avec la clé privée »"
    L'image vient de RSA, où les deux opérations se ressemblent. Elle est fausse pour ECDSA, Ed25519 ou ML-DSA, qui
    savent signer mais pas chiffrer. Même avec RSA, la signature et le chiffrement utilisent des formats différents
    (PSS ou PKCS#1 v1.5 d'un côté, OAEP de l'autre).

## Symétrique contre asymétrique

| | Symétrique | Asymétrique |
|---|---|---|
| Clés | Une même clé secrète pour chiffrer et déchiffrer | Deux clés distinctes mais mathématiquement liées |
| Exemples | AES, ChaCha20 | RSA, ECDSA, ECDH, Ed25519 |
| Vitesse | Très rapide | Lent (de l'ordre de mille fois plus) |
| Difficulté | Partager la clé secrète sans qu'elle soit interceptée | Prouver à qui appartient la clé publique (d'où le certificat) |

![Bob chiffre avec la clé publique d’Alice, Alice déchiffre avec sa clé privée](../../../../assets/certificats-numeriques-et-pki-en-entreprise-chiffrement-cle-publique.webp)

*Le chiffrement asymétrique. Les rôles sont inversés par rapport à la signature : on chiffre avec la clé publique, on déchiffre avec la clé privée. Image : Davidgothberg, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Public_key_encryption.svg), domaine public.*

En pratique, on combine les deux : la cryptographie asymétrique met en place une **clé symétrique** aléatoire, qui chiffre ensuite les données. La façon de faire dépend du contexte :

| Contexte | Comment la clé symétrique est protégée ou établie |
|---|---|
| S/MIME, EFS | Elle est **chiffrée** avec la clé publique du destinataire et voyage avec le message : c'est le chiffrement hybride au sens strict |
| TLS 1.3 | Elle est **calculée des deux côtés** par un échange éphémère ; le certificat du serveur ne sert qu'à signer cet échange |
| BitLocker | La clé du volume est chiffrée par une clé que le **TPM** ne libère que si le démarrage est conforme |

Attention au vocabulaire : en post-quantique, « hybride » a un autre sens (un algorithme classique **et** un algorithme post-quantique, plus bas).

## Les algorithmes courants

| Algorithme | Catégorie | Usage |
|---|---|---|
| RSA | Asymétrique | Signature et certains mécanismes de chiffrement |
| ECDSA | Asymétrique (courbes elliptiques) | Signature numérique |
| ECDH | Asymétrique (courbes elliptiques) | Établissement de secrets partagés |
| ECC | Famille asymétrique | Cryptographie sur courbes elliptiques |
| Ed25519 | Asymétrique | Signature numérique |
| AES | Symétrique | Chiffrement des données |
| SHA-256, SHA-384 | Hachage | Calcul d'empreintes |
| SHA-1, MD5 | Hachage | **Obsolètes** : collisions démontrées, refusés pour les signatures de certificats |

## Tailles de clés et robustesse

À sécurité équivalente, les courbes elliptiques utilisent des clés bien plus courtes que RSA :

| Niveau de sécurité | RSA | Courbe elliptique | Remarque |
|---|---|---|---|
| ~112 bits | 2048 bits | 224 bits | Encore très répandu ; à éviter pour toute nouvelle autorité |
| ~128 bits | 3072 bits | 256 bits (P-256, X25519) | RSA 3072 : minimum recommandé pour une nouvelle clé RSA. P-256 : à ne plus choisir, surtout pour une autorité (ci-dessous) |
| ~192 bits | 7680 bits | 384 bits (P-384) | La courbe à prendre aujourd'hui si l'on reste en ECC |

Ces équivalences supposent que les meilleures attaques connues restent les mêmes. C'est justement ce que l'alerte de décembre 2026 a remis en question pour les courbes elliptiques.

Un certificat d'AC racine valable vingt ans doit être dimensionné pour la **fin** de sa vie, pas pour aujourd'hui.

## L'alerte de décembre 2026 : pourquoi P-256 est à remplacer

**Ce qui s'est passé**

- **2 décembre** : la NSA, la CISA et l'ONCD (la direction cyber de la Maison-Blanche) annoncent que des entreprises d'IA leur ont signalé des découvertes qui touchent une partie de la cryptographie en service. Elles ne nomment pas les algorithmes et précisent que la menace n'est **ni immédiate ni généralisée**.[^oncd]
- **Même jour** : la NSA demande de partir de **RSA 3072 ou P-384** pour les racines, et de repérer les courbes autres que P-384 et P-521. P-256, X25519 et Ed25519 sont donc visées par déduction, sans être déclarées cassées.[^hicks-adcs]
- **3 et 4 décembre** : Chrome, puis Microsoft, annoncent la fin de la confiance dans les autorités publiques en P-256 (tableau plus bas).
- **18 décembre** : l'ANSSI recommande **au moins 384 bits** pour les courbes elliptiques et **au moins 3072 bits** pour RSA, à titre transitoire, en attendant le post-quantique.[^anssi-ecc]
- **Même période** : le BSI allemand conseille lui aussi 384 bits, en prévenant que même cette taille pourrait passer sous son objectif de sécurité si les travaux se confirment.[^bsi-ecc]
- **30 décembre** : cinq organismes américains, dont la NSA, la CISA et le NIST, **nomment** les algorithmes. Les courbes autres que P-384 et P-521, dont P-256 et Ed25519, sont à quitter rapidement. DSA, les groupes Diffie-Hellman 22 à 24 et la cryptographie à couplages sont à traiter immédiatement. Le même jour, le NIST avance son calendrier.[^usg-3012]

**Ce qu'on sait, et ce qu'on ne sait pas**

- Aucune clé P-256 n'a été cassée publiquement, et aucune agence n'a déclaré P-256 compromise.[^hicks-ee]
- La nature exacte de la faiblesse n'est pas publiée. Toute explication détaillée lue en ligne est, à ce jour, une hypothèse.
- P-384 est un **répit**, pas une destination : le NIST la déprécie déjà après 2028. La cible reste le post-quantique.

**Ce qui change, et quand**

| Date | Produit | Ce qui n'est plus accepté |
|---|---|---|
| 23 février 2027 | Windows | Racines **publiques** en ECDSA P-256 |
| 15 mars 2027 | Chrome, Edge (et WebView2) | Toute chaîne **publique** dont une autorité, racine ou intermédiaire, a une clé P-256 |

Trois précisions évitent les contresens :

- **Le problème est la clé de l'autorité, pas celle du serveur.** Un certificat de serveur en P-256 signé par une autorité RSA ou P-384 reste accepté ; un certificat en P-384 signé par une intermédiaire P-256 sera refusé.
- **Les PKI privées ne sont pas bloquées.** Google l'a précisé le 11 décembre : Chrome ne refusera pas les autorités P-256 approuvées localement.[^chrome-p256] Microsoft le dit aussi pour Edge.[^edge-pqc]
- **Ce n'est pas un blanc-seing pour la PKI interne.** Une autorité interne en P-256 reste à remplacer ; elle a seulement le temps de le faire proprement.

Les dates de Windows et d'Edge viennent de l'annonce du programme de racines de Microsoft.[^ms-trp]

## La menace quantique et la cryptographie post-quantique

Un ordinateur quantique suffisamment puissant casserait RSA et les courbes elliptiques (algorithme de Shor). Il n'existe pas encore, mais deux raisons poussent à s'y préparer dès maintenant :

- **« Récolter maintenant, déchiffrer plus tard »** (*harvest now, decrypt later*) : un attaquant peut enregistrer aujourd'hui des échanges chiffrés pour les déchiffrer dans dix ou quinze ans. C'est un risque pour le **chiffrement** de données qui doivent rester secrètes longtemps.
- **La durée de vie des PKI** : une AC racine créée aujourd'hui pour vingt ans sera encore en service quand la menace se concrétisera.

Le NIST a normalisé en août 2024 les premiers algorithmes post-quantiques ; d'autres suivent :

| Algorithme | Norme | Usage | État fin 2026 |
|---|---|---|---|
| **ML-KEM** | FIPS 203 | Établissement de clé | Final ; déjà dans TLS 1.3, SSH et les navigateurs |
| **ML-DSA** | FIPS 204 | Signature, donc certificats | Final ; pris en charge par AD CS depuis mai 2026 (chapitre 35) |
| **SLH-DSA** | FIPS 205 | Signature à base de hachage | Final ; très prudent, mais signatures volumineuses |
| **FN-DSA** (Falcon) | À paraître | Signature compacte | Normalisation en cours |
| **HQC** | À paraître | Établissement de clé, en secours de ML-KEM | Sélectionné en 2025, norme en préparation |

L'état des normes est tenu à jour par le NIST.[^nist-pqc]

**Les échéances officielles**

- **NIST**, calendrier du 30 décembre 2026, qui remplace les dates de 2030 et 2035 encore citées un peu partout :[^nist-tl]
    - **dès maintenant** : courbes de moins de 384 bits (P-256, Ed25519) *dépréciées*, donc encore permises mais à ses risques ;
    - **après le 31 décembre 2027** : ces courbes sont *interdites* pour toute nouvelle signature et tout nouvel échange de clé. On peut encore vérifier une signature existante ;
    - **après le 31 décembre 2028** : RSA, P-384 et P-521 *dépréciés*, quelle que soit la taille de clé ;
    - **après le 31 décembre 2032** : interdiction générale *prévue* des algorithmes vulnérables au quantique.
- **ANSSI** : migration des systèmes sensibles terminée **fin 2030**, et plus aucun déploiement sans post-quantique ensuite. La menace quantique entre dans les exigences de qualification dès 2027 pour les produits les plus critiques, en 2028 pour les autres.[^anssi-2030]
- **Union européenne** : feuille de route par pays et premières actions fin 2026, cas à haut risque fin 2030, le reste autant que possible fin 2035.[^ue-pqc]
- **Microsoft** : cible avancée de 2029 à **fin 2027** pour ses propres produits et services critiques.[^ms-2027]

**Échange de clés et certificats : deux chantiers différents**

| | Échange de clés (confidentialité) | Certificats et signatures (authentification) |
|---|---|---|
| Risque | Récolter aujourd'hui, déchiffrer plus tard : il est **déjà** là | Falsifier une signature : il faut disposer de l'attaque **au moment** de la connexion |
| Solution | Échange hybride **X25519MLKEM768** en TLS 1.3 | ML-DSA, ou certificats Merkle pour le web |
| Difficulté | Faible : une mise à jour des deux extrémités | Forte : racines, HSM, cartes, équipements et clients doivent tous suivre |
| Priorité | À activer dès maintenant | À préparer maintenant, car une PKI met des années à migrer |

**Pourquoi les certificats sont plus difficiles : la taille**

| Algorithme | Clé publique | Signature |
|---|---|---|
| ECDSA P-256 | 64 octets | 64 octets environ |
| RSA 2048 | 256 octets | 256 octets |
| ML-DSA-44 | 1 312 octets | 2 420 octets |
| ML-DSA-65 | 1 952 octets | 3 309 octets |
| ML-DSA-87 | 2 592 octets | 4 627 octets |

Une chaîne de trois certificats passe ainsi de quelques kilo-octets à une vingtaine. C'est supportable pour un site web, beaucoup moins pour une carte à puce, un automate ou une authentification Wi-Fi EAP-TLS découpée en petits paquets. Les tailles de ML-DSA viennent de la documentation d'AD CS.[^adcs-mldsa]

Pour le web public, Chrome ne compte pas ajouter de certificats X.509 post-quantiques classiques à son magasin de racines. Il prépare des **certificats Merkle** (*Merkle Tree Certificates*) : l'autorité signe d'un coup un grand lot de certificats, et le serveur n'envoie qu'une courte preuve d'appartenance au lot.[^chrome-mtc]

L'ANSSI recommande l'**hybridation** pendant la transition : combiner un algorithme éprouvé et un algorithme post-quantique, pour rester protégé si l'un des deux tombe.[^anssi-2030]

La prudence n'est pas théorique : fin novembre 2026, Anthropic a publié une attaque quantique, inexploitable en pratique, contre la structure mathématique de ML-KEM et ML-DSA. La consigne qui en est sortie est de **ne pas ralentir** la migration, de prendre les paramètres les plus élevés et de savoir changer d'algorithme.[^numerama-pq]

Savoir changer d'algorithme sans tout reconstruire s'appelle la **crypto-agilité**. Elle repose sur trois choses concrètes :

- un **inventaire** : quelles autorités, quels modèles, quels équipements, avec quels algorithmes et quelles tailles ;
- un **renouvellement automatique** : on ne change pas à la main l'algorithme de dix mille certificats ;
- des **produits remplaçables** : aucun algorithme codé en dur dans une application ou un équipement qu'on ne peut plus mettre à jour.

[^oncd]: Maison-Blanche (ONCD), NSA et CISA, [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf), 2 décembre 2026.
[^hicks-adcs]: Richard Hicks, [NSA Immediate PQC Transition and AD CS](https://directaccess.richardhicks.com/2026/12/04/nsa-immediate-pqc-transition-ad-cs/), 4 décembre 2026 (analyse de l'avis de la NSA).
[^anssi-ecc]: ANSSI, [Courbes elliptiques et transition post-quantique](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/), 18 décembre 2026 ; présenté par [Le Monde informatique](https://www.lemondeinformatique.fr/cybersecurite-conformite/face-aux-progres-de-l-ia-l-anssi-recommande-de-renforcer-la-cryptographie-rsa-et-ecc).
[^bsi-ecc]: Born City, [BSI verschärft Kryptografie-Empfehlung](https://borncity.com/news/bsi-verschaerft-kryptografie-empfehlung-256-bit-kurven-durch-384-bit-ersetzen/), décembre 2026.
[^hicks-ee]: Richard Hicks, [P-256 End-Entity Certificates](https://directaccess.richardhicks.com/2026/12/06/p256-end-entity-certificates/), 6 décembre 2026.
[^chrome-p256]: Google, [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), 3 décembre 2026, mis à jour le 11.
[^edge-pqc]: Microsoft, [Post-quantum certificate changes coming to Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/), 4 décembre 2026.
[^ms-trp]: Microsoft Trusted Root Program, [Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md), consulté en décembre 2026.
[^nist-pqc]: NIST, [Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography).
[^nist-tl]: NIST, [Transition Timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines), 30 décembre 2026 ; ces dates remplacent celles de SP 800-131A et d'IR 8547.
[^usg-3012]: NIST, [USG Follow-Up Joint Statement on Post Quantum Cryptography](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography), 30 décembre 2026.
[^anssi-2030]: Le Monde informatique, [IA et cryptographie : l'ANSSI maintient le cap sur 2030](https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030), décembre 2026.
[^ue-pqc]: Commission européenne, [Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography), juin 2025.
[^ms-2027]: Microsoft, [Accelerating the transition to stronger cryptography](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/), 18 décembre 2026.
[^adcs-mldsa]: Microsoft Learn, [ML-DSA dans AD CS : vue d'ensemble](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/ml-dsa-overview).
[^chrome-mtc]: Google, [Cultivating a robust and efficient quantum-safe HTTPS](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/), 2026.
[^numerama-pq]: Numerama, [Après l'attaque quantique de Claude, des cryptographes appellent à ne pas retarder la transition](https://www.numerama.com/tech/2388389-apres-lattaque-quantique-de-claude-des-cryptographes-appellent-a-ne-pas-retarder-la-transition-vers-le-chiffrement-du-futur.html), décembre 2026.
