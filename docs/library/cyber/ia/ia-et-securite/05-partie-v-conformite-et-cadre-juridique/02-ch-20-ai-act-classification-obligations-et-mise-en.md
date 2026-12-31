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

**Le classement porte sur l’usage, jamais sur le modèle.** Un même modèle généraliste est à risque minimal quand il reformule un courriel, limité quand il répond aux assurés, élevé s’il calcule leur tarif. On classe donc chaque cas d’usage séparément, dans un document d’une page qui nomme la finalité, les personnes touchées, le point de l’annexe examiné et la conclusion. Conserver les raisons d’un classement en risque minimal est aussi utile que documenter un haut risque : c’est ce que l’on montrera si quelqu’un pose la question.

**Attention au glissement.** Un outil acheté pour aider les gestionnaires à rédiger peut finir par trier les candidatures d’une équipe, parce qu’il était là et qu’il marchait bien. Rien n’a été acheté ni développé, et l’entreprise vient d’entrer dans le haut risque. Le contrôle le plus efficace reste la question posée chaque année aux métiers : à quoi vous sert-il vraiment ?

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

**La plupart des entreprises sont déployeuses, pas fournisseuses.** Elles achètent un système et l’utilisent. Leurs obligations, plus légères, sont concrètes, et l’article 26 les énumère.[^aia-26] Il faut suivre la notice du fournisseur, confier le contrôle humain à des personnes formées **et dotées de l’autorité nécessaire**, surveiller le fonctionnement, et suspendre l’usage en cas de risque. Les journaux placés sous leur contrôle sont conservés **au moins six mois**. Les salariés et leurs représentants sont informés avant la mise en service sur le lieu de travail. Un incident grave est signalé sans attendre au fournisseur et à l’autorité.

La formule sur l’autorité mérite que l’on s’y arrête. Un opérateur qui peut lire la décision de la machine sans pouvoir la contredire, ou qui doit se justifier longuement chaque fois qu’il le fait, n’exerce aucun contrôle. Le taux de décisions modifiées par l’humain est un bon révélateur : à zéro, le contrôle n’existe que sur le papier.

**L’analyse d’impact sur les droits fondamentaux**, prévue à l’article 27, s’ajoute pour certains déployeurs : les organismes publics, les opérateurs privés de services publics, et ceux qui évaluent la solvabilité d’une personne ou tarifent une assurance-vie ou maladie.[^aia-27] Elle décrit les personnes touchées, les préjudices possibles, le contrôle humain et les recours. Elle complète l’AIPD sans la remplacer, car la discrimination ou la perte d’un droit ne sont pas des questions de données. La Commission a publié un projet de modèle le 16 novembre 2026, encore en consultation à cette date.[^fria-modele] Pour NovaSanté, un futur module de tarification santé y serait soumis.

## 20.4 Obligations GPAI

Les fournisseurs de modèles GPAI (*General Purpose AI*, les modèles de fondation comme GPT, Claude, Gemini ou Mistral) ont des obligations spécifiques de documentation technique, de respect du droit d’auteur, de publication d’un résumé du contenu d’entraînement, et de coopération avec les autorités. Un modèle est présumé à **risque systémique** au-delà de 10^25 opérations de calcul à l’entraînement. S’ajoutent alors l’évaluation, la réduction des risques, la cybersécurité et le signalement des incidents graves.

Depuis le 2 août 2026, le Bureau de l’IA peut demander des informations, imposer des mesures et sanctionner. Selon Bloomberg, la Commission préparait en décembre des procédures contre OpenAI et Anthropic après les intrusions de leurs agents. Rien d’officiel n’a été annoncé.[^aia-proc]

Une entreprise utilisatrice n’est pas toujours à l’écart de ces règles. Si elle modifie fortement un modèle par **fine-tuning**, elle peut en devenir le fournisseur. C’est à vérifier avant de diffuser un modèle dérivé.

## 20.5 Marquer les contenus générés

L’article 50 du règlement vise quatre situations : une personne parle à une machine, un système produit du contenu, un autre reconnaît les émotions ou classe les personnes, un contenu truqué ressemble au réel. Deux acteurs sont concernés. Le **fournisseur** du système marque les contenus de façon lisible par une machine. Le **déployeur** signale aux personnes un hypertrucage, ou un texte d’intérêt public publié sans relecture humaine responsable.[^art50]

