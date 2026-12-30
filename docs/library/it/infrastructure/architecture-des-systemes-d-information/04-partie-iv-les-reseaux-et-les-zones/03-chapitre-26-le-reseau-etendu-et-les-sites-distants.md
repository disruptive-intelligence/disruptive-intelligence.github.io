---
title: Chapitre 26 — Le réseau étendu et les sites distants
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

## 26.1 Ce que la distance change

Relier deux sites introduit quatre contraintes. La **latence**, c'est-à-dire le délai de transmission, rend certaines applications inutilisables au-delà d'un seuil. Le **débit** est partagé entre tous les usages du site. La **disponibilité** devient une question, puisqu'un lien unique est un point de rupture pour un site entier. Le **coût**, enfin, est récurrent, et redonder un lien double la facture.

La question de lecture est la suivante : *ce site fonctionne-t-il si le lien tombe ?* Si la réponse est « non, rien », tout est centralisé. Si elle est « en partie », des services locaux subsistent, comme l'annuaire ou les fichiers. Si elle est « oui », le site est autonome, avec ses propres dépendances.

La deuxième réponse est la plus répandue, et elle est rarement documentée. Personne ne sait exactement ce qui subsiste, parce que personne n'a coupé le lien pour voir.

## 26.2 Les dépendances locales

Appliquons le principe des trois flux à la géographie. Pour qu'un site survive à une coupure, trois services devraient s'y trouver. Sans **résolution de noms** locale, presque plus rien ne fonctionne. Sans **contrôleur d'annuaire** local, les nouvelles authentifications échouent. Sans **attribution d'adresses** locale, la panne est différée, au fil des échéances. Ce sont les flux de dépendance des chapitres 14 à 16, et un site qui en est privé n'a aucune autonomie, quelle que soit la qualité de son réseau.

Pour le reste, tout dépend de l'usage. Si les fichiers sont distants, le travail se bloque. Si les applications métier le sont, le site est à l'arrêt fonctionnel. Quant à l'accès à Internet, il dépend du choix entre sortie centralisée et sortie locale.

Un piège guette le contrôleur d'annuaire local. Il fonctionne, mais il se synchronise avec le siège. Si le lien reste coupé longtemps, un mot de passe changé au siège n'est pas connu sur place, et un compte désactivé y reste actif. L'autonomie n'est pas totale, elle est datée.

## 26.3 Trois architectures de sites

```mermaid
flowchart TB
  subgraph A["A. Tout centralisé"]
    A1[Site distant] == lien ==> A2["Siège : tout"]
  end
  subgraph B["B. Socle local"]
    B1["Site distant :<br/>noms, annuaire, fichiers"] == lien ==> B2["Siège : applications"]
  end
  subgraph C["C. Site autonome"]
    C1["Site distant :<br/>tout ce dont il a besoin"] == lien ==> C2["Siège : consolidation"]
  end
```


Tout **centraliser** évite d'exploiter quoi que ce soit sur place, mais la coupure du lien arrête complètement le site. Un **socle local** permet aux postes de démarrer, aux sessions de s'ouvrir et au travail local de continuer ; les applications restent indisponibles, et cette autonomie est rarement testée. Un site **autonome** ne dépend de personne, au prix d'autant de systèmes à exploiter que de sites.

La contrainte qui décide est : *combien de temps le site peut-il rester arrêté ?* Une réponse chiffrée conduit presque directement au choix.

### À reconnaître — MPLS

Vous rencontrerez presque toujours **MPLS** sous la forme d'un service d'opérateur, qui interconnecte plusieurs sites dans un réseau privé porté par cet opérateur. Il évite de construire dix liaisons dédiées pour relier dix agences, avec des garanties de débit, de délai et de priorité que l'accès Internet ordinaire n'offre pas. « Nos agences sont sur le MPLS » désigne ce réseau étendu.

Les sites se voient comme s'ils étaient sur un même réseau privé. Mais une erreur est très courante : **un réseau privé d'opérateur n'est pas un chiffrement de bout en bout**. « Privé » signifie séparé du trafic des autres clients, pas illisible pour l'opérateur. Demandez donc quelles garanties le service apporte réellement, et s'il faut ajouter un chiffrement par-dessus. Les autres coûts sont la dépendance à un opérateur, le délai de raccordement d'un nouveau site et le prix.

### À reconnaître — SD-WAN

Il faut être précis, car la confusion est constante. **Le SD-WAN n'est pas un nouveau type de liaison. C'est une couche de pilotage, qui utilise plusieurs transports et décide lequel chaque flux emprunte, selon des politiques.**

Un site dispose souvent de plusieurs accès : un lien d'opérateur, un accès Internet, une connexion cellulaire de secours. Sans pilotage, on choisit une route par destination. Avec le SD-WAN, on choisit par application : la téléphonie sur le lien au délai le plus faible, le progiciel sur le lien d'opérateur, le web en sortie locale.

