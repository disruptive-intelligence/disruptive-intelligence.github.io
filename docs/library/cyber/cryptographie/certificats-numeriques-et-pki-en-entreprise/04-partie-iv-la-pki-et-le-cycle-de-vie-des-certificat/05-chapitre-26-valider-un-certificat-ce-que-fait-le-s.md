---
title: 'Chapitre 26 — Valider un certificat : ce que fait le système'
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie IV — La PKI et le cycle de vie des certificats
  - index.md
---

Quand un navigateur, un VPN ou un contrôleur de domaine reçoit un certificat, il ne se contente pas de regarder la date. Il déroule une série de contrôles (définis par la RFC 5280). Un seul échec suffit à rejeter le certificat.

| Contrôle | Ce qui est vérifié | Erreur typique si ça échoue |
|---|---|---|
| 1. Chemin | Une suite de certificats mène à une racine présente dans le magasin ; les intermédiaires manquants sont téléchargés via l'AIA | *Untrusted Root*, *Incomplete Chain* |
| 2. Signatures | Chaque certificat est bien signé par la clé de son émetteur | Certificat falsifié ou corrompu |
| 3. Dates | Chaque certificat de la chaîne (pas seulement le final) est dans sa période de validité, **selon l'horloge du poste** | *Expired*, *Not yet valid* |
| 4. Contraintes | Seuls des certificats d'AC (`CA:TRUE`) signent d'autres certificats ; la profondeur et les noms autorisés sont respectés | Chaîne invalide |
| 5. Révocation | Aucun certificat de la chaîne n'est révoqué, et le statut a pu être obtenu | *Revoked*, *Revocation Offline* |
| 6. Usages | KU et EKU autorisent l'usage demandé (EKU dans toute la chaîne pour certains logiciels) | *Wrong EKU*, usage non valide |
| 7. Nom | Le SAN correspond au nom du serveur contacté | *Name Mismatch* |
| 8. Application | Règles propres : correspondance au compte AD, liste d'autorités acceptées par le VPN, épinglage | *Mapping Failure* |

Deux pièges fréquents :

- **L'horloge** : un poste dont la date est fausse (pile du BIOS morte, machine virtuelle restaurée) rejette des certificats parfaitement valides. La synchronisation de l'heure fait partie du bon fonctionnement de la PKI, comme de Kerberos.
- **La révocation injoignable** : si le poste ne peut pas télécharger la CRL (pare-feu, proxy, serveur de CRL en panne), certaines applications refusent le certificat par sécurité (*fail closed*) ; d'autres l'acceptent quand même (*fail open*). Les navigateurs ne bloquent pas quand l'information manque sur un site public : ils s'appuient sur des listes qu'ils reçoivent à l'avance (chapitre 29). Un contrôleur de domaine refuse une ouverture de session par carte à puce si la révocation est invérifiable.
