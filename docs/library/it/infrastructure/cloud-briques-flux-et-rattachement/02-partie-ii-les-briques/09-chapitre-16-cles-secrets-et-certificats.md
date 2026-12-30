---
title: Chapitre 16 — Clés, secrets et certificats
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 16.1 Le chiffrement au repos

Presque tous les services chiffrent les données sur leurs disques, souvent sans qu'on le demande. Cela protège du vol d'un disque dans un centre de données, un risque infime. Cela ne protège pas d'une personne qui possède les droits de lecture, puisque le service déchiffre pour elle.

La vraie question porte sur la *clé*. Qui la détient, et qui peut l'utiliser ?

## 16.2 Quatre degrés de contrôle

| Niveau | Qui gère la clé | Ce que cela apporte |
|---|---|---|
| Clé du fournisseur | Lui seul | Simplicité, aucune maîtrise |
| Clé gérée par le client, chez le fournisseur | Le client en fixe les droits | Traçabilité, possibilité de couper |
| Clé apportée par le client | Le client la fabrique, puis la dépose | Maîtrise de l'origine |
| Clé conservée à l'extérieur | Un équipement hors du fournisseur | Le fournisseur ne peut rien lire sans elle |

Plus on descend dans ce tableau, plus on contrôle, et plus on peut se blesser. Une clé perdue équivaut à des données détruites. Une clé conservée à l'extérieur rend tout le service dépendant de la disponibilité de cet équipement.

Le service qui garde ces clés s'appelle un **KMS**. Il enregistre chaque utilisation, ce qui en fait un excellent poste d'observation.

## 16.3 Les secrets d'application

Un mot de passe de base de données ne se trouve ni dans le code, ni dans une variable visible dans la console. Il se trouve dans un **coffre** : *Secrets Manager*, *Key Vault* ou *Secret Manager*. L'application le lit au démarrage avec sa propre identité, et le coffre le renouvelle automatiquement.

La meilleure solution, on l'a vu, reste de s'en passer. De nombreuses bases gérées acceptent désormais une connexion fondée sur l'identité de la machine, sans aucun mot de passe.

## 16.4 Les certificats

Les fournisseurs délivrent et renouvellent gratuitement les certificats de leurs répartiteurs et de leurs réseaux de diffusion. C'est un vrai progrès : la panne du certificat expiré disparaît. Restent les certificats installés à la main sur une machine, qui, eux, expirent toujours un dimanche. Le cours [Certificats numériques et PKI en entreprise](../../../../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) explique leur fonctionnement.

## 16.5 Comment une clé en protège une autre

Chiffrer des téraoctets avec la clé du KMS serait lent et risqué. Les fournisseurs emploient un mécanisme en deux étages, le **chiffrement par enveloppe**. Une clé de données, unique, chiffre le fichier. La clé principale, qui ne sort jamais du KMS, chiffre cette clé de données. On range le fichier chiffré et sa clé chiffrée côte à côte.

Pour lire, l'application demande au KMS de déchiffrer la petite clé. Le KMS vérifie ses droits et inscrit l'opération dans le journal. Deux conséquences en découlent. Retirer à quelqu'un le droit d'utiliser la clé principale lui retire l'accès à toutes les données d'un coup. Et supprimer cette clé rend *toutes* les données illisibles, sauvegardes comprises.

Les fournisseurs imposent d'ailleurs un délai avant la suppression définitive d'une clé, souvent de sept à trente jours. Une alerte sur cet événement est l'une des plus importantes que vous puissiez créer.

## 16.6 Ce que le chiffrement ne fait pas

Le chiffrement répond à un risque précis et ne remplace pas les droits. On peut résumer ainsi :

| Menace | Le chiffrement au repos protège-t-il ? |
|---|---|
| Vol d'un disque dans un centre de données | Oui |
| Stockage rendu public par erreur | Non, sauf si le lecteur n'a pas droit à la clé |
| Compte d'administrateur volé | Non |
| Copie d'un instantané vers un autre compte | Oui, si la clé n'est pas partagée |
| Demande judiciaire adressée au fournisseur | Seulement si la clé est hors de sa portée |

Cette table évite une réponse fréquente et fausse : « ce n'est pas grave, les données étaient chiffrées ».

## 16.7 Préparer les changements de cryptographie

Les algorithmes vieillissent, et l'arrivée possible d'ordinateurs quantiques oblige à préparer de nouveaux procédés. Les grands fournisseurs commencent à les proposer pour les échanges réseau. Le client n'a pas à les programmer. Il doit savoir *où* il utilise de la cryptographie qui lui appartient : clés apportées, certificats installés à la main, tunnels VPN, signatures de documents. Cet inventaire est utile dès maintenant, pour les expirations, et le sera davantage encore plus tard.
