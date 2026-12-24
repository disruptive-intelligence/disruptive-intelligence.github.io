---
title: Chapitre 10 — Le certificat serveur TLS et le mTLS
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

## Le certificat serveur TLS (« SSL »)

C'est celui qu'on rencontre quotidiennement en visitant un site HTTPS. Il permet au navigateur de **vérifier l'identité du serveur** et participe à l'établissement d'une connexion chiffrée.

| Champ | Exemple |
|---|---|
| Adresse | `https://intranet.entreprise.fr` |
| Identité du serveur (SAN) | `DNS=intranet.entreprise.fr` |
| Usage (EKU) | Server Authentication |
| Protocole | TLS 1.2 ou 1.3 |

Ces certificats sont présents sur les serveurs IIS, Apache, Nginx, les pare-feu, les répartiteurs de charge, les contrôleurs de domaine (LDAPS, port 636), les portails VPN, les imprimantes, les interfaces d'administration des équipements…

On parle encore souvent de « certificat SSL », bien que SSL soit obsolète depuis longtemps : TLS est le protocole moderne (le [Réseau](../../../../it/reseau/reseau/index.md) en détaille le fonctionnement).

## Ce qui se passe lors d'une connexion HTTPS (TLS 1.3, simplifié)

```mermaid
sequenceDiagram
    participant N as Navigateur
    participant S as Serveur intranet
    N->>S: ClientHello (versions, algorithmes, partage de clé, nom demandé : SNI)
    S->>N: ServerHello (choix, partage de clé)
    S->>N: Certificat + chaîne intermédiaire
    S->>N: CertificateVerify (signature avec la clé privée du serveur)
    N->>N: Valide la chaîne, les dates, la révocation, le nom (SAN)
    N->>N: Vérifie la signature → le serveur possède bien la clé privée
    N-->>S: Échanges chiffrés avec les clés de session
```


![Chronologie : échange TCP, puis échange TLS 1.3 en un aller-retour](../../../../assets/certificats-numeriques-et-pki-en-entreprise-tls13-echanges.webp)

*TLS 1.3 dans le temps : un aller-retour pour TCP, un seul pour TLS, puis les données. Image : Fleshgrinder et le projet Tango, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Full_TLS_1.3_Handshake.svg), domaine public.*

Points importants :

- Le serveur envoie son certificat **et les certificats intermédiaires** ; la racine est déjà dans le magasin du client. Un serveur qui oublie l'intermédiaire provoque l'erreur « chaîne incomplète ».
- Le nom vérifié est celui du **SAN**. Les navigateurs ignorent le CN depuis des années : un certificat sans SAN est refusé.
- Les données ne sont pas chiffrées avec la clé du certificat : un échange de clés éphémère (ECDHE) produit des **clés de session**. Voler plus tard la clé privée du serveur ne permet donc pas de déchiffrer les échanges passés enregistrés (*Forward Secrecy*, confidentialité persistante). TLS 1.3 l'impose ; TLS 1.2 l'offre seulement avec les suites ECDHE ou DHE, pas avec l'ancien échange RSA.
- Depuis TLS 1.3, le certificat du serveur est **chiffré** pendant l'échange : une sonde réseau passive ne peut plus lire son sujet ni ses noms. Elle voit encore le nom demandé (SNI), sauf si le site utilise *Encrypted Client Hello*.

## Noms multiples et certificats wildcard

| Type | Exemple de SAN | Couvre | Remarque |
|---|---|---|---|
| Nom unique | `intranet.entreprise.fr` | Ce nom seulement | Le plus sûr |
| Multi-domaines (SAN) | `intranet.entreprise.fr`, `rh.entreprise.fr` | Chaque nom listé | Pratique pour un serveur hébergeant plusieurs sites |
| Wildcard | `*.entreprise.fr` | `rh.entreprise.fr`, `paie.entreprise.fr`… mais pas `a.b.entreprise.fr` ni `entreprise.fr` | Une seule clé privée déployée partout : sa compromission touche tous les sites |

