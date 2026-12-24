---
title: Annexe D — Templates opérationnels
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Annexes
  - index.md
---

## D.1 Fiche de signalement d'un phénomène inauthentique

**Identifiant :** [AAAA-MM-JJ-NNN] | **Date et heure de détection (UTC) :** | **Analyste :**

**Source du signalement :** ☐ Monitoring interne ☐ Plateforme ☐ Société civile ☐ Partenaire ☐ Signalement citoyen

**Description synthétique :** [2-3 phrases]

**Indicateurs observés :** Nombre de comptes impliqués, fenêtre temporelle, URLs identifiées, plateformes concernées, volumétrie.

**Preuves conservées :** ☐ URL ☐ Captures ☐ Fichiers d'origine ☐ Empreintes ☐ Archive publique | **Première publication connue :** [compte, date, heure]

**Qualification initiale :** ☐ Probable CIB ☐ Probable organique ☐ Indéterminé ☐ Spam commercial

**Critères INE** (Ch.5) : Acteur étranger, étatique ou non ☐ Établi ☐ Probable ☐ Non démontré | Contenu manifestement inexact ou trompeur ☐ Oui ☐ Non ☐ À vérifier | Diffusion artificielle ou automatisée, massive et délibérée ☐ Oui ☐ Non ☐ À vérifier | Atteinte aux intérêts fondamentaux de la Nation ☐ Oui ☐ Non ☐ Potentielle

**Portée** (échelle de Nimmo) : ☐ 1 ☐ 2 ☐ 3 ☐ 4 ☐ 5 ☐ 6 | **Hypothèse organique testée :** ☐ Oui ☐ Non

**Recommandation :** ☐ Classement ☐ Surveillance renforcée ☐ Investigation approfondie ☐ Signalement immédiat

## D.2 Checklist d'analyse de réseau coordonné

☐ Identification du corpus initial (comptes, contenus, URLs)
☐ Analyse de synchronicité temporelle (fenêtres de publication)
☐ Construction du graphe d'interactions (retweets, mentions, URLs communes)
☐ Détection de clusters (algorithme de Louvain/Leiden)
☐ Identification des nœuds centraux (centralité de degré, d'intermédiarité)
☐ Analyse des photos de profil (détection IA, cohérence)
☐ Analyse des horaires d'activité (fuseau horaire implicite)
☐ Analyse d'infrastructure (RDAP, DNS passif, certificats, redirections)
☐ Comparaison avec des TTPs documentés
☐ Évaluation du ratio authentique/inauthentique
☐ Hypothèse organique écrite et testée
☐ Documentation des niveaux de confiance
☐ Relecture par une deuxième personne

## D.3 Grille d'évaluation de crédibilité d'un contenu

| Critère | Score (1-5) | Observations |
|---------|------------|-------------|
| Source identifiable et vérifiable | | |
| Cohérence interne du document | | |
| Métadonnées cohérentes | | |
| Corroboration par des sources indépendantes | | |
| Contextualisation factuelle vérifiable | | |
| Absence d'artefacts techniques (IA, montage) | | |
| Antécédents de la source (crédibilité historique) | | |
| **Score global** | **/35** | |

> Score de 1 à 2 : crédibilité faible ; 3 : zone grise ; 4 à 5 : élevée. Un total sous 15 signale un contenu peu crédible. **Un critère peut suffire à lui seul** : si la source citée dément, le total n'a plus d'importance.

## D.4 Note d'une page au décideur

1. **Ce qui se passe** : deux phrases, avec heure de situation.
2. **Ce que nous savons** : faits vérifiés, trois au plus.
3. **Ce que nous pensons** : évaluation et niveau de confiance.
4. **Ce que nous ignorons** : angles morts, prochaine vérification et son heure.
5. **Portée** : catégorie 1 à 6, tendance.
6. **Options** : se taire, répondre, attribuer, avec le risque de chacune.
7. **Décision demandée**, et avant quand.

---
