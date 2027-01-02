---
title: Chapitre 91 — Une seule matrice d'exigences
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIV — Numérique, droit pénal et étranger
  - index.md
---

Le tableur s'appelle « conformité_V7_final_def ». Il a un onglet par texte. NIS 2 demande la double authentification, ISO aussi, DORA, HDS et PCI DSS également. Cinq lignes, cinq responsables, cinq échéances différentes. L'administrateur a reçu cinq courriels pour activer une seule fonction.

## 91.1 Retourner le tableau

On ne part plus des textes, mais de ce que l'on **fait**. Chaque ligne décrit une mesure interne, avec un seul propriétaire et une seule preuve. Les colonnes disent à quelles exigences elle répond.

| Mesure interne | Propriétaire | Preuve, fréquence | ISO 27002 | NIS 2 (art. 21) | DORA | RGPD | HDS |
|---|---|---|---|---|---|---|---|
| Double authentification sur tous les accès distants et d'administration | Responsable des infrastructures | Extraction mensuelle et liste des exceptions | 8.5, 8.2 | Famille 10 | Oui | Art. 32 | Oui, par ISO |
| Restauration complète de chaque service vital | Exploitation | Procès-verbal semestriel | 8.13, 5.30 | Famille 3 | Oui | Art. 32 | Oui, par ISO |
| Revue des accès par les métiers | Responsables métiers | Liste avec retraits, trimestrielle | 5.18 | Famille 9 | Oui | Art. 32 | Oui, par ISO |
| Clauses et suivi des fournisseurs essentiels | Achats | Contrat et revue annuelle | 5.19 à 5.22 | Famille 4 | Oui, renforcé | Art. 28 | Contrat |

L'annexe consacrée à la grande table de correspondance prolonge cet exemple sur une trentaine de mesures et huit référentiels.

## 91.2 « Correspond à » ne veut pas dire « satisfait »

C'est le piège principal. Deux exigences portent le même nom et demandent des choses différentes. Une note interne distingue donc trois degrés.

**Couvre** : la mesure suffit pour l'exigence. **Contribue** : elle y participe, et il manque quelque chose que l'on précise. **Voisine** : le sujet est le même, pas la demande.

La sauvegarde en offre un exemple. ISO demande de sauvegarder et de tester selon ses propres règles. Le ReCyF attend un test au moins annuel. DORA exige en plus que les systèmes de sauvegarde soient séparés du système source. Une seule mesure interne peut tout couvrir, si elle est calée sur la demande la plus forte, point par point.

## 91.3 Construire la matrice en quatre passes

1. **Lister les exigences** qui s'appliquent vraiment. On découpe chaque texte en phrases vérifiables. Une ligne, un verbe.
2. **Regrouper** par sujet. Trois cents lignes donnent une soixantaine de sujets.
3. **Rédiger la mesure interne** qui répond au groupe, en prenant le niveau le plus exigeant sur chaque critère : fréquence, périmètre, délai, preuve.
4. **Noter le degré de couverture**, et traiter les écarts comme un plan d'action ordinaire.

Des correspondances existent déjà, publiées par l'ANSSI, le NIST ou le CIS. Elles font gagner des semaines. On les relit tout de même avec ses propres mesures, car elles comparent des textes, pas votre entreprise.

## 91.4 La tenir à jour

Chaque exigence porte un numéro, une version, une date et un lien vers la source. Quand un texte change, on cherche les lignes concernées au lieu de tout reprendre. Un responsable unique tient l'outil. Les propriétaires des mesures n'y lisent que leurs lignes.

L'outil peut être un tableur jusqu'à quelques centaines de lignes. Le classeur d'analyse d'écart fourni avec ce cours suit cette structure. Au-delà, le chapitre 95 aide à choisir un logiciel.

## 91.5 Ce que Marine a gagné

Avant : cinq classeurs, 412 lignes, 31 personnes sollicitées. Après : 74 mesures, 19 propriétaires, une preuve chacune. L'audit HDS et l'audit ISO utilisent les mêmes pièces. Le jour où un client demande « êtes-vous conforme à tel référentiel ? », Marine ajoute une colonne et lit la réponse. Elle répond aussi, parfois : « Sur 74 mesures, 66 couvrent, 5 contribuent, 3 manquent. Voici lesquelles. » Cette franchise a fait signer plus de contrats que les « oui » d'autrefois.
