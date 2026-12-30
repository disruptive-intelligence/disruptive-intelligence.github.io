---
title: Chapitre 36 — La grille de lecture en sept passes
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VI — Lire une architecture
  - index.md
---

## 36.1 Pourquoi une méthode plutôt qu'un œil

Sans méthode, on regarde d'abord ce qui nous intéresse, ce que l'on reconnaît, ou ce qui se trouve au centre du dessin. On manque alors toujours les mêmes choses : les frontières implicites, les flux invisibles, ce qui n'a pas de doublure. Une grille apporte un ordre fixe, qui oblige à regarder ce que l'on n'aurait pas regardé.

```mermaid
flowchart TB
  A["1. LES ZONES<br/>où sont les frontières, qu'est-ce qui les matérialise ?"]
  A --> B["2. L'ENTRÉE<br/>par où arrive-t-on, de l'extérieur et de l'intérieur ?"]
  B --> C["3. LES DONNÉES<br/>où sont-elles, où vont leurs copies ?"]
  C --> D["4. L'IDENTITÉ<br/>où s'authentifie-t-on, et contre quoi ?"]
  D --> E["5. LES FLUX<br/>quel chemin suit une requête ?"]
  E --> F["6. LES RUPTURES<br/>qu'est-ce qui n'a pas de doublure ?"]
  F --> G["7. L'INVISIBLE<br/>qu'est-ce qui existe sans être dessiné ?"]
```


L'ordre compte, car chaque passe s'appuie sur les précédentes. On ne peut pas suivre un flux sans connaître les frontières, ni trouver les points de rupture sans avoir suivi les flux. Quand vous débutez, gardez-le tel quel.

## 36.2 Les sept passes, en détail

**Première passe, les zones.** Comptez-les et comparez-les aux six zones de référence du [chapitre 5](../01-partie-i-lire-un-systeme-d-information/05-chapitre-5-les-grandes-zones.md). Pour chaque frontière, demandez ce qui la matérialise : un filtrage, une segmentation, ou rien. Cherchez la seconde frontière après la zone démilitarisée. Repérez les composants à cheval sur deux zones, qui sont soit des frontières assumées, soit des brèches.

**Deuxième passe, l'entrée.** Il y en a trois à chercher, pas une seule. Celle de l'utilisateur externe est en général dessinée. Celle de l'utilisateur interne est souvent plus courte, et moins contrôlée. Celle de l'administrateur manque presque toujours.

