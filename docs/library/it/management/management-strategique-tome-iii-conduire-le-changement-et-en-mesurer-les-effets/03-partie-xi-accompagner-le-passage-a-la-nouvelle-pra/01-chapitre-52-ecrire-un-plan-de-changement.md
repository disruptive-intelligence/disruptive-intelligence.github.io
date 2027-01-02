---
title: Chapitre 52 — Écrire un plan de changement
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie XI — Accompagner le passage à la nouvelle pratique
  - index.md
---

## 52.1 Quarante-trois lignes

M14. On vous remet le « plan de conduite du changement » d'un projet précédent, comme modèle. Il compte quarante-trois lignes : *newsletter n° 1, affiche, vidéo du directeur, webinaire, newsletter n° 2, tasses.* Chaque ligne a une date et un responsable. Tout est coché.

Vous demandez ce que ce projet a changé. On vous montre une tasse.

Que manque-t-il à ces quarante-trois lignes ?

## 52.2 Une action répond à quelque chose

Un plan d'activités énumère ce que l'on va faire. Un **plan de changement** énonce ce que l'on espère obtenir, et pourquoi l'action choisie y mènerait. Chaque ligne se lit comme une petite hypothèse.

> *Parce que* nous avons observé **une difficulté**, *nous faisons* **une action**, avec **ces moyens**, *et nous saurons que cela marche si* **un signe** apparaît **à cette date** ; *sinon,* **nous changerons ceci**.

La newsletter disparaît dès la première case : à quelle difficulté observée répond-elle ?

Voici quatre lignes du plan d'HELIOMED, qui en compte onze.

| Difficulté observée | Public | Action | Moyens | Signe attendu | Si le signe n'apparaît pas |
|---|---|---|---|---|---|
| Six échecs identiques : pompe non répertoriée | Nuit, 9 personnes | Dossier provisoire, règle écrite avec elles, exercice | 2 j. de Calyx, 6 h par personne | 10 scénarios sur 12, avant la bascule | Doublage de nuit |
| Saisie non payée | Prestataires | Avenant : 5 min payées par intervention | Environ 9 k€ par an | 90 % des fiches complètes à M21 | Revoir ce que l'on demande de saisir |
| « On ne sait plus qui appeler » | Tous les techniciens | Un numéro unique, tenu par Bastien et deux collègues | 2 après-midi par semaine | Moins de 10 min d'attente | Ajouter une personne |
| Denis informé quatre jours avant son équipe | 6 chefs d'équipe | Une heure entre eux, avant chaque annonce | 1 h par quinzaine | Ils apportent des questions | Les voir un par un |

La dernière colonne transforme le document. Elle fait du plan un instrument de pilotage, et elle autorise à se tromper.

## 52.3 Combien cela coûte

« Prévoyez 15 % du budget pour la conduite du changement » circule partout. Ce pourcentage n'a pas de fondement établi. Un petit logiciel qui transforme un métier demande plus d'accompagnement que de développement. Une grosse migration invisible n'en demande presque pas.

On calcule donc à partir des lignes, en comptant **tout le temps demandé aux équipes**.

| Poste | Calcul | k€ |
|---|---|---:|
| Temps des techniciens (74 × 9 h à 38 €) | exercices, simulations, pratique | 25 |
| Remplacement pendant ce temps | renfort de deux personnes, 6 semaines | 22 |
| Relais (Bastien et deux collègues) | 3 × 8 h × 26 semaines à 38 € | 24 |
| Prestataires | 60 personnes × 3 h à 45 € | 8 |
| Animation, supports | | 11 |
| **Total** | | **90** |

Le dossier d'investissement prévoyait 50 k€ de formation et 30 k€ de renfort. Il manque une dizaine de milliers d'euros, et surtout l'essentiel est du **temps interne**, qui n'apparaissait nulle part. Dites-le. Un temps que personne n'a compté sera pris sur les soirées.

## 52.4 Planifier sans figer

Certains défendent un plan complet, approuvé au début : il sécurise les moyens et rassure la direction. D'autres ne veulent qu'une direction et des ajustements : un plan détaillé sur douze mois sera faux dès le deuxième.

On peut tenir les deux en variant la précision. Les **quatre prochaines semaines** sont détaillées, avec des noms. Les **trois mois suivants** sont en grandes lignes. **Au-delà**, on écrit des questions : *comment intégrerons-nous les nouveaux arrivants ?* Une revue toutes les deux semaines décide de garder, corriger ou abandonner chaque action.

