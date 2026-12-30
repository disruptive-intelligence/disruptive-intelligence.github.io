---
title: Partie 3 — Portables, mini-PC et stations de travail
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Les mêmes composants changent de caractère selon la machine qui les accueille. Un portable sacrifie la chaleur et l'évolution, une station de travail privilégie la fiabilité.

## 12. PC portables et mini-PC

Un portable est un ordinateur contraint par la **place** et par la **chaleur**. Tout en découle.

Son processeur est une version à basse consommation, et une lettre du nom change tout. Chez Intel, U désigne un modèle économe, H un modèle performant, HX un modèle proche d'un ordinateur de bureau. AMD emploie une logique voisine, de U à HX. À nom ressemblant, un portable reste plus lent qu'un fixe, et deux portables équipés de la même puce peuvent différer nettement selon la qualité de leur refroidissement.

La **batterie** se mesure en wattheures (Wh), la vraie unité d'énergie. Les compagnies aériennes l'utilisent aussi : au-delà de 100 Wh, il faut en général leur accord, et c'est pourquoi beaucoup de portables s'arrêtent à 99. L'**écran** ne se change pas facilement : c'est lui qu'il faut choisir avec le plus de soin.

Restent les deux questions qui décident de la durée de vie. *La mémoire est-elle soudée ?* Si oui, on achète aujourd'hui la quantité dont on aura besoin dans cinq ans. *Le SSD est-il remplaçable ?* Depuis 2021, la France impose un **indice de réparabilité** affiché sur les portables ; il donne une première idée, à compléter par les guides de démontage publiés en ligne.

Un changement récent simplifie la vie des acheteurs. Depuis le 28 avril 2026, les nouveaux modèles de portables vendus dans l'Union européenne doivent pouvoir se recharger en USB-C[^m12-usbc]. Le bloc peut ne pas être fourni ; l'emballage doit l'indiquer.

### Mini-PC, NUC, thin client

Un **mini-PC** est un ordinateur complet dans un boîtier qui tient dans la main. Il convient à la bureautique, à un centre multimédia ou à un petit serveur domestique, avec une consommation de quelques watts au repos. Le nom *NUC* vient d'une gamme d'Intel, reprise depuis par Asus.

Un **client léger**, ou *thin client*, est différent. Il ne calcule presque rien : il affiche un bureau qui s'exécute sur un serveur. On en trouve dans les hôpitaux, les guichets et les centres d'appel. Son intérêt est autant la sécurité que le coût, puisqu'aucune donnée ne reste sur le poste.

**Cas concret.** « Mon portable de travail rame. » Avec 8 Go de mémoire soudée et constamment pleine, on ne peut qu'alléger le système et réduire les logiciels lancés au démarrage. S'il possède un vieux disque dur, le remplacer par un SSD le transforme pour un coût modique. Connaître la réparabilité oriente tout le diagnostic.

> **À retenir.** Pour un portable que l'on garde longtemps, la mémoire et le SSD comptent plus que la marque. Et pour un premier serveur personnel, un mini-PC d'entreprise reconditionné, à 10 ou 15 W, est souvent le meilleur choix.

## 13. Stations de travail

Une **station de travail** est une machine professionnelle taillée pour les calculs lourds et longs : conception assistée par ordinateur, rendu 3D, simulation, montage haut de gamme, apprentissage de modèles d'intelligence artificielle.

Elle emploie des processeurs à très nombreux cœurs, comme les Xeon W d'Intel ou les Threadripper d'AMD, et accepte beaucoup de mémoire, en général avec correction d'erreurs. Un bit inversé peut ruiner un calcul de douze heures sans que personne ne le voie. Ses cartes graphiques professionnelles, comme les RTX PRO de NVIDIA ou les Radeon PRO d'AMD, valent surtout par leurs pilotes : les éditeurs de logiciels *certifient* des configurations précises, et le support en dépend.

**Erreur fréquente.** Croire qu'une station est « un PC de jeu en mieux ». Les priorités diffèrent. La station vise la stabilité sur des calculs longs et le support de l'éditeur. Un PC de jeu peut être plus rapide en images par seconde, et moins fiable au bout de dix heures de rendu. Inversement, payer une carte professionnelle pour jouer n'a pas de sens.

[^m12-usbc]: Service-Public Entreprendre, *Quels équipements électroniques doivent utiliser le chargeur universel (USB-C) ?* https://entreprendre.service-public.gouv.fr/vosdroits/F38511
