---
title: Ch.19 — RGPD et traitements IA
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie V — Conformité et cadre juridique
  - index.md
---

## 19.1 Base légale par traitement IA

Tout traitement de données personnelles dans un système IA doit reposer sur une base légale (article 6 du RGPD). Les bases légales mobilisables varient selon le cas d’usage.

**L’intérêt légitime** est la base la plus fréquemment invoquée pour les traitements IA en entreprise (détection de fraude, amélioration de service, optimisation de processus). Il suppose un intérêt réel et légitime de l’entreprise, la nécessité du traitement IA (pas de moyen moins intrusif pour atteindre le même résultat), et la mise en balance avec les droits des personnes (le traitement ne porte pas une atteinte disproportionnée). La CNIL a précisé en 2025 qu’un intérêt commercial constitue un intérêt légitime, à condition que le traitement soit nécessaire et proportionné.[^cnil-il] À l’inverse, le développement de systèmes catégoriquement interdits par d’autres réglementations (comme l’AI Act) ne peut pas reposer sur l’intérêt légitime.

**Le consentement** est requis dans certains cas spécifiques (profilage à des fins marketing, traitement de données sensibles sauf exceptions). Il doit être libre, spécifique, éclairé et univoque. Dans un contexte employeur-employé, le caractère « libre » du consentement est souvent contesté.

**L’exécution d’un contrat** peut fonder un traitement IA directement lié à l’exécution du service contractuel (un assistant pour les gestionnaires de sinistres qui traite les données des sinistres dans le cadre du contrat d’assurance).

**La base légale se choisit par finalité, et non par outil.** C’est l’erreur de méthode la plus fréquente. « L’assistant » n’a pas une base légale ; il en a autant que d’usages. Résumer un dossier pour le gestionnaire relève du contrat. Repérer une fraude relève plutôt de l’intérêt légitime. Réutiliser les conversations pour améliorer le modèle est une troisième finalité, que la personne n’attendait pas et qui demande sa propre analyse. Cette dernière est souvent celle que l’on oublie, parce qu’elle arrive après coup, quand les données sont déjà là.

**Le salarié est aussi une personne concernée.** Ses questions à l’assistant révèlent ses lacunes, ses inquiétudes, parfois son état de santé. Les conserver sans le lui dire, ou s’en servir pour l’évaluer, expose l’entreprise bien plus sûrement qu’une attaque.

## 19.2 Minimisation et DPIA

Le principe de minimisation (article 5.1.c) exige de ne traiter que les données adéquates, pertinentes et limitées à ce qui est nécessaire. En IA, cela signifie ne pas indexer toute la base RH dans le RAG si seules les fiches de poste sont nécessaires, ne pas conserver les historiques de conversation au-delà de la durée nécessaire, et ne pas utiliser de données personnelles réelles quand des données synthétiques ou anonymisées suffisent.

**La minimisation demande un effort particulier avec l’IA**, car la pente naturelle est inverse. Plus on donne de contexte, meilleures sont les réponses, et le coût technique d’un document de plus est nul. Il faut donc décider à l’avance. Une méthode simple consiste à retirer un champ, puis à mesurer si la qualité baisse. Très souvent, le nom, la date de naissance et l’adresse ne servent à rien pour résumer un courrier. On les remplace par des repères neutres avant l’envoi, et l’application remet les vraies valeurs à la réception. Cette **pseudonymisation** ne sort pas du RGPD, mais elle réduit fortement ce qu’une fuite révélerait.

La DPIA (Data Protection Impact Assessment / AIPD en français) est obligatoire pour les traitements susceptibles d’engendrer un risque élevé pour les droits et libertés des personnes. La CNIL considère que la réalisation d’une AIPD est présumée nécessaire pour le déploiement de tout système d’IA à haut risque au sens de l’AI Act dès lors qu’il implique des données personnelles, et que le développement de modèles de fondation ou de systèmes d’IA à usage général nécessite dans la majorité des cas une AIPD.[^cnil-aipd]

En pratique, la CNIL retient neuf critères, parmi lesquels les données sensibles, les personnes vulnérables, le traitement à grande échelle, le croisement de données et l’usage d’une technologie nouvelle. Un traitement qui en remplit au moins deux appelle en principe une AIPD, et un seul peut parfois suffire.[^cnil-aipd-criteres] NovaSanté en réunit plusieurs dès son premier pilote : des données de santé, des assurés malades, un volume important et un outil nouveau. La question y est donc vite réglée. Pour un assistant qui cherche dans des procédures internes, elle se pose vraiment ; la réponse, même négative, s’écrit et se date.

