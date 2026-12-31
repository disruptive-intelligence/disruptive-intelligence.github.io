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

L’expression « mesures de protection raisonnables » est le point sensible. Une entreprise qui laisse ses équipes coller des plans dans un assistant grand public, sans règle ni outil de remplacement, aura du mal à soutenir devant un juge qu’elle protégeait ce secret. À l’inverse, une politique diffusée, un outil interne et des contrôles documentés constituent des preuves utiles. La sécurité de l’IA sert ici directement la défense juridique de l’entreprise.

**Vos consignes et vos jeux d’essai sont aussi des secrets.** Le savoir-faire d’un projet d’IA tient dans ses instructions, ses exemples corrigés, ses critères d’évaluation. Ils se retrouvent souvent dans un dépôt accessible à tous, ou chez le prestataire, sans mention particulière. Le contrat doit dire à qui ils appartiennent.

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

## 21.5 Qui répond des erreurs et des actes d’une IA ?

**L’entreprise répond de ce que dit son assistant.** La décision la plus citée est canadienne. En février 2024, un tribunal de Colombie-Britannique a condamné Air Canada, dont l’assistant en ligne avait donné à un client une information fausse sur un tarif de deuil. La compagnie soutenait que ce robot était une entité distincte, responsable de ses propres actes. L’argument a été écarté : le robot n’est qu’une partie du site, et l’entreprise répond de tout son site.[^moffatt] Il s’agit d’un petit tribunal, sans autorité en France. Le raisonnement est néanmoins celui que l’on retrouve partout où la question se pose.

**Avec un agent, la question se durcit**, parce qu’il ne se contente plus de parler. Il commande, réserve, résilie, envoie. Aucun droit ne lui reconnaît de personnalité. Ses actes remontent donc à quelqu’un : l’entreprise qui l’a déployé, l’utilisateur qui l’a lancé, l’éditeur qui l’a conçu, selon les faits et les contrats. Celui qui a choisi l’outil, fixé ses droits et tiré profit de son action est rarement celui qui s’en sort le mieux. D’où l’importance de tout ce qui a été décrit aux chapitres 9 et 15 : des droits bornés, une validation tracée et des journaux fiables sont, le jour du litige, les seules pièces qui permettent de répartir la responsabilité.

**Le logiciel devient un produit.** La directive européenne 2024/2853 sur les produits défectueux inclut expressément les logiciels, donc les systèmes d’IA. La victime n’a plus à prouver une faute, seulement le défaut, le dommage et le lien entre les deux, avec des règles qui facilitent la preuve quand le système est trop complexe. Un défaut de cybersécurité ou l’absence de mise à jour peuvent constituer ce défaut. Les États devaient la transposer avant le 9 décembre 2026.[^produits-defectueux] À la fin de 2026, la transposition française restait à confirmer. Une entreprise qui vend un produit contenant de l’IA a donc intérêt à revoir dès maintenant sa documentation et son assurance.

**L’assurance, justement, ne suit pas toujours.** Avant le premier incident, il faut poser trois questions à son courtier : une erreur de l’IA relève-t-elle de la responsabilité civile, de la cyber ou de rien du tout ? Une fraude par voix clonée est-elle un vol ou un virement volontaire ? Les coûts d’une clé d’IA détournée sont-ils pris en charge ? La réponse écrite vaut mieux qu’une impression.

## 21.6 Le dialogue avec les représentants du personnel

Dans une entreprise dotée d’un comité social et économique, l’introduction d’une nouvelle technologie importante demande sa **consultation préalable**. Les tribunaux français l’ont rappelé à plusieurs reprises pour l’IA. À Nanterre, en février 2025 puis en janvier 2026, des outils déjà déployés, y compris en simple phase pilote dans la première affaire, ont été **suspendus** tant que la consultation n’était pas achevée.[^cse-ia]

La règle n’est pas automatique. Le tribunal de Paris a jugé en février 2026 que la mise à disposition d’un assistant bureautique ne constituait pas, dans le cas examiné, un projet important.[^cse-copilot] L’effet réel sur les conditions de travail est donc déterminant : un outil qui surveille, évalue, répartit les tâches ou supprime des étapes n’est pas un correcteur d’orthographe.

Pour le responsable de la sécurité, l’enjeu dépasse le droit. Une suspension judiciaire interrompt aussi les contrôles en cours de mise en place. Et des représentants associés assez tôt posent d’excellentes questions sur la conservation des échanges, la surveillance et le droit de contredire la machine.

## 21.7 Le paysage international, en bref

Une entreprise française dépend de règles écrites ailleurs, parce que ses fournisseurs y sont soumis. Aux États-Unis, l’essentiel se joue dans les États. New York a adopté en décembre 2026 une loi qui oblige les développeurs à publier un résumé des données d’entraînement de leurs modèles, et une autre sur la provenance des contenus générés.[^ny-ia] La Californie a adopté ses propres obligations sur les contenus truqués.[^californie-ia] Au Royaume-Uni, l’AISI a publié en décembre 2026 trois premiers textes de bonnes pratiques pour les modèles les plus avancés : surveillance des usages internes, transparence sur la recherche automatisée, documentation des risques avant les grandes étapes.[^aisi-lignes] Ce texte n’oblige personne, mais il décrit ce qu’un acheteur exigeant peut demander.

Les déclarations internationales, elles, engagent peu. Elles indiquent cependant une direction : davantage d’évaluations indépendantes, de signalement des incidents et de contrôle des usages internes des laboratoires. Le dossier du site sur [l’autonomie des systèmes d’IA](https://disruptive-intelligence.github.io/dossiers/autonomie-des-systemes-dia-risques-et-mecanismes-de-controle/) suit ces mécanismes, et l’analyse sur [l’audit et la coordination](https://disruptive-intelligence.github.io/analyses/le-grand-continent-dario-amodei-ralentir-l-ia-par-l-audit-et-la-coordination/) présente l’un des débats en cours.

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

[^moffatt]: Civil Resolution Tribunal, [*Moffatt v. Air Canada*](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do), 2024 BCCRT 149, 14 février 2024.
[^produits-defectueux]: [Directive (UE) 2024/2853](https://eur-lex.europa.eu/eli/dir/2024/2853/eng) relative à la responsabilité du fait des produits défectueux ; [réponse ministérielle du 12 mai 2026](https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE11448) sur sa transposition.
[^cse-ia]: CMS Francis Lefebvre, [l’IA suspendue : le juge exige la consultation du CSE](https://cms.law/fr/fra/legal-updates/l-ia-suspendue-le-juge-exige-la-consultation-du-cse-avant-tout-deploiement), 2026.
[^cse-copilot]: CMS Francis Lefebvre, [décision du 10 février 2026 sur Copilot 365](https://cms.law/fr/fra/legal-updates/copilot-365-n-est-pas-un-projet-important-rendant-necessaire-la-consultation-du-cse), 2026.
[^ny-ia]: [The Decoder](https://the-decoder.com/new-york-requires-ai-developers-to-disclose-what-data-they-train-their-models-on/), 2026.
[^californie-ia]: [IEEE Spectrum](https://spectrum.ieee.org/california-deepfake-law), 2026.
[^aisi-lignes]: AISI (Royaume-Uni), [premières bonnes pratiques techniques](https://aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices), 10 décembre 2026. Textes volontaires, publiés pour discussion.
