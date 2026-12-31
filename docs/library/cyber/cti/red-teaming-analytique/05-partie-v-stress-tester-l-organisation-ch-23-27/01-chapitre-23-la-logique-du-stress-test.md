---
title: Chapitre 23 — La logique du stress-test
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie V — Stress-tester l'organisation (ch.23-27)
  - index.md
---

## Synopsis

Distinction fondamentale avec l'exercice :

- **L'exercice** (Partie IV) met en scène un scénario et observe comment l'organisation réagit.
- **Le stress-test** prend un plan ou une stratégie existante, identifie ses hypothèses implicites, et les soumet au démontage systématique par les TAS de la Partie III.

Les deux sont complémentaires : un stress-test peut précéder un exercice (« quelles hypothèses de ce plan sont les plus fragiles ? → on va tester celles-là ») ou lui succéder (« l'exercice a révélé que X ne fonctionnait pas → stress-test systématique de X »).

**Méthodologie générale du stress-test :**

1. Identifier l'objet à stress-tester (document : stratégie, plan IR, PCA, plan de com)
2. Déconstruire en hypothèses explicites et implicites
3. Pour chaque hypothèse, appliquer les TAS pertinentes : Devil's Advocacy, pre-mortem, What-If, ACH
4. Classer les hypothèses par solidité : vérifiées, plausibles non vérifiées, fragiles
5. Produire un rapport de stress-test avec recommandations

**L'écueil à éviter :** le stress-test qui se contente de lister des risques génériques sans les ancrer dans des hypothèses spécifiques du document analysé. Un stress-test qui pourrait s'appliquer à n'importe quelle organisation est un stress-test qui ne sert à rien.

## Lire un plan comme un ingénieur lit un pont

L'ingénieur ne demande pas si le pont est beau. Il cherche ce qui supporte la charge. Faites de même avec une phrase : « L'équipe d'astreinte isole le serveur dans les trente minutes. » La charge repose ici sur au moins six éléments : l'alerte est arrivée, quelqu'un l'a vue, cette personne sait quel serveur isoler, elle en a le droit, l'outil fonctionne, et l'isolement n'arrête rien d'essentiel.

Classez ensuite chaque élément.

| Hypothèse | État | Preuve ou manque |
|---|---|---|
| L'alerte arrive à l'astreinte | Vérifiée | Test réussi le mois dernier |
| L'astreinte sait identifier le serveur | Plausible | Inventaire à jour à environ 80 % |
| Elle a le droit d'isoler | **Fragile** | Aucun document ne le précise |
| L'isolement n'arrête rien d'essentiel | **Fragile** | Dépendances inconnues |

Deux lignes concentrent le travail. On n'a pas besoin de réécrire le plan ; il faut une décision signée et une carte des dépendances. Cette précision distingue un bon stress-test d'une critique générale.

## Trouver ce qui n'est pas écrit

Les hypothèses les plus dangereuses n'apparaissent pas dans le document. Quatre questions les font sortir. **Qui est absent ?** Le plan parle rarement du week-end, des vacances ou d'une épidémie. **Que se passe-t-il si deux choses arrivent ensemble ?** Chaque plan suppose généralement que tous les autres fonctionnent. **Qu'est-ce qui a changé depuis sa rédaction ?** Un déménagement vers le cloud ou une réorganisation peut l'avoir vidé de son sens. **Qui d'autre compte sur la même ressource ?** Trois plans prévoient peut-être la même salle, le même prestataire ou la même personne.

## Remettre la conclusion à l'épreuve

Terminez en vous appliquant votre propre méthode. L'hypothèse que vous jugez fragile l'est-elle réellement ? Quelqu'un possède peut-être une preuve que vous n'avez pas demandée. Envoyez la liste des points fragiles au propriétaire du plan avant toute présentation, avec une question simple : « Qu'est-ce qui nous échappe ? » Il apportera parfois une réponse solide. Plus souvent, il ajoutera deux fragilités que vous n'aviez pas vues.

> **🪞 MIRRORGATE — Épisode 23 :** Diane explique le protocole à Thomas. « On prend le plan IR. On sort un stylo rouge. On ne cherche pas ce qui nous plaît. On cherche chaque phrase qui commence par un 'en cas de' ou un 'si', et on se demande : cette hypothèse est-elle vraie ? Si elle est fausse, qu'est-ce qui casse ? »

---
