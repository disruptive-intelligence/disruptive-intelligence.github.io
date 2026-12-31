---
title: Chapitre 16 — Partage de fichiers et transfert de données
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie III — Données, stockage, messagerie et transferts
  - index.md
---

Les protocoles de transfert : **FTP** (port 21, en clair → obsolète, ne jamais utiliser), **FTPS** (FTP + TLS — acceptable), **SFTP** (port 22, via SSH — recommandé, ce n'est PAS du FTP, c'est un sous-système SSH), **SCP** (copie simple via SSH), **rsync** (synchronisation incrémentale via SSH).

**SMB/CIFS** (Server Message Block — port 445, protocole de partage Windows) : SMBv1 est responsable de la propagation de WannaCry et NotPetya via EternalBlue (MS17-010) → **désactiver immédiatement** (Get-SmbServerConfiguration | Select EnableSMB1Protocol). SMBv2 est le minimum acceptable. SMBv3 ajoute le chiffrement et la signature — recommandé.

**NFS** (Network File System — port 2049, partage Unix) : les risques sont les exports trop larges (exporter vers * au lieu d'une IP/sous-réseau spécifique) et no_root_squash (un utilisateur root sur le client est root sur le partage → écriture de fichiers arbitraires, escalade de privilèges).

Le stockage cloud (S3, Azure Blob, GCS — accès via API REST, risque de buckets publics — des milliers de fuites documentées). Le transfert moderne (WebDAV — extension HTTP pour l'édition collaborative, MFT — Managed File Transfer — transfert sécurisé avec traçabilité).

## Les partages grossissent, les droits aussi

Un partage de fichiers commence bien rangé. Puis une personne change de service et garde ses anciens accès, un dossier est ouvert à « tout le monde » pour une urgence, un groupe est placé dans un autre groupe. Cinq ans plus tard, personne ne sait dire qui peut lire le dossier des ressources humaines, et la bonne réponse est « mille deux cents personnes ».

Un rançongiciel profite directement de cette situation, car il chiffre tout ce que le compte piégé peut modifier. Réduire les droits d'écriture limite donc les dégâts autant qu'un outil de protection. On commence par les dossiers les plus sensibles, on demande à leur responsable métier qui doit vraiment y accéder, et l'on donne les droits à des groupes, jamais à des personnes. Une revue annuelle suffit ensuite, si quelqu'un en est chargé.

## Transférer un fichier, c'est aussi le recevoir

On chiffre le transport et l'on pense avoir terminé. Il reste à savoir si le fichier est arrivé entier, s'il n'a pas été déposé deux fois, qui peut le lire sur le serveur et quand il sera effacé. Les plateformes d'échange se transforment en archives oubliées, où dorment des années d'exports.

Les logiciels de transfert spécialisés méritent une attention particulière. Ils sont exposés sur Internet et remplis de fichiers sensibles. En 2023, le groupe Cl0p a exploité une faille de MOVEit Transfer et volé les données de milliers d'organisations sans chiffrer un seul poste. La leçon reste valable pour n'importe quel produit : un fichier effacé dès sa réception ne peut plus être volé. La durée de conservation est donc une vraie mesure de sécurité.

## Un cloisonnement pour les vieux protocoles

Trois transporteurs de CargoPlex ne savent parler que FTP. Refuser net arrêterait des livraisons ; accepter sans rien changer laisserait passer des mots de passe en clair. Lucas installe un petit serveur dédié à cet échange, isolé du reste, avec un compte par transporteur, limité à un dossier et à l'adresse IP connue. Un programme interne vient y chercher les fichiers, les contrôle et les efface. La faiblesse existe encore, mais elle ne mène plus nulle part, et une date de fin est fixée avec chaque partenaire.

---
