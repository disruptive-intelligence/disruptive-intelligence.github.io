---
title: Chapitre 23 — Les rôles et responsabilités dans une IGC
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Une IGC n'est pas un serveur : c'est une **organisation**. Les politiques de certification (en France, sur le modèle des PC Types du RGS et des normes ETSI) la découpent en fonctions, confiées à des entités et à des personnes clairement désignées.

## Les fonctions d'une IGC

| Fonction | Ce qu'elle fait |
|---|---|
| **Enregistrement** (AE) | Vérifie l'identité et les attributs du futur porteur, constitue le dossier, transmet la demande |
| **Génération des certificats** | Construit le certificat à partir de la demande validée et le signe avec la clé de l'AC |
| **Génération des éléments secrets du porteur** | Quand l'AC s'en charge : génère la bi-clé, les codes d'activation et de déblocage, prépare le support |
| **Remise au porteur** | Remet le certificat et, le cas échéant, le support, la clé et les codes |
| **Publication** | Met à disposition les PC, les CGU, les certificats d'AC |
| **Gestion des révocations** | Reçoit, authentifie et traite les demandes de révocation |
| **Information sur l'état des certificats** | Publie les CRL et fait fonctionner le répondeur OCSP |
| **Gestion des recouvrements** | Reçoit et valide les demandes de récupération d'une clé de confidentialité |
| **Séquestre et recouvrement** | Conserve les clés de confidentialité et les restitue sur demande validée |

Une même entité peut assurer plusieurs fonctions, et une fonction peut être sous-traitée. Le découpage sert à attribuer clairement les **responsabilités** et à les auditer.

## Les acteurs

| Acteur | Responsabilité |
|---|---|
| **Comité de surveillance** ou **autorité de politique** | Organe de décision : approuve la PC et la DPC, veille à leur application |
| **Autorité de certification (AC)** | Responsable, vis-à-vis des porteurs et des utilisateurs, de tous les certificats émis sous son nom ; c'est elle qui figure dans le champ *Issuer* |
| **Prestataire de services de certification électronique (PSCE)** | L'organisme juridiquement responsable de l'offre de certification ; il peut opérer plusieurs AC |
| **Opérateur technique** ou **opérateur de service de certification (OSC)** | Prestataire qui héberge et exploite la plateforme (serveurs, HSM, CMS) pour le compte de l'AC |
| **Autorité d'enregistrement (AE)** | Vérifie l'identité des porteurs, constitue et archive les dossiers |
| **Autorité d'enregistrement déléguée (AED)** | Assure une partie du rôle de l'AE, par délégation, sur un périmètre (une direction, un site) |
| **Mandataire de certification (MC)** | Personne désignée par une entité cliente pour vérifier l'identité de ses porteurs et porter leurs demandes |
| **Autorité de séquestre déléguée** | Assure, par délégation de l'AC, le séquestre et le recouvrement pour un périmètre |
| **Porteur** | Détient la clé privée ; respecte les CGU, protège son support et son PIN, signale toute compromission |
| **Responsable du certificat** | Pour un serveur ou un cachet : personne nommément désignée qui répond de l'usage du certificat et de sa clé |
| **Utilisateur de certificat** | Se fie au certificat : il doit vérifier sa validité, sa chaîne et sa révocation avant de l'accepter |
| **Personne autorisée** | Peut agir pour le porteur dans certains cas, typiquement demander une révocation : supérieur hiérarchique, service RH |
| **Évaluateur** | Vérifie la conformité : organisme de qualification RGS, organisme d'évaluation de la conformité eIDAS, sous le contrôle de l'ANSSI |

Le chapitre suivant détaille les nuances entre AE, AED et mandataire, souvent confondues.

## Les rôles de confiance

À l'intérieur de chaque composante de l'IGC, les politiques de type RGS imposent au moins **cinq rôles de confiance** :

| Rôle | Responsabilité |
|---|---|
| **Responsable de sécurité** | Met en œuvre et contrôle la politique de sécurité de la composante ; gère les accès physiques ; peut consulter les archives et les journaux |
| **Responsable d'application** | Met en œuvre la PC et la DPC au niveau de l'application dont il a la charge |
| **Ingénieur système** | Installe, configure et maintient les équipements et le réseau |
| **Opérateur** | Exploite l'application au quotidien (enregistrement, révocation, personnalisation) |
| **Contrôleur** | Analyse régulièrement les archives et les journaux pour détecter incidents et anomalies |

S'y ajoutent les **porteurs de parts de secret**, qui détiennent chacun un fragment du secret d'activation de la clé de l'AC.

Les règles qui encadrent ces rôles :

- chaque attribution de rôle est **notifiée par écrit** à la personne ;
- certains cumuls sont **interdits** : un opérateur ne peut pas être son propre contrôleur, un ingénieur système ne doit pas pouvoir valider des demandes ;
- les opérations les plus sensibles exigent **plusieurs personnes** (génération ou activation de la clé de l'AC) ;
- le personnel est **vérifié** avant habilitation et **formé** à chaque évolution des outils ;
- un rôle retiré entraîne la révocation des accès et du certificat opérateur.

## Qui fait quoi dans les opérations courantes

| Opération | Porteur | Mandataire | AE / AED | AC et opérateur technique | Comité |
|---|---|---|---|---|---|
| Demande de certificat | Initie | Initie (externes) | Initie (agents connus) | | |
| Vérification de l'identité | Présente sa pièce | Vérifie (son entité) | Vérifie, face-à-face | | |
| Validation de la demande | | Signe le dossier | Valide | | |
| Génération de la clé | | | Déclenche | Génère (confidentialité) | |
| Signature du certificat | | | | Signe | |
| Remise | Accepte, choisit son PIN | | Remet en face-à-face | | |
| Révocation | Demande | Demande | Demande, traite | Publie (CRL, OCSP) | |
| Recouvrement | Demande | | Valide | Restitue la clé | |
| Évolution de la PC | | | | Propose | Approuve |

## Les documents qui encadrent l'IGC

| Document | Public ? | Contenu |
|---|---|---|
| Politique de certification (PC) | Oui | Règles de la famille de certificats, engagements de l'AC |
| Déclaration des pratiques de certification (DPC) | En partie | Mise en œuvre concrète, procédures |
| Conditions générales d'utilisation (CGU) | Oui | Obligations du porteur, acceptées à la remise |
| Déclaration d'information (PDS) | Oui | Résumé normalisé des conditions de l'AC (eIDAS) |
| Procédures de l'AE et du mandataire | Non | Contrôles à effectuer, pas à pas |
| Mandat du mandataire de certification | Non | Désignation signée par le représentant légal de l'entité |
| Convention de délégation (AED) | Non | Ce que l'AE délègue et à quelles conditions |
| Procès-verbal de cérémonie des clés | Non | Preuve du déroulement de la génération des clés d'AC |
| Analyse de risques | Non | Fondement des mesures de sécurité de la DPC |
