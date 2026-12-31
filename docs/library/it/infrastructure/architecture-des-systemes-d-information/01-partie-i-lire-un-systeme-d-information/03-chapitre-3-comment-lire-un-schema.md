---
title: Chapitre 3 — Comment lire un schéma
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

On apprend rarement à lire un schéma d'architecture ; on suppose que c'est évident. Ce ne l'est pas. Ce chapitre est l'un des plus utiles du cours, parce qu'il s'applique à tous les schémas, y compris à ceux que vous dessinerez.

## 3.1 Ce qu'une boîte représente

Une boîte peut représenter cinq choses différentes, et le plus souvent rien ne l'indique.

- Une **machine**, physique ou virtuelle. On la devine à un nom d'hôte ou à la mention d'un système.
- Un **rôle** : « serveur web », sans dire combien. Le nom est générique.
- Un **groupe** : trois machines dessinées en une. Un nombre ou des boîtes empilées le signalent.
- Un **service**, c'est-à-dire un ensemble de composants. Il porte un nom métier et se trouve souvent isolé.
- Un **fournisseur externe**, vu comme une boîte noire. Il porte un nom commercial et se place en bordure.

La confusion la plus coûteuse consiste à lire un rôle comme une machine. « Serveur web » ne dit pas s'il y en a un ou douze, et ne dit donc pas s'il s'agit d'un point de rupture. Devant toute boîte, demandez : *combien y en a-t-il réellement, et que se passe-t-il si l'un tombe ?*

## 3.2 Ce qu'un trait représente

Un trait est encore plus ambigu qu'une boîte. Il peut figurer un **câble**, sur les schémas physiques ; un **flux**, sur les schémas de flux ; une **relation logique** du type « dépend de » ou « appartient à » ; une **adjacence réseau**, qui signifie seulement « peut joindre » ; ou bien **rien de précis**, parce que le dessinateur a relié deux choses voisines. Ce dernier cas est plus fréquent qu'on ne le croit.

Trois questions permettent de s'y retrouver :

1. Qui prend l'initiative de l'échange ? Le sens compte, et il est rarement fléché.
2. Qu'est-ce qui circule, et à quelle famille de flux cela appartient-il ?
3. Est-ce permis, ou seulement possible ?

La troisième est la plus importante en sécurité. Un trait indique souvent une possibilité technique, pas une autorisation. Deux machines placées dans le même segment peuvent se parler, que ce soit voulu ou non.

## 3.3 Les quatre vues d'un même système

Une architecture ne tient pas dans un seul schéma. Il en faut au moins quatre, et les confondre est une source d'erreur permanente.

La **vue physique** montre les machines, les câbles, les baies et les sites, mais pas ce qui s'exécute dessus. L'équipe d'infrastructure la produit. La **vue logique** montre les rôles, les zones et les relations, mais cache le nombre réel de machines ; c'est celle des architectes. La **vue de flux** montre ce qui circule, dans quel sens et avec quel protocole, sans rien dire de la topologie matérielle ; elle vient des équipes réseau et sécurité. La **vue service**, enfin, montre ce qui produit une valeur métier et cache presque toute la technique ; elle sert aux métiers et à la continuité d'activité.

Voici le même système, une application de suivi médical à distance, dans les quatre vues :

```text
VUE PHYSIQUE   3 machines dans la baie B12, site de Lyon

VUE LOGIQUE    serveurs web ──► applicatif ──► base

VUE DE FLUX    poste ──443──► reverse proxy ──8080──► web
               applicatif ──1433──► base
               applicatif ──389──► annuaire          (dépendance)

VUE SERVICE    « Télésuivi HelioLink », disponible jour et nuit
               dépend de : authentification, base, réseau de Lyon
```


La vue service ne mentionne aucune machine, et la vue physique ne mentionne aucun service. Aucune des deux ne ment : elles répondent à deux questions différentes. Remarquez aussi que l'annuaire n'apparaît que dans la vue de flux. C'est ce qui la rend si utile en sécurité, et c'est malheureusement la plus rare dans les organisations.

En France, l'ANSSI propose dans son guide de cartographie un découpage plus fin, qui va de l'écosystème et des processus métier jusqu'à l'infrastructure physique, en passant par les applications, l'administration et l'infrastructure logique[^c3-carto]. Le principe est le même : une vue par question.