[^cnil-aipd-criteres]: CNIL, [Ce qu’il faut savoir sur l’analyse d’impact relative à la protection des données (AIPD)](https://www.cnil.fr/fr/RGPD-analyse-impact-protection-des-donnees-aipd).

L’AIPD peut s’articuler avec la documentation exigée par l’AI Act : la CNIL encourage la réutilisation d’éléments entre les deux cadres pour éviter la redondance.

**Une bonne AIPD d’IA contient quatre éléments que les modèles classiques oublient.** Elle décrit le trajet de la donnée jusqu’au fournisseur du modèle et à ses sous-traitants. Elle traite l’**erreur** comme un risque pour la personne, au même titre que la fuite : un assuré à qui l’on refuse un droit sur la base d’une réponse inventée subit un préjudice réel. Elle envisage la manipulation du système par un tiers. Et elle dit ce qui déclenchera sa révision, un nouveau modèle, un nouvel outil ou une nouvelle source, sans quoi elle décrira bientôt un système qui n’existe plus.

## 19.3 Sous-traitance et transferts

L’utilisation d’une API LLM cloud constitue un traitement de sous-traitance au sens du RGPD. Un DPA (Data Processing Agreement, article 28) est obligatoire entre le responsable de traitement (l’entreprise) et le sous-traitant (le fournisseur de l’API). Le DPA doit couvrir la finalité et la durée du traitement, les catégories de données traitées, les obligations du sous-traitant (sécurité, confidentialité, notification de violation), les droits d’audit, et les conditions de sous-sous-traitance.

Si le fournisseur est américain (OpenAI, Anthropic, Google), le traitement implique un transfert hors UE. Depuis l’invalidation du Privacy Shield (arrêt Schrems II, 2020)[^schrems2] et l’adoption du EU-US Data Privacy Framework (DPF, 2023)[^dpf], les transferts vers les US reposent sur le DPF pour les entreprises certifiées, ou sur des SCC (Standard Contractual Clauses) avec évaluation d’impact du transfert. Le Tribunal de l’Union européenne a rejeté un premier recours contre le DPF le 3 septembre 2025.[^latombe] Un pourvoi est pendant devant la Cour de justice (C-703/25 P).[^latombe-pourvoi] Prévoir une solution de repli : clauses types, hébergement européen ou modèle interne.

Pour les données de santé, les contraintes sont renforcées, mais souvent mal comprises. **La certification HDS** s’impose à celui qui héberge ces données **pour le compte d’un tiers** (article L.1111-8 du code de la santé publique).[^hds] Un organisme qui héberge lui-même ses propres données relève d’une autre situation, à faire qualifier par le DPO.

**Des offres cloud certifiées existent.** Il faut vérifier que le certificat couvre bien le service d’IA utilisé, pas seulement l’hébergement de base, et qu’il suit la version 2 du référentiel, exigée depuis le 16 mai 2026. Pour NovaSanté, l’hébergement interne n’est donc pas imposé par le HDS : il est retenu pour limiter les transferts et garder la maîtrise des journaux.

## 19.4 Droits des personnes et décisions automatisées

L’article 22 du RGPD donne aux personnes le droit de ne pas faire l’objet d’une décision fondée exclusivement sur un traitement automatisé produisant des effets juridiques ou des effets significatifs similaires.[^rgpd-droits] Le module de détection de fraude de NovaSanté est directement concerné : un scoring qui déclenche le rejet automatique d’un sinistre est une décision automatisée au sens de l’article 22.

Les obligations incluent le droit d’obtenir une explication de la décision (ce qui suppose une forme d’explicabilité du modèle), le droit de contester la décision et d’obtenir une intervention humaine, et la nécessité d’une base légale spécifique (consentement explicite ou nécessité pour l’exécution du contrat).

Le droit d’effacement dans un modèle fine-tuné est une question juridique ouverte : si des données personnelles sont mémorisées dans les poids du modèle, le droit d’effacement (article 17) implique-t-il un ré-entraînement du modèle ? La CNIL a indiqué en 2025 que selon les cas, elle pourrait exiger le ré-entraînement ou la suppression du modèle en cas de violation de données avérée.[^cnil-statut][^cnil-droits]

**Quand un agent traite des données personnelles**, trois points s’ajoutent. Sa **finalité** d’abord : un agent qui explore librement une messagerie dépasse vite ce qui était prévu, il faut donc borner ses sources et ses outils. Sa **mémoire** ensuite, qui a une durée de conservation et doit pouvoir être consultée, corrigée et effacée. L’**information** enfin : les personnes savent quelles actions l’agent peut prendre, et à qui demander une intervention humaine.

## 19.5 Statut RGPD du modèle et vraisemblance de réidentification

La CNIL a publié en juillet 2025 une méthodologie spécifique pour évaluer si un modèle d’IA entre dans le champ du RGPD.[^cnil-statut] Le principe : un modèle entraîné sur des données personnelles peut être considéré comme anonyme (hors RGPD) uniquement si la vraisemblance de réidentification de personnes physiques à partir du modèle est insignifiante. Si cette vraisemblance est non négligeable — ce qui est le cas dès que des techniques d’extraction, d’inférence d’appartenance ou d’inversion du modèle peuvent révéler des données personnelles avec des moyens raisonnables — le RGPD s’applique pleinement au modèle lui-même.

Cette logique a des conséquences directes pour le praticien. Tout modèle fine-tuné sur des données personnelles doit faire l’objet d’une évaluation documentée de la vraisemblance de réidentification. Cette évaluation doit être régulièrement réévaluée, car l’état de l’art en matière de techniques d’extraction évolue — une extraction jugée improbable aujourd’hui peut devenir réalisable demain. Le fournisseur doit prévoir des modalités de remontée d’information par les utilisateurs en cas d’incident (extraction inattendue de données personnelles) et gérer l’incident comme une violation de données potentielle (documentation, notification CNIL dans les 72 heures si risque pour les personnes, information des personnes si risque élevé).

Cette approche est directement cohérente avec les attaques de membership inference, model inversion et extraction de données détaillées au Ch.7. Le threat model d’un système IA doit inclure explicitement la vraisemblance de réidentification comme risque à évaluer et à surveiller dans le temps (voir aussi l’Annexe C — checklist d’exploitation).

[^cnil-il]: CNIL, [l’intérêt légitime pour développer un système d’IA](https://www.cnil.fr/fr/base-legale-interet-legitime-developpement-systeme), 19 juin 2025.
[^cnil-aipd]: CNIL, [réaliser une analyse d’impact si nécessaire](https://www.cnil.fr/fr/realiser-une-analyse-dimpact-si-necessaire).
[^schrems2]: CJUE, [communiqué sur l’arrêt Schrems II](https://curia.europa.eu/jcms/upload/docs/application/pdf/2020-07/cp200091en.pdf) (C-311/18), 16 juillet 2020.
[^dpf]: Commission européenne, [transferts de données entre l’UE et les États-Unis](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/eu-us-data-transfers_en).
[^latombe]: Tribunal de l’UE, [communiqué sur l’arrêt Latombe](https://curia.europa.eu/jcms/upload/docs/application/pdf/2025-09/cp250106en.pdf) (T-553/23), 3 septembre 2025.
[^rgpd-droits]: RGPD, [chapitre III, droits de la personne concernée](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3) (articles 17 et 22), texte publié par la CNIL.
[^cnil-statut]: CNIL, [analyser le statut d’un modèle d’IA au regard du RGPD](https://www.cnil.fr/fr/ia-analyser-le-statut-dun-modele-dia-au-regard-du-rgpd), 22 juillet 2025.
[^cnil-droits]: CNIL, [respecter et faciliter l’exercice des droits des personnes](https://www.cnil.fr/fr/ia-respecter-lexercice-des-droits-des-personnes).
[^latombe-pourvoi]: Pourvoi *Latombe / Commission*, C-703/25 P, déposé le 31 octobre 2025. Aucune audience annoncée au 30 octobre 2026.
[^hds]: Agence du numérique en santé, [objectif du régime de l’hébergement de données de santé](https://esante.gouv.fr/faq/quel-est-lobjectif-du-regime-juridique-de-lhebergement-de-donnees-de-sante-fixe-larticle-l1111-8-du-code-de-la-sante-publique).

-----
