---
title: Chapitre 29 — Renouvellement, révocation et expiration
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Un certificat n'est pas créé une fois pour toutes. Il suit un cycle de vie.

```mermaid
flowchart LR
    G["Génération<br/>de la paire de clés"] --> CSR["CSR"] --> V["Vérification<br/>(AE)"] --> S["Signature<br/>(AC)"] --> D["Déploiement"] --> U["Utilisation"]
    U --> R["Renouvellement<br/>avant expiration"]
    R --> G
    U --> RV["Révocation<br/>(CRL, OCSP)"]
    U --> E["Expiration"]
```


## Le renouvellement

Chaque certificat possède une période de validité. Le **renouvellement** consiste à obtenir un nouveau certificat **avant** l'expiration de l'ancien.

Selon la politique de l'entreprise, le nouveau certificat peut réutiliser la paire de clés existante ou être associé à une **nouvelle** paire de clés (*rekey*). Le rekey est préférable : une clé utilisée longtemps a plus de chances d'avoir fuité.

Un certificat renouvelé est un **nouvel objet** : il a son propre numéro de série et sa propre empreinte. Tout ce qui référençait l'ancien par son empreinte (liaison HTTPS dans IIS, configuration d'un VPN, épinglage dans une application, mapping fort dans AD) doit être mis à jour.

AD CS renouvelle automatiquement les certificats d'auto-enrollment pendant la **période de renouvellement** définie dans le modèle (par exemple les 6 dernières semaines).

## La révocation

Un certificat peut devenir indigne de confiance avant sa date d'expiration : perte d'un token USB, compromission d'une clé privée, départ d'un collaborateur, certificat émis par erreur, mise au rebut d'un équipement. Il faut alors le **révoquer**, en indiquant un motif :

| Motif (RFC 5280) | Usage |
|---|---|
| Key Compromise | La clé privée est compromise ou soupçonnée de l'être |
| CA Compromise | La clé d'une autorité est compromise |
| Affiliation Changed | Le titulaire a changé d'organisation ou de nom |
| Superseded | Le certificat est remplacé par un autre |
| Cessation of Operation | Le certificat n'est plus utilisé (poste mis au rebut) |
| Certificate Hold | Suspension temporaire, levable (seul motif réversible) |
| Privilege Withdrawn | Un droit inscrit dans le certificat a été retiré |
| Unspecified | Aucun motif précis : à éviter, il n'aide personne après coup |

Le motif n'est pas décoratif : *Key Compromise* dit aux vérificateurs que même les signatures **antérieures** sont douteuses, si la date de compromission est inconnue. La suspension (*Certificate Hold*) est interdite pour le TLS public et exclue par beaucoup de politiques, car elle laisse planer un doute sur ce qui a été signé entre-temps.
Deux mécanismes permettent aux systèmes de connaître les révocations :

**CRL (Certificate Revocation List)** : liste signée contenant les numéros de série des certificats révoqués par une autorité. Elle est publiée périodiquement, avec une date de prochaine mise à jour (*Next Update*). Les clients la téléchargent depuis le **CDP** inscrit dans le certificat (URL HTTP ou LDAP) et la gardent en cache jusqu'à cette date. Une **delta CRL** contient seulement les révocations récentes, pour éviter de retélécharger une grosse liste.

**OCSP (Online Certificate Status Protocol)** : permet d'interroger un **répondeur** en temps réel pour connaître le statut d'un certificat donné : *good*, *revoked* ou *unknown*. Le répondeur est indiqué dans l'extension AIA. Sous Windows Server, c'est le rôle *Online Responder*. Avec l'**agrafage OCSP** (*OCSP stapling*), c'est le serveur TLS qui joint à la connexion une réponse OCSP récente, ce qui évite au client d'interroger le répondeur.

