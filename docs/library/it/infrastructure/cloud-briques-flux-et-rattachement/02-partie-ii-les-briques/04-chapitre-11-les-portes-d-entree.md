---
title: Chapitre 11 — Les portes d'entrée
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 11.1 De l'adresse à l'application

Entre le visiteur et l'application se trouvent plusieurs briques, que l'on peut combiner. Chacune a un rôle précis.

La **résolution de noms** transforme `portail.exemple.fr` en adresse. Les services DNS des fournisseurs savent aussi diriger un visiteur vers la région la plus proche, ou éviter une région en panne.

Le **réseau de diffusion**, ou **CDN**, garde des copies des images, des vidéos et des pages près des utilisateurs. Il accélère le site et absorbe une grande partie de la charge.

Le **pare-feu applicatif**, ou **WAF**, examine le contenu des requêtes web et bloque les plus suspectes. Il gagne du temps face à une faille publiée ; il ne corrige pas l'application.

Le **répartiteur de charge** distribue les requêtes entre plusieurs exemplaires et écarte ceux qui ne répondent plus.

La **passerelle d'API** reçoit les appels d'autres programmes. Elle vérifie les jetons, limite le nombre d'appels et compte les usages.

## 11.2 Deux répartiteurs différents

Un répartiteur de **niveau 4** ne regarde que les adresses et les ports. Il est très rapide et transporte n'importe quel protocole. Un répartiteur de **niveau 7** comprend le web : il lit l'adresse demandée et peut envoyer `/api` d'un côté et `/images` de l'autre. Il termine aussi, le plus souvent, la connexion chiffrée.

Cette terminaison mérite une question en réunion. Le trafic est-il *rechiffré* entre le répartiteur et l'application ? Dans beaucoup d'architectures, la réponse est non, et personne ne l'avait remarqué.

## 11.3 Le contrôle de santé

Le répartiteur interroge régulièrement chaque exemplaire. Si la page de contrôle répond, il lui envoie du trafic. Tout dépend de ce que vérifie cette page. Trop superficielle, elle répond « tout va bien » alors que la base est injoignable. Trop exigeante, elle déclare *tous* les exemplaires malades au moindre ralentissement de la base, et coupe un service qui aurait pu fonctionner en partie.

## 11.4 Trois erreurs d'assemblage

**La porte de derrière.** Le CDN et le WAF protègent `portail.exemple.fr`, mais le répartiteur répond aussi sur son nom technique, que l'on retrouve dans les registres publics de certificats. On restreint donc le répartiteur aux seules connexions venant du CDN, par une liste d'adresses, un en-tête secret ou une liaison privée.

**L'adresse du visiteur perdue.** Derrière deux intermédiaires, l'application voit toujours la même adresse. Ses journaux deviennent inutiles, et la limite de tentatives par adresse bloque tout le monde d'un coup. On transmet l'adresse d'origine par un en-tête, et l'on n'accorde foi à cet en-tête que s'il vient d'un intermédiaire connu. Sinon, n'importe qui l'invente.

**Le cache trop généreux.** Un réseau de diffusion mal réglé garde la page personnelle d'une cliente et la sert à la suivante. L'incident est rare et désastreux. On ne met en cache que ce qui est explicitement marqué comme public.

## 11.5 Se protéger des vagues

Une attaque par déni de service cherche à saturer. Contre les vagues les plus grossières, qui remplissent les tuyaux, la taille du fournisseur protège déjà, souvent sans supplément. Contre les attaques plus fines, qui imitent de vrais visiteurs et demandent mille fois la recherche la plus coûteuse, il faut des règles propres à l'application : limiter le nombre de requêtes, exiger une preuve de navigateur, mettre en cache les réponses lourdes.

Il existe une variante propre au cloud. L'attaquant ne cherche pas à arrêter le service, mais à faire grandir la *facture*, puisque tout s'ajuste automatiquement. Le plafond d'exemplaires et l'alerte de budget sont alors des protections de sécurité.

## 11.6 Où placer la connexion des utilisateurs

Chaque application peut gérer elle-même ses comptes. Mieux vaut confier cette tâche à un service d'identité, qui traite les mots de passe, le second facteur, les comptes oubliés et les tentatives répétées. L'application reçoit un jeton signé et se concentre sur ses propres droits : cette cliente peut-elle voir *cette* commande ?

Cette dernière vérification ne peut être déléguée à personne. L'une des failles les plus fréquentes du web consiste à vérifier que la personne est connectée, sans vérifier que le document demandé est bien le sien.

> **À retenir.** Chaque porte apporte une protection et une dépendance. On note, pour chacune, ce qui se passe quand *elle* tombe.
