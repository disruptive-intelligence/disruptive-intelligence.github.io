---
title: Chapitre 12 — SAML et OpenID Connect
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

Deux langages dominent les échanges entre guichet et applications. On n'a pas besoin de les programmer pour administrer correctement un parc, mais il faut savoir ce qui circule.

## 12.1 SAML, l'enveloppe signée

**SAML 2.0** date de 2005. L'attestation, appelée *assertion*, est un document XML signé que le navigateur transporte du fournisseur d'identité jusqu'à l'application. Elle contient l'identifiant de l'utilisateur, l'instant de l'authentification, le destinataire et souvent des attributs, comme le service ou les groupes.

Le protocole reste omniprésent dans les logiciels d'entreprise et n'a pas vocation à disparaître. Sa faiblesse tient au XML signé, un format subtil dont les bibliothèques ont connu des failles à répétition. La prudence consiste à ne jamais écrire soi-même la vérification, à maintenir la bibliothèque à jour et à surveiller l'expiration du **certificat de signature**. Ce dernier point provoque plus d'interruptions que toutes les attaques réunies : un certificat arrive à échéance un dimanche, et lundi plus personne n'entre dans l'application de paie.

## 12.2 OpenID Connect, la version moderne

**OpenID Connect** sert le même but avec des outils plus récents, adaptés au web et aux applications mobiles. L'attestation s'appelle un *jeton d'identité*. C'est un objet JSON signé, au format **JWT**. Son contenu est lisible par quiconque le détient, ce qui étonne parfois : il est **signé**, pas chiffré. On n'y met donc rien de confidentiel.

```json
{
  "iss": "https://identite.exemple.fr",
  "aud": "application-conges",
  "sub": "8f14e45f-ceea-467a-9f6d-1b2c3d4e5f60",
  "name": "Inès Caradec",
  "auth_time": 1798700400,
  "amr": ["fido", "user_verified"],
  "iat": 1798700410,
  "exp": 1798704010,
  "nonce": "n-0S6_WzA2Mj"
}
```


Chaque champ a un rôle précis. `iss` désigne le guichet, `aud` l'application destinataire, `exp` l'heure de péremption. `sub` est l'identifiant stable de la personne, et c'est lui qu'il faut utiliser pour la reconnaître. Beaucoup d'applications se servent à tort de l'adresse électronique. Or une adresse change après un mariage et se réattribue parfois après un départ, si bien que le nouveau Pierre Martin peut hériter des dossiers de l'ancien. `amr` indique la méthode d'authentification, et permet à une application sensible d'exiger une méthode forte.

## 12.3 Le déroulement, pas à pas

```mermaid
sequenceDiagram
    participant U as Navigateur
    participant A as Application
    participant I as Fournisseur d'identité
    U->>A: Ouvrir la page
    A->>U: Redirection vers le guichet
    U->>I: Demande + preuve d'identité
    I->>U: Code à usage unique
    U->>A: Remise du code
    A->>I: Code + preuve PKCE
    I->>A: Jeton d'identité, jeton d'accès
    A->>U: Session ouverte
```


Le détail qui compte est l'étape du code. Le guichet ne confie pas les jetons au navigateur, où ils pourraient être interceptés. Il lui donne un **code** valable quelques secondes, que l'application échange ensuite directement. Le mécanisme **PKCE**, prononcé « pixy », ajoute une précaution : l'application a tiré au départ un secret aléatoire et n'en a montré que l'empreinte, donc un voleur de code ne saurait pas répondre à la question finale. Il est aujourd'hui recommandé pour toutes les applications, et non plus seulement mobiles.

## 12.4 Quel protocole choisir

Pour une application nouvelle, OpenID Connect. Pour un logiciel du commerce, celui qu'il propose, SAML étant tout à fait acceptable. Une situation doit en revanche faire réagir : l'éditeur qui **facture la connexion unique en supplément**, parfois au double du prix. Cette pratique pousse les petites structures à garder des mots de passe locaux. Elle se négocie, surtout avant la signature, et le coût d'une base de comptes supplémentaire mérite de figurer dans la comparaison des offres.

## 12.5 Raccorder une application sans se tromper

Le raccordement lui-même prend une heure. Les erreurs qui coûtent cher se glissent dans ce que l'on ne vérifie pas. Une liste courte suffit à les éviter.

L'**adresse de retour** est inscrite exactement, sans caractère générique, faute de quoi un attaquant peut se faire envoyer le code. L'application contrôle la signature, l'émetteur, le destinataire et la date ; l'atelier de l'annexe H permet de le constater soi-même. Le **compte local** d'administration de l'application, conservé pour dépanner, est placé au coffre avec une alerte sur son usage, et la connexion locale est fermée pour tous les autres. Les **attributs transmis** se limitent au nécessaire. La **déconnexion** est essayée : se déconnecter de l'application ferme-t-il aussi la session du guichet ? Sur un poste partagé, la réponse a son importance. Enfin, une personne désignée connaît la date d'expiration du certificat.

Le test final consiste à essayer avec **quelqu'un qui ne doit pas entrer**. Beaucoup d'équipes vérifient que l'utilisateur légitime passe, et s'arrêtent là. Or le réglage par défaut de plusieurs fournisseurs autorise **toute** personne de l'annuaire à utiliser une application nouvellement raccordée.

---