## Durée de vie des certificats TLS publics

Les navigateurs et les autorités publiques (réunis dans le **CA/Browser Forum**) réduisent progressivement la durée maximale des certificats TLS publics, et la durée pendant laquelle une preuve de contrôle du domaine peut resservir, pour limiter la durée d'exploitation d'une clé compromise et forcer l'automatisation :

| Certificat émis à partir du | Durée maximale | Réutilisation de la preuve de contrôle du domaine |
|---|---|---|
| Avant le 15 mars 2026 | 398 jours | 398 jours |
| 15 mars 2026 | 200 jours | 200 jours |
| **15 mars 2027** | 100 jours | 100 jours |
| 15 mars 2029 | 47 jours | 10 jours |

La dernière colonne est la plus contraignante : en 2029, une validation faite à la main tous les dix jours n'est plus tenable. Les certificats publics se renouvellent par **ACME** (chapitre 27). Ces règles ne s'imposent pas aux PKI internes, qui fixent leurs propres durées.[^br]

**Let's Encrypt va plus vite que la règle** :[^le-45]

| Date | Certificat par défaut | Réutilisation de la preuve |
|---|---|---|
| Aujourd'hui | 90 jours (45 jours ou 6 jours en option) | 30 jours |
| 10 février 2027 | 64 jours | 10 jours |
| 16 février 2028 | 45 jours | 7 heures |

Un script qui renouvelle « tous les 60 jours » cassera donc le 10 février 2027 : 60 jours sur 64 ne laissent aucune marge en cas d'échec. Il faut renouveler aux deux tiers de la durée de vie, ou laisser l'autorité dire quand (extension ARI, chapitre 27).

## Le 15 mars 2027 : trois changements le même jour

| Changement | Qui est touché | Que faire |
|---|---|---|
| Durée maximale de 100 jours | Tout certificat TLS public renouvelé à la main | Automatiser par ACME |
| Autorités P-256 refusées par Chrome et Edge | Sites dont une autorité de la chaîne est en P-256 (chapitre 3) | Changer de chaîne avant la date, y compris si le certificat n'a pas expiré |
| Plus d'EKU *Client Authentication* dans les certificats TLS publics | Connexions mTLS qui réutilisent un certificat public | Passer à une PKI privée |

Pour savoir si un site est concerné par P-256, il faut regarder **chaque autorité** de la chaîne, pas seulement le certificat du serveur. Dans l'onglet *Chemin d'accès de certification*, ouvrir chaque maillon supérieur et lire *Clé publique* : `ECC (256 bits)` sur une autorité signale le problème. Attention aussi au renouvellement automatique : si le client ACME est réglé sur une chaîne préférée en P-256, il la redemandera. Les autorités publiques changent leurs chaînes en ce moment : Sectigo, par exemple, émet depuis des autorités P-384 depuis le 14 décembre 2026.[^sectigo-p384]

## Limiter qui peut émettre pour ton domaine : CAA

N'importe quelle autorité publique peut, techniquement, délivrer un certificat pour n'importe quel domaine. L'enregistrement DNS **CAA** (RFC 8659) réduit ce risque : il liste les autorités autorisées, et toutes sont obligées de le consulter avant d'émettre.

```text
entreprise.fr.   CAA 0 issue "letsencrypt.org"
entreprise.fr.   CAA 0 issuewild ";"
entreprise.fr.   CAA 0 iodef "mailto:pki@entreprise.fr"
```


- `issue` autorise une autorité ; `issuewild ";"` interdit tout certificat wildcard ; `iodef` donne une adresse où signaler une demande refusée.
- Les paramètres `accounturi` et `validationmethods` (RFC 8657) vont plus loin : ils limitent l'émission à **ton** compte ACME et à une méthode précise. Les autorités doivent les respecter à partir du 15 mars 2027.
- Depuis le 15 mars 2026, une autorité qui rencontre une erreur DNSSEC en lisant le CAA doit **refuser** d'émettre.
- CAA protège contre une émission par erreur ou par fraude chez une autre autorité. Il ne protège pas contre un attaquant qui contrôle ta zone DNS : il peut modifier l'enregistrement.