Le mot important est *abandonner*. Un plan qui ne perd jamais de lignes n'est pas piloté.

```mermaid
flowchart TD
    O["Difficulté observée"] --> H["Explication, et sa rivale"]
    H --> A["Action, moyens, responsable"]
    A --> S{"À la date prévue,<br/>le signe est-il là ?"}
    S -- oui --> K["Arrêter le soutien progressivement"]
    S -- non --> R{"L'action a-t-elle<br/>vraiment eu lieu ?"}
    R -- non --> M["Problème de moyens ou de temps"]
    R -- oui --> N["Problème d'explication : revenir à l'observation"]
    M --> A
    N --> H
```


*La question du bas évite une erreur classique : conclure qu'une action est inefficace alors que personne n'a eu le temps de la faire.*

## 52.5 Une méthode : le plan sur une page

1. Reprenez les **contradictions** du chapitre 47 et les **explications** de l'atelier 9. Ce sont vos lignes.
2. Classez-les selon le danger, puis selon la date limite.
3. Gardez-en **douze au plus**.
4. Pour chaque action, écrivez le signe *avant* de choisir l'action.
5. Ajoutez, en haut de la page, **ce que l'on arrête** pour dégager le temps.
6. Faites-la lire par quelqu'un de chaque public, avec une seule question : *« Cela changerait-il quelque chose pour vous ? »*

**Là où la méthode se retourne.** Une page peut masquer un problème qui n'est pas d'accompagnement. Si la moitié des lignes répare un défaut de l'outil, corrigez l'outil. Un plan très soigné peut aussi donner bonne conscience : tout le monde a reçu un soutien pour supporter une mauvaise idée. Chez Atelier Martin, le plan est oral. Il contient pourtant les éléments essentiels : *« Si à la Toussaint les devis ne sont pas plus rapides, on arrête, et je m'excuserai. »*

## 52.6 Exercice : réécrire trois lignes

Transformez ces actions en lignes complètes, ou supprimez-les.

1. « Envoyer un guide de 24 pages à tous les agents. »
2. « Organiser un petit-déjeuner de lancement. »
3. « Nommer 15 ambassadeurs. »

Vous savez que les agents appellent le support parce qu'ils ne trouvent pas comment corriger une saisie erronée (38 % des appels), que le site de Nantes travaille en horaires décalés et que les ambassadeurs du projet précédent n'avaient reçu aucun temps.

??? success "Corrigé"

    **1.** *Difficulté :* 38 % des appels concernent la correction d'une saisie. *Action :* un bouton « corriger », ou à défaut une fiche de cinq lignes affichée à l'endroit où l'erreur apparaît. *Signe :* ces appels passent sous 15 % en un mois. *Sinon :* regarder trois personnes corriger une erreur. Le guide de 24 pages disparaît.

    **2.** À supprimer, ou à justifier. Un moment convivial peut avoir une vraie raison, comme réunir des équipes qui ne se connaissent pas. Il faut alors l'écrire ainsi, et prévoir un horaire pour les équipes décalées. Sinon, on aura fêté le projet sans elles.

    **3.** *Difficulté :* les agents ne savent pas à qui demander près de leur poste. *Action :* quatre relais, choisis par leurs collègues, avec quatre heures par semaine retirées de leur charge. *Signe :* ils sont réellement sollicités. *Sinon :* demander pourquoi. Quinze sans temps valent moins que quatre avec.

    **Erreur fréquente.** Garder les trois actions et leur inventer une difficulté après coup.

## 52.7 À retenir

Chaque ligne d'un plan relie une difficulté observée à une action et à un signe. On écrit ce que l'on fera si le signe n'apparaît pas. Le coût principal est le temps des équipes ; aucun pourcentage général ne le remplace. On détaille quatre semaines, pas douze mois. Un plan vivant perd des lignes.

**Question de transfert.** Dans votre programme de sensibilisation, quelle action répond à une difficulté que vous avez observée vous-même ?

**Pour continuer.** Chapitre 53 pour la communication, chapitre 54 pour la formation, chapitre 57 pour le temps disponible.

**Bibliographie commentée.** *Synthèse :* Rousseau et ten Have, 2022 (chapitre 42), proposent d'agir en continu et de collecter des retours tout au long du changement, ce qui inspire la revue bimensuelle. *Méthode voisine :* la théorie du changement, présentée au chapitre 16 et développée dans le *Magenta Book* britannique.

---
