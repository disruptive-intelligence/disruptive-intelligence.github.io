---
title: Chapitre 31 — Résister aux pannes
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie V — Concevoir
  - index.md
---

## 31.1 Tout finit par tomber

Un serveur tombe une fois tous les quelques années. Avec mille serveurs, il en tombe un chaque jour ou presque. Les fournisseurs ne cherchent donc pas à supprimer les pannes, mais à les rendre *banales*. L'architecture du client doit suivre la même logique.

On part d'une question simple pour chaque brique : si elle disparaît maintenant, que se passe-t-il ? Quatre réponses sont acceptables. Une autre prend le relais. Le service continue en mode réduit. Le service s'arrête pendant une durée connue et acceptée. Ou bien ce n'est pas grave. La cinquième, « on ne sait pas », est la seule mauvaise.

![Vue aérienne d'un centre de données en banlieue, avec ses équipements extérieurs](../../../../assets/cloud-briques-flux-et-rattachement-dc3.webp)

*Le centre de données DC3 du groupe Iliad, à Vitry-sur-Seine. Les installations techniques extérieures font partie de la résistance aux pannes autant que les serveurs. Image : Online.net / Iliad, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Aerial_view_of_Online_DC3.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

## 31.2 Les niveaux de protection

| Niveau | Ce que l'on fait | Protège contre | Prix |
|---|---|---|---|
| Une zone | Un exemplaire | Presque rien | Le plus bas |
| Plusieurs zones | Exemplaires répartis, base avec secours | Panne d'un bâtiment | Modéré |
| Deux régions, une active | Copie des données ailleurs, bascule préparée | Perte d'une région | Élevé |
| Deux régions actives | Les deux servent en même temps | Presque tout, sauf l'erreur logique | Très élevé |

Pour la grande majorité des applications, *plusieurs zones et une sauvegarde dans une autre région* suffisent. On réserve le reste aux services dont l'arrêt met en danger des personnes ou l'entreprise.

## 31.3 Le calcul des disponibilités

Un service promis à 99,9 % peut s'arrêter environ quarante-trois minutes par mois. S'il dépend de trois autres services à 99,9 %, et si chacun est indispensable, la promesse réelle tombe à environ 99,6 %, soit près de trois heures par mois. *Chaque dépendance obligatoire se paie.*

L'engagement du contrat, le **SLA**, mérite aussi d'être lu. Il ne garantit pas le fonctionnement ; il prévoit un *avoir* sur la facture en cas de manquement. Un avoir de 10 % sur un service à 200 euros n'indemnise pas une journée d'usine arrêtée.

## 31.4 Les pannes communes

Le modèle suppose des régions indépendantes. Elles le sont pour l'électricité et les bâtiments. Elles le sont moins pour les logiciels, qui sont les mêmes partout.

Le 29 octobre 2025, le service mondial de diffusion d'Azure est tombé sur l'ensemble de la planète après un changement de configuration qu'un défaut logiciel avait laissé passer sans contrôle[^c31-afd]. Le 13 décembre 2026, le stockage du même fournisseur a connu une panne simultanée dans trente-sept régions[^c31-sto]. Aucune architecture à deux régions *chez ce fournisseur* ne protégeait complètement de ces deux événements.

Il en découle une question pour les services vitaux : que peut-on encore faire quand le fournisseur entier est indisponible ? La réponse n'est pas forcément un second cloud. Ce peut être une procédure sur papier, une copie de l'annuaire téléphonique, une page d'information hébergée ailleurs. HELIOMED conserve chaque nuit, sur un poste de l'usine, la liste des commandes du lendemain. Cela coûte presque rien.

## 31.5 Les bonnes manières d'une application

Les applications solides ont des habitudes communes. Elles fixent un **délai maximal** à chaque appel, au lieu d'attendre indéfiniment. Elles **réessaient**, mais en espaçant leurs tentatives et avec une part de hasard, pour ne pas écraser un service qui se relève. Elles **coupent le circuit** quand un voisin échoue trop souvent. Et elles **dégradent** : si les recommandations ne répondent plus, la page s'affiche sans elles.

## 31.6 Analyser son propre système

L'exercice suivant tient en une heure et demie, avec quatre personnes et un tableau. On dessine l'application, puis on barre une brique à la fois.

| Brique perdue | Effet constaté | Durée | Décision |
|---|---|---|---|
| Un exemplaire de l'application | Aucun | — | Rien à faire |
| Une zone | Ralentissement | 3 minutes | Accepté |
| Le service d'identité | Personne ne se connecte, les sessions ouvertes continuent | Durée de la panne | Allonger les sessions de lecture |
| Le service de paiement | Pas de nouvelle commande | Durée de la panne | Mettre les commandes en attente |
| La résolution de noms | Tout s'arrête | Inconnue | *À étudier* |

La troisième colonne est la plus instructive. Les services partagés, comme l'identité, le DNS, les clés ou la passerelle de sortie, n'apparaissent dans aucun schéma d'application. Ils sont pourtant la dépendance de *toutes*.

## 31.7 Provoquer la panne

Certaines équipes arrêtent volontairement des machines en pleine journée pour vérifier que tout continue. Netflix a rendu cette pratique célèbre sous le nom d'**ingénierie du chaos**.

On n'a pas besoin d'une telle échelle pour s'en inspirer. On commence dans un environnement d'essai, avec une hypothèse écrite : « si nous arrêtons cet exemplaire, aucun visiteur ne verra d'erreur ». On coupe, on observe, on corrige. Plus tard, on recommence en production, à une heure calme, avec un bouton d'arrêt. La valeur ne vient pas de la panne, mais de l'écart entre ce que l'on croyait et ce qui arrive.

## 31.8 Pendant une panne du fournisseur

Le premier réflexe est de tout modifier. Il faut y résister : beaucoup d'incidents secondaires viennent de manœuvres faites pendant la panne.

On vérifie d'abord que le problème ne vient pas de soi, avec la page d'état du fournisseur et une source indépendante, car la page officielle a souvent du retard. On prévient les utilisateurs avec une phrase claire. On gèle les déploiements. On applique le plan prévu, s'il existe, et l'on note l'heure de chaque action. Au retour, on surveille la vague : tous les clients reviennent en même temps, et les files d'attente se vident d'un coup.

[^c31-afd]: InfoQ, *Azure Front Door control plane failure*, novembre 2025. https://www.infoq.com/news/2025/11/azure-afd-control-plane-failure
[^c31-sto]: Digital Trends, *Microsoft Azure down, impacting over 250 flights and multiple services in over 37 regions*, décembre 2026. https://www.digitaltrends.com/computing/microsoft-azure-down-impacting-over-250-flights-and-multiple-services-in-over-37-regions
