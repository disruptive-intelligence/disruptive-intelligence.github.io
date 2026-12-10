---
title: Chapitre 21 — Les magasins de certificats (Certificate Stores)
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie V — Les certificats dans Windows et active directory
  - index.md
---

Windows range les certificats dans des espaces logiques appelés **magasins**. Il en existe deux grandes familles :

- **Current User** (utilisateur actuel) : propre à chaque utilisateur, stocké dans son profil ;
- **Local Computer** (ordinateur local) : commun à tout le poste, utilisé par le système et les services.

Chacune contient les mêmes dossiers :

| Magasin | Nom technique | Contenu |
|---|---|---|
| Personnel | `My` | Certificats **avec leur clé privée** : ceux de l'utilisateur ou de l'ordinateur |
| Autorités de certification racines de confiance | `Root` | Les ancres de confiance |
| Autorités intermédiaires | `CA` | Les autorités intermédiaires, mises en cache |
| Éditeurs approuvés | `TrustedPublisher` | Éditeurs dont le code signé est accepté (PowerShell `AllSigned`, ClickOnce) |
| Certificats non autorisés | `Disallowed` | Certificats explicitement refusés, même avec une chaîne valide |
| Personnes autorisées | `TrustedPeople` | Certificats de personnes approuvés explicitement |
| Autorités racines tierces | `AuthRoot` | Racines publiques gérées par Microsoft (mise à jour automatique) |
| Enterprise NTAuth | `NTAuth` | AC autorisées à délivrer des certificats d'ouverture de session dans le domaine (copie locale) |

Windows dispose également de magasins propres à certains services (un service Windows peut avoir son magasin personnel).

**D'où viennent les racines ?** Les racines publiques sont mises à jour automatiquement par Windows Update (programme de racines de Microsoft). Les racines de la PKI interne sont déployées par **GPO** (*Stratégies de clé publique*) ou publiées dans Active Directory, où chaque poste du domaine les récupère automatiquement. Ajouter une racine dans le magasin *Root* d'un poste, c'est lui faire confiance pour **tout** ce qu'elle signera : c'est aussi ce que fait un logiciel d'inspection TLS (proxy, antivirus), et ce que tente parfois un logiciel malveillant pour intercepter le trafic.

!!! note "Le magasin ne contient pas toujours la clé"
    Le magasin Windows contient le certificat public et une **référence** vers la clé privée. La clé elle-même peut être
    dans un fichier protégé par DPAPI, dans le TPM ou sur un token USB. C'est pour cela qu'un certificat peut apparaître
    dans `certmgr.msc` alors que sa clé est inutilisable (token débranché, TPM effacé).
