---
title: Chapitre 9 — Les certificats d'équipement
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie II — Les types de certificats
  - index.md
---

postes, contrôleurs de domaine, réseau, objets

Le certificat machine présenté au chapitre 6 n'est qu'un cas parmi d'autres. Tout équipement qui doit **prouver son identité** sans intervention humaine peut recevoir un certificat : poste, serveur, commutateur, borne Wi-Fi, imprimante, caméra, automate.

## Panorama des certificats d'équipement

| Certificat | Titulaire | Usage principal (EKU) | Délivrance habituelle |
|---|---|---|---|
| Poste de travail (*Workstation Authentication*) | PC joint au domaine | Client Authentication | Auto-enrollment par GPO, clé dans le TPM |
| Appareil géré par MDM | PC ou mobile inscrit dans Intune | Client Authentication | Profil SCEP ou PKCS |
| Contrôleur de domaine (*Kerberos Authentication*) | Contrôleur de domaine | Server et Client Authentication, KDC Authentication, Smart Card Logon | Auto-enrollment |
| Serveur web, applicatif, LDAPS | Serveur | Server Authentication | Demande manuelle (CSR), ACME |
| Serveur RADIUS / NPS | Serveur d'authentification réseau | Server Authentication | Demande manuelle ou auto-enrollment |
| Passerelle VPN | Concentrateur VPN | Server Authentication, IKE intermédiaire (IPsec) | Demande manuelle |
| Routeur, pare-feu, commutateur | Équipement réseau | Client et Server Authentication, IPsec | SCEP, EST, demande manuelle |
| Imprimante, multifonction | Périphérique | Server Authentication (interface d'administration), Client Authentication (802.1X) | Demande manuelle, souvent oubliée |
| Console d'administration matérielle (iLO, iDRAC), hyperviseur | Carte de gestion, hôte | Server Authentication | Remplace le certificat autosigné d'usine |
| Objet connecté, automate industriel | Capteur, caméra, automate | Client Authentication | Certificat d'usine puis certificat de l'entreprise (EST) |
| Téléphone IP, smartphone | Terminal | Client Authentication | Chapitre 12 |

## Le certificat du contrôleur de domaine

Il conditionne plusieurs fonctions critiques de l'annuaire :

| Fonction | Pourquoi le certificat est nécessaire |
|---|---|
| Ouverture de session par carte à puce et Windows Hello | Le poste vérifie le certificat du contrôleur avant d'accepter la réponse Kerberos (PKINIT) |
| LDAPS (port 636) | Le contrôleur présente un certificat serveur |
| Réplication entre sites par messagerie (SMTP) | Cas ancien et rare. La réplication normale passe par RPC et s'authentifie avec Kerberos, sans certificat |

Le modèle moderne s'appelle *Kerberos Authentication* ; il porte l'EKU **KDC Authentication** et le nom DNS du domaine dans le SAN. Un contrôleur dont le certificat a expiré provoque des échecs d'ouverture de session par carte sur tout le site.

## Le serveur RADIUS et le Wi-Fi d'entreprise

Avec PEAP ou EAP-TLS, c'est le **serveur RADIUS** qui présente un certificat au poste avant toute authentification. Le poste doit :

- faire confiance à l'AC émettrice (racine déployée par GPO ou MDM) ;
- vérifier le **nom** du serveur RADIUS, configuré dans le profil Wi-Fi.

Sans cette vérification, un attaquant qui monte une borne au même nom (*evil twin*) peut présenter son propre certificat et capturer les échanges d'authentification des postes.

**Le vrai sujet est la méthode d'authentification choisie :**

| Méthode | Ce que le poste prouve | Faiblesse |
|---|---|---|
| PEAP-MSCHAPv2 | La connaissance du mot de passe | Un faux point d'accès récupère un échange dérivé du mot de passe, à casser hors ligne |
| **EAP-TLS** | La possession d'une clé privée | Rien à casser : c'est la méthode à viser |

Sur les postes récents, le choix est déjà fait : **Credential Guard**, actif par défaut depuis Windows 11 22H2 et Windows Server 2025, empêche l'ouverture de session unique avec MSCHAPv2. L'utilisateur doit ressaisir son mot de passe, ou le Wi-Fi ne se connecte plus. Microsoft recommande de passer à PEAP-TLS ou EAP-TLS.[^credguard]

## L'identité d'usine et l'identité de l'entreprise (IDevID, LDevID)

Beaucoup d'équipements sortent d'usine avec un certificat déjà installé, comme le certificat d'endossement d'un TPM (chapitre 16). La norme IEEE 802.1AR formalise cette logique :

| Identité | Délivrée par | Prouve | Durée |
|---|---|---|---|
| **IDevID** (*Initial Device Identity*) | Le fabricant, en usine | « Je suis un équipement authentique de tel modèle, numéro de série X » | Toute la vie de l'équipement |
| **LDevID** (*Locally significant Device Identity*) | La PKI de l'entreprise, à l'installation | « Je suis un équipement enrôlé dans **notre** réseau » | Renouvelée régulièrement |

L'IDevID sert à **enrôler** l'équipement en confiance (protocoles EST, BRSKI) ; l'entreprise lui délivre ensuite son propre certificat. Les téléphones IP suivent exactement ce schéma (chapitre 12).

## Ce qui distingue un certificat d'équipement en pratique

| Aspect | Ce qu'il faut savoir |
|---|---|
| Nommage | CN et SAN = le nom DNS complet de l'équipement (`PC-0042.entreprise.local`) |
| Lien avec AD | Compte ordinateur `PC-0042$`, extension SID pour le mapping fort |
| Accès à la clé privée | Réservé au système (SYSTEM) ; un service applicatif doit recevoir explicitement le droit de lire la clé |
| Réinstallation | Nouvelle clé, nouveau certificat ; l'ancien doit être révoqué s'il pouvait avoir été copié |
| Mise au rebut | Révocation (motif *Cessation of Operation*), effacement du TPM |
| Renommage | Nouveau certificat : l'ancien nom n'est plus valable |
| Clonage de machine virtuelle | Deux machines avec la même clé et le même certificat : il faut généraliser l'image et réenrôler |

## Certificat d'appareil et conformité

Le certificat machine prouve qu'un équipement a été **enrôlé** par l'entreprise. Il ne prouve pas que l'équipement est **sain** : à jour, sans logiciel malveillant, avec un antivirus actif. Les architectures [Zero Trust](../../../notions/zero-trust.md) combinent donc :

- le certificat d'appareil (« ce poste est à nous ») ;
- l'état de conformité remonté par le MDM ou l'EDR (« ce poste est en bon état ») ;
- l'identité de l'utilisateur (« cette personne est autorisée »).

Un contrôle d'accès réseau (NAC) peut ainsi placer un poste au certificat valide, mais non conforme, dans un réseau de quarantaine.

[^credguard]: Microsoft Learn, [Credential Guard : points d'attention et problèmes connus](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/considerations-known-issues).
