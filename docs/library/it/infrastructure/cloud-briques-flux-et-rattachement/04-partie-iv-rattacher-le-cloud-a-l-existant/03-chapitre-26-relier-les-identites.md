---
title: Chapitre 26 — Relier les identités
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 26.1 Un seul annuaire de référence

Si chaque service cloud possède ses propres comptes, le départ d'une personne devient une chasse au trésor. On relie donc les services à l'annuaire de l'entreprise, qui devient l'unique source.

Deux mécanismes se complètent. La **fédération** traite la connexion : le service fait confiance à l'annuaire, au moyen de protocoles nommés SAML ou OpenID Connect. Le **provisionnement** traite l'existence des comptes : une norme appelée SCIM crée, modifie et supprime les comptes dans le service.

La fédération sans provisionnement laisse un reste gênant. La personne partie ne peut plus se connecter par l'annuaire, mais son compte existe encore, avec ses jetons et ses clés d'accès personnelles.

## 26.2 L'annuaire hybride

Beaucoup d'organisations ont un Active Directory interne et un annuaire dans le cloud, souvent Microsoft Entra ID. Un serveur de synchronisation copie les comptes de l'un vers l'autre.

Ce serveur est l'une des machines les plus sensibles de l'entreprise, et l'une des moins considérées. Il relie les deux mondes, et un attaquant l'utilise comme un pont. En août 2025, Microsoft a décrit un groupe, Storm-0501, qui partait du réseau interne, passait par ce serveur, trouvait un compte d'administration générale sans authentification multifacteur, puis copiait les données d'Azure avant de détruire les sauvegardes[^c26-storm].

## 26.3 Trois règles pour le pont

- **Ne pas synchroniser les administrateurs.** Les comptes qui dirigent le cloud n'existent *que* dans le cloud. Ainsi, la chute de l'annuaire interne n'entraîne pas celle du reste. Et inversement.
- **Protéger le serveur de synchronisation** comme un contrôleur de domaine : accès réservé, correctifs rapides, surveillance.
- **Garder deux comptes de secours** dans le cloud, indépendants de l'annuaire interne, avec des clés physiques rangées dans deux lieux.

## 26.4 Les accès conditionnels

L'annuaire moderne ne répond pas seulement « bon mot de passe ». Il examine le poste, le lieu, le risque et la sensibilité de l'application, puis autorise, refuse ou demande une preuve de plus. C'est l'un des leviers les plus efficaces du cloud.

Il demande de la méthode. On teste une règle en mode *rapport seulement*, on garde les comptes de secours en dehors, et l'on évite les exceptions sans date. Chaque exception est une porte dont quelqu'un cherchera la poignée.

## 26.5 Suivre une connexion fédérée

Amélie clique sur un outil de gestion de projet. Voici ce que les deux systèmes se disent.

```mermaid
sequenceDiagram
  participant A as Amélie
  participant S as Outil SaaS
  participant E as Annuaire de HELIOMED
  A->>S: Je veux entrer
  S-->>A: Prouvez votre identité auprès de votre annuaire
  A->>E: Connexion, clé physique
  E->>E: Poste géré ? Risque ? Groupe autorisé ?
  E-->>A: Jeton signé, destiné à cet outil, valable peu de temps
  A->>S: Voici le jeton
  S->>S: Signature valide ? Destinataire correct ? Expiré ?
  S-->>A: Bienvenue
```


L'outil n'a jamais vu le mot de passe. Il fait confiance à une *signature*. Celui qui vole la clé de signature de l'annuaire peut donc fabriquer un jeton pour n'importe qui, sans mot de passe ni second facteur. C'est pourquoi les certificats de signature comptent parmi les secrets les plus précieux d'une organisation.

## 26.6 Le cycle de vie d'une personne

Une arrivée, une mutation, un départ : le cloud rend ces trois événements plus visibles.

À l'arrivée, l'appartenance à un groupe donne les outils du métier. À la mutation, elle doit *retirer* les anciens en même temps qu'elle donne les nouveaux, faute de quoi les droits s'accumulent tout au long d'une carrière. Au départ, on désactive le compte, on ferme les sessions en cours, on révoque les jetons d'application, on récupère les clés physiques et l'on transfère les documents.

Le délai se mesure : combien d'heures entre la sortie d'une personne et la fermeture *effective* de tous ses accès ? HELIOMED annonçait un jour. Le premier contrôle a donné quarante-trois jours, à cause de six outils non reliés à l'annuaire.

## 26.7 Les invités

On collabore avec des partenaires, que l'on invite dans son espace. Ces comptes externes vivent souvent très longtemps après le projet. On leur fixe une date de fin, on demande à la personne qui les a invités de confirmer chaque trimestre et l'on restreint ce qu'ils peuvent voir de l'annuaire lui-même. La liste complète des employés, des groupes et des projets est déjà un beau cadeau pour un attaquant.

[^c26-storm]: Microsoft, *Storm-0501's evolving techniques lead to cloud-based ransomware*, 27 août 2025. https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/
