---
title: Les bases pour comprendre la couche Vérifier
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie X — Vérifier (couche H)
  - index.md
---

> Cette page explique les notions que les trois chapitres suivants utilisent sans cesse. Si vous travaillez dans la sécurité informatique, vous pouvez la parcourir rapidement. Sinon, prenez-la dans l'ordre : chaque notion s'appuie sur la précédente.

## Une donnée, un bit, un octet

Un ordinateur ne manipule que des suites de 0 et de 1. Un **bit** est l'un de ces chiffres. Un **octet** en contient huit et peut prendre 256 valeurs. Une lettre occupe un octet dans les codages les plus simples, une photo de téléphone quelques millions. Une « clé de 256 bits » est donc une suite de 256 zéros et uns tirés au hasard. Le nombre de clés possibles s'écrit avec 78 chiffres : les essayer toutes est hors de portée de n'importe quelle machine concevable.

## L'empreinte : résumer un fichier en une ligne

Une **fonction de hachage** transforme n'importe quel fichier, d'une phrase à un film entier, en une suite courte de longueur fixe, appelée **empreinte**. SHA-256 est la plus connue ; elle produit 256 bits.

Trois propriétés la rendent utile. Le même fichier donne toujours la même empreinte. Changer une seule virgule change toute l'empreinte. Et personne ne sait fabriquer deux fichiers différents qui auraient la même. Comparer deux empreintes revient donc à comparer deux fichiers sans les transporter. C'est ainsi qu'une machine vérifie qu'un programme n'a pas été modifié.

Une empreinte n'est pas un chiffrement. On ne peut pas remonter de l'empreinte au fichier, de même qu'une empreinte digitale ne permet pas de reconstituer la personne.

## Chiffrer avec une clé partagée

**Chiffrer** consiste à rendre un message illisible pour quiconque ne possède pas la clé. Dans le chiffrement **symétrique**, la même clé ferme et ouvre. AES est la méthode la plus répandue. Elle est très rapide et solide.

Son problème est ailleurs : il faut que les deux personnes possèdent déjà la même clé. Comment la transmettre à un inconnu, à travers un réseau que l'on suppose écouté ?

## Chiffrer avec deux clés

Le chiffrement **asymétrique**, ou à **clé publique**, répond à cette question. Chacun possède deux clés liées par un calcul. La **clé publique** se distribue à tout le monde, comme un cadenas ouvert que l'on enverrait par la poste. N'importe qui peut fermer une boîte avec ce cadenas. Seule la **clé privée**, gardée chez soi, l'ouvre.

La sécurité vient d'une opération facile dans un sens et très difficile dans l'autre. Multiplier deux grands nombres premiers prend un instant ; retrouver ces deux nombres à partir du résultat demande un temps démesuré quand ils sont assez grands. C'est le principe de **RSA**. Les **courbes elliptiques** reposent sur un autre problème du même genre, avec des clés plus courtes.

Ces calculs sont lents. En pratique, on les utilise au début de la conversation, pour se mettre d'accord sur une clé symétrique, puis on passe à AES. C'est ce que fait votre navigateur à chaque connexion en `https`.

## Signer : prouver l'origine

La signature numérique utilise les deux clés dans l'autre sens. L'auteur calcule l'empreinte du document et la traite avec sa clé **privée**. Le résultat accompagne le document. Tout le monde peut le contrôler avec la clé **publique**. Si le contrôle réussit, on sait deux choses : le document vient du détenteur de la clé, et il n'a pas été modifié depuis.

## Le certificat : relier une clé à un nom

Reste une question : cette clé publique est-elle bien celle de votre banque ? Un **certificat** est une carte d'identité numérique qui dit « cette clé appartient à tel site », signée par une **autorité de certification**. Votre ordinateur contient une liste d'autorités auxquelles il fait confiance. L'ensemble (autorités, certificats, règles d'émission et de révocation) s'appelle une **infrastructure à clé publique**, ou PKI.

**Révoquer** un certificat consiste à annoncer qu'il n'est plus valable avant sa date de fin, par exemple parce que la clé privée a été volée.

## Du bouton d'allumage au système d'exploitation

Un ordinateur éteint ne sait rien faire. Quand on l'allume, plusieurs programmes se succèdent. Le premier, le **micrologiciel** (*firmware*), est stocké dans une puce de la carte mère ; sur un PC récent, il suit la norme UEFI. Il réveille le matériel, puis lance le **chargeur de démarrage**. Celui-ci charge le **noyau** du système d'exploitation, c'est-à-dire la partie de Windows, de Linux ou d'iOS qui commande tout le reste. Viennent enfin les applications.

Un programme installé au début de cette chaîne contrôle tout ce qui suit, y compris l'antivirus. C'est ce qui rend le démarrage si important à protéger.

## La mémoire vive et ses erreurs

Un programme en cours d'exécution range ses données dans la **mémoire vive**, une très longue rangée de cases numérotées. Le numéro d'une case s'appelle une **adresse**. Certains langages anciens et rapides, comme le C et le C++, laissent le programmeur manipuler ces adresses directement. S'il se trompe, le programme lit ou écrit à côté de la zone prévue. Un attaquant qui provoque volontairement cette erreur peut faire exécuter ses propres instructions.

## Norme, certification, homologation

Une **norme** est un texte commun qui décrit comment faire. Une **certification** est l'avis d'un tiers qui a vérifié qu'un produit suit une norme ou atteint un niveau. Une **homologation** est l'autorisation de mise en service donnée par une autorité. Un produit peut respecter une norme sans être certifié, et être certifié sans avoir le droit d'être utilisé partout.

## Modèle appris et système programmé

Un logiciel classique suit des règles écrites par une personne. On peut les relire. Un **modèle appris** a réglé lui-même des millions ou des milliards de nombres à partir d'exemples. Il fonctionne souvent mieux sur des tâches comme reconnaître un piéton, mais personne ne peut lire ces nombres et dire ce qu'il fera devant une scène nouvelle. Le chapitre 30 existe à cause de cette différence.

---
