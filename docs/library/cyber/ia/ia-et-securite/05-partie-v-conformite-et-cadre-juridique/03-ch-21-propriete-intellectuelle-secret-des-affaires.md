---
title: Ch.21 — Propriété intellectuelle, secret des affaires, contrats fournisseurs et articulation NIS2/DORA/HDS
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie V — Conformité et cadre juridique
  - index.md
---

## 21.1 Propriété intellectuelle des outputs IA

En droit français, une œuvre est protégée par le droit d’auteur si elle est originale et créée par un humain. Le statut juridique des contenus générés par IA est incertain : un texte, une image, ou un code entièrement généré par une IA sans intervention créative humaine significative n’est probablement pas protégeable. En pratique, cela signifie que les contenus produits par l’IA de l’entreprise ne bénéficient pas nécessairement de la protection du droit d’auteur — un concurrent pourrait les réutiliser.

Les données d’entraînement posent un problème inverse : les modèles sont entraînés sur des œuvres protégées et peuvent en restituer des passages. La jurisprudence se construit, avec des réponses différentes selon les pays.

En **Allemagne**, le tribunal de Munich a jugé en novembre 2025 (GEMA contre OpenAI) que la mémorisation de paroles dans le modèle est une reproduction ; un appel est en cours.[^gema] Au **Royaume-Uni**, la Cour d’appel a confirmé le 10 décembre 2026 (Getty contre Stability AI) que les poids du modèle ne sont pas une copie contrefaisante.[^getty]

Aux **États-Unis**, un accord de 1,5 milliard de dollars entre Anthropic et des auteurs, approuvé en juillet 2026, a réglé l’usage de copies piratées.[^bartz] L’affaire du New York Times contre OpenAI continue. Dans l’**Union européenne**, la Cour de justice est saisie (Like Company contre Google, C-250/25). L’avocat général a conclu en novembre 2026 ; l’arrêt n’est pas connu.[^like]

Pour l’entreprise utilisatrice, le risque concret est de publier un contenu trop proche d’une œuvre protégée. Parades : garantie contractuelle du fournisseur, contrôle de similarité pour le code et les visuels diffusés, trace de l’outil utilisé.

## 21.2 Secret des affaires

Les données stratégiques (plans commerciaux, algorithmes propriétaires, données de R&D) ne doivent jamais transiter par un LLM cloud sans garanties contractuelles fortes. Le secret des affaires (directive 2016/943 transposée en droit français) protège les informations qui ont une valeur commerciale parce qu’elles sont secrètes et qui font l’objet de mesures de protection raisonnables.[^secret-affaires] L’envoi de ces informations à un LLM cloud peut compromettre le caractère « secret » si les mesures de protection sont jugées insuffisantes.

## 21.3 Clauses essentielles des contrats fournisseurs IA

Lors de la contractualisation avec un fournisseur d’IA (API, modèle, plateforme), les clauses critiques concernent d’abord **les données envoyées**. Le contrat exclut l’entraînement sans accord écrit, fixe la durée de conservation et encadre l’accès du personnel du fournisseur. Il précise la **localisation** du stockage **et** du traitement, y compris en cas de débordement vers une autre région. Il tient à jour la liste des **sous-traitants**, en incluant le fournisseur du modèle derrière une application.

Viennent ensuite **les contenus produits et le modèle lui-même** : la propriété des contenus générés, la garantie en cas de contrefaçon, et surtout le changement de modèle. Un préavis, une version figée et une durée de maintien évitent de découvrir un matin que l’assistant répond autrement.

**L’exploitation** appelle ses propres engagements : disponibilité, limites de débit, plafond de facturation. Pour les **agents et connecteurs**, on précise les droits demandés, la liste des outils et la responsabilité des actions exécutées.

Il faut enfin prévoir **ce qui se passe mal**. La clause d’incident fixe le délai de notification, l’accès aux journaux et la coopération attendue, en couvrant aussi l’agent qui sort de son cadre. L’audit s’appuie sur des preuves (rapports, certifications), et la fin de contrat organise la réversibilité et la suppression des données.

## 21.4 Articulation NIS2, DORA et HDS

