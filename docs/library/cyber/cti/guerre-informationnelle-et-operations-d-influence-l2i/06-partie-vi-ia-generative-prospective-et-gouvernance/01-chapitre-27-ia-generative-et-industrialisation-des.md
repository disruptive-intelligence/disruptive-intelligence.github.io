---
title: Chapitre 27 — IA générative et industrialisation des opérations d'influence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie VI — IA générative, prospective et gouvernance
  - index.md
---

## 27.1 Le changement de paradigme

Avant l'IA générative, produire du contenu de qualité dans une langue cible étrangère était cher et lent — il fallait des locuteurs natifs, des rédacteurs, des traducteurs, des producteurs vidéo. L'IA a abaissé le coût marginal de production à un niveau quasi nul. Un opérateur peut générer des articles personnalisés dans des dizaines de langues, produire des voix synthétiques dans n'importe quel accent, créer des vidéos avec des présentateurs générés, et personnaliser les messages à l'échelle individuelle.

L'économie change, mais pas partout. Le coût de **production** tend vers zéro. Restent chers : obtenir une audience, garder des comptes en vie, passer pour un membre de la communauté visée. C'est là que la défense a prise.

## 27.2 Les usages documentés

Le rapport VIGINUM sur l'IA et la menace informationnelle (février 2025) identifie les usages documentés : génération de texte (articles, commentaires, reformulations pour contourner la détection), traduction idiomatique, création de photos de profil, génération de deepfakes vidéo et audio, et personnalisation des messages.
**L'état fin 2026 :**

- **Fréquence** : 27 % des incidents recensés par le SEAE en 2025 comportaient de l'IA[^eeas4-7]. Chez Meta, **tous** les réseaux démantelés au premier semestre 2026 en utilisaient[^metah2-10].
- **Usage principal** : l'arrière-boutique. Traduire, réécrire, planifier, rédiger les comptes rendus au donneur d'ordre. *Dark Clark* s'en est servi pour bâtir un faux centre de recherche en Amérique latine, plus de 60 articles à l'appui[^openai-6].
- **Escroquerie au recrutement** : des comptes liés à la société moscovite Skala ont employé Claude, ChatGPT et les plateformes de Meta pour attirer des étrangers par de fausses offres d'emploi vers des contrats militaires russes[^skala-2]. L'influence sert ici à obtenir une signature, pas une opinion.
- **Erreurs révélatrices** : consigne laissée dans l'article, visage de faux présentateur réutilisé, traduction littérale d'un idiome.

**Volume n'est pas influence.** VIGINUM (2025) et Meta (2026) aboutissent au même constat : l'IA augmente les quantités, sans rupture d'efficacité observée. Le verrou reste la diffusion.

## 27.3 Viser la machine plutôt que le lecteur

Une part croissante du public s'informe par un assistant d'IA. Deux voies pour l'atteindre :

- **Le corpus d'entraînement** : saturer le web de textes pour qu'ils soient absorbés (*LLM grooming*). Le DFRLab a retrouvé des contenus du réseau Pravda et de RT dans Common Crawl, archive publique du web qui sert à entraîner de nombreux modèles[^dfrlab].
- **La recherche en direct** : être la seule page qui répond à une question rare. L'assistant la cite faute de mieux.

**L'effet est débattu :**

| Étude | Méthode | Résultat |
|---|---|---|
| NewsGuard, mars 2025 | 15 récits faux, dont des questions **orientées ou piégées** | Récit répété dans environ 33 % des réponses |
| *HKS Misinformation Review*, oct. 2025 | Questions plus neutres, quatre assistants | 5 % de réponses répétant le faux, 8 % citant un site du réseau |

Sources : NewsGuard[^ngpravda] ; revue de Harvard[^hks].

L'interprétation la mieux étayée est celle du **vide informationnel** : les assistants se trompent surtout là où aucune source fiable n'a écrit. La parade est donc à la portée de chaque organisation : **publier une page claire, datée et indexable** sur les sujets où elle risque d'être visée.

**Audit simple, chaque mois :**

1. Vingt questions fixes sur son organisation et ses sujets, neutres puis orientées.
2. Trois assistants au moins, en français et dans la langue de l'adversaire supposé.
3. Noter la réponse, les sources citées, la date.
4. Vérifier les domaines cités contre les listes publiques du réseau Pravda.

## 27.4 La persuasion conversationnelle et les essaims d'agents

**Ce qui est démontré en laboratoire :**

- Une conversation avec un modèle **déplace** les opinions politiques, davantage qu'un message statique. Étude sur 76 977 participants et 19 modèles[^persu].
- Le levier est la **densité d'arguments factuels**, bien plus que la personnalisation psychologique.
- Les réglages qui rendent le modèle plus persuasif le rendent aussi **moins exact**.
- L'effet se retrouve dans des contextes électoraux de plusieurs pays[^persunat].

