---
title: Chapitre 22 — L'architecture d'une PKI
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

**PKI** signifie *Public Key Infrastructure*, ou **IGC** en français (infrastructure de gestion de clés). La PKI représente tout l'écosystème qui permet de **délivrer, administrer, renouveler, contrôler et révoquer** des certificats : des serveurs, mais aussi des procédures, des documents et des personnes.

Dans les environnements Microsoft, on rencontre surtout **AD CS** (*Active Directory Certificate Services*), intégré à Active Directory. Ailleurs :

- **EJBCA** : PKI complète (CRL, OCSP, SCEP, EST, CMP), en édition communautaire libre et en édition commerciale ;
- **step-ca** : petite autorité libre, pensée pour ACME et les certificats de courte durée ;
- **HashiCorp Vault** et **OpenBao**, son dérivé libre depuis le changement de licence de 2023 : certificats délivrés à la volée pour les applications et les conteneurs ;
- les PKI managées des clouds et des prestataires.

## La hiérarchie des autorités

Une PKI est organisée de manière hiérarchique.

**L'autorité racine (Root CA)** est le sommet de la hiérarchie. Sa confiance provient de sa **présence dans les ancres de confiance** du système (magasin *Trusted Root Certification Authorities*), et non du simple fait qu'elle possède un certificat autosigné. Dans une architecture sécurisée, elle est maintenue **hors ligne** (*Offline Root CA*) : un serveur éteint, non joint au domaine, souvent protégé par un HSM et rangé dans un coffre. On ne la rallume que pour signer une autorité subordonnée ou publier sa liste de révocation. Si sa clé privée est compromise, toute la hiérarchie qui en dépend est remise en cause.

**L'autorité intermédiaire (Sub CA, Intermediate CA)** est certifiée par une autorité supérieure. Une **autorité émettrice** (*Issuing CA*) délivre les certificats finaux aux utilisateurs, postes et serveurs. Toutes les intermédiaires ne délivrent pas directement des certificats finaux : dans une hiérarchie à trois niveaux, une AC « de politique » s'intercale entre la racine et les émettrices.

Cette organisation limite l'utilisation de la clé privée de la racine : si une autorité émettrice est compromise, on la révoque et on en crée une nouvelle, sans redistribuer la racine à tous les postes.

```mermaid
flowchart TB
    R["Entreprise Root CA<br/>hors ligne · HSM · 20 ans"]
    I1["Entreprise Issuing CA 1<br/>en ligne · utilisateurs et postes"]
    I2["Entreprise Issuing CA 2<br/>en ligne · serveurs"]
    U["Jean Dupont<br/>1 an"]
    P["PC-ENTREPRISE-0042<br/>1 an"]
    S["intranet.entreprise.fr<br/>1 an"]
    R --> I1
    R --> I2
    I1 --> U
    I1 --> P
    I2 --> S
```


| Architecture | Description | Quand l'utiliser |
|---|---|---|
| Un seul niveau | Une seule AC, racine et émettrice | Lab, très petite structure ; déconseillé en production (la racine est en ligne) |
| Deux niveaux | Racine hors ligne + une ou plusieurs émettrices | Le standard en entreprise |
| Trois niveaux | Racine + AC de politique + émettrices | Grandes organisations, plusieurs politiques ou pays |

**Durées de validité typiques** : racine 10 à 20 ans, émettrice 5 à 10 ans, certificats finaux 1 à 2 ans (beaucoup moins pour le TLS public). Une autorité ne peut pas délivrer un certificat qui expire après elle : AD CS raccourcit automatiquement la durée demandée.

Une racine créée aujourd'hui pour vingt ans vivrait jusqu'en 2046, bien après la date où RSA et ECC doivent disparaître (chapitre 3). Mieux vaut prévoir une racine classique plus courte, dix ans par exemple, et une racine post-quantique à côté. Côté public, Chrome retire d'ailleurs les racines dont la clé a plus de quinze ans.[^chrome-policy-2]

## La chaîne de confiance

Lorsqu'un ordinateur reçoit un certificat, il cherche à établir un **chemin de confiance** entre ce certificat et une autorité racine en laquelle il a confiance :

| Niveau | Certificat | Signé par | Où le poste le trouve |
|---|---|---|---|
| Ancre de confiance | Entreprise Root CA | Elle-même | Magasin des autorités racines (déployé par GPO) |
| Intermédiaire | Entreprise Issuing CA | Root CA | Magasin des autorités intermédiaires, envoyé par le serveur, ou téléchargé via l'AIA |
| Certificat final | Jean Dupont | Issuing CA | Présenté par le titulaire |