Ces obligations figurent dans les règles du CA/Browser Forum.[^br]

## La transparence des certificats (Certificate Transparency)

Tout certificat TLS délivré par une autorité publique est inscrit dans des **journaux publics en ajout seul** (CT logs) : on peut y ajouter une entrée, pas en retirer ni en modifier une sans que cela se voie. Les principaux navigateurs refusent un certificat public qui n'apporte pas la preuve de son inscription (*SCT*).

![Arbre de hachage : quatre blocs, leurs empreintes, jusqu’à une empreinte unique au sommet](../../../../assets/certificats-numeriques-et-pki-en-entreprise-arbre-merkle.webp)

*La structure des journaux CT, un arbre de Merkle : modifier une seule entrée change l’empreinte du sommet, donc la fraude se voit. Image : Azaghal, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hash_Tree.svg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

- Pour la défense : une entreprise peut surveiller ces journaux (par exemple sur crt.sh) et détecter un certificat émis à son nom sans qu'elle l'ait demandé. Le journal détecte, il n'empêche pas : la prévention, c'est CAA.
- Pour l'attaquant et l'OSINT : ces journaux révèlent les sous-domaines d'une organisation (`vpn.`, `preprod.`, `admin.`), ce qui en fait une source classique de reconnaissance.
- Un certificat **wildcard** ou un certificat de la PKI interne évite de publier un nom sensible. Un nom déjà publié reste dans les journaux : inutile de le « retirer ».

Les certificats d'une PKI interne n'y figurent pas.

## Les niveaux de validation des certificats publics

Une autorité publique ne vérifie pas toujours la même chose avant de délivrer un certificat serveur :

| Niveau | Ce que l'autorité vérifie | Ce qu'on lit dans le certificat | Usage |
|---|---|---|---|
| **DV** (*Domain Validation*) | Le demandeur contrôle le nom de domaine (défi ACME, enregistrement DNS ; la validation par mail disparaît au plus tard le 15 mars 2028) | Seulement le nom de domaine | La grande majorité des sites ; gratuit avec Let's Encrypt |
| **OV** (*Organization Validation*) | En plus, l'existence de l'organisation (registre du commerce, SIREN) | Le nom de l'organisation dans le sujet | Sites d'entreprise, d'administration |
| **EV** (*Extended Validation*) | Contrôles approfondis de l'organisation et du demandeur | Nom, numéro d'immatriculation, pays | Banques, grands services en ligne ; les navigateurs n'affichent plus de barre verte |
| **QWAC** | Certificat qualifié eIDAS d'authentification de site web | Mentions eIDAS (*QcStatements*) | Exigé dans certains secteurs réglementés européens (paiement) ; eIDAS 2 oblige les navigateurs à le reconnaître et à afficher l'identité vérifiée |

Pour le navigateur, un DV et un EV chiffrent exactement de la même façon : la différence porte sur **ce que l'autorité a vérifié** de l'identité du site.

## Les autorités publiques

| Autorité | Particularité |
|---|---|
| Let's Encrypt | Gratuite, uniquement DV, entièrement automatisée par ACME ; certificats de 90 jours, 64 jours à partir du 10 février 2027 |
| DigiCert | Une des plus grandes autorités commerciales |
| **Sectigo** | Une des plus grandes autorités commerciales en volume (voir ci-dessous) |
| GlobalSign | Autorité commerciale historique |
| HARICA | Autorité académique grecque ; fournit depuis 2025 les certificats du réseau de la recherche européen |
| Certigna, et d'autres prestataires français | Autorités françaises, également prestataires qualifiés eIDAS pour la signature et le cachet |

![La racine publique est transmise à l’éditeur, qui la livre dans son logiciel](../../../../assets/certificats-numeriques-et-pki-en-entreprise-racine-vers-magasin.webp)

