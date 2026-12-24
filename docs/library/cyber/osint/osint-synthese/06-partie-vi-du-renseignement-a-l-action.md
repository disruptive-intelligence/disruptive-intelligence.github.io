---
title: Partie VI — Du renseignement à l'action
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

*Transformer l'investigation en livrables exploitables — le rapport, le cadre judiciaire, la veille, la désinformation, et l'adaptation de la méthode aux contextes spécifiques.*

---


## Chapitre 21 — Rédaction du rapport d'investigation OSINT

La structure du rapport professionnel : **sommaire exécutif** (1 page pour le décideur — conclusions, confiance, recommandations critiques), **mandat et périmètre**, **méthodologie et sources** (transparence totale), **constatations** (chaque fait avec source, date, cotation A-F/1-6, capture horodatée en annexe), **analyse** (ACH, timeline, inférences), **conclusions** (probabilité, puis confiance ; « il est probable que Delaunay contrôle Delta », jamais « il est coupable »), **recommandations** (pistes, réquisitions), **annexes** (captures hashées, graphes, timelines).

Le **graphe relationnel** (la visualisation la plus impactante pour le client). La **timeline** (le « quand » de chaque événement). Le **vocabulaire calibré** (renseignement ≠ verdict — le rapport fournit du renseignement, le tribunal établit la culpabilité).

**« Compatible avec » ne suffit pas** : presque tout est compatible avec presque tout. Dites ce qui est probable, et ce qui vous ferait changer d'avis.

---


## Chapitre 22 — OSINT et investigation judiciaire

- **Le privé** travaille en sources ouvertes, sans réquisition ni contrainte.
- **Les enquêteurs** ont les réquisitions (opérateurs, plateformes, banques), interceptions, perquisitions, auditions, saisies.

Le rapport donne une trame. Les autorités la vérifient avec leurs moyens.

**Transmettre.** Pièces hachées, datées, avec leur historique, et la liste des demandes utiles : quelles données, chez qui, pour quel fait.

**À qui.**

- **Procureur** : plainte du client, par son avocat.
- **PNF** : fraude fiscale complexe, corruption, grande délinquance financière.
- **Police** : OFAC (cyber), OCRGDF (finance). **Gendarmerie** : Unité nationale cyber. **Paris** : section J3, JUNALCO.
- **Article 40** : il oblige les agents publics, pas un enquêteur privé.

**Expertise judiciaire.** Un expert désigné par un juge travaille contradictoirement. Un rapport privé est une pièce, que le juge apprécie librement.

---


## Chapitre 23 — Veille opérationnelle et monitoring continu

**Pourquoi continuer.** Une société est dissoute, un profil passe en privé, un site disparaît : l'archivage précoce protège.

- **Alertes** : Google Alertes, BODACC et suivi de société (Pappers, Companies House).
- **Technique** : certificats (crt.sh), DNS.
- **Réseaux** : Mention, Brand24, canaux Telegram publics.
- **Événement en direct** : agrégation de messages, médias, webcams.

**Limite.** Surveiller une personne en continu est un traitement lourd au regard du RGPD. Il faut un mandat qui le prévoit et une date de fin.

> **🎯 MIRAGE — Épisode 9 :** trois semaines après le rapport, une alerte signale la dissolution volontaire de Delta Consulting. Le fait est capturé et transmis au cabinet. Il est **compatible** avec une volonté d'effacer, et avec une fermeture ordinaire : le rapport ne choisit pas.

---


## Chapitre 24 — Désinformation, influence et fact-checking

*Ce chapitre enseigne la détection et l'investigation de la désinformation comme compétence OSINT opérationnelle — pas comme un résumé académique.*

- **Faux comptes** : création récente ou groupée, nom générique, avatar généré ou volé, peu de contenus propres. Aucun signe ne suffit seul.
- **Coordination** : mêmes textes, mêmes fenêtres de quelques minutes, de façon **répétée**. Des militants sincères se coordonnent aussi.
- **Infrastructure** : domaines créés le même jour, et surtout traceurs partagés. Un même hébergeur ne prouve rien.