Si le chemin ne peut pas être validé, le certificat est rejeté, **même si sa date d'expiration est correcte**.

## PKI interne et PKI externe

| Critère | PKI interne | PKI externe publique |
|---|---|---|
| Gestion | Entreprise ou prestataire dédié | Autorité tierce |
| Confiance | Distribuée aux systèmes concernés (GPO, MDM) | Préinstallée dans les systèmes et navigateurs |
| Exemple d'usage | VPN, Wi-Fi, postes AD, serveurs internes | Sites HTTPS publics |
| Noms possibles | Tous, y compris `.local` et noms internes | Seulement des noms de domaine publics dont on prouve la possession |
| Certificats personnalisés | Selon les besoins internes | Selon les politiques de l'autorité |
| Exemples | Microsoft AD CS, EJBCA, step-ca | DigiCert, Let's Encrypt, GlobalSign, Sectigo |

Une entreprise utilise souvent les trois en même temps : une PKI interne pour ses postes de travail, une autorité publique pour ses sites Internet, et un **prestataire de services de confiance qualifié** pour certaines signatures électroniques (chapitre 40). Il existe aussi des PKI privées hébergées ou administrées par un fournisseur.

## Les composants et acronymes d'une PKI

| Acronyme | Signification et rôle |
|---|---|
| PKI / IGC | Infrastructure complète de gestion des certificats |
| CA / AC | Autorité de certification, qui signe les certificats |
| RA / AE | Autorité d'enregistrement, chargée de vérifier les demandes et les identités avant signature |
| Root CA | Autorité racine |
| Sub CA | Autorité subordonnée |
| Issuing CA | Autorité émettrice |
| CSR | Demande de signature de certificat |
| CRL | Liste des certificats révoqués |
| Delta CRL | Liste complémentaire des seules révocations depuis la dernière CRL complète |
| OCSP | Protocole de consultation du statut d'un certificat |
| CDP | *CRL Distribution Point* : emplacement d'où télécharger la CRL (indiqué dans chaque certificat) |
| AIA | *Authority Information Access* : où télécharger le certificat de l'émetteur et où trouver le répondeur OCSP |
| TSA | Autorité d'horodatage |
| KRA | Agent de récupération de clés archivées |
| CP / PC | Politique de certification : ce que la PKI garantit et à quelles conditions |
| CPS / DPC | Déclaration des pratiques de certification : comment elle le met en œuvre concrètement |

## La cérémonie des clés

La création de la clé d'une AC racine se fait lors d'une **cérémonie des clés** : une procédure écrite, exécutée devant témoins, filmée ou consignée, où chaque étape est contrôlée (génération de la clé dans le HSM, signature du certificat racine, sauvegarde, répartition des cartes d'administration M parmi N). Le procès-verbal sert ensuite de preuve lors des audits. C'est cette rigueur qui justifie la confiance dans la racine.

L'affaire **eMudhra** (octobre 2026) montre ce que coûte une cérémonie ratée. L'autorité publique a relié la faiblesse des clés de huit de ses intermédiaires à un défaut de sa cérémonie d'avril 2025 : une fois découvert, dix-huit mois plus tard, il a fallu tout révoquer.[^emudhra-2] Les points à contrôler et à écrire au procès-verbal :

- [ ] La clé est générée **par le HSM**, avec son générateur aléatoire certifié, jamais importée depuis un fichier.
- [ ] La version du firmware est notée et comparée aux avis de sécurité du fabricant (cas ROCA, chapitre 16).
- [ ] L'algorithme et la taille obtenus sont **relus sur le certificat produit**, pas seulement dans le script.
- [ ] Une personne étrangère à l'équipe assiste à la cérémonie et signe le procès-verbal.
- [ ] La sauvegarde de la clé est **restaurée une fois**, sur un second HSM, avant la mise en service.

[^chrome-policy-2]: Google, [Chrome Root Program Policy](https://googlechrome.github.io/chromerootprogram/crp/policy), version 1.8.
[^emudhra-2]: BleepingComputer, [Mozilla, Google, Apple block compromised eMudhra CA certificates](https://www.bleepingcomputer.com/news/security/mozilla-google-apple-block-compromised-emudhra-ca-certificates/), octobre 2026.