*Pourquoi le navigateur fait confiance : l’éditeur du logiciel a déjà placé la racine dans son magasin. Figure : NIST, [SP 1800-16](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1800-16.pdf), figure 2-5 (recadrée).*

## Zoom : Sectigo

| Aspect | Ce qu'il faut savoir |
|---|---|
| Origine | Ancienne activité d'autorité de certification de Comodo, devenue Sectigo en 2018 |
| Certificats TLS | DV, OV, EV ; émetteurs reconnaissables (« Sectigo RSA Domain Validation Secure Server CA », « Sectigo Public Server Authentication CA… ») |
| Autres certificats | S/MIME, signature de code (livrée sur token ou dans un HSM), signature de documents |
| Gestion de parc | *Sectigo Certificate Manager* : inventaire des certificats, découverte sur le réseau, renouvellement automatique (ACME, SCEP, EST), autorités privées hébergées |
| Recherche et enseignement | A fourni de 2020 à 2024 les certificats du service européen TCS de GÉANT, distribués en France par RENATER aux universités ; le service est passé chez HARICA en 2025 |
| Rachat d'Entrust | En 2024, Chrome a cessé de faire confiance aux nouveaux certificats TLS d'Entrust ; Entrust a vendu son activité de certificats publics à Sectigo (annonce en janvier 2025, migration des clients terminée en septembre 2025) |

La confiance dans une autorité publique est **accordée par les navigateurs et les systèmes**, et peut être retirée. Trois cas récents, trois raisons différentes :

| Autorité | Ce qui s'est passé | Raison |
|---|---|---|
| **Entrust** (2024) | Chrome refuse les nouveaux certificats | Manquements répétés aux règles |
| **Chunghwa Telecom, Netlock** (2025) | Chrome 139 refuse les certificats émis après le 31 juillet 2025 | Engagements d'amélioration non tenus |
| **eMudhra** (octobre 2026) | Clés de huit autorités intermédiaires compromises ; blocage en urgence, puis retrait de toutes ses racines par Microsoft le 16 novembre | Clés trop faibles, issues d'une cérémonie de clés défaillante en avril 2025 |

Pour Chunghwa et Netlock, la décision est expliquée par Google.[^chrome-chunghwa] Pour eMudhra, Microsoft détaille les blocages[^ms-trp-2] et l'autorité a elle-même attribué le problème à sa cérémonie de clés.[^emudhra]

Ce que l'affaire eMudhra apprend de plus :

- **Le navigateur se protège en quelques heures, le reste non.** Une application Java, Python ou Go, un conteneur, un équipement réseau ont leur propre magasin de racines, rarement surveillé.
- **Deux des huit autorités signaient du code** : un logiciel malveillant aurait pu porter une signature valide.
- **Ne jamais « réparer » l'erreur en désactivant la vérification du certificat** dans l'application.[^cf-emudhra]
- Une organisation qui dépend d'une seule autorité doit pouvoir en changer vite : inventaire à jour, renouvellement automatisé, deuxième autorité déjà testée.

## Certificat serveur interne ou public ?

| Situation | Émetteur | Pourquoi |
|---|---|---|
| Intranet, application interne, nom en `.internal`, `.local` ou `.lan` | PKI interne | Une autorité publique refuse les noms internes ; la racine interne est déjà sur les postes |
| Site accessible depuis Internet par des tiers | Autorité publique | Les navigateurs des visiteurs ne connaissent pas la racine interne |
| Serveur interne au nom public, consulté seulement par les postes de l'entreprise | Au choix | La PKI interne évite de publier le nom dans les journaux CT |
| Interface d'administration d'un équipement | PKI interne | Remplacer le certificat autosigné d'usine |

Pour un nouveau domaine interne, préférer un **sous-domaine d'un nom qu'on possède** (`int.entreprise.fr`) ou `.internal`, que l'ICANN a réservé à l'usage privé en juillet 2024.[^icann] `.local` entre en conflit avec le protocole de découverte mDNS, et `.lan` n'est réservé par personne.

