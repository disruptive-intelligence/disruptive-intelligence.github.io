---
title: Chapitre 29 — Évaluer le risque sans prophétie
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 29.1 Pourquoi la méthode habituelle grince

Une analyse de risque croise d'ordinaire une vraisemblance et une gravité. Pour un rançongiciel, on dispose de statistiques. Pour une coupure décidée par un État, il n'y en a presque pas, et chacun projette ses opinions politiques. Deux directeurs intelligents, devant la même question, répondront « jamais » et « demain ».

On s'en sort en changeant de question. Au lieu de *quelle est la probabilité ?*, on demande : ***si* cela arrivait, combien de temps tiendrions-nous, et que coûterait le fait de tenir plus longtemps ?** La réponse ne dépend plus des opinions.

## 29.2 Cinq scénarios qui couvrent presque tout

| Scénario | Exemple réel | Ce qu'il teste |
|---|---|---|
| **Coupure brutale** d'un service | Nayara, 2025 | La capacité à travailler sans lui demain matin |
| **Hausse de prix** ou changement de licence | VMware, 2024 | La crédibilité d'un départ |
| **Accès étranger aux données** | OVHcloud et la justice canadienne | Le chiffrement, le choix de l'hébergeur |
| **Pénurie** d'un composant | Nexperia, 2025 | Les stocks, la seconde source |
| **Rachat** d'un fournisseur de confiance | Solvinity, 2026 | Les clauses de sortie |

Le deuxième est de loin le plus fréquent. Une organisation qui se prépare à une hausse de prix se prépare aux trois quarts à une coupure : il lui faut dans les deux cas une solution de rechange, des données exportables et des gens qui savent s'en servir. **C'est l'argument le plus efficace devant une direction financière.**

## 29.3 Classer chaque dépendance

On note deux choses de 1 à 4.

**La criticité** : combien de temps l'activité tient-elle sans ? Plus d'un mois (1), une semaine à un mois (2), un jour à une semaine (3), moins d'un jour (4).

**La difficulté de substitution** : combien de temps faut-il pour remplacer ? Moins d'une semaine (1), moins de trois mois (2), moins d'un an (3), plus d'un an ou impossible (4).

On place ensuite chaque dépendance dans une case.

| | Facile à remplacer (1-2) | Difficile à remplacer (3-4) |
|---|---|---|
| **Critique (3-4)** | Préparer et tester le remplacement | **Agir maintenant** : seconde source, mode dégradé, plan de sortie |
| **Peu critique (1-2)** | Ne rien faire | Surveiller, négocier au renouvellement |

Dans la case « ne rien faire », il faut vraiment ne rien faire. Une politique de souveraineté qui traite l'outil de sondage comme la messagerie épuise tout le monde en six mois.

## 29.4 Rattacher à l'analyse existante

Ce travail n'appelle pas un nouveau comité. Dans la méthode **EBIOS RM** de l'ANSSI, un État étranger ou un fournisseur peut figurer parmi les sources de risque, et l'atelier 3 étudie l'écosystème des parties prenantes. Les entités soumises à NIS 2 doivent de toute façon traiter la sécurité de leur chaîne d'approvisionnement. Le cours [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) présente la méthode.

## 29.5 Le mot juste devant la direction

« Nous sommes à la merci de Washington » provoque un débat politique. « Si ce service s'arrête, nous perdons 300 000 euros par jour à partir du troisième jour, et il nous faudrait quatre mois pour le remplacer » provoque une décision. Nour Delmas a demandé à son équipe de bannir le mot *souveraineté* du dossier présenté au conseil d'administration. Il contient des durées et des montants.

> **À retenir.** On remplace la probabilité par une durée de résistance. Cinq scénarios couvrent l'essentiel, et la hausse de prix est le plus fréquent. On croise criticité et difficulté de substitution, puis l'on agit sur une seule des quatre cases.

---