| | CRL | OCSP |
|---|---|---|
| Principe | Télécharger la liste complète | Demander le statut d'un seul certificat |
| Fraîcheur | Celle de la dernière publication | Temps réel (ou presque) |
| Volume | Peut devenir gros | Petit, mais une requête par certificat |
| Vie privée | Neutre | Le répondeur voit quels certificats sont consultés |
| Usage | PKI internes, Windows | PKI internes ; abandonné par plusieurs AC publiques |

**Côté TLS public, OCSP disparaît.** Il est devenu facultatif pour les autorités publiques, alors que la CRL est obligatoire.[^br-2] Let's Encrypt a arrêté son répondeur en 2025. Les navigateurs reçoivent désormais les révocations à l'avance :

| Navigateur | Mécanisme | Couverture |
|---|---|---|
| Firefox | **CRLite** : l'ensemble des révocations publiques, compressé, mis à jour toutes les 12 heures | Toutes les révocations connues ; OCSP coupé pour les certificats DV depuis Firefox 142 |
| Chrome, Edge | **CRLSets** : une sélection de révocations jugées importantes | Environ 1 % des révocations, selon Mozilla |

Un certificat révoqué peut donc être refusé par Firefox et accepté par Chrome : ce n'est pas une panne.[^crlite]

**L'autre réponse : des certificats si courts qu'on ne les révoque plus.** Un certificat de six jours expire avant qu'une révocation ait fini de se propager. Les règles publiques dispensent ces certificats d'information de révocation.

**Les PKI d'entreprise, elles, continuent à utiliser CRL et OCSP** : Windows, les VPN et les serveurs RADIUS en dépendent.

## Les états possibles d'un certificat

| État | Signification |
|---|---|
| Valide | Satisfait aux vérifications applicables |
| Expiré | Période de validité dépassée |
| Révoqué | Invalidé avant expiration |
| Non approuvé | Chaîne de confiance non acceptée |
| Statut inconnu | Statut de révocation non déterminé |
| Pas encore valide | Date de début de validité non atteinte |

## Ce que la révocation fait, et ne fait pas

- La révocation **ne supprime pas** physiquement le certificat ni sa clé privée du poste. Elle informe les systèmes chargés de vérifier le certificat qu'ils doivent le considérer comme révoqué.
- Inversement, **supprimer localement un certificat ne le révoque pas** : une copie de la clé (PFX exporté par un attaquant) reste utilisable.
- La prise en compte effective dépend des caches : un client qui a téléchargé la CRL hier ne verra la révocation qu'à la prochaine publication. Une CRL publiée toutes les semaines laisse donc jusqu'à une semaine d'exploitation à un attaquant. OCSP a le même défaut : ses réponses sont aussi mises en cache, et un répondeur Windows s'appuie lui-même sur la CRL. En cas d'incident, on publie une CRL immédiatement (`certutil -crl`) ; les clients qui ont encore l'ancienne en cache ne la verront qu'après.
- **Révoquer ne ferme pas les sessions.** Un ticket Kerberos ou un jeton déjà obtenu avec le certificat reste valable jusqu'à sa propre expiration. Il faut le traiter à part (chapitre 36).
- En urgence, **désactiver le compte** agit plus vite que la CRL.
- **La CRL elle-même expire.** Si l'AC racine hors ligne n'a pas republié sa CRL avant la date *Next Update*, tous les certificats de la hiérarchie peuvent devenir invérifiables du jour au lendemain. C'est une panne classique : la tâche de republication de la racine doit figurer au calendrier d'exploitation.

[^br-2]: CA/Browser Forum, [Baseline Requirements for TLS Server Certificates](https://cabforum.org/working-groups/server/baseline-requirements/requirements/), version 2.3.2, décembre 2026.
[^crlite]: Mozilla Hacks, [CRLite: Fast, private, and comprehensive certificate revocation checking in Firefox](https://hacks.mozilla.org/2025/08/crlite-fast-private-and-comprehensive-certificate-revocation-checking-in-firefox/), août 2025.
