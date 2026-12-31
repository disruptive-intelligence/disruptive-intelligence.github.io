---
title: Chapitre 1 — Modèle client-serveur, TCP/IP et protocoles fondamentaux
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie I — Réseau, protocoles et services fondamentaux
  - index.md
---

## 1.1 Le modèle client-serveur

Presque toute l'informatique d'entreprise repose sur un principe simple : un client demande, un serveur répond. Le navigateur web (client) envoie une requête HTTP au serveur web. L'application mobile (client) appelle une API (serveur). Le poste de travail (client) demande un ticket Kerberos au contrôleur de domaine (serveur). En investigation, on cherche toujours « qui a demandé quoi à qui ». En pentest, on cherche à envoyer des requêtes malformées pour obtenir une réponse inattendue.

## 1.2 TCP/IP

Tous les échanges réseau passent par la pile TCP/IP. **IP** (Internet Protocol) assure l'adressage des machines — IPv4 (192.0.2.10), IPv6 (2001:db8::1). **TCP** (Transmission Control Protocol) assure un transport fiable avec connexion en 3 étapes (SYN, SYN-ACK, ACK), garantit l'arrivée et l'ordre des données — utilisé par HTTP, SSH, SMTP, SQL. **UDP** (User Datagram Protocol) assure un transport rapide sans garantie — utilisé par DNS, SNMP, syslog, la voix, et HTTP/3 à travers QUIC, qui reconstruit la fiabilité au-dessus d'UDP. DNS sait aussi utiliser TCP, pour les réponses volumineuses et les transferts de zone. Les **ports** (0-65535) identifient le service sur une machine : HTTP=80, HTTPS=443, SSH=22, DNS=53, SMTP=25. Règle : un service qui écoute sur un port = une surface d'attaque. Moins de ports ouverts = moins de risque.

## 1.3 HTTP/HTTPS

HTTP est le protocole du web. Chaque requête a une méthode (GET — récupérer, POST — créer/envoyer, PUT — remplacer, DELETE — supprimer, PATCH — modifier partiellement, OPTIONS — lister les méthodes autorisées), un chemin, des headers, et éventuellement un body. Les codes de retour essentiels en sécurité : 200 OK, 301/302 redirection (open redirect → phishing), 401 Unauthorized (pas authentifié), 403 Forbidden (authentifié mais pas autorisé), 404 Not Found, 500 Internal Server Error (peut révéler des infos en mode debug).

**Cookies et sessions :** HTTP est stateless — chaque requête est indépendante. Pour « se souvenir » de l'utilisateur, le serveur envoie un cookie (Set-Cookie: session_id=abc123) que le navigateur renvoie à chaque requête. Ce cookie est la clé de la session — le voler (XSS) revient à voler l'identité de l'utilisateur.

## 1.4 TLS

HTTPS = HTTP + TLS. TLS chiffre le trafic entre le client et le serveur. Le serveur prouve son identité avec un **certificat** signé par une autorité de certification (CA). Le navigateur vérifie la chaîne de confiance. Ce que TLS fait : chiffrer en transit, authentifier le serveur. Ce que TLS ne fait PAS : protéger les données sur le serveur, authentifier l'utilisateur, empêcher les vulnérabilités applicatives.

## 1.5 DNS en profondeur

Le DNS traduit les noms de domaine en adresses IP — c'est l'annuaire d'Internet. Les types d'enregistrement : **A/AAAA** (nom → IP), **CNAME** (alias), **MX** (serveur mail), **TXT** (métadonnées — SPF, DKIM, DMARC, vérification de propriété), **CAA** (quelles CA peuvent émettre des certificats), **NS** (serveurs DNS autoritaires), **PTR** (reverse DNS, IP → nom).

Le TXT est le couteau suisse du DNS : SPF (qui peut envoyer des mails pour ce domaine), DKIM (signature cryptographique des mails), DMARC (politique anti-spoofing), vérification de propriété (Google, Microsoft, Let's Encrypt).

Par défaut, les requêtes DNS sont en clair — un attaquant sur le réseau voit tous les domaines visités. DNS-over-HTTPS (DoH) et DNS-over-TLS (DoT) chiffrent les requêtes. Le DNS est aussi utilisé pour l'exfiltration de données (DNS tunneling — données encodées dans les sous-domaines) et comme canal C2 par les APT (cf. cours APT Ch.3).

## Ce qui se passe quand vous ouvrez une page

Suivre une seule action de bout en bout relie toutes ces notions. Un employé de CargoPlex tape l'adresse du portail de suivi des colis. Son poste cherche d'abord l'adresse IP qui correspond à ce nom : il regarde dans sa mémoire, puis interroge le serveur DNS de l'entreprise. Une fois l'adresse connue, il doit savoir si la machine se trouve sur le même réseau que lui. Ce n'est pas le cas, donc il confie le paquet à sa passerelle, et les routeurs se le transmettent jusqu'au serveur.

Le poste ouvre ensuite une connexion TCP sur le port 443. Les deux machines échangent trois messages pour vérifier qu'elles s'entendent bien. Vient alors TLS : le serveur présente son certificat, le navigateur vérifie qu'il porte le bon nom, qu'il n'est pas expiré et qu'une autorité connue l'a signé. Les deux côtés fabriquent une clé temporaire. C'est seulement après tout cela que la première requête HTTP part, déjà chiffrée. L'ensemble prend souvent moins de deux dixièmes de seconde.

```mermaid
flowchart TB
    A[Le poste demande<br/>l'adresse du nom] --> B[Le DNS répond<br/>avec une adresse IP]
    B --> C[La passerelle transmet<br/>vers le bon réseau]
    C --> D[Connexion TCP<br/>sur le port 443]
    D --> E[TLS : certificat vérifié<br/>et clé temporaire]
    E --> F[Requête HTTP<br/>déjà chiffrée]
```


Cette histoire sert aussi de méthode de dépannage. Quand « le site ne marche pas », remontez les étapes dans l'ordre. Le nom se résout-il ? La machine répond-elle ? Le port est-il ouvert ? Le certificat est-il valable ? L'application renvoie-t-elle une erreur ? Chaque réponse élimine une couche entière, alors qu'un redémarrage au hasard n'apprend rien, même quand il fonctionne.

## Ce que chaque étape laisse derrière elle

La même promenade intéresse l'enquêteur, parce que chaque étape écrit quelque part. Le serveur DNS garde la question posée, le pare-feu garde la connexion, le proxy garde l'adresse visitée, le serveur web garde la requête et l'application garde le compte utilisé. Aucune de ces traces ne raconte l'histoire complète. Le pare-feu connaît une adresse IP mais pas la personne ; l'application connaît la personne mais voit parfois l'adresse du proxy au lieu de celle du poste.

Relier ces journaux demande trois choses : une heure commune, un moyen de savoir quelle machine portait une adresse à ce moment, et une durée de conservation suffisante. Les trois reviennent tout au long de ce cours. Elles paraissent secondaires le jour de l'installation, et deviennent les premières questions posées le jour d'un incident.

## 1.6 Fil rouge — BACKBONE : la cartographie protocolaire

> **🔧 BACKBONE — Épisode 1**
>
> Lucas lance un scan Nmap sur les plages IP de CargoPlex. Résultat : 47 services écoutent sur Internet (dont FTP 21 en clair, un vCenter 443 accessible, un Elasticsearch 9200 sans authentification, et 3 interfaces iLO/iDRAC en HTTPS avec un mot de passe trivial). 12 de ces services ne sont pas nécessaires et sont des surfaces d'attaque gratuites.

---