**Attribuer** se fait par étages : même opérateur, puis profil de l'opérateur, puis commanditaire. Le dernier est rarement atteint en source ouverte.

**Vérifier une affirmation.** Image d'origine, lieu, date, source : le média existe-t-il, la personne a-t-elle dit cela ?

**Limites :** l'attribution de campagnes de désinformation est intrinsèquement incertaine — les opérateurs utilisent des VPN, des domaines jetables, et des identités multiples. Un réseau de faux comptes coordonnés est un signal fort, mais l'attribution au commanditaire final nécessite souvent des preuves que seules les LEA peuvent obtenir (réquisitions aux plateformes, aux registrars). **Risque :** accuser publiquement un acteur de désinformation sans preuves solides = diffamation potentielle.

> **🎯 MIRAGE — Épisode 10 :** `verites-technovert.com` (12 octobre 2025) et `info-finance-eu.com` (18 octobre) partagent le même identifiant Google Analytics : même opérateur, très probablement. Huit comptes X et neuf canaux Telegram relaient. Berthier avait été licencié quatre à cinq semaines plus tôt. L'implication de Delaunay est possible, **non démontrée**.

---


## Chapitre 25 — Adapter la méthodologie OSINT aux contextes spécialisés

*Ce chapitre ne liste pas des domaines — il montre comment la même méthodologie OSINT s'adapte à différents contextes, ce qui change et ce qui reste constant.*

### 25.1 Le noyau méthodologique invariant

Quel que soit le contexte (financier, criminel, géopolitique, corporate), le cycle du renseignement reste le même (orientation → collecte → traitement → analyse → diffusion), la logique du pivot reste la même (un sélecteur mène à un autre), la cotation de fiabilité reste la même (A-F/1-6), et la discipline de vérification reste la même (corroboration multi-sources, ACH). Ce qui change, c'est le **focus des sources**, les **types de sélecteurs prioritaires**, et les **red flags spécifiques** au domaine.

### 25.2 Les adaptations par contexte

L'**investigation financière/compliance** (KYC/AML, due diligence) : les sources prioritaires sont les registres d'entreprises, les comptes publiés, les listes de sanctions, et les leaks ICIJ. Le sélecteur prioritaire est la société (pas la personne — on part de la structure pour remonter à l'individu). Les red flags sont les montages multi-juridictions, les nominees, et les flux incohérents. L'erreur courante est de conclure « suspect » sur la base d'une seule société offshore sans autre élément.

L'**investigation criminelle** (personnes disparues, traite, extrémisme) : les sources prioritaires sont les réseaux sociaux (SOCMINT intensive), les messageries (Telegram, WhatsApp), les archives de données (Wayback Machine pour les profils supprimés). Le sélecteur prioritaire est la personne (dernier lieu connu, dernières connexions, réseau social). La spécificité est la dimension humanitaire (Trace Labs pour les personnes disparues) ou la dimension sécuritaire (surveillance de la radicalisation). L'erreur courante est de confondre un individu radicalisé en ligne avec un individu qui passe à l'acte — le discours n'est pas l'action.

L'**investigation conflits/géopolitique** (méthodologie Bellingcat) : les sources prioritaires sont l'imagerie satellite (Sentinel-2, Google Earth historique), les vidéos géolocalisées (GEOINT), et les bases de données de mouvements (ADS-B Exchange, MarineTraffic, Global Fishing Watch). Le sélecteur prioritaire est le lieu et le temps (pas la personne). La spécificité est la chronolocation et la vérification d'authenticité (Ch.13-14). L'erreur courante est de prendre une vidéo virale pour argent comptant sans vérifier le lieu, la date et l'authenticité.

L'**investigation réputationnelle** (e-réputation, défense) : les sources prioritaires sont les moteurs de recherche (Google — ce que les gens voient en premier), les réseaux sociaux (mentions, tags), et les avis en ligne. Le sélecteur prioritaire est le nom de la personne/marque. La spécificité est le volet défensif (droit à l'oubli RGPD, suppression de données personnelles, nettoyage de résultats).

---
