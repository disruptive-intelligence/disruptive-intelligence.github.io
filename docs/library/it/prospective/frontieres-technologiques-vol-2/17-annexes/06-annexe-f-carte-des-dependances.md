---
title: Annexe F — Carte des dépendances
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Annexes
  - index.md
---

## F.1 Les dépendances entre couches

**Deux couches sont les plus transversales.** *Calculer* et *alimenter* conditionnent la grande majorité des capacités de l'atlas — quelques procédés et matériaux n'ont pas le calcul pour prérequis — et un verrou qui s'y installe se propage largement. C'est la raison pour laquelle le raccordement électrique — une entrée qui ne décrit aucune technologie — est l'un des objets les plus structurants du volume.

**Une couche est en aval de tout.** *Vérifier* ne produit aucune capacité nouvelle mais conditionne le déploiement de celles que les autres produisent. **Elle est donc fréquemment bloquante dans les déploiements critiques ou réglementés, et presque toujours traitée en dernier**, dans le volume comme dans les projets réels — ce qui est précisément le problème.

| Couche | Dépend principalement de | Conditionne |
|---|---|---|
| A — percevoir | Calculer, Alimenter | Agir, Apprendre et décider, Vérifier |
| B — calculer | Alimenter, Fabriquer | toutes |
| C — apprendre et décider | Calculer, Percevoir | Agir, Interagir |
| D — agir | Percevoir, Apprendre et décider, Alimenter, Vérifier | usages physiques |
| E — fabriquer | calculer, alimenter, matériaux | toutes les couches matérielles |
| F — alimenter | fabriquer, réseaux, raccordement | toutes |
| G — relier | calculer, alimenter, spatial | perception distribuée, autonomie |
| G-bis — plan spatial | Fabriquer, Alimenter, Relier | percevoir, positionner, relier |
| H — vérifier | Calculer, Percevoir | **le déploiement de tout le reste** |
| I — interagir | Percevoir, Calculer, Alimenter | adoption |

**Lecture.** Ce tableau ne dit pas ce qui est important, il dit **par où un blocage se propage**. Une contrainte dans *alimenter* atteint toutes les couches ; une contrainte dans *interagir* n'atteint que l'adoption.

## F.2 Les entrées-carrefour

**20 entrées servent plus d'un dossier de convergence.** Ce sont les points où un progrès se paie plusieurs fois — et où un retard coûte plusieurs fois.

| Entrée | Dossiers servis | Nb |
|---|---|:---:|
| Edge, on-device et embarqué | 38 · 39 · 40 | 3 |
| Accélérateurs de calcul spécialisés | 38 · 40 | 2 |
| Biocapteurs | 37 · 41 | 2 |
| Bioproduction | 37 · 41 | 2 |
| Calcul à faible précision | 38 · 40 | 2 |
| Calcul en mémoire | 38 · 40 | 2 |
| Caméras événementielles | 36 · 38 | 2 |
| Conception de protéines | 37 · 41 | 2 |
| Continuum cloud-edge | 38 · 40 | 2 |
| Dégradation maîtrisée | 36 · 39 | 2 |
| Détection de sortie de domaine | 36 · 39 | 2 |
| Fusion de capteurs | 36 · 39 | 2 |
| Laboratoires autonomes | 37 · 41 | 2 |
| Lidar | 36 · 39 | 2 |
| Modèles de fondation | 37 · 41 | 2 |
| Modèles du monde | 36 · 39 | 2 |
| Perception distribuée | 37 · 38 | 2 |
| Reproductibilité et réplication | 37 · 41 | 2 |
| Réseaux non terrestres | 38 · 39 | 2 |
| Sim-to-real | 36 · 39 | 2 |

**Ce que cette liste apprend.** Les carrefours ne sont pas les technologies les plus visibles : ce sont *sim-to-real*, *modèles du monde*, *fusion de capteurs*, *détection de sortie de domaine*, *edge*, *laboratoires autonomes*. **Aucune n'est un objet qu'on achète** ; toutes sont des capacités intermédiaires, ce qui explique qu'elles soient sous-discutées.

**Le cas d'*Edge, on-device et embarqué*** est isolé : c'est la seule entrée mobilisée par trois dossiers. Une contrainte sur cette entrée se propagerait à l'intelligence distribuée, à l'autonomie mobile et au couple énergie-calcul simultanément.

## F.3 Les dépendances non décidées

Cinq cas, constitués par agrégation de décisions individuellement rationnelles, sans autorité de gestion : **positionnement et temps · congestion orbitale · cryptographie déployée · identité machine · modèles de fondation tiers.** Le mécanisme est traité au chapitre 45 ; trois relèvent de l'infrastructure spatiale.

## F.4 Les entrées qui décrivent une contrainte, non un objet

**Matériaux critiques et substitution · Raccordement et files d'attente · Débris et congestion orbitale · Reproductibilité et réplication · Biosécurité · Domaine de conception opérationnelle.**

**Ce sont les entrées les plus transférables de l'atlas** : elles ne se périment pas au rythme des technologies qu'elles contraignent, et cinq d'entre elles sont majeures pour cette raison.

---
