---
title: 'Chapitre 33 — Cas complet : mise en conformité NIS 2 pour un opérateur'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

*Un opérateur de services postaux, 3 000 salariés, un système d'information réparti sur 150 sites.*

## 33.1 Établir son statut

La taille ferait penser à une entité essentielle. Pourtant, les services postaux appartiennent aux secteurs critiques et non hautement critiques : l'opérateur est donc une entité **importante**, quelle que soit sa taille. Il est soumis aux objectifs 1 à 15 de ReCyF et peut être contrôlé sur la base d'indices. Une de ses filiales, qui exploite un datacenter pour des clients extérieurs, relève en revanche de l'infrastructure numérique et du règlement d'exécution européen. Le groupe conduit donc deux analyses.

## 33.2 Mesurer l'écart

L'analyse compare l'existant aux quinze objectifs, avec une preuve par affirmation. Le résultat est de 60 %. Les bonnes surprises viennent des accès physiques et de la continuité, cultivés de longue date dans ce métier. Les écarts portent sur l'inventaire des 150 sites, les comptes d'administration partagés, la gestion des prestataires et l'absence de processus de notification.

## 33.3 Le plan en cinq chantiers

| Chantier | Contenu | Échéance |
|---|---|---|
| Gouvernance | PSSI approuvée, comité, formation de la direction, recensement des systèmes | M4 |
| Incidents | Procédure 24 h, 72 h et un mois, astreinte, exercice de notification | M6 |
| Protection | MFA, comptes d'administration nominatifs, correctifs, accès distants | M14 |
| Chaîne d'approvisionnement | 50 prestataires informatiques, dont 10 critiques : évaluation, PAS, clauses, revue | M18 |
| Continuité et exercices | Sauvegardes hors ligne testées, procédures dégradées en agence, exercice de crise annuel | M24 |

L'analyse de risques n'est exigée par ReCyF que des entités essentielles, mais l'opérateur la conduit quand même sur ses deux systèmes vitaux, le tri et le suivi des colis. Elle lui sert à ordonner les travaux. Deux scénarios dominent : un rançongiciel à l'approche des fêtes et la compromission d'un prestataire de maintenance présent sur tous les sites.

## 33.4 Les difficultés réelles

Le plus dur n'est pas technique. Les 150 sites ont chacun leurs habitudes, leurs vieux postes et parfois leur propre accès Internet, installé un jour pour dépanner. L'équipe traite d'abord dix sites pilotes, en tire un modèle de configuration, puis le déploie par vagues. Pour les fournisseurs, trois refusent la clause de notification sous 24 heures. Deux finissent par l'accepter lorsque le renouvellement du contrat est lié à cette condition. Le troisième est remplacé.

Au bout de 24 mois, la conformité atteint 92 %. Les 8 % restants figurent dans un tableau d'exceptions, avec une justification, une compensation et une date. Pour un contrôleur, ce tableau est un meilleur signe qu'un 100 % sans nuance.

---