**Ce qui est redouté :** des **essaims d'agents**, comptes autonomes qui gardent une mémoire, s'adaptent à une communauté et testent leurs messages en continu. Vingt-deux chercheurs en ont décrit le risque dans *Science* en janvier 2026[^essaims]. Fin 2026, Meta dit ne pas encore observer d'agents d'influence à grande échelle[^metah2-10].

**Ce que cela change pour la détection :** le copier-coller et la synchronisation disparaissent. Restent l'infrastructure, l'origine des comptes, la cohérence d'une biographie dans la durée, et la **convergence** de comptes sans lien apparent vers la même conclusion.

## 27.5 Contre-mesures : ce qu'elles couvrent vraiment

| Mesure | Ce qu'elle apporte | Ce qu'elle ne fait pas |
|---|---|---|
| **C2PA / Content Credentials** | Prouve l'origine d'un fichier signé | Ne dit rien d'un fichier **sans** signature ; souvent effacé au partage |
| **Filigrane invisible** (SynthID…) | Survit à une partie des recadrages et compressions | Ne couvre que l'outil qui l'a posé ; absent des modèles ouverts |
| **AI Act, article 50** | Marquage des contenus générés et mention des deepfakes | Un opérateur clandestin ne respecte pas la règle |
| **Détecteurs** | Tri rapide de grands volumes | Pas de preuve ; vieillissent vite |
| **Suspension par le fournisseur d'IA** | Coupe l'outil et révèle les consignes | Reste possible de passer à un modèle local |

La direction utile est de **prouver le vrai** plutôt que de traquer le faux : signer ses propres publications, conserver les originaux, tenir une page de référence des communications officielles.

## 27.6 Vers le « doute profond »

Pour le texte et pour un extrait audio court, distinguer le vrai du faux par le seul contenu n'est déjà plus fiable. La confiance se déplace donc du **contenu** vers la **source** et la chaîne de transmission. Le concept de « deep doubt » — un scepticisme généralisé où les citoyens ne parviennent plus à distinguer le vrai du faux — est le risque ultime. Il profite à ceux qui ont un fait réel à nier (Ch.1).

[^eeas4-7]: SEAE, [4th EEAS Annual Report on Foreign Information Manipulation and Interference Threats](https://www.eeas.europa.eu/eeas/4th-eeas-annual-report-foreign-information-manipulation-and-interference-threats_en), mars 2026.
[^metah2-10]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.
[^openai-6]: Rapport d'OpenAI du 8 octobre 2026 sur les opérations *Dark Clark* et *Bogus Bylines*, d'après [Qazinform](https://qazinform.com/news/openai-disrupts-russian-iranian-ai-enabled-influence-operations-e46004) et [BusinessToday](https://www.businesstoday.in/technology/news/story/openai-bans-russian-and-iranian-accounts-over-ai-powered-fake-news-campaigns-targeting-global-audiences-560608-2026-10-09).
[^skala-2]: [Anthropic, OpenAI and Meta report a deceptive drive to recruit foreigners for Russia's war](https://onthewire.ai/article/anthropic-openai-and-meta-report-a-moscow-firm-s-deceptive-drive-to-recruit-fore), On The Wire, 16 décembre 2026 ; démenti dans [Al Jazeera](https://www.aljazeera.com/news/2026/12/16/tech-firms-say-they-busted-recruitment-campaign-for-russias-war-in-ukraine), 16 décembre 2026.
[^dfrlab]: DFRLab, [Pravda in the pipeline](https://dfrlab.org/2026/04/08/pravda-in-the-pipeline/), 8 avril 2026.
[^ngpravda]: NewsGuard, [A well-funded Moscow-based global “news” network has infected Western AI tools](https://www.newsguardrealitycheck.com/p/a-well-funded-moscow-based-global), 6 mars 2025.
[^hks]: [LLMs grooming or data voids?](https://misinforeview.hks.harvard.edu/article/llms-grooming-or-data-voids-llm-powered-chatbot-references-to-kremlin-disinformation-reflect-information-gaps-not-manipulation), *HKS Misinformation Review*, octobre 2025.
[^persu]: [The levers of political persuasion with conversational artificial intelligence](https://www.science.org/doi/10.1126/science.aea3884), *Science*, 4 décembre 2025.
[^persunat]: [Persuading voters using human–artificial intelligence dialogues](https://www.nature.com/articles/s41586-025-09771-9), *Nature*, 4 décembre 2025.
[^essaims]: [How malicious AI swarms can threaten democracy](https://www.science.org/doi/10.1126/science.adz1697), *Science*, 22 janvier 2026.

---