**Troisième passe, les données.** Appliquez le cycle du [§32.1](../05-partie-v-les-flux/04-chapitre-32-suivre-une-donnee.md#321-le-cycle-complet) : base, répliques, sauvegardes, recette, exports, rapports. La question utile n'est pas « où sont-elles stockées ? », mais « en combien d'endroits existent-elles ? ».

**Quatrième passe, l'identité.** Contre quel composant s'authentifie-t-on : un annuaire, un fournisseur d'identité, ou la base de l'application ? Combien de fois sur un même parcours ? Que se passe-t-il si ce composant tombe ?

**Cinquième passe, les flux.** Déroulez les douze étapes du [§29.1](../05-partie-v-les-flux/01-chapitre-29-suivre-une-requete.md#291-les-douze-etapes-dune-requete-ordinaire), en distinguant les trois familles. C'est la passe la plus longue et la plus productive.

**Sixième passe, les ruptures.** Quels composants sont uniques ? Un rôle dessiné une fois peut correspondre à plusieurs machines. Les exemplaires sont-ils sur des hôtes différents ? La bascule a-t-elle été testée ? Où sont les sessions ?

**Septième passe, l'invisible.** Parcourez systématiquement la liste de l'annexe H : résolution de noms, annuaire, horloge, administration, sauvegardes, postes, services en ligne, liens avec les partenaires, certificats, versions, date du schéma.

## 36.3 Une lecture entièrement déroulée

Une méthode ne s'apprend pas en la lisant. Voici les sept passes appliquées au schéma 1.1, telles qu'un lecteur exercé les conduirait, avec ses hésitations.

### Première passe — Les zones

« Je compte trois zones dessinées : la zone démilitarisée, l'interne et l'industriel. J'ajoute l'extérieur, qui est implicite, et la bordure, avec les deux pare-feu. Cela fait cinq. La première frontière est matérialisée. La seconde, entre la zone démilitarisée et l'interne, n'est pas dessinée. Soit elle existe sans être représentée, soit elle n'existe pas. C'est ma première question. Le site industriel n'a qu'un lien. Par quoi passe-t-il ? Rien ne l'indique. Deuxième question. »

*Constat :* cinq zones, une seule frontière matérialisée sur trois, deux questions.

### Deuxième passe — L'entrée

« Pour l'utilisateur externe, c'est clair : Internet, pare-feu, mandataire. Pour l'utilisateur interne, rien n'est dessiné : les postes n'apparaissent pas. Or une grande partie des flux part de là. Et selon ce que répond la résolution interne, ils atteignent peut-être le serveur web sans passer par le mandataire. Troisième question. Pour l'administrateur, aucun chemin. Quatrième question, et c'est celle qui compte le plus. »

*Constat :* une entrée sur trois est dessinée.

### Troisième passe — Les données

« Je vois une base, un serveur de fichiers et une sauvegarde. Mais où sont les copies ? Répliques, recette, exports, rapports : rien. Cinquième question. Quant à la sauvegarde, elle atteint la base, mais par où, et avec quel compte ? Sixième question. »

*Constat :* trois emplacements dessinés, nombre réel inconnu.

### Quatrième passe — L'identité

« L'annuaire est dessiné, mais aucun trait ne s'y connecte. C'est le cas typique : tout s'y connecte, rien ne le montre. Combien y a-t-il de contrôleurs ? Un seul apparaît. S'il est vraiment seul, c'est un point de rupture majeur. S'il y en a deux, sont-ils sur des hôtes différents ? Septième question. Où s'authentifie-t-on, au mandataire ou dans l'application ? La réponse change ce que traverse un poste interne. Huitième question. »

*Constat :* un composant dessiné, aucune relation, deux questions.

### Cinquième passe — Les flux

« Je suis une requête externe : sur les douze étapes, j'en retrouve à peu près la moitié. Je suis une requête interne : le chemin est plus court, et aucun des contrôles du mandataire ne s'y applique. Je suis une authentification : elle n'est pas dessinée. Je suis un journal : la collecte n'est pas sur le schéma. »

*Constat :* sur quatre flux suivis, un seul est dessiné, et en partie.

### Sixième passe — Les ruptures

« Composants uniques dessinés : l'applicatif, la base et peut-être le mandataire. Composants uniques non dessinés : la résolution de noms, l'annuaire, les certificats. Redondance apparente : trois serveurs web. Sont-ils sur des hôtes différents ? Où vivent les sessions ? Sans réponse, je ne peux pas conclure. Neuvième et dixième questions. »

*Constat :* trois ruptures visibles, trois invisibles, une redondance non vérifiable.

### Septième passe — L'invisible

« Je parcours la liste. Sont absents : la résolution de noms, l'horloge, les chemins d'administration, les postes, les postes des prestataires, les services en ligne, les liens avec les partenaires, les certificats, la recette, la collecte des journaux, les versions et la date du schéma. L'annuaire est présent, mais n'est relié à rien. La sauvegarde est présente, sans son chemin. »

*Constat :* douze éléments absents sur quatorze.

### Le rendu, en une page

```text
ARCHITECTURE : HELIOMED        DATE DU SCHÉMA : mars 2023 (non indiquée)
LU PAR : ...                   DATE DE LECTURE : ...

ZONES        5, dont 1 frontière matérialisée sur 3
             frontière DMZ vers interne : NON REPRÉSENTÉE
ENTRÉES      externe : oui     interne : non     administration : non
DONNÉES      3 emplacements dessinés, nombre réel inconnu
IDENTITÉ     1 annuaire dessiné, 0 relation, contrôleurs : nombre inconnu
FLUX         requête externe : visible en partie
             3 autres flux suivis : aucun dessiné
RUPTURES     3 visibles, 3 invisibles, 1 redondance non vérifiable
INVISIBLE    12 éléments absents sur 14

LES TROIS QUESTIONS À POSER À L'AUTEUR
  1. Existe-t-il un filtrage entre la DMZ et le réseau interne ?
     Si non, ce n'est pas une DMZ.
  2. Depuis quels postes administre-t-on ces serveurs ?
     C'est le chemin le plus court vers la compromission totale.
  3. Les trois serveurs web sont-ils sur des hôtes différents,
     et où vivent les sessions ?
     Sinon, la redondance affichée ne protège pas.
```


Le lecteur a relevé dix questions et n'en pose que trois. C'est délibéré. Une liste de dix remarques est reçue comme un jugement global ; quelques questions bien choisies sont reçues comme une contribution. Les sept autres attendront. Le [chapitre 49](../09-partie-ix-concevoir/04-chapitre-49-critiquer-une-architecture.md) y reviendra.

Cette lecture demande environ une heure, sans aucun accès technique, sans documentation et sans réunion.

## 36.4 Le rendu d'une lecture

Une lecture produit un document d'une page, pas une opinion. En voici le modèle vierge :

```text
ARCHITECTURE :                 DATE DU SCHÉMA :
LU PAR :                       DATE DE LECTURE :

ZONES        nombre :          frontières matérialisées :
                               frontières seulement dessinées :
ENTRÉES      externe :         interne :         administration :
DONNÉES      en combien d'endroits :
IDENTITÉ     contre quoi :     si indisponible :
FLUX         requête type :    étapes invisibles :
RUPTURES     identifiées :     dont invisibles :
INVISIBLE    éléments absents du schéma :

LES TROIS QUESTIONS À POSER À L'AUTEUR
  1.
  2.
  3.
```


La dernière section est la plus utile. Une lecture se termine par des *questions*, et non par un verdict. C'est aussi ce qui la rend acceptable pour ceux qui ont conçu l'architecture.

Comptez une heure pour une architecture simple, et une demi-journée pour un système réel. Une lecture bâclée en dix minutes produit exactement les jugements naïfs du [chapitre 4](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md).

### Questions de vérification

1. Pourquoi la passe des ruptures vient-elle après celle des flux ?
2. Quelles sont les trois entrées à chercher sur un schéma ?
3. Pourquoi terminer par trois questions plutôt que par dix constats ?
