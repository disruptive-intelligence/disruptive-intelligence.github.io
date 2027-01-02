---
title: Révision — Cryptographie
revision: cyber/cryptographie
domaine: Cyber
sources:
- Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
- Révision/Cryptographie — questions de révision.md
---

## Certificats numériques et PKI en entreprise

*D'après le cours [Certificats numériques et PKI en entreprise](../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md)*

### Questions essentielles

**Qu'est-ce qu'un certificat numérique ?**
Un document signé par une autorité de certification qui associe une identité (utilisateur, machine, serveur) à une clé publique, avec une période de validité et des usages autorisés. Il ne contient jamais la clé privée.

**Quelle est la différence entre clé publique et clé privée ?**
Elles forment une paire. La clé publique est diffusée (dans le certificat) et sert à vérifier les signatures et à chiffrer pour le titulaire ; la clé privée reste secrète et sert à signer, à déchiffrer et à prouver son identité.

**Qu'est-ce qu'une PKI ?**
L'ensemble des autorités, des services, des procédures et des politiques qui délivrent, renouvellent et révoquent les certificats. En entreprise Windows : AD CS, avec une racine hors ligne et une ou plusieurs autorités émettrices.

**Comment un système valide-t-il un certificat ?**
Il construit la chaîne jusqu'à une racine approuvée, vérifie chaque signature, les dates, les contraintes, la révocation (CRL ou OCSP), les usages (KU, EKU) et le nom (SAN), puis applique les règles de l'application.

**Quelle est la différence entre CRL et OCSP ?**
La CRL est une liste signée des certificats révoqués, publiée périodiquement et mise en cache ; OCSP interroge un répondeur pour le statut d'un certificat précis. Les deux restent courants en entreprise ; sur le web public, OCSP disparaît au profit de listes compactes distribuées par les navigateurs.

**À quoi servent le TPM, le token USB et le HSM ?**
À protéger la clé privée contre la copie : le TPM dans le poste, le token chez l'utilisateur, le HSM pour les clés des infrastructures (AC, services de signature).

### Questions complémentaires

**Pourquoi la racine est-elle hors ligne ?**
Sa compromission invaliderait toute la hiérarchie. Hors ligne, sa clé n'est exposée que lors des rares signatures d'AC intermédiaires et des publications de CRL.

