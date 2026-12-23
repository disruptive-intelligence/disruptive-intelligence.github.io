---
title: Annexe C — Grille de cotation et template de note d'analyse
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Annexes
  - index.md
---

## Grille de cotation

*(système de l'Amirauté, repris par l'OTAN, adapté à la CTI)*

**Fiabilité de la source :**

| Code | Signification | Exemples CTI |
|------|--------------|-------------|
| A | Totalement fiable | Constat technique fait soi-même, décision de justice |
| B | Généralement fiable | Éditeur CTI reconnu, base commerciale de référence |
| C | Assez fiable | Rapport chercheur indépendant, information partiellement recoupée |
| D | Pas toujours fiable | Vendeur ou acteur connu, dont certaines annonces se sont révélées fausses |
| E | Peu fiable | Source déjà prise à mentir ou à fabriquer |
| F | Non évaluable | Source inconnue, première utilisation, blog anonyme : la note par défaut |

**Crédibilité de l'information :**

| Code | Signification |
|------|--------------|
| 1 | Confirmée par des sources indépendantes |
| 2 | Probablement vraie (cohérente, logique) |
| 3 | Peut-être vraie (ni confirmée ni contredite) |
| 4 | Douteuse (possible, mais peu logique ou peu compatible avec le reste) |
| 5 | Improbable (contredit par la majorité) |
| 6 | Non évaluable |

**Échelle de probabilité, à joindre à la note.** Celle du renseignement britannique (*PHIA*), dont les intervalles laissent volontairement des trous pour éviter les fausses précisions :

| Expression | Intervalle |
|---|---|
| Presque exclu | 0 à 5 % |
| Très improbable | 10 à 20 % |
| Improbable | 25 à 35 % |
| Possible, une chance sur deux environ | 40 à 50 % |
| Probable | 55 à 75 % |
| Très probable | 80 à 90 % |
| Presque certain | 95 à 100 % |

## Template de note d'analyse

```
# NOTE D'ANALYSE — [TITRE DE L'INVESTIGATION]
## Classification : [TLP:AMBER+STRICT / TLP:AMBER / TLP:GREEN] + marquage interne
## Date : [JJ/MM/AAAA]    Version : [X.X]    Analyste(s) : [Noms]

---

## 1. RÉSUMÉ EXÉCUTIF (1 page max)
[Réponse, probabilité, confiance, ce que cela change, recommandations clés]

## 2. QUESTION ANALYTIQUE
[Formulation explicite de la question à laquelle la note répond]

## 3. FAITS ÉTABLIS
[Chaque fait coté : source (A-F), crédibilité (1-6), date de l'événement et date d'observation]

## 4. ANALYSE
### 4.1 Hypothèses concurrentes
[H1, H2, H3... avec ACH]
### 4.2 Cartographie de l'écosystème
[Graphe simplifié + description des clusters, hubs, brokers]
### 4.3 Analyse économique
[Chaîne de valeur, business model, flux financiers]
### 4.4 Évaluation de la résilience
[Points de concentration, dépendances critiques, substituabilité]

## 5. ANGLES MORTS ET LIMITES
[Ce que l'investigation n'a pas pu établir, et ce qui a été cherché en vain]

## 6. CE QUI NOUS FERAIT CHANGER D'AVIS
[Deux ou trois signaux observables, et qui les surveille]

## 7. RECOMMANDATIONS
[Classées par priorité et faisabilité, avec impact estimé]

## ANNEXES
- A : IoC techniques (hashes, domaines, IP, wallets)
- B : Graphe complet (Maltego export)
- C : Journal de collecte
- D : Correspondance MITRE ATT&CK (préciser la version)
```


## Checklist de validation avant livraison

- [ ] Tous les faits sont cotés (source + crédibilité), et aucune conclusion ne l'est
- [ ] Les hypothèses concurrentes sont formulées et testées
- [ ] Chaque conclusion porte une probabilité et un niveau de confiance, distincts
- [ ] Les angles morts sont documentés
- [ ] Le graphe tient encore quand on retire les liens faibles
- [ ] Aucune identité réelle n'est citée sans nécessité ni validation juridique
- [ ] Aucune donnée volée n'est jointe ou conservée
- [ ] Les déclarations urgentes (plainte, ANSSI, CNIL, assureur) sont parties sans attendre la note
- [ ] Les renvois croisés sont cohérents
- [ ] Le vocabulaire est harmonisé (pas de mélange affilié/opérateur, pas de confusion wallet/adresse)
- [ ] Le graphe est lisible et légendé
- [ ] Les recommandations sont actionnables (qui fait quoi, avec quels moyens)
- [ ] Le rapport est adapté au destinataire (CERT vs direction vs autorités)
- [ ] Le fil rouge (si applicable) est cohérent de bout en bout

---
