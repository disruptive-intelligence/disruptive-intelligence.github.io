---
title: Chapitre 12 — Le calcul
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 12.1 La machine virtuelle

C'est la brique la plus familière. On choisit un système, un nombre de processeurs, une quantité de mémoire, une zone, et la machine démarre en une minute. AWS l'appelle *EC2*, Azure *Virtual Machines*, Google *Compute Engine*.

Le catalogue compte des centaines de modèles, rangés en familles : usage général, calcul, mémoire, stockage, cartes graphiques. Les noms ressemblent à des codes secrets, mais se lisent : une famille, une génération, une taille. Choisir une génération récente apporte souvent plus de puissance pour un prix inférieur.

Trois modes d'achat coexistent. À la *demande*, on paie à la seconde, sans engagement. Avec un *engagement* d'un à trois ans, on obtient une forte remise. Avec les capacités *excédentaires*, dites *spot*, la remise est encore plus grande, mais le fournisseur peut reprendre la machine avec quelques minutes de préavis. C'est parfait pour un calcul que l'on peut relancer, et désastreux pour une base de données.

## 12.2 Le groupe qui s'adapte

Un **groupe à dimensionnement automatique** maintient un nombre d'exemplaires et l'ajuste selon la charge. Il remplace aussi ceux qui tombent.

Il impose une discipline : l'application ne doit rien garder d'important sur la machine. Pas de fichiers envoyés par les clients, pas de sessions en mémoire. Sinon, chaque réduction efface des données et déconnecte des gens. On dit qu'elle doit être **sans état**.

## 12.3 Les métadonnées, une curiosité dangereuse

Une machine virtuelle peut interroger une adresse spéciale, `169.254.169.254`, pour connaître sa région, son nom et surtout *obtenir les jetons de son identité*. C'est pratique : l'application n'a pas besoin de mot de passe.

C'est aussi un piège célèbre. Si l'application accepte d'aller chercher une adresse fournie par un visiteur, celui-ci peut lui demander de lire cette page et récupérer les jetons. En 2019, une attaque de ce type a contribué à la fuite de données d'environ cent millions de clients de la banque Capital One. Les versions récentes de ce service exigent une étape supplémentaire, que l'on nomme **IMDSv2** chez AWS. On vérifie qu'elle est *obligatoire* et non simplement disponible.

## 12.4 Les conteneurs

On peut confier des conteneurs au fournisseur de deux façons. Un **Kubernetes géré**, *EKS*, *AKS* ou *GKE*, laisse au client les applications et une partie des nœuds. Un service plus simple, comme *Fargate*, *Container Apps* ou *Cloud Run*, prend une image et la fait tourner, sans montrer de serveur.

La seconde voie suffit à une majorité de projets. On choisit Kubernetes quand on a plusieurs équipes, des besoins particuliers ou des compétences déjà présentes. Le cours [Virtualisation, conteneurs et automatisation](../../../conteneurs/virtualisation-conteneurs-et-automatisation/index.md) explique ce choix.

## 12.5 Les fonctions

Une **fonction** est un morceau de code déclenché par un événement : un fichier déposé, un message reçu, une requête web, une heure fixée. On paie au nombre d'exécutions et à leur durée. Sans visiteurs, la facture est nulle.

Le modèle convient à merveille aux tâches courtes et irrégulières : redimensionner une image, envoyer une notification, nettoyer chaque nuit. Il convient mal aux traitements longs, et la première exécution après une pause est plus lente, ce que l'on nomme un *démarrage à froid*.

Un risque curieux l'accompagne : la boucle. Une fonction se déclenche à chaque fichier déposé dans un dossier, et dépose son résultat... dans le même dossier. Elle se relance alors à l'infini. On fixe donc toujours une limite d'exécutions simultanées et une alerte de budget.

## 12.6 Choisir

| Situation | Choix naturel |
|---|---|
| Logiciel d'éditeur, système particulier | Machine virtuelle |
| Application web classique | Plateforme d'hébergement ou conteneurs simples |
| Nombreux services, plusieurs équipes | Kubernetes géré |
| Tâche courte, déclenchée par un événement | Fonction |
| Calcul massif et interruptible | Machines excédentaires |

## 12.7 L'image de départ

Une machine virtuelle naît d'une **image**. Partir de l'image publique du fournisseur, puis installer les logiciels au démarrage, est simple et lent. Fabriquer sa propre image, avec les correctifs et les agents déjà présents, est plus rapide et plus régulier.

La seconde méthode crée une obligation : reconstruire l'image chaque mois. Une image de dix-huit mois redonne vie, à chaque démarrage, à dix-huit mois de failles. On automatise cette fabrication et l'on refuse les images trop anciennes.

## 12.8 Remplacer plutôt que réparer

Dans une salle classique, un serveur porte un nom, et l'on s'y attache. On le soigne pendant des années. Dans le cloud, on préfère des machines identiques et jetables. Une machine qui se comporte mal est retirée et remplacée, puis étudiée à froid.

Cette discipline demande que rien d'important ne vive sur la machine, ce que l'on a déjà vu. Elle a une vertu de sécurité : un intrus installé sur une machine qui disparaît chaque semaine perd sa position. Et une vertu d'organisation : personne ne peut plus dire « ne touchez pas à ce serveur, on ne sait plus comment il a été installé ».

## 12.9 Quand la machine virtuelle reste le bon choix

Le discours ambiant présente la machine virtuelle comme dépassée. Elle reste le bon outil pour un logiciel d'éditeur certifié sur un système précis, une licence liée au processeur, un besoin de matériel particulier ou une application que personne ne modifiera plus. Une machine virtuelle bien tenue vaut mieux qu'un Kubernetes que personne ne comprend.