**Qu'est-ce qu'un modèle de certificat AD CS et quel risque présente-t-il ?**
Un gabarit qui définit titulaire, usages, clé et permissions. Un modèle trop permissif (sujet fourni par le demandeur, EKU d'authentification, inscription ouverte, sans approbation) permet d'obtenir un certificat au nom d'un administrateur : c'est ESC1.

**Qu'est-ce que le mapping fort des certificats ?**
Depuis KB5014754, le contrôleur de domaine exige un lien vérifiable entre le certificat et le compte, en pratique l'extension SID ajoutée par AD CS. Il est obligatoire depuis septembre 2025. Il empêche d'associer un certificat au mauvais compte par simple correspondance de nom.

**Un certificat de signature expire : que deviennent les documents signés ?**
Ils restent vérifiables si la signature est horodatée et si les éléments de validation ont été conservés (format LT ou LTA).

**Que faire quand un token est perdu ?**
Révoquer ses certificats (motif *Key Compromise* si une utilisation est possible), publier la CRL, fournir un nouveau token avec de nouvelles clés, et récupérer les clés de chiffrement archivées si des données doivent être relues.

**Quelle est la différence entre une AE, une AE déléguée et un mandataire de certification ?**
L'AE vérifie l'identité des porteurs et archive les dossiers. L'AED assure une partie de ce rôle par délégation, sur le périmètre d'une direction ou d'un site, avec un poste d'enregistrement et un certificat opérateur. Le mandataire, désigné par une entité cliente, vérifie l'identité des porteurs de son entité et dépose leurs dossiers, sans accès aux clés.

**Pourquoi un agent a-t-il deux certificats sur sa carte ?**
Un certificat d'authentification et de signature, dont la clé est générée dans la carte et n'en sort jamais ; un certificat de confidentialité, dont la clé est générée et séquestrée par l'AC pour pouvoir être recouvrée. Les deux usages ont des besoins opposés.

**Quelle taille de clé choisir aujourd'hui ?**
RSA 3072 ou P-384 au minimum pour une nouvelle autorité : c'est la recommandation de l'ANSSI depuis décembre 2026. RSA 2048 reste toléré pour une clé enfermée dans un TPM qui ne sait pas faire mieux. On n'émet plus de P-256.

**Pourquoi les certificats TLS publics durent-ils de moins en moins longtemps ?**
Pour limiter la durée d'exploitation d'une clé volée ou d'une erreur, et pour imposer l'automatisation : 200 jours aujourd'hui, 100 au 15 mars 2027, 47 en 2029. La réponse est ACME, avec une surveillance des échecs.

**Comment prépares-tu une PKI au post-quantique ?**
Inventaire des algorithmes, renouvellement automatisé, échange de clés hybride en TLS 1.3 tout de suite, puis une hiérarchie ML-DSA parallèle. On ne convertit pas l'AC existante.

### Questions les plus probables en entretien

**Comment surveilles-tu une PKI dans le cadre du MCS ?**
Inventaire des AC, des modèles et des certificats ; alertes sur les échéances des certificats serveur, des AC et des CRL ; republication planifiée de la CRL de la racine ; revue des modèles et des permissions ; audit de l'AC envoyé au SIEM ; correctifs et sauvegardes testées ; veille sur les racines retirées et les algorithmes à abandonner.

**Quelles traces une demande de certificat laisse-t-elle ?**
Sur l'AC, si l'audit est activé : 4886 (demande reçue), 4887 (délivré), 4888 (refusé), 4899 et 4900 (modèle modifié). Sur le contrôleur de domaine : 4768 avec les champs du certificat pour une authentification PKINIT, et les événements 39 à 41 du KDC pour les problèmes de mapping.

**Un utilisateur a obtenu un certificat au nom d'un administrateur : que fais-tu ?**
Désactiver les deux comptes, révoquer le certificat et publier la CRL, dépublier le modèle en cause, fermer les sessions et les tickets, puis chercher les autres certificats émis par ce modèle. Changer le mot de passe ne suffit pas : le certificat y survit.

### Réponses flash

| Question | Réponse |
|---|---|
| Le certificat contient-il la clé privée ? | Non |
| On signe avec… | La clé privée |
| On vérifie avec… | La clé publique |
| Fichier qui peut contenir une clé privée | PFX / P12, PEM, KEY |
| Champ qui porte le nom vérifié par TLS | SAN |
| Usage applicatif d'un certificat | EKU |
| Supprimer un certificat le révoque-t-il ? | Non |
| Où est la racine dans une PKI sécurisée ? | Hors ligne |
| Protocole d'enrôlement des MDM | SCEP |
| Protocole d'automatisation TLS | ACME |
| Taille minimale pour une nouvelle AC | RSA 3072 ou P-384 |
| Durée maximale d'un certificat TLS public | 200 jours, 100 au 15 mars 2027 |
| Console de l'état d'une PKI AD CS | `pkiview.msc` |
| Commande de diagnostic de chaîne et révocation | `certutil -verify -urlfetch` |

## Cryptographie

### Questions essentielles

- **Question :** Quelle est la différence entre encodage, chiffrement et hachage ?
    - **Réponse type :** L'encodage transforme le format sans sécurité — Base64 est réversible sans clé, c'est du transport. Le chiffrement protège la confidentialité — c'est réversible uniquement avec la clé (AES, RSA). Le hachage produit une empreinte irréversible — on ne peut pas retrouver l'entrée à partir du hash (SHA-256, bcrypt). En entretien, ne jamais dire que Base64 est du chiffrement, et ne jamais dire qu'il faut "chiffrer" les mots de passe — il faut les hasher.

- **Question :** Expliquez le mécanisme hybride asymétrique + symétrique.
    - **Réponse type :** L'asymétrique est lent mais résout le problème de l'échange de clés. Le symétrique est rapide mais nécessite une clé partagée. En pratique, on combine les deux : l'asymétrique (ou Diffie-Hellman) sert uniquement à échanger une clé symétrique éphémère, puis le symétrique fait le gros du travail pour chiffrer le trafic. C'est le modèle de TLS, SSH, et GPG.

- **Question :** C'est quoi la Forward Secrecy et pourquoi c'est important ?
    - **Réponse type :** Avec ECDHE, les clés d'échange sont éphémères — générées pour chaque session et détruites après. Même si la clé privée du serveur est compromise dans le futur, les sessions passées restent protégées car la clé de session n'a jamais été transmise, elle a été calculée indépendamment de chaque côté. Sans Forward Secrecy (ancien RSA key exchange), un attaquant qui enregistre le trafic et vole la clé privée plus tard peut tout déchiffrer rétroactivement.

- **Question :** Comment doit-on stocker des mots de passe ?
    - **Réponse type :** Avec un algorithme de hachage conçu pour les mots de passe : Argon2id en priorité, sinon bcrypt ou scrypt. Chaque mot de passe a un salt unique — une valeur aléatoire ajoutée avant le hachage pour empêcher les rainbow tables. Le salt est stocké en clair à côté du hash, ce n'est pas un secret. En complément, un pepper (secret serveur stocké séparément de la base) ajoute une couche supplémentaire. Jamais de MD5 ou SHA-256 brut pour les mots de passe — ils sont trop rapides et vulnérables au brute force GPU.

- **Question :** Expliquez la chaîne de confiance TLS.
    - **Réponse type :** Le certificat du site est signé par une CA intermédiaire, elle-même signée par une CA racine. La CA racine est préinstallée dans le trust store du navigateur ou de l'OS. Le navigateur vérifie la chaîne : le certificat est-il valide, non expiré, le domaine correspond-il au SAN, la CA est-elle de confiance. Si la chaîne est brisée ou le certificat invalide, le navigateur affiche un avertissement — un possible MITM.

### Questions complémentaires

- **Question :** Pourquoi ECB est-il dangereux et quel mode utiliser ?
    - **Réponse type :** ECB chiffre chaque bloc indépendamment — deux blocs identiques en clair donnent deux blocs identiques en chiffré, donc les patterns sont visibles (l'exemple classique c'est le pingouin). Le mode recommandé c'est AES-GCM : c'est un mode AEAD qui fournit confidentialité, intégrité et authenticité en une seule opération, et c'est le standard de TLS 1.3.

- **Question :** C'est quoi un HMAC et quelle est la différence avec un hash simple ?
    - **Réponse type :** Un hash simple vérifie l'intégrité — le fichier n'a pas été modifié. Mais n'importe qui peut calculer un hash. Un HMAC (Hash-based Message Authentication Code) utilise une clé secrète : seul celui qui a la clé peut produire et vérifier un HMAC valide. Ça ajoute l'authenticité à l'intégrité — on sait non seulement que le message n'a pas été modifié, mais aussi qu'il vient de quelqu'un qui possède la clé.

### Questions les plus probables en entretien

1. Encodage vs chiffrement vs hachage ?
2. Mécanisme hybride (asymétrique + symétrique) ?
3. Forward Secrecy : c'est quoi, pourquoi ?
4. Comment stocker les mots de passe ?
5. Chaîne de confiance TLS ?
6. AES-GCM vs AES-CBC ?

### Réponses flash

- **Encodage, chiffrement, hachage** → Encodage (réversible sans clé, pas de sécurité). Chiffrement (réversible avec clé). Hachage (irréversible).
- **Hybride** → Asymétrique = échange de clé. Symétrique = chiffrement du trafic. Modèle TLS/SSH/GPG.
- **Forward Secrecy** → ECDHE, clés éphémères, calculées pas transmises. Compromise future ≠ déchiffrement du passé.
- **Mots de passe** → Argon2id/bcrypt + salt unique. Jamais MD5/SHA brut. Pepper en complément.
- **TLS** → Certificat → CA intermédiaire → CA racine (trust store). Vérifier validité, domaine, chaîne.
- **GCM vs CBC** → GCM = AEAD (confidentialité + intégrité + authenticité). CBC = confidentialité seule, vulnérable aux padding oracle.
- **HMAC vs hash** → Hash = intégrité seule. HMAC = intégrité + authenticité (clé secrète).

---
