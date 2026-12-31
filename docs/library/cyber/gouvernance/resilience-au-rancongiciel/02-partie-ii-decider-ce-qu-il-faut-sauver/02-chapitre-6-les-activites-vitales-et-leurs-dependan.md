---
title: Chapitre 6 — Les activités vitales et leurs dépendances
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie II — Décider ce qu'IL faut sauver
  - index.md
---

Quand tout est à terre, on ne relève pas tout. Il faut avoir décidé avant ce qui passe en premier, car pendant la crise chaque service est persuadé d'être prioritaire, et chacun a de bons arguments.

## 6.1 Partir du métier

On ne commence pas par la liste des serveurs. On demande à chaque direction ce qu'elle doit absolument produire, et ce qui se passe si elle ne le produit pas pendant un jour, trois jours, deux semaines. Cet exercice porte un nom, l'**analyse d'impact sur l'activité**, ou BIA. Il a mauvaise réputation parce qu'il prend souvent la forme d'un tableau de trois cents lignes. Une heure d'entretien bien menée par direction donne de meilleurs résultats.

Quatre questions suffisent :

1. Quelle est la chose que vous devez livrer, et à qui ?
2. À partir de quand son absence met-elle quelqu'un en danger, vous met hors la loi ou vous fait perdre le client ?
3. De quoi avez-vous besoin pour la faire, y compris hors informatique ?
4. Comment feriez-vous demain matin si l'écran restait noir ?

La quatrième est la plus utile. Elle révèle les classeurs que l'on a jetés, la personne qui connaît tout par cœur et part en retraite en juin, ou l'imprimante d'étiquettes dont dépend l'usine entière.

## 6.2 Remonter les dépendances

Une activité repose sur une application, qui repose sur une base de données, qui repose sur un serveur, qui repose sur un hyperviseur, un stockage, un réseau, un annuaire, un serveur de noms, une horloge. La reprise parcourt cette chaîne dans l'autre sens. Oublier un maillon signifie s'arrêter devant une application parfaitement restaurée que personne ne peut ouvrir.

Les dépendances oubliées se ressemblent d'une entreprise à l'autre. Le **serveur de licences** sans lequel le logiciel refuse de démarrer. Le **certificat** délivré par une autorité interne elle-même chiffrée. Le **coffre de mots de passe** hébergé sur une machine virtuelle qui a disparu. Le **serveur de temps**, dont l'absence fait échouer l'authentification Kerberos dès que les horloges divergent de plus de cinq minutes. L'**imprimante d'étiquettes**. Le **fournisseur** qui a coupé la liaison en apprenant l'attaque et ne la rétablira qu'après avoir reçu des garanties.

## 6.3 Le cercle qui se mord la queue

Certaines dépendances tournent en rond, et ce sont les plus dangereuses. La console de virtualisation demande l'annuaire pour authentifier ses administrateurs, or l'annuaire est une machine virtuelle qu'il faut démarrer depuis la console. Le serveur de sauvegarde demande un mot de passe, rangé dans un coffre, lui-même à restaurer depuis la sauvegarde. La double authentification passe par un téléphone dont l'application dépend d'un service arrêté.

Tant que tout fonctionne, personne ne remarque ces boucles. Elles n'apparaissent qu'au redémarrage à froid. On les cherche donc exprès, et l'on place à chacune une **coupure** : un compte local, une copie papier, une machine physique, un jeton rangé dans un coffre-fort.

## 6.4 Trois paliers

On classe ensuite les services en paliers, pas plus de trois ou quatre. Le palier zéro contient ce sans quoi rien ne démarre et que personne dans les métiers ne réclamera jamais.

| Palier | Contenu | Ordre de grandeur visé |
|---|---|---|
| **0 — Socle** | Réseau, administration saine, hyperviseurs, annuaire, noms, temps, sauvegarde | Avant tout le reste |
| **1 — Vital** | Ce dont l'arrêt met en danger des personnes ou l'existence de l'entreprise | Quelques jours |
| **2 — Important** | Ce qui coûte cher mais peut s'improviser une à deux semaines | Deux à quatre semaines |
| **3 — Le reste** | Archives, outils de confort, applications que personne n'a réclamées | Quand on pourra, ou jamais |

Le palier 1 doit rester petit. S'il contient quarante applications, il n'a pas été arbitré. Une règle simple aide à trancher : chaque direction dispose de deux jetons.

Le palier 3 réserve une surprise agréable. Après un incident, une part notable des applications n'est jamais redemandée.

> **Fil rouge, épisode 3**
>
> Les entretiens durent trois semaines. Le palier vital des Trois Rives tient en cinq lignes : le planning de collecte, les résultats du laboratoire qui autorisent le déchargement, la supervision des cuves, la traçabilité des lots et la paie du lait versée aux éleveurs le 12 de chaque mois.
>
> Le progiciel de gestion, que l'informatique plaçait en premier, arrive sixième. La messagerie n'y figure pas, puisqu'elle est hébergée ailleurs. En remontant les dépendances, Soline découvre que la supervision des cuves démarre avec un compte du domaine. Si l'annuaire tombe et que les postes de conduite redémarrent, les opérateurs perdent la vue sur 1,2 million de litres.

---
