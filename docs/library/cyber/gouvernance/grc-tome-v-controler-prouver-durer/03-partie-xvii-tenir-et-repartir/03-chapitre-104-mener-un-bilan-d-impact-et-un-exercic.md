---
title: Chapitre 104 — Mener un bilan d'impact et un exercice de continuité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XVII — Tenir et repartir
  - index.md
---

« Quel est le délai maximal d'interruption de votre service ? » demande le formulaire. Réponse reçue de onze services sur douze : « Zéro. » Le douzième n'a pas répondu, parce qu'il était en panne.

## 104.1 L'entretien de bilan d'impact

On ne demande pas un délai. On raconte une panne, heure par heure.

- « Il est 9 heures, l'application est morte. Que fait l'équipe ? »
- « Il est midi. Qui s'inquiète ? »
- « Demain matin, toujours rien. Quel client appelle ? Que lui dites-vous ? »
- « Vendredi. Qu'est-ce qui est devenu irréparable ? »

L'heure où la voix change est le vrai délai. On demande aussi le **calendrier** : la paie le 25, la clôture en décembre, les inscriptions en juin. Un service tranquille onze mois sur douze peut devenir vital le douzième.

On recueille enfin les **besoins minimaux** : combien de personnes, quels documents, quels fournisseurs, quel contournement déjà utilisé. Les équipes ont presque toujours une astuce que personne n'a écrite.

## 104.2 Mettre les réponses ensemble

On confronte les délais demandés aux délais **possibles**, et l'on suit les dépendances.

| Activité | Tenable | Demande de reprise | Dépend de | Reprise réelle mesurée | Écart |
|---|---|---|---|---|---|
| Dossiers des patients | 8 h | 4 h | Annuaire, réseau, base | 6 h 40 | **Oui** |
| Paie | 5 jours, 24 h autour du 25 | 2 jours | Éditeur en ligne | Inconnue | **À mesurer** |
| Annuaire | — | 2 h | Matériel, sauvegarde | 9 h | **Grave** |

![Barres : annuaire demandé 2 heures et mesuré 9, dossiers demandés 4 et mesurés 6,7](../../../../assets/grc-tome-v-controler-prouver-durer-grc-reprise.svg)

*Un délai écrit dans un plan n'est qu'un souhait tant qu'on ne l'a pas chronométré.*

L'annuaire n'avait été cité par aucun métier. Il commande pourtant tout le reste. Le bilan d'impact a rempli son rôle : montrer ce que chacun tenait pour acquis.

## 104.3 Écrire un plan par les gestes

Chaque service critique reçoit deux pages. Comment travailler **sans** : formulaires papier, téléphone, priorités, activités que l'on suspend. Et comment **revenir** : dans quel ordre, qui vérifie, comment ressaisir ce qui a été fait sur papier. La ressaisie est toujours oubliée. Après deux jours de panne, elle peut en demander cinq.

## 104.4 Une progression d'exercices

| Étape | Durée | Ce que l'on apprend |
|---|---|---|
| **Relecture à voix haute** | 45 min | Le plan est incompréhensible, et on le corrige |
| **Appel de test** | 10 min | Trois numéros sur huit ne répondent plus |
| **Exercice sur table** | 2 h | Qui décide, et avec quelle information |
| **Essai technique** | 1 jour | Le temps réel de restauration |
| **Journée sans l'outil** | 1 jour | Le mode papier fonctionne-t-il ? |
| **Exercice complet** | 1 à 2 jours | L'ensemble, avec la fatigue |

On ne saute pas les étapes. Un exercice complet avec un plan jamais relu produit du désordre et aucune leçon.

## 104.5 Préparer un exercice sur table

On choisit **un** objectif. « Vérifier que l'équipe de nuit sait décider d'arrêter le service » est un objectif. « Tester la résilience » n'en est pas un. On écrit ensuite un scénario simple, sept à dix **messages** à distribuer dans le temps, et la liste de ce que l'on veut observer.

Trois rôles : un animateur, un observateur qui note, des participants. On annonce la règle : « Nous testons le plan, pas les personnes. » Chaque message commence par « EXERCICE ». Un jour, quelqu'un a pris un message fictif pour un vrai et a prévenu un client.

## 104.6 Apprendre vraiment

Le retour se fait à chaud, pendant vingt minutes : ce qui a marché, ce qui a bloqué, ce qui nous a surpris. Puis à froid, une semaine après, avec **trois** actions au plus, un nom et une date. Trente recommandations meurent ensemble. Trois ont une chance.

L'exercice suivant commence par les vérifier. Chez Néoforma, le premier a révélé que le plan de reprise se trouvait sur le serveur à reprendre. Le deuxième, que la version papier datait de l'année précédente. Au troisième, la reprise a pris 3 heures 50.
