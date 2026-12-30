---
title: Cas C — Concevoir sous contrainte réelle
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - index.md
---

Comptez deux heures et demie. Vous devez produire une architecture, un registre des compromis et la liste de ce qui reste à vérifier.

## C.1 La situation

L'organisation fabrique des composants électroniques, avec 450 personnes sur deux sites. Elle veut publier un portail permettant à 80 clients de suivre leurs commandes et de télécharger des documents techniques. Voici les contraintes telles qu'elles vous sont données ; deux ne sont pas chiffrées.

```text
DISPONIBILITÉ   « Il faut que ce soit fiable »
PERFORMANCE     Non exprimée
COÛT            60 k€ d'investissement ; 1,5 personne à l'exploitation, pour tout
SÉCURITÉ        Les documents techniques relèvent de la propriété industrielle
CONFORMITÉ      Données de contact des clients
HISTOIRE        Le progiciel de gestion contient les données de commande
                (version 2019, éditeur actif, interface applicative disponible)
                Aucune zone démilitarisée. Rien n'est publié aujourd'hui.
```


## C.2 Les questions

1. Que faites-vous des deux contraintes non chiffrées ?
2. Produisez deux options, avec leurs compromis.
3. Retenez-en une et écrivez le registre.
4. Que reste-t-il à vérifier avant de s'engager ?

## C.3 Corrigé — les contraintes non chiffrées

C'est la première tâche, et la plus déterminante. Pour la disponibilité, demandez : « Si le portail est indisponible une demi-journée en semaine, que se passe-t-il ? » Pour la performance : « Combien de clients en même temps, et quelle taille de documents ? » Quatre-vingts clients qui consultent de temps en temps et quatre-vingts qui téléchargent des fichiers lourds n'appellent pas la même réponse.

Supposons pour la suite qu'une demi-journée d'arrêt soit tolérable, que les consultations soient occasionnelles et que les documents pèsent jusqu'à 50 Mo. Cette réponse écarte immédiatement une redondance complète. Elle libère le budget pour la sécurité, qui est ici la vraie contrainte forte.

## C.4 Corrigé — les deux options

| | Option A, publication directe | Option B, zone démilitarisée et copie des données |
|---|---|---|
| Composants nouveaux | Un serveur de portail | Mandataire inverse, serveur de portail, base de copie, segment, règles |
| Accès au progiciel | Le portail l'interroge directement | Le portail lit une copie, alimentée depuis l'intérieur |
| Exposition du progiciel | Atteignable depuis un serveur exposé | Jamais atteignable depuis l'extérieur |
| Investissement (scénario) | Environ 20 k€ | Environ 45 k€ |
| Exploitation (scénario) | 0,2 personne | 0,6 personne |
| Si le portail est compromis | Accès possible au progiciel de 2019 | Accès à la copie, et aux documents publiés |

```mermaid
flowchart TB
  I((Internet)) --> F1["Frontière 1"]
  F1 --> M["Mandataire inverse"]
  subgraph D["Zone démilitarisée"]
    M --> P["Portail"] --> K[("Copie : commandes<br/>et documents autorisés")]
  end
  subgraph N["Réseau interne"]
    X["Export planifié"]
    E[("Progiciel de gestion")]
    E --> X
  end
  X -- "à travers la frontière 2 :<br/>l'intérieur pousse, rien n'entre" --> K
```


**Retenu : l'option B.** La contrainte forte n'est pas la disponibilité, c'est la propriété industrielle. L'option A met un serveur exposé en relation directe avec un progiciel de 2019, sans doute l'un des composants les plus difficiles à corriger de l'organisation.

Le point de conception le plus important est la *copie des données*. Le portail ne lit pas le progiciel. Il lit une base alimentée par un export périodique, *envoyé depuis l'intérieur*. Les données ont jusqu'à une heure de retard, et il n'existe plus aucun chemin de l'extérieur vers le progiciel. C'est un compromis, et il doit être écrit.

## C.5 Corrigé — le registre des compromis

| Compromis | Privilégié | Dégradé | Conséquence acceptée | Revoir si |
|---|---|---|---|---|
| Aucune redondance du portail | Coût, exploitation | Disponibilité | Interruption jusqu'à une demi-journée | La tolérance du métier change |
| Copie au lieu d'un accès direct | Sécurité | Fraîcheur | Données à jour à une heure près | Un besoin de temps réel apparaît |
| Mandataire unique | Coût | Disponibilité | Portail injoignable s'il tombe | La disponibilité devient critique |
| Comptes clients gérés par le portail | Simplicité, indépendance de l'annuaire | Gouvernance des identités | 80 comptes à gérer, avec second facteur | Le nombre de clients dépasse 200 |
| Pas de détection avancée sur le portail | Coût | Observation | On dépend des journaux du mandataire et du portail | Le budget suivant |

Dans dix ans, quelqu'un découvrira ce portail et comprendra *pourquoi* il lit une copie. Il ne conclura pas à une incohérence.

## C.6 Corrigé — ce qui reste à vérifier

1. **L'interface du progiciel permet-elle l'export nécessaire ?** Toute l'option en dépend. La réponse appartient à l'éditeur.
2. **Quelle est la charge réelle des téléchargements ?** Elle dimensionne le lien Internet.
3. **Le lien actuel supporte-t-il un usage entrant ?** Aujourd'hui, il sert surtout à sortir.
4. **Qui exploitera le mandataire et le portail ?** 0,6 personne sur 1,5 disponible, est-ce tenable ?
5. **Les documents sont-ils tous partageables ?** Certains peuvent être couverts par un accord de confidentialité ou par des règles d'exportation. C'est au service juridique de le dire.
6. **Existe-t-il un mode dégradé ?** Un envoi manuel, par exemple, si le portail tombe.

La quatrième question peut faire échouer le projet. Une architecture qui consomme 0,6 exploitant en laisse 0,9 pour tout le reste. Si la réponse est non, il faut simplifier : un service hébergé par un tiers, ou l'option A avec ses compromis écrits.

## C.7 Le barème

| Critère | Points |
|---|---|
| Chiffrer les deux contraintes manquantes *avant* de concevoir | **25** |
| Identifier la propriété industrielle comme contrainte forte | **20** |
| Éviter l'accès direct du portail au progiciel | **20** |
| Écrire un registre complet, avec des conditions de réexamen | 15 |
| Lister ce qui reste à vérifier, dont la capacité d'exploitation | 15 |
| Ne pas en faire trop | 5 |

Une faute élimine : proposer une architecture redondée sans avoir chiffré l'interruption tolérable.

---
