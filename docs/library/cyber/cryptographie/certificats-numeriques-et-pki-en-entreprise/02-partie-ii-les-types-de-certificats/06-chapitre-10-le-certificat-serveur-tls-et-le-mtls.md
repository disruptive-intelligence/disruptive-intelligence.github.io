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


Points importants :

- Le serveur envoie son certificat **et les certificats intermédiaires** ; la racine est déjà dans le magasin du client. Un serveur qui oublie l'intermédiaire provoque l'erreur « chaîne incomplète ».
- Le nom vérifié est celui du **SAN**. Les navigateurs ignorent le CN depuis des années : un certificat sans SAN est refusé.
- Les données ne sont pas chiffrées avec la clé du certificat : un échange de clés éphémère (ECDHE) produit des **clés de session**. Avec TLS 1.3, voler plus tard la clé privée du serveur ne permet pas de déchiffrer les échanges passés enregistrés (*Forward Secrecy*, confidentialité persistante).

## Noms multiples et certificats wildcard

| Type | Exemple de SAN | Couvre | Remarque |
|---|---|---|---|
| Nom unique | `intranet.entreprise.fr` | Ce nom seulement | Le plus sûr |
| Multi-domaines (SAN) | `intranet.entreprise.fr`, `rh.entreprise.fr` | Chaque nom listé | Pratique pour un serveur hébergeant plusieurs sites |
| Wildcard | `*.entreprise.fr` | `rh.entreprise.fr`, `paie.entreprise.fr`… mais pas `a.b.entreprise.fr` ni `entreprise.fr` | Une seule clé privée déployée partout : sa compromission touche tous les sites |

## Durée de vie des certificats TLS publics

Les navigateurs et les autorités publiques (réunis dans le **CA/Browser Forum**) réduisent progressivement la durée maximale des certificats TLS publics, pour limiter la durée d'exploitation d'une clé compromise et forcer l'automatisation :

| À partir du | Durée maximale |
|---|---|
| Avant le 15 mars 2026 | 398 jours |
| 15 mars 2026 | 200 jours |
| 15 mars 2027 | 100 jours |
| 15 mars 2029 | 47 jours |

Conséquence pratique : un renouvellement manuel annuel n'est plus tenable. Les certificats publics se renouvellent par **ACME** (chapitre 27). Cette règle ne s'impose pas aux PKI internes, qui fixent leurs propres durées.

## La transparence des certificats (Certificate Transparency)

Tout certificat TLS délivré par une autorité publique est inscrit dans des **journaux publics infalsifiables** (CT logs). Les navigateurs refusent un certificat public qui n'y figure pas.

- Pour la défense : une entreprise peut surveiller ces journaux (par exemple sur crt.sh) et détecter un certificat émis à son nom sans qu'elle l'ait demandé.
- Pour l'attaquant et l'OSINT : ces journaux révèlent les sous-domaines d'une organisation (`vpn.`, `preprod.`, `admin.`), ce qui en fait une source classique de reconnaissance.

Les certificats d'une PKI interne n'y figurent pas.

## Les niveaux de validation des certificats publics

Une autorité publique ne vérifie pas toujours la même chose avant de délivrer un certificat serveur :

| Niveau | Ce que l'autorité vérifie | Ce qu'on lit dans le certificat | Usage |
|---|---|---|---|
| **DV** (*Domain Validation*) | Le demandeur contrôle le nom de domaine (défi ACME, enregistrement DNS, mail) | Seulement le nom de domaine | La grande majorité des sites ; gratuit avec Let's Encrypt |
| **OV** (*Organization Validation*) | En plus, l'existence de l'organisation (registre du commerce, SIREN) | Le nom de l'organisation dans le sujet | Sites d'entreprise, d'administration |
| **EV** (*Extended Validation*) | Contrôles approfondis de l'organisation et du demandeur | Nom, numéro d'immatriculation, pays | Banques, grands services en ligne ; les navigateurs n'affichent plus de barre verte |
| **QWAC** | Certificat qualifié eIDAS d'authentification de site web | Mentions eIDAS (*QcStatements*) | Exigé dans certains secteurs réglementés européens (paiement) |

Pour le navigateur, un DV et un EV chiffrent exactement de la même façon : la différence porte sur **ce que l'autorité a vérifié** de l'identité du site.

## Les autorités publiques

| Autorité | Particularité |
|---|---|
| Let's Encrypt | Gratuite, uniquement DV, entièrement automatisée par ACME |
| DigiCert | Une des plus grandes autorités commerciales |
| **Sectigo** | Une des plus grandes autorités commerciales en volume (voir ci-dessous) |
| GlobalSign | Autorité commerciale historique |
| HARICA | Autorité académique grecque ; fournit depuis 2025 les certificats du réseau de la recherche européen |
| Certigna, et d'autres prestataires français | Autorités françaises, également prestataires qualifiés eIDAS pour la signature et le cachet |

## Zoom : Sectigo

| Aspect | Ce qu'il faut savoir |
|---|---|
| Origine | Ancienne activité d'autorité de certification de Comodo, devenue Sectigo en 2018 |
| Certificats TLS | DV, OV, EV ; émetteurs reconnaissables (« Sectigo RSA Domain Validation Secure Server CA », « Sectigo Public Server Authentication CA… ») |
| Autres certificats | S/MIME, signature de code (livrée sur token ou dans un HSM), signature de documents |
| Gestion de parc | *Sectigo Certificate Manager* : inventaire des certificats, découverte sur le réseau, renouvellement automatique (ACME, SCEP, EST), autorités privées hébergées |
| Recherche et enseignement | A fourni de 2020 à 2024 les certificats du service européen TCS de GÉANT, distribués en France par RENATER aux universités ; le service est passé chez HARICA en 2025 |
| Rachat d'Entrust | En 2024, Chrome a cessé de faire confiance aux nouveaux certificats TLS d'Entrust ; Entrust a vendu son activité de certificats publics à Sectigo (annonce en janvier 2025, migration des clients terminée en septembre 2025) |

Ce dernier épisode illustre un point essentiel : la confiance dans une autorité publique est **accordée par les navigateurs**, et peut être retirée. Une organisation qui dépend d'une seule autorité doit pouvoir en changer rapidement, ce qui suppose un inventaire de ses certificats et un renouvellement automatisé.

## Certificat serveur interne ou public ?

| Situation | Émetteur | Pourquoi |
|---|---|---|
| Intranet, application interne, nom en `.local` ou `.lan` | PKI interne | Une autorité publique refuse les noms internes ; la racine interne est déjà sur les postes |
| Site accessible depuis Internet par des tiers | Autorité publique | Les navigateurs des visiteurs ne connaissent pas la racine interne |
| Serveur interne au nom public, consulté seulement par les postes de l'entreprise | Au choix | La PKI interne évite de publier le nom dans les journaux CT |
| Interface d'administration d'un équipement | PKI interne | Remplacer le certificat autosigné d'usine |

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

Les certificats clients sont presque toujours délivrés par une **PKI privée** : les autorités publiques TLS délivrent désormais des certificats réservés à l'authentification serveur.