## 3.4 Ce qui n'est jamais dessiné

Cette liste est la plus utile du chapitre. Elle compte onze éléments, que le [chapitre 50](../09-partie-ix-concevoir/05-chapitre-50-ce-qu-un-schema-ne-dira-jamais.md) reprendra.

| Ce qui manque presque toujours | Pourquoi | Conséquence |
|---|---|---|
| **Le DNS** (résolution de noms) | Tout le monde s'y connecte, le schéma serait illisible | Sa panne paraît inexplicable |
| **L'annuaire** | Même raison | On sous-estime son caractère critique |
| **La synchronisation d'horloge** | On la considère comme acquise | Une dérive provoque des rejets d'authentification incompréhensibles |
| **Les chemins d'administration** | Ils ne servent pas le métier | Ce sont souvent les plus sensibles, voir le chapitre 27 |
| **Les sauvegardes** | Elles ne participent pas au service courant | On découvre en incident qu'elles passent par un chemin non protégé |
| **Les postes de travail** | Trop nombreux | Beaucoup d'incidents commencent là, voir le chapitre 6 |
| **Les services en ligne** | Ils ne sont pas « chez nous » | Une partie du système est oubliée, voir le chapitre 38 |
| **Les liens avec des partenaires** | Anciens, oubliés | Des portes restent ouvertes sans surveillance |
| **Les certificats et leur autorité** | Invisibles tant que tout marche | Une expiration arrête un service sans prévenir |
| **Le temps** | Un schéma est un instantané | On ne voit ni l'histoire ni les migrations en cours |
| **Les versions** | Elles alourdiraient le dessin | On ne peut pas raisonner sur l'obsolescence |

Il y a un exercice à faire une fois dans sa carrière. Prenez le schéma de votre organisation et dessinez au crayon ces onze éléments. En quelques minutes, la page devient illisible. C'est pour cela qu'ils ne sont pas dessinés, et c'est pour cela qu'il faut savoir qu'ils existent.

## 3.5 Les conventions courantes

Il existe des langages normalisés pour modéliser une architecture, comme ArchiMate ou UML, mais la plupart des schémas que l'on vous montrera n'en suivent aucun. Quelques habitudes reviennent pourtant.

En général, le haut représente l'extérieur et le bas les données : Internet se trouve en haut de la page, la base au fond. Un nuage figure ce que l'on ne maîtrise pas ou ce que l'on ne détaille pas. Des boîtes empilées signalent plusieurs exemplaires du même rôle. Un trait pointillé désigne un flux logique, une relation ou un lien non permanent. Une double ligne indique une redondance ou un lien à haut débit. Un composant dessiné à cheval sur deux zones traverse une frontière, et c'est toujours un point d'attention.

Aucune de ces habitudes n'est garantie. Devant un schéma inconnu, la première question est donc : *y a-t-il une légende ?* S'il n'y en a pas, ce qui est très répandu, traitez ces conventions comme des hypothèses à vérifier.

## 3.6 🔬 Mini-lab 2 — Un schéma à cinq boîtes

L'objectif est de lire un schéma minimal et de formuler ce qu'il ne dit pas. Comptez vingt-cinq minutes.

![Un schéma réduit à cinq éléments reliés par des traits](../../../../assets/architecture-des-systemes-d-information-ch03-cinq-boites.svg){ width="805" }

*Le schéma à commenter.*

1. Combien de machines ce schéma représente-t-il ?
2. De quelle vue s'agit-il ?
3. Que se passe-t-il si le serveur web tombe ?
4. Citez cinq choses qui manquent.
5. Entre la base et la sauvegarde, qui prend l'initiative de l'échange ?

**Corrigé**

*Première question : on ne sait pas.* Chaque boîte peut être une machine, un rôle ou un groupe, et rien ne l'indique. C'est la bonne réponse, et c'est la première question à poser à l'auteur du schéma.

*Deuxième question : une vue logique, probablement.* Il n'y a ni protocole, ni adresse, ni site ; ce n'est donc ni une vue physique ni une vue de flux. Aucun nom métier n'apparaît, ce qui écarte la vue service.