Chaque certificat serveur doit avoir un **responsable** nommément désigné, qui reçoit les alertes d'expiration et répond de l'usage de la clé : c'est le « responsable du certificat serveur » des politiques administratives (chapitre 28).

## Le certificat client et le mTLS

Lors d'une connexion HTTPS classique, seul le client vérifie l'identité du serveur. Avec le **mTLS** (*Mutual TLS*), le serveur demande aussi un certificat au client (message *CertificateRequest*), et les deux parties s'authentifient mutuellement.

C'est très utilisé pour sécuriser les API, les microservices, les applications sensibles, les échanges entre serveurs et les équipements (IoT, agents de supervision ou d'EDR qui parlent à leur console). Le trafic est ensuite protégé par des clés de session, distinctes des clés privées des certificats.

| | TLS classique | mTLS |
|---|---|---|
| Le client vérifie le serveur | Oui | Oui |
| Le serveur vérifie le client | Non (mot de passe ou jeton ensuite, si besoin) | Oui, par certificat |
| Certificat côté client | Aucun | EKU *Client Authentication* |
| Usage typique | Sites web | API, services, VPN, 802.1X (EAP-TLS) |

**Les certificats clients viennent désormais d'une PKI privée.** Beaucoup de certificats TLS publics portaient les deux EKU, *Server* et *Client Authentication*, et servaient aussi au mTLS entre serveurs. C'est terminé :

- **Let's Encrypt** a retiré l'EKU client de ses certificats le 11 février 2026, et fermé le dernier profil de transition le 8 juillet 2026.[^le-client]
- **Chrome** impose que tout certificat TLS public émis à partir du **15 mars 2027** ne porte que *Server Authentication*.[^chrome-policy]
- Les certificats déjà émis restent valables jusqu'à leur expiration : la panne arrive donc **au renouvellement**, pas à la date de la règle.

À vérifier avant : passerelles d'API, connexions entre serveurs de messagerie, liaisons avec des partenaires, équipements Cisco ou serveurs RADIUS configurés avec un certificat public comme identité cliente.

Un piège de sécurité accompagne le mTLS : approuver une autorité **publique** pour authentifier des clients revient à accepter tous ses clients. Le serveur doit n'accepter que l'AC privée dédiée, et vérifier en plus le nom présenté.

[^br]: CA/Browser Forum, [Baseline Requirements for TLS Server Certificates](https://cabforum.org/working-groups/server/baseline-requirements/requirements/), version 2.3.2, décembre 2026.
[^le-45]: Let's Encrypt, [Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45), décembre 2025.
[^sectigo-p384]: Sectigo, [December 14 update: deprecation of ECC P-256 issuing CAs](https://www.sectigo.com/resource-library/december-14-update-deprecation-of-ecc-p-256-issuing-cas), décembre 2026.
[^chrome-chunghwa]: Google, [Sustaining Digital Certificate Security: Chrome Root Store Changes](https://blog.google/security/sustaining-digital-certificate-security-chrome-root-store-changes/), mai 2025.
[^ms-trp-2]: Microsoft Trusted Root Program, [Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md), consulté en décembre 2026.
[^emudhra]: BleepingComputer, [Mozilla, Google, Apple block compromised eMudhra CA certificates](https://www.bleepingcomputer.com/news/security/mozilla-google-apple-block-compromised-emudhra-ca-certificates/), octobre 2026.
[^cf-emudhra]: Cloudflare, [eMudhra certificate compromise](https://blog.cloudflare.com/emudhra-certificate-compromise/), octobre 2026.
[^icann]: ICANN, [résolution du conseil d'administration réservant `.INTERNAL`](https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-special-meeting-of-the-icann-board-29-07-2024-en), 29 juillet 2024.
[^le-client]: Let's Encrypt, [Ending TLS Client Authentication Certificate Support](https://letsencrypt.org/2025/05/14/ending-tls-client-authentication), mis à jour en 2026.
[^chrome-policy]: Google, [Chrome Root Program Policy](https://googlechrome.github.io/chromerootprogram/crp/policy), version 1.8.
