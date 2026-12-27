---
title: Chapitre 25 — Transfert de fichiers
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

éviter les liens publics permanents

*Un lien « toute personne ayant le lien » n'est pas un partage privé. C'est une porte dont la clé se copie à l'infini.*

## 25.1 Les pièges du transfert facile

- WeTransfer, lien Google Drive ouvert, OneDrive sans expiration, lien Dropbox collé dans un email : les outils les plus pratiques sont aussi les moins maîtrisés.
- Un lien **fuit** : transféré, archivé dans une boîte piratée, collé au mauvais endroit, parfois indexé. Le contenu reste alors accessible à quiconque possède l'adresse.

| Besoin | Mauvais réflexe | Meilleur réflexe |
|--------|-----------------|------------------|
| Envoyer un gros fichier banal à un proche | Lien public sans expiration | Lien temporaire (7-15 jours), mot de passe si possible |
| Envoyer CNI / RIB / document sensible | Pièce jointe email non chiffrée, lien public | Lien nominatif (le destinataire s'authentifie), mot de passe transmis par un autre canal, durée limitée |
| Envoyer un fichier professionnel | Drive perso, WeTransfer perso | Outil de partage de l'entreprise (avec DLP, audit, contrôle d'accès) |
| Agent public, fichier volumineux | Outil externe non validé | **France Transfert** (outil de La Suite numérique) |

**France Transfert** (agents de l'État)

- Envoi de fichiers volumineux (jusqu'à 20 Go), y compris vers l'extérieur, avec mot de passe et durée de conservation.
- C'est un **canal de transport**, pas une protection du contenu : un fichier sensible se **chiffre d'abord** (par exemple avec Zed!), puis se transporte.

## 25.2 Les bons réflexes du partage

- **Lien nominatif** : le destinataire s'authentifie.
- **Expiration courte** : 7 jours par défaut.
- **Mot de passe** envoyé par un **autre canal** que le lien.
- **Révocation** : savoir où désactiver un lien.
- **Ménage** : revoir les partages actifs deux fois par an.

## 25.3 Chiffrer avant d'envoyer

Zed!, conteneurs chiffrés et alternatives

*Le canal transporte. Le conteneur protège.*

Le fichier est chiffré dans un conteneur **avant** l'envoi. Le canal (email, clé USB, cloud) ne voit jamais le contenu en clair.

**Zed!** (PRIM'X, éditeur français)

- On glisse des fichiers dans un conteneur `.zed`, on choisit les destinataires (certificat ou mot de passe), on envoie par le canal de son choix.
- La version Q.2023 est certifiée Critères communs EAL3+ (jusqu'en août 2027) et qualifiée par l'ANSSI au niveau standard.[^q25-cat]
- C'est une **valise de transport**, pas un coffre d'archivage à valeur probante.

**Le couple Zed! + France Transfert** : l'un protège le contenu, l'autre le transporte. Si l'un fuit, l'autre tient.

| Besoin | Solution |
|--------|----------|
| Envoyer un fichier sensible à un destinataire identifié, contexte pro/institutionnel | **Zed!** (conteneur chiffré) — éventuellement transporté via France Transfert, email, ou clé USB |
| Coffre chiffré synchronisé dans un cloud personnel (iCloud, Google Drive…) | **Cryptomator** (open source, gratuit) |
| Conteneur ou volume chiffré local plus avancé | **VeraCrypt** (open source, plus technique) |
| Protection ponctuelle simple d'un fichier | Archive **7z ou ZIP avec mot de passe AES-256** (7-Zip, gratuit) |

**Trois précautions** :

- **La clé ne voyage jamais avec le coffre** : conteneur par email, mot de passe par téléphone ou en personne.
- **ZIP chiffré** : choisir AES-256 dans 7-Zip et non l'ancien chiffrement ZIP, qui se casse. L'Explorateur de Windows ne sait pas toujours l'ouvrir : prévenir le destinataire. Les **noms de fichiers** restent visibles dans un ZIP ; le format 7z permet de les masquer.
- **Le fichier déchiffré** traîne ensuite dans les Téléchargements du destinataire : lui demander de le supprimer.

[^q25-cat]: ANSSI, [Catalogue des produits et services certifiés, qualifiés et agréés](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf), édition de décembre 2026.

---

<a id="chapitre-26"></a>