*Troisième question : on ne sait pas non plus.* Si le serveur web est unique, le service s'arrête. S'il représente un groupe, il ne se passe peut-être rien. Le schéma ne permet pas de répondre à la question la plus importante qu'on puisse lui poser.

*Quatrième question.* Il manque au moins la résolution de noms, sans laquelle personne n'atteint le serveur ; l'authentification, dont on ne sait pas où elle se fait ; les chemins d'administration ; les postes des utilisateurs internes ; les protocoles et le sens des flux ; la journalisation et la supervision ; les certificats, qui diraient si le flux est chiffré ; et le nombre d'exemplaires de chaque élément.

*Cinquième question : le plus souvent, c'est la sauvegarde qui prend l'initiative.* Le serveur de sauvegarde, ou l'agent qu'il pilote, vient lire la base. Le sens de lecture du schéma suggère l'inverse. La différence est importante, car si la sauvegarde vient chercher les données, elle possède un accès à la base, donc à tout son contenu. Le trait ne dit rien du sens, et le sens change tout.

Deux erreurs sont attendues. La première est de répondre « cinq machines » : le schéma ne le dit pas, et l'admettre est justement la compétence visée. La seconde est d'affirmer que le service s'arrête à la troisième question. C'est probable, ce n'est pas établi, et toute la différence est là.

## 3.7 🔴 FIL ROUGE — décembre 2025 : ce que le schéma ne dit pas

Amélie applique au schéma 1.1 la liste du §3.4, puis demande à Malik de confirmer.

| Élément absent | Existe-t-il ? | Réponse de Malik |
|---|---|---|
| DNS (résolution de noms) | Oui, deux serveurs | « On ne les dessine jamais » |
| Synchronisation d'horloge | Oui | « Je n'y avais jamais pensé » |
| Chemins d'administration | Oui | « On passe par le réseau d'admin, il n'est pas sur ce schéma » |
| Postes de travail | 620 | « Ils sont partout, ça n'aurait pas de sens de les dessiner » |
| Services en ligne | « Une trentaine ? » | « Là, je ne sais pas. Ce n'est pas moi qui les gère » |
| Sauvegarde | Oui | « Elle est dessinée, mais son chemin ne l'est pas » |
| Site de Nantes | Oui | « Il n'est pas sur ce schéma. C'est un oubli » |

Deux réponses comptent plus que les autres. « Je ne sais pas », à propos des services en ligne, désigne un périmètre entier que personne ne suit ; ce sera l'un des points les plus coûteux de la mission d'Amélie. « C'est un oubli », à propos de Nantes, révèle que le schéma officiel du groupe ne mentionne pas l'un de ses trois sites, depuis mars 2023.

Amélie note : *le schéma n'est pas faux. Il est incomplet, et personne ne sait de combien. C'est exactement le problème que je suis censée résoudre.*

## Synthèse mentale du chapitre 3

Une boîte peut représenter une machine, un rôle, un groupe, un service ou un fournisseur. L'erreur coûteuse est de lire un rôle comme une machine, parce qu'elle empêche de savoir s'il s'agit d'un point de rupture. Un trait est plus ambigu encore, et trois questions l'éclaircissent : qui prend l'initiative, qu'est-ce qui circule, est-ce permis ou seulement possible ?

Il faut quatre vues pour représenter un système : physique, logique, de flux et service. Aucune ne ment, elles répondent à des questions différentes. La vue de flux est la seule à faire apparaître les dépendances. Enfin, onze éléments ne sont presque jamais dessinés, parce que le schéma deviendrait illisible ; il faut donc les avoir en tête.

**Questions de vérification**

1. Un schéma porte une boîte « serveur web ». Quelles questions posez-vous avant d'en tirer une conclusion sur la disponibilité ?
2. Un trait relie une base de données à une sauvegarde. Pourquoi le sens compte-t-il, et qu'implique chaque réponse ?
3. Citez cinq éléments qui figurent rarement sur un schéma d'architecture, et l'effet de leur absence.

[^c3-carto]: ANSSI, *Cartographie du système d'information : guide d'élaboration en 5 étapes*, 2018. https://messervices.cyber.gouv.fr/guides/cartographie-du-systeme-dinformation
