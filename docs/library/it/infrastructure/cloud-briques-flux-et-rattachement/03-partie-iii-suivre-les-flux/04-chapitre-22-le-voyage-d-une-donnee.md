---
title: Chapitre 22 — Le voyage d'une donnée
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie III — Suivre les flux
  - index.md
---

## 22.1 De l'atelier au tableau de bord

L'usine de Saint-Étienne mesure la température de ses fours toutes les secondes. La direction veut un tableau de bord des rebuts. La donnée passe par cinq états.

Elle est d'abord **collectée** par une passerelle dans l'atelier, qui la garde en mémoire si la liaison est coupée. Elle est **transportée** par un flux vers le cloud. Elle est **déposée** telle quelle dans un stockage d'objets, que l'on appelle un *lac de données*. Elle est **transformée** : on nettoie, on convertit, on relie à la commande. Elle est enfin **présentée** dans un entrepôt et un tableau de bord.

## 22.2 Les questions que personne ne pose

Chaque étape crée une copie. Au bout du voyage, la même information existe en cinq endroits, avec cinq réglages d'accès, et parfois cinq durées de conservation. L'original est bien protégé ; le fichier d'export hebdomadaire ne l'est pas.

Pour toute donnée sensible, on dessine donc son parcours et l'on note, à chaque arrêt, l'emplacement, la région, les personnes autorisées et la date de suppression. C'est un travail d'une demi-journée qui rend service au responsable de la protection des données, à la sécurité et au contrôle des coûts.

## 22.3 Les environnements d'essai

La fuite vient souvent de là. Pour tester avec réalisme, quelqu'un copie la base de production dans un environnement moins protégé. On utilise des données fabriquées, ou des données masquées de façon irréversible. Remplacer les noms ne suffit pas toujours : une date de naissance, un code postal et une profession peuvent désigner une seule personne.

## 22.4 Lac, entrepôt et ce qu'il y a entre les deux

Un **lac de données** accepte tout, dans son format d'origine, pour presque rien. Un **entrepôt** n'accepte que des données rangées, et répond vite à des questions précises. Le premier est souple et tourne facilement au *marécage*, où personne ne sait plus ce que contient quoi. Le second est fiable et demande du travail.

Beaucoup de plateformes récentes mélangent les deux : les fichiers restent dans le stockage d'objets, avec une couche qui leur donne des tables, un historique et des droits. L'étiquette importe peu. La valeur vient du **catalogue** : pour chaque jeu de données, un propriétaire, une description, une date de fraîcheur et un niveau de sensibilité.

## 22.5 Échanger avec l'extérieur

Une donnée part vers un partenaire, ou en arrive. On choisit entre un fichier déposé, un appel d'API et un flux continu. Dans tous les cas, on écrit un **contrat d'échange** d'une page : le format, la fréquence, le volume, l'identité présentée, la personne à prévenir, le comportement en cas d'erreur.

Cette page évite un incident très ordinaire. Un partenaire ajoute une colonne au milieu du fichier. Rien ne tombe en panne, mais les prix se retrouvent à la place des quantités pendant neuf jours. Un contrôle simple à l'entrée, sur le nombre de colonnes et les valeurs plausibles, aurait refusé le fichier.

## 22.6 Supprimer vraiment

Une cliente demande l'effacement de ses données. Elles se trouvent dans la base, l'entrepôt, un fichier d'export, trois sauvegardes et un outil de statistiques. La suppression n'est possible que si le parcours a été dessiné *avant*.

Pour les sauvegardes, on ne réécrit généralement pas les copies anciennes. On documente leur durée de vie, et l'on tient une liste des effacements à rejouer en cas de restauration. Cette pratique est raisonnable si la durée est courte et annoncée. Une sauvegarde gardée dix ans « par précaution » rend toute promesse d'effacement mensongère.
