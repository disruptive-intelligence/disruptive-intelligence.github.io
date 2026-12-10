---
title: Chapitre 7 — Le certificat serveur TLS et le mTLS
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

Conséquence pratique : un renouvellement manuel annuel n'est plus tenable. Les certificats publics se renouvellent par **ACME** (chapitre 17). Cette règle ne s'impose pas aux PKI internes, qui fixent leurs propres durées.

## La transparence des certificats (Certificate Transparency)

Tout certificat TLS délivré par une autorité publique est inscrit dans des **journaux publics infalsifiables** (CT logs). Les navigateurs refusent un certificat public qui n'y figure pas.

- Pour la défense : une entreprise peut surveiller ces journaux (par exemple sur crt.sh) et détecter un certificat émis à son nom sans qu'elle l'ait demandé.
- Pour l'attaquant et l'OSINT : ces journaux révèlent les sous-domaines d'une organisation (`vpn.`, `preprod.`, `admin.`), ce qui en fait une source classique de reconnaissance.

Les certificats d'une PKI interne n'y figurent pas.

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
