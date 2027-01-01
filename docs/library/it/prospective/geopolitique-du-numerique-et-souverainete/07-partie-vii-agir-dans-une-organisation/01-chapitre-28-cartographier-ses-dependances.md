---
title: Chapitre 28 — Cartographier ses dépendances
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 28.1 Partir de l'activité

Le réflexe habituel consiste à demander la liste des logiciels. On obtient quatre cents lignes que personne ne lira. Il vaut mieux commencer par l'autre bout : **quelles activités ne peuvent pas s'arrêter, et au bout de combien de temps l'arrêt devient-il grave ?**

Chez Hélianthe, Nour Delmas réunit cinq responsables pendant une matinée. Ils retiennent quatre activités vitales : fabriquer les pompes, les livrer, surveiller celles qui sont déjà dans les hôpitaux, payer les salariés et les fournisseurs. La conception d'un nouveau modèle peut attendre un mois. La surveillance des pompes, quatre heures.

Cet exercice porte un nom en continuité d'activité, le **bilan d'impact sur l'activité**. Si l'organisation l'a déjà fait, on le reprend tel quel. Le cours [Sauvegardes et reprise d'activité](../../../../cyber/gouvernance/sauvegardes-et-reprise-d-activite/index.md) en explique la méthode.

## 28.2 Descendre la pile

Pour chaque activité vitale, on descend les étages du chapitre 3 et l'on note ce qu'elle utilise. Voici le résultat pour la surveillance des pompes.

| Étage | Ce qui est utilisé | Fournisseur | Loi applicable | Remplaçable en |
|---|---|---|---|---|
| Application | Tableau de bord de supervision | Développé en interne | France | Sans objet |
| Données | Base de données gérée, propriétaire | Cloud américain | États-Unis | 6 mois |
| Identité | Connexion des hôpitaux et des techniciens | Même fournisseur | États-Unis | 4 mois |
| Réseau | Cartes SIM dans les pompes | Opérateur français, plateforme irlandaise | Union européenne | 9 mois |
| Équipement | Microcontrôleur | Concepteur néerlandais, gravure à Taïwan | Plusieurs | 8 mois |
| Compétences | Deux personnes connaissent l'architecture | Internes | Sans objet | 6 mois |

La dernière ligne surprend toujours. Une dépendance à deux salariés est une dépendance.

## 28.3 Aller au-delà du premier rang

Le fournisseur direct se connaît par le contrat. Le **fournisseur du fournisseur**, qu'on dit de rang 2, se découvre en posant la question. Le prestataire de paie d'Hélianthe est français ; il héberge son service chez le même cloud américain que la messagerie. Deux contrats que l'on croyait indépendants tomberaient le même jour.

C'est le résultat le plus précieux d'une cartographie : faire apparaître les **dépendances communes**. On les repère en triant le tableau par fournisseur final au lieu de le trier par application.

## 28.4 Les angles morts fréquents

- **L'annuaire et l'authentification**, qu'on oublie parce qu'ils sont partout.
- **Les boutiques d'applications** des téléphones : sans elles, pas de mise à jour de l'application mobile.
- **Les noms de domaine**, les certificats et l'hébergeur du DNS.
- **Les licences vérifiées en ligne** : un logiciel installé chez soi peut refuser de démarrer s'il ne joint plus son éditeur.
- **Les dépôts de code** et les bibliothèques téléchargées à chaque construction d'un logiciel.
- **L'IA intégrée** à un outil existant, activée par une mise à jour, qui envoie des données à un nouveau sous-traitant.
- **Les équipements du bâtiment** : badges, climatisation, onduleurs.

## 28.5 Combien de temps y passer ?

Deux à trois semaines, pour quatre ou cinq activités vitales. Une cartographie complète prendrait un an et serait fausse avant la fin. Il faut surtout une personne chargée de la tenir à jour, et un déclencheur simple : tout nouveau contrat passe par elle.

> **À retenir.** On part des activités vitales, on descend la pile, on note le fournisseur, la loi et le délai de remplacement. La valeur vient des dépendances communes, que l'on voit en triant par fournisseur final. Trois semaines suffisent pour commencer.

---
