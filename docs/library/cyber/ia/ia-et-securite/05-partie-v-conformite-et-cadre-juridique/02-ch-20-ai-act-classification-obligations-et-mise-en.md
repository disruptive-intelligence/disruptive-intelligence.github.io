---
title: 'Ch.20 — AI Act : classification, obligations et mise en conformité'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie V — Conformité et cadre juridique
  - index.md
---

## 20.1 Les quatre niveaux de risque

L’AI Act (Règlement UE 2024/1689) classe les systèmes d’IA en quatre niveaux de risque.[^ai-act-2]

**Risque inacceptable** → interdit. La liste inclut la notation sociale (social scoring), la manipulation subliminale, l’exploitation de vulnérabilités de groupes spécifiques, la reconnaissance faciale en temps réel dans l’espace public par les forces de l’ordre (sauf exceptions), et l’inférence d’émotions sur le lieu de travail ou dans l’éducation (sauf raisons médicales ou de sécurité). Depuis le 2 décembre 2026 s’y ajoutent les IA qui génèrent des images intimes d’une personne identifiable sans son consentement, et celles qui génèrent des contenus pédocriminels.

**Risque élevé** → conformité stricte. Les systèmes listés à l’Annexe III incluent : biométrie, infrastructures critiques, éducation et formation professionnelle, emploi et gestion du personnel, accès aux services essentiels (banque, assurance), forces de l’ordre, migration et contrôle aux frontières, administration de la justice. En assurance, l’annexe vise précisément **l’évaluation des risques et la tarification** des personnes en assurance-vie et maladie.[^annexe3] Pour NovaSanté, un module qui calculerait un tarif santé serait donc à haut risque. Le module anti-fraude n’y figure pas en tant que tel ; il faut documenter l’analyse, car il peut y basculer s’il sert à décider de l’accès au contrat. Une dérogation existe pour les systèmes sans risque important (article 6, paragraphe 3) ; elle ne vaut pas en cas de profilage de personnes.

**Risque limité** → obligations de transparence. Les systèmes qui interagissent avec des personnes (chatbots) doivent informer l’utilisateur qu’il interagit avec une IA. Les contenus générés par IA (texte, image, audio, vidéo) doivent être marqués comme tels.

**Risque minimal** → pas d’obligations spécifiques. La grande majorité des systèmes IA en entreprise relèvent de cette catégorie.

## 20.2 Calendrier d’application (au 24 décembre 2026)

Le règlement est en vigueur depuis le 1er août 2024. Son calendrier a été modifié par le [règlement (UE) 2026/1744](https://www.lewissilkin.com/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo), dit « omnibus numérique sur l’IA », en vigueur depuis le 27 juillet 2026.

|Date|Ce qui s’applique|
|----|-----------------|
|2 février 2025|Pratiques interdites, obligation de formation à l’IA (*AI literacy*), formulée de façon plus souple par l’omnibus|
|2 août 2025|Obligations des fournisseurs de modèles GPAI|
|2 août 2026|Transparence : signaler un chatbot, étiqueter un deepfake, marquer les contenus générés|
|2 décembre 2026|Marquage des contenus par les systèmes déjà sur le marché avant août 2026 ; nouvelles interdictions (images intimes non consenties, contenus pédocriminels)|
|**2 décembre 2027**|Systèmes haut risque de l’Annexe III (prévu à l’origine le 2 août 2026)|
|**2 août 2028**|Haut risque intégré à des produits réglementés, Annexe I (prévu à l’origine le 2 août 2027)|

> **⚠️ Point de vigilance**
> Le report ne concerne que le haut risque. La transparence, les interdictions et les obligations GPAI s’appliquent déjà. Si NovaSanté classe son module de fraude à haut risque, elle a donc jusqu’en décembre 2027, mais un chatbot ouvert aux assurés doit déjà se présenter comme une IA. Le praticien suit les publications de l’AI Office et des autorités nationales, dont la CNIL en France.

## 20.3 Obligations pour les systèmes haut risque

Les systèmes haut risque doivent respecter des exigences strictes : système de gestion des risques, gouvernance des données, documentation technique détaillée, journalisation (logging), transparence et information des déployeurs, supervision humaine, exactitude, robustesse et cybersécurité, et évaluation de conformité (auto-évaluation ou par un organisme notifié selon les cas). Le marquage CE est requis avant la mise sur le marché. Les sanctions peuvent atteindre 15 M€ ou 3 % du CA mondial pour ces obligations ; le plafond de 35 M€ ou 7 % vise les pratiques interdites.

## 20.4 Obligations GPAI

Les fournisseurs de modèles GPAI (*General Purpose AI*, les modèles de fondation comme GPT, Claude, Gemini ou Mistral) ont des obligations spécifiques de documentation technique, de respect du droit d’auteur, de publication d’un résumé du contenu d’entraînement, et de coopération avec les autorités. Un modèle est présumé à **risque systémique** au-delà de 10^25 opérations de calcul à l’entraînement. S’ajoutent alors l’évaluation, la réduction des risques, la cybersécurité et le signalement des incidents graves.

Depuis le 2 août 2026, le Bureau de l’IA peut demander des informations, imposer des mesures et sanctionner. Selon Bloomberg, la Commission préparait en décembre des procédures contre OpenAI et Anthropic après les intrusions de leurs agents. Rien d’officiel n’a été annoncé.[^aia-proc]

Une entreprise utilisatrice n’est pas toujours à l’écart de ces règles. Si elle modifie fortement un modèle par **fine-tuning**, elle peut en devenir le fournisseur. C’est à vérifier avant de diffuser un modèle dérivé.

[^ai-act-2]: [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R1689) sur l’intelligence artificielle, EUR-Lex.
[^annexe3]: Règlement (UE) 2024/1689, [annexe III, point 5](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/annex-3), service d’aide de la Commission européenne.
[^aia-proc]: [ActuIA](https://www.actuia.com/actualite/lue-prepare-des-procedures-ai-act-contre-openai-et-anthropic-selon-bloomberg/), décembre 2026.

-----
