---
title: Chapitre 12 — Les certificats des téléphones
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

L'expression « certificat du téléphone » recouvre quatre réalités très différentes :

| Cas | Ce que protège le certificat | Qui le délivre |
|---|---|---|
| Smartphone géré par l'entreprise | L'accès au Wi-Fi, au VPN, à la messagerie, aux applications | La PKI de l'entreprise, via le MDM |
| Certificat dérivé | L'identité de l'agent, reprise de sa carte à puce sur le téléphone | La PKI de l'entreprise, après authentification par la carte |
| Téléphone sécurisé (chiffrant) | Les communications voix, SMS et données, chiffrées de bout en bout | L'IGC propre à la solution de sécurisation |
| Téléphone IP de bureau | L'accès au réseau et le chiffrement des appels | L'usine, puis le serveur de téléphonie de l'entreprise |

## Le smartphone géré (MDM)

Un téléphone inscrit dans un outil de gestion des terminaux (Intune, Workspace ONE…) reçoit des **profils** qui contiennent des certificats :

| Profil | Usage du certificat |
|---|---|
| Wi-Fi d'entreprise | Authentification EAP-TLS à la borne |
| VPN | Authentification au concentrateur |
| Messagerie | Authentification au serveur de messagerie, S/MIME pour signer et chiffrer les mails |
| Applications | Authentification aux applications internes (mTLS) |
| Racines de confiance | Installation de l'AC racine et des intermédiaires de l'entreprise |

Deux modes de délivrance coexistent (chapitre 27) :

| Mode | Où est générée la clé | Quand l'utiliser |
|---|---|---|
| **SCEP** | Sur le téléphone, qui ne la livre jamais | Authentification (Wi-Fi, VPN, applications) : le cas recommandé |
| **PKCS** | Par le connecteur du MDM, puis envoyée au téléphone | Quand la même clé doit se retrouver sur plusieurs appareils |
| **PKCS importé** | Clé de chiffrement séquestrée, réinjectée par le MDM | S/MIME : pour lire sur le téléphone les anciens mails chiffrés |

Selon le modèle de téléphone et le mode de génération, la clé est protégée par l'environnement d'exécution sécurisé du processeur ou par une puce dédiée (*StrongBox* sous Android, *Secure Enclave* sur iPhone). Le retrait du téléphone de la flotte doit déclencher la suppression des profils **et** la révocation des certificats.

## Le certificat dérivé

Une carte agent ne se lit pas facilement depuis un smartphone. Le **certificat dérivé** (*derived credential*, défini par le NIST dans le document SP 800-157) résout le problème :

1. L'agent s'authentifie avec sa **carte** auprès d'un service d'enrôlement.
2. Le téléphone génère une **nouvelle** paire de clés dans sa puce de sécurité.
3. La PKI délivre un certificat au nom de l'agent pour cette nouvelle clé.

La clé de la carte n'est jamais copiée sur le téléphone : il s'agit d'un second certificat, au même nom, dont la délivrance s'appuie sur le premier. Intune sait gérer ce type de certificat avec des fournisseurs spécialisés.

## Le téléphone sécurisé : l'exemple de Cryptosmart

Pour les échanges sensibles, des administrations équipent leurs agents de téléphones **durcis**, dont toutes les communications sont chiffrées. La solution française la plus connue est **Cryptosmart Mobile**, de la société Ercom (groupe Thales).

| Aspect | Description |
|---|---|
| Terminaux | Smartphones Samsung, renforcés par leur environnement de sécurité Knox |
| Services protégés | Voix, SMS et données, via un tunnel VPN vers une passerelle de l'organisation |
| Élément sécurisé | Une carte à puce amovible, au format microSD ou SIM selon les versions, qui contient les clés et les certificats |
| Activation | PIN saisi par l'utilisateur, comme pour une carte agent |
| IGC | Les certificats sont délivrés et révoqués par l'infrastructure d'administration de la solution, gérée par l'organisation |
| Agrément | Agrément ANSSI pour les informations **Diffusion Restreinte** annoncé en 2015 (vérifier sa validité dans le catalogue de l'ANSSI avant tout achat) ; Ercom indique des équipements au ministère des Armées et à la présidence de la République |
| Équivalent poste de travail | Cryptosmart PC, sur le même principe |

La logique est exactement celle de la carte à puce (chapitre 17) : la clé ne quitte pas la puce, le PIN autorise son usage, et un téléphone perdu se neutralise par **révocation** de son certificat dans la console d'administration. Ces certificats appartiennent à la solution de chiffrement : ils sont distincts des certificats de la carte agent.

## Le téléphone IP de bureau

Les téléphones posés sur les bureaux suivent le schéma usine / entreprise des équipements réseau (chapitre 9). Chez Cisco, par exemple :

| Certificat | Délivré par | Usage |
|---|---|---|
| **MIC** (*Manufacturing Installed Certificate*) | Le fabricant, en usine | Prouver que le téléphone est authentique ; amorcer l'enrôlement |
| **LSC** (*Locally Significant Certificate*) | Le serveur de téléphonie de l'entreprise | Authentification 802.1X, signalisation SIP chiffrée en TLS, voix chiffrée (SRTP) |

Sans certificat local, un téléphone IP reste un équipement que n'importe qui peut débrancher et remplacer par un PC pour entrer dans le réseau de la téléphonie.

## Synthèse

| | Smartphone géré | Certificat dérivé | Téléphone sécurisé | Téléphone IP |
|---|---|---|---|---|
| Titulaire | Appareil ou utilisateur | Utilisateur | Utilisateur et terminal | Appareil |
| Support de la clé | Puce de sécurité du téléphone | Puce de sécurité du téléphone | Carte à puce amovible | Puce du téléphone |
| Émetteur | PKI d'entreprise via MDM | PKI d'entreprise | IGC de la solution | Fabricant puis serveur de téléphonie |
| Perte du téléphone | Retrait MDM, révocation | Révocation | Révocation dans la console | Révocation du LSC |