```mermaid
flowchart TB
  A["Site A"] --> S1["Équipement SD-WAN<br/>application + qualité du lien + politique"]
  S1 --> M[Lien d'opérateur]
  S1 --> I[Accès Internet]
  S1 --> G[4G ou 5G]
  M --> S2[Équipement SD-WAN]
  I --> S2
  G --> S2
  S2 --> B["Centre de données ou cloud"]
```


On le trouve dans les architectures multi-sites récentes et dans les organisations qui utilisent beaucoup de services en ligne : faire remonter au siège un trafic destiné à Internet devient absurde.

Quatre implications sont à retenir. D'abord, *il existe un plan de pilotage supplémentaire* : une architecture qui paraît avoir trois liens indépendants peut dépendre d'un contrôleur central. Ensuite, *le chemin devient dynamique*, ce qui complique le dépannage, la journalisation et le filtrage. Troisièmement, *la sortie locale contourne le centre de données*, et les contrôles centraux ne s'appliquent plus. Enfin, *le SD-WAN apporte de la connectivité et du pilotage*, et la sécurité dépend des fonctions que l'on y ajoute.

La troisième implication est la plus lourde. Elle déplace l'endroit où l'on peut agir sans que rien, sur le schéma, ne le signale. C'est ce qui a favorisé les offres dites **SASE**, qui associent ce pilotage à des contrôles de sécurité rendus dans le cloud d'un fournisseur.

| Ce que vous entendrez | Ce que cela signifie probablement | À vérifier |
|---|---|---|
| « Le site est en SD-WAN » | Plusieurs transports pilotés par une couche logique | Quels transports ? Qui décide du chemin ? |
| « On fait du breakout local » | Le trafic Internet sort directement du site | Quels contrôles restent sur ce chemin ? |
| « Ça bascule automatiquement » | Une politique choisit un autre lien | Sous quelles conditions ? Testé ? En combien de temps ? |
| « Le SD-WAN prend le meilleur lien » | Il applique des mesures et des politiques | Meilleur selon quel critère ? |

## 26.4 Le lien lui-même

Un lien unique ne protège de rien. Deux liens chez le même opérateur protègent d'une panne d'équipement, pas d'une panne de l'opérateur. Deux liens chez deux opérateurs protègent d'une panne de l'un d'eux, mais pas d'une coupure de la tranchée qu'ils partagent peut-être. Deux liens, deux opérateurs et deux arrivées physiques couvrent la plupart des cas, pour un coût nettement supérieur.

La tranchée commune n'est pas une hypothèse d'école. Deux opérateurs peuvent emprunter le même fourreau à l'entrée du bâtiment, ou louer la fibre du même propriétaire. Une pelleteuse coupe alors les deux. Demandez toujours : *les deux liens entrent-ils par le même endroit ?*

![Tourets de gaines orange destinées à recevoir de la fibre optique, sur un chantier en Allemagne](../../../../assets/architecture-des-systemes-d-information-fibre-tranchee.webp)

*Un chantier de fibre optique. Plusieurs gaines partagent souvent la même tranchée. Image : Profpcde, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Construction_site_with_large_wooden_cable_drums_and_orange_conduit_for_fibre-optic_installation,_Germany.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

### Scénario — le lien fonctionne, le site est bloqué

Le lien est au vert dans la supervision, et pourtant les utilisateurs du site ne peuvent plus travailler. On conclut à un problème réseau. En réalité, l'authentification centrale ne répond plus : le lien transporte bien les paquets, mais vers un composant en panne. Le schéma aurait dû distinguer ce qui est local de ce qui est distant. Il faut superviser *le service rendu*, et pas seulement le lien.

### Contrainte et coût

Centraliser simplifie l'exploitation et rend le site entièrement dépendant du lien. Un socle local apporte de l'autonomie, avec des composants à exploiter sur chaque site. Redonder le lien double une facture récurrente et crée souvent une fausse redondance.

### Trois tailles — les sites distants

Atelier Martin n'a qu'un site : la question ne se pose pas. HELIOMED en a trois, avec la résolution et l'annuaire en local à Nantes et à Saint-Étienne, mais des applications centralisées à Lyon ; son autonomie est partielle et n'a jamais été testée. Novaris a quarante sites et un socle local standardisé, parce que la coupure d'un lien ne doit pas arrêter un magasin.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le site est coupé » | Le lien est indisponible | Ou bien un service central l'est, ce qui n'est pas la même chose |
| « On a un lien de secours » | Un second lien existe | Même opérateur ? Même arrivée physique ? Testé ? |
| « Ils ont un DC local » | Un contrôleur d'annuaire se trouve sur le site | Depuis quand se synchronise-t-il correctement ? |
| « Ils sortent par le siège » | La sortie Internet est centralisée | Si le lien tombe, plus d'Internet non plus |