Un code de bonnes pratiques volontaire, publié le 10 juin 2026, précise comment s’y prendre. Il repose sur une idée réaliste : aucune technique ne suffit seule, il faut donc en **superposer plusieurs**.[^code-marquage]

```mermaid
flowchart TB
    G["Contenu généré"] --> M["Métadonnées signées<br/>origine et modifications"]
    G --> W["Filigrane invisible<br/>dans l'image, le son, le texte"]
    G --> E["Étiquette visible<br/>pour les personnes"]
    M --> V["Vérification"]
    W --> V
    V --> R["Provenance établie,<br/>ou inconnue"]
```


**Les métadonnées signées** sont le mécanisme le plus précis. Le standard ouvert C2PA attache au fichier un historique signé : quel appareil ou quel outil l’a créé, quelles retouches ont suivi.[^c2pa] Son défaut est de se perdre facilement. Une capture d’écran, un passage par certaines messageries, et l’historique disparaît.

**Le filigrane** se loge dans le contenu lui-même, sans être perçu. Il résiste mieux à la recopie. Pour un texte, il oriente légèrement le choix des mots et se détecte par une analyse statistique, ce qui suppose un passage assez long. Une reformulation soignée l’affaiblit ou l’efface, et des chercheurs ont montré qu’on pouvait aussi l’imiter pour faire passer un texte humain pour une production de machine.[^filigrane-limites] D’autres travaux constatent qu’il reste détectable sur de longs passages, même remaniés.[^filigrane-robuste]

![Un texte généré, avec ou sans filigrane, échappe au détecteur après reformulation ; un texte humain peut recevoir un faux filigrane](../../../../assets/ia-et-securite-filigrane-contournement.webp)

*Les deux faiblesses de la détection. En rouge, une reformulation fait disparaître la marque. En bleu, un tiers apprend le filigrane et l’imite sur un texte humain. Figure : [arXiv 2303.11156](https://arxiv.org/abs/2303.11156), figure 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Les détecteurs sans filigrane**, qui jugent un texte à son style, sont les plus fragiles. Ils accusent à tort, notamment des personnes qui écrivent dans une langue apprise. Un tel résultat ne devrait jamais fonder à lui seul une sanction disciplinaire, un refus d’indemnisation ou une note d’examen.

Pour la sécurité, la conclusion se formule en une phrase : **l’absence de marque ne prouve rien**. L’attaquant utilise un modèle ouvert qui ne marque pas. Le marquage aide les acteurs honnêtes à prouver l’origine de leurs contenus, et c’est dans ce sens que l’entreprise a intérêt à s’en servir : signer ses communiqués, ses vidéos officielles, les messages de ses dirigeants, pour que le public ait un moyen de reconnaître le vrai.

[^ai-act-2]: [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R1689) sur l’intelligence artificielle, EUR-Lex.
[^annexe3]: Règlement (UE) 2024/1689, [annexe III, point 5](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/annex-3), service d’aide de la Commission européenne.
[^aia-proc]: [ActuIA](https://www.actuia.com/actualite/lue-prepare-des-procedures-ai-act-contre-openai-et-anthropic-selon-bloomberg/), décembre 2026.

-----

[^aia-26]: Règlement (UE) 2024/1689, [article 26](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-26), service d’aide de la Commission européenne. Ces obligations suivent le calendrier du haut risque (20.2).
[^aia-27]: Règlement (UE) 2024/1689, [article 27](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-27).
[^fria-modele]: Commission européenne, [projet de modèle d’analyse d’impact sur les droits fondamentaux](https://digital-strategy.ec.europa.eu/en/news/commission-seeks-feedback-draft-template-fundamental-rights-impact-assessment-under-ai-act), 16 novembre 2026.
[^art50]: Commission européenne, [questions et réponses sur la transparence des systèmes d’IA](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-and-code-practice-transparent-ai-systems).
[^code-marquage]: Commission européenne, [code de bonnes pratiques sur la transparence des contenus générés](https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content), 10 juin 2026.
[^c2pa]: C2PA, [présentation du standard](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html).
[^filigrane-limites]: V. S. Sadasivan et al., [*Can AI-Generated Text be Reliably Detected?*](https://arxiv.org/abs/2303.11156), 2023.
[^filigrane-robuste]: J. Kirchenbauer et al., [*On the Reliability of Watermarks for Large Language Models*](https://arxiv.org/abs/2306.04634), 2023.
