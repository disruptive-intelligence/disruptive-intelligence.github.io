---
title: Chapitre 25 — Le poste d'autorité d'enregistrement déléguée
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Le poste d'AE ou d'AED est le guichet physique de l'IGC : un ordinateur, des lecteurs de cartes et un opérateur habilité. C'est de ce poste que partent toutes les identités numériques du périmètre. Sa sécurité compte autant que celle de l'AC : un poste d'enregistrement compromis permet de fabriquer des cartes **parfaitement valides** au nom de n'importe qui.

## À quoi sert le poste

| Opération | Description |
|---|---|
| Enregistrement | Saisie ou validation d'une demande dans le logiciel de l'IGC (souvent le CMS) |
| Personnalisation | Génération des clés et inscription des certificats dans la carte du porteur |
| Remise | Face-à-face, choix du PIN, acceptation des CGU |
| Déblocage | Réinitialisation du PIN après authentification du porteur |
| Renouvellement | Quand il n'est pas fait en libre-service |
| Révocation | Sur demande du porteur, de sa hiérarchie, ou à l'initiative de l'AE |
| Recouvrement | Réinjection d'anciennes clés de confidentialité dans une nouvelle carte (opérateur habilité au recouvrement) |
| Fin de vie des cartes | Remise à zéro des cartes temporaires, destruction des cartes nominatives |

## Ce qu'on trouve sur le poste

| Élément | Rôle |
|---|---|
| Ordinateur **dédié** | Réservé aux opérations d'enregistrement ; ni messagerie, ni navigation libre |
| Lecteur de la **carte opérateur** | L'opérateur s'authentifie avec sa propre carte et son certificat opérateur |
| Lecteur ou encodeur de la **carte du porteur** | Reçoit la carte à personnaliser |
| Imprimante à cartes | Personnalisation graphique (photo, nom), quand elle se fait au guichet |
| Scanner ou webcam | Photo d'identité, copie de la pièce si la politique l'exige |
| Middleware de la carte | Pilote qui permet à Windows et au logiciel de l'IGC de dialoguer avec la puce |
| Client de l'IGC | Navigateur vers le portail opérateur ou logiciel du CMS |
| Connexion réseau filtrée | Flux limités au CMS, en HTTPS avec authentification mutuelle |
| Coffre ou armoire forte | Cartes vierges, cartes en attente de remise, dossiers papier |
| Registre | Traces des remises, des destructions, des incidents (souvent dans le CMS lui-même) |

```mermaid
flowchart LR
    OP["Carte<br/>opérateur"] --> PC["Poste d'AED"]
    CP["Carte<br/>du porteur"] --> PC
    PC -- "HTTPS mutuel" --> CMS["CMS"]
    CMS --> AC["AC"]
```


## Le déroulé d'une remise de carte

1. La demande est validée : le CMS affecte un numéro de carte et envoie au porteur un mail avec un **code à usage unique** et le lien vers les CGU.
2. Le porteur se présente au guichet avec une pièce d'identité.
3. L'opérateur vérifie la pièce et sa cohérence avec la demande ; il note le numéro de la pièce.
4. L'opérateur insère **sa** carte, s'authentifie au CMS par son PIN.
5. Il insère la carte du porteur ; le CMS vérifie que son numéro de série est bien celui affecté à la demande.
6. Il lance la personnalisation ; le porteur saisit son code à usage unique.
7. La carte génère les clés d'authentification et de signature et envoie les demandes (CSR) ; l'AC renvoie les certificats, inscrits dans la carte.
8. La clé de confidentialité, générée et séquestrée par l'AC, est injectée dans la carte par le canal chiffré.
9. Le porteur choisit son **PIN** ; le code de déblocage est changé par le CMS.
10. Les certificats s'affichent à l'écran ; le porteur vérifie son nom et coche l'acceptation, qui vaut acceptation des CGU.
11. La carte est remise en mains propres ; l'opération est journalisée avec l'identité de l'opérateur.

