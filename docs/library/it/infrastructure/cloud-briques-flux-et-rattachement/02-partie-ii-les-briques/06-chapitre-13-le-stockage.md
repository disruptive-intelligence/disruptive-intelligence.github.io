---
title: Chapitre 13 — Le stockage
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 13.1 Trois formes

Le stockage **bloc** est un disque virtuel attaché à une machine. Il contient son système et ses données. Il se trouve dans *une seule zone*, ce que l'on oublie souvent.

Le stockage **fichier** est un partage réseau, avec des dossiers et des droits, que plusieurs machines montent en même temps. Il remplace un serveur de fichiers.

Le stockage **objet** est l'invention la plus caractéristique du cloud. On y dépose des fichiers entiers, dans des espaces appelés *buckets* ou conteneurs, et on les récupère par une adresse web. On ne modifie pas un morceau de fichier : on remplace l'objet. En échange, la capacité est presque illimitée, le prix très bas et la durabilité remarquable, car chaque objet est copié plusieurs fois, dans plusieurs zones.

| | Bloc | Fichier | Objet |
|---|---|---|---|
| Ressemble à | Un disque | Un partage réseau | Un entrepôt |
| Accès | Une machine, en général | Plusieurs machines | Par le web, avec une API |
| Usage | Système, base de données | Documents, applications anciennes | Sauvegardes, images, données d'analyse, journaux |
| Prix | Élevé | Élevé | Bas |
| AWS | EBS | EFS, FSx | S3 |
| Azure | Managed Disks | Azure Files | Blob Storage |
| Google | Persistent Disk | Filestore | Cloud Storage |

## 13.2 Les classes et le cycle de vie

Un objet lu chaque jour et une archive consultée une fois en dix ans ne coûtent pas la même chose. Les classes **froides** sont très peu chères à conserver, mais la lecture est payante, parfois lente, et une durée minimale est facturée.

Des règles de **cycle de vie** déplacent les objets automatiquement : trente jours en classe normale, puis en classe froide, puis suppression au bout de cinq ans. Sans elles, un stockage grossit indéfiniment, puisque rien ne force à le vider.

## 13.3 La fuite la plus célèbre du monde

Pendant dix ans, l'actualité a été remplie d'espaces de stockage ouverts à tous : listes de clients, passeports, sauvegardes complètes. La cause était presque toujours la même : un réglage changé « juste pour partager un fichier ».

Les fournisseurs ont fini par bloquer l'accès public par défaut. Le risque subsiste sous d'autres formes : un vieux stockage créé avant ce changement, une politique trop large, ou un **lien signé**. Ce dernier est une adresse temporaire qui donne accès à un objet sans compte. C'est utile, à condition que « temporaire » ne veuille pas dire dix ans.

## 13.4 Versions et verrouillage

Deux options transforment un stockage d'objets en protection sérieuse. La **conservation des versions** garde les anciennes copies quand un objet est remplacé ou supprimé. Le **verrouillage**, ou immuabilité, interdit toute suppression avant une date, même à un administrateur.

La première aide contre les erreurs, la seconde contre les attaquants. En janvier 2025, un groupe nommé Codefinger a chiffré des espaces S3 en utilisant une fonction normale d'AWS, avec une clé qu'il était seul à connaître[^c13-codefinger]. Il n'a exploité aucune faille : il possédait simplement des clés d'accès volées, avec le droit de lire et d'écrire.

## 13.5 Comprendre la durabilité et la disponibilité

Deux mots voisins cachent deux promesses différentes. La **durabilité** répond à la question « retrouverai-je mon fichier ? ». Les stockages d'objets annoncent onze neuf, soit 99,999999999 % par an. Avec dix millions d'objets, cela correspond en théorie à la perte d'un objet tous les dix mille ans.

La **disponibilité** répond à « puis-je le lire *maintenant* ? ». Elle est bien plus modeste, entre 99,9 % et 99,99 % selon les classes. Votre fichier peut donc être parfaitement conservé et inaccessible pendant une heure. Les deux chiffres s'emploient souvent l'un pour l'autre dans les présentations commerciales.

## 13.6 Partager sans ouvrir

Un partenaire doit recevoir chaque nuit un fichier. Quatre solutions existent, de la pire à la meilleure.

La pire rend l'espace public avec une adresse « impossible à deviner ». Les adresses se devinent, se copient et finissent dans un historique. La deuxième donne une clé d'accès permanente au partenaire, qui la rangera où il voudra. La troisième produit un lien signé, court, pour un seul objet. La meilleure autorise l'*identité* du partenaire, dans son propre compte, à lire un seul dossier. Aucun secret ne circule, et l'accès se retire en une ligne.

## 13.7 Les instantanés

Un **instantané** photographie un disque à un moment donné. Il est rapide, peu coûteux et très utile avant une opération risquée. Il comporte deux pièges. Il contient *tout* ce que contenait le disque, y compris les mots de passe et les données supprimées depuis. Et il peut être partagé avec un autre compte en une commande, ce qui en fait une façon discrète de voler une base entière.

On chiffre donc les instantanés avec une clé que l'on contrôle, on surveille leur partage et on les supprime à échéance.

> **À retenir.** « Durable à onze neuf » veut dire que le fournisseur ne perdra pas l'objet. Cela ne protège ni de votre erreur, ni de celui qui a volé votre clé.

[^c13-codefinger]: The Register, *Ransomware crew abuses AWS native encryption*, janvier 2025. https://www.theregister.com/2025/01/13/ransomware_crew_abuses_compromised_aws/