Pour un organisme comme NovaSanté, plusieurs cadres réglementaires se superposent au RGPD et à l’AI Act.

**NIS2** (directive (UE) 2022/2555)[^nis2] impose aux entités essentielles et importantes la gestion des risques, la notification d’incidents, la sécurité de la chaîne d’approvisionnement et l’implication des dirigeants.

En France, la directive est transposée par la **loi Résilience**, n° 2026-1234 du 23 décembre 2026, publiée au Journal officiel du 24 décembre.[^resilience] Ses décrets d’application restent à suivre. Pour NovaSanté, la question est de savoir si elle entre dans le champ. L’assurance n’est pas un secteur listé par NIS2 ; une mutuelle y entre plutôt par ses activités de soins, si elle gère des centres de santé.

**DORA** (règlement (UE) 2022/2554)[^dora] s’applique depuis le 17 janvier 2025 au secteur financier, assurance comprise, avec des exemptions pour les plus petites structures.

Il lui impose la gestion des risques informatiques, des tests de résilience, la gestion des incidents et celle des prestataires. Pour une entité financière, DORA prime sur les dispositions équivalentes de NIS2. Un fournisseur de modèle ou de plateforme d’agents y est un prestataire informatique comme un autre : il figure au registre, avec clauses obligatoires et stratégie de sortie s’il soutient une fonction critique.

**HDS** (hébergement de données de santé) est la certification obligatoire pour qui héberge des données de santé pour le compte d’un tiers.[^hds-2] Si NovaSanté confie serveur d’inférence, base vectorielle ou journaux à un prestataire, celui-ci doit être certifié pour ces activités. Les journaux de conversation contiennent des données de santé : ils suivent la même règle.

L’articulation de ces cadres n’est pas redondante — chacun adresse une dimension spécifique (données personnelles, sécurité des systèmes IA, résilience opérationnelle, cybersécurité des entités essentielles, hébergement de données de santé). Le RSSI doit construire un tableau de conformité croisé qui identifie les exigences de chaque cadre et les mesures techniques et organisationnelles qui y répondent, en évitant la duplication d’efforts.

[^secret-affaires]: [Directive (UE) 2016/943](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016L0943) sur le secret des affaires, EUR-Lex.
[^nis2]: [Directive (UE) 2022/2555](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32022L2555), dite NIS2, EUR-Lex.
[^dora]: [Règlement (UE) 2022/2554](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32022R2554), dit DORA, EUR-Lex.
[^gema]: Norton Rose Fulbright, [analyse du jugement GEMA contre OpenAI](https://www.nortonrosefulbright.com/en-jp/insights/publications/2025/11/germany-delivers-landmark-copyright-ruling-against-openai-what-it-means-for-ai-and-ip), novembre 2025.
[^getty]: Finnegan, [arrêt Getty Images contre Stability AI](https://www.finnegan.com/en/insights/blogs/european-ip-blog/getty-images-v-stability-ai-uk-court-of-appeal-dismisses-secondary-copyright-infringement-appeal.html), [2026] EWCA Civ 1599, décembre 2026.
[^bartz]: Authors Guild, [approbation de l’accord Anthropic](https://authorsguild.org/news/court-grants-final-approval-anthropic-copyright-settlement/), juillet 2026. Des appels sont en cours.
[^like]: Fieldfisher, [conclusions dans l’affaire Like Company contre Google](https://www.fieldfisher.com/en/services/intellectual-property/intellectual-property-blog/landmark-ag-opinion-in-like-company-v-google-can-eu-copyright-law-keep-pace-with-generative-ai), novembre 2026.
[^resilience]: [Loi n° 2026-1234 du 23 décembre 2026](https://www.senat.fr/dossier-legislatif/pjl24-033.html) relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, JO du 24 décembre 2026 (dossier du Sénat).
[^hds-2]: Agence du numérique en santé, [objectif du régime de l’hébergement de données de santé](https://esante.gouv.fr/faq/quel-est-lobjectif-du-regime-juridique-de-lhebergement-de-donnees-de-sante-fixe-larticle-l1111-8-du-code-de-la-sante-publique).

-----