L'opérateur ne voit jamais le PIN, ne possède jamais la clé privée du porteur et ne peut pas lancer la personnalisation sans le code à usage unique du porteur. Ces trois garde-fous empêchent un opérateur seul de fabriquer une carte utilisable en son nom pour quelqu'un d'autre… à condition que le circuit des codes soit respecté.

## Sécuriser le poste

- [ ] Poste dédié, inventorié, à jour, avec EDR et journalisation remontée au SIEM
- [ ] Session Windows sans droits d'administration ; mise en veille et verrouillage rapides
- [ ] Ni messagerie, ni navigation libre, ni clé USB de stockage
- [ ] Flux réseau limités au CMS et aux services indispensables
- [ ] Local fermé, accès limité aux opérateurs ; poste non visible du public pendant la saisie du PIN
- [ ] Cartes vierges sous clé, stock compté, écarts signalés
- [ ] Carte opérateur retirée dès que l'opérateur quitte le poste
- [ ] Liste des opérateurs habilités revue régulièrement ; certificats opérateur révoqués au départ
- [ ] Opérateurs formés aux contrôles d'identité et aux évolutions du logiciel
- [ ] Journaux des opérations analysés par un contrôleur qui n'est pas opérateur

## Les menaces propres au poste d'enregistrement

| Menace | Exemple | Parade |
|---|---|---|
| Opérateur malveillant ou corrompu | Délivre une carte au nom d'un directeur à un complice | Code à usage unique du porteur, double contrôle des cas sensibles, revue des journaux, notification au porteur |
| Usurpation au guichet | Fausse pièce d'identité, sosie | Formation au contrôle des pièces, vérification croisée avec le référentiel RH |
| Logiciel malveillant sur le poste | Utilise la carte opérateur insérée pour valider des demandes | Poste dédié et durci, retrait de la carte, PIN à chaque opération sensible |
| Vol de cartes vierges | Cartes personnalisées ailleurs | Stock sous clé et compté ; une carte non affectée par le CMS ne peut pas être personnalisée |
| Ingénierie sociale par téléphone | « J'ai oublié mon PIN, débloquez-moi vite » | Déblocage uniquement après authentification forte du porteur |
| Erreur d'homonymie | Carte au nom du mauvais Jean Dupont | Identifiant unique, vérification de la date de naissance ou du matricule |
| Opérateur parti, accès toujours actif | Ancien opérateur qui garde sa carte | Révocation du certificat opérateur, revue périodique des habilitations |
| Poste partagé entre opérateurs | Actions impossibles à imputer | Une carte opérateur par personne, jamais de session commune |

## Contrôler l'activité

Le contrôleur, distinct des opérateurs, surveille notamment :

| Indicateur | Ce qu'il peut révéler |
|---|---|
| Cartes délivrées hors des heures d'ouverture | Opération clandestine |
| Nombre inhabituel de cartes par un même opérateur | Fraude ou contournement des procédures |
| Cartes délivrées à des comptes à privilèges | Tentative d'obtenir une identité d'administrateur |
| Déblocages répétés pour un même porteur | Vol de carte en cours d'exploitation |
| Écart entre le stock physique et le CMS | Cartes vierges disparues |
| Opérations d'un opérateur dont l'habilitation a expiré | Accès non retiré |

## Le poste d'agent d'inscription chez Microsoft

Dans un environnement AD CS sans CMS, l'équivalent est le **poste d'agent d'inscription** : un opérateur, muni d'un certificat *Certificate Request Agent* sur carte à puce, demande des certificats d'ouverture de session **au nom** des utilisateurs (*Enroll On Behalf Of*) et les inscrit dans leurs cartes.

Les mêmes règles s'appliquent, avec deux réglages propres à AD CS :

- les **restrictions d'agent d'inscription** de l'AC limitent les comptes au nom desquels chaque agent peut demander un certificat (exclure les administrateurs du domaine, par exemple) ;
- le modèle d'agent d'inscription ne doit être accessible qu'aux opérateurs : un modèle d'agent ouvert à tous permet à n'importe quel utilisateur de devenir agent, puis administrateur (ESC3, chapitre 36).
