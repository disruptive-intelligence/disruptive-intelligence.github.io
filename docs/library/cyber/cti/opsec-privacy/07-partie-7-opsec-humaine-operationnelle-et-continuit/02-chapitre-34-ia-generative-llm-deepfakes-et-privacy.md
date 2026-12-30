---
title: Chapitre 34 — IA générative, LLM, deepfakes et privacy
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 7 — OPSEC humaine, opérationnelle et continuité
  - index.md
---

## 34.1 Quatre vagues qui changent le paysage

L’IA générative 2023-2026 a modifié quatre vecteurs :

- **Création de contenu falsifié** plausible (texte, image, vidéo, voix) à coût marginal nul.
- **Capacité d’attaque automatisée** (phishing personnalisé à grande échelle, génération de pretext crédibles).
- **Aspiration de données** : modèles entraînés sur du contenu massif incluant des données personnelles.
- **Intégration dans les appareils** (Apple Intelligence, Gemini sur Android, Copilot dans Windows) : nouvelles surfaces d’exposition.

## 34.2 LLM cloud : ce que ton fournisseur voit

Quand tu utilises ChatGPT, Claude, Gemini, Mistral Le Chat depuis le navigateur ou l’app, tu envoies tes prompts à leurs serveurs. Conséquences :

- **Stockage** : par défaut, les conversations sont conservées. Leur usage pour l’entraînement dépend d’un **réglage**, souvent activé.
- **Accès** : employés habilités (sécurité, abus), prestataires, justice sur réquisition.
- **La suppression n’est pas toujours immédiate, ni garantie.** De mai à septembre 2025, une décision de justice américaine a obligé OpenAI à conserver des conversations que les utilisateurs avaient supprimées, dans son litige avec le *New York Times*[^oaiord].
- **Liens de partage** : une conversation « partagée » est une page publique. Des milliers se sont retrouvées dans les moteurs de recherche en 2025.
- **Pas d’E2EE** : du contenu en clair entre toi et le fournisseur.
- **Publicité** : des annonces ciblées apparaissent depuis 2026 dans l’offre gratuite et l’offre d’entrée de ChatGPT.
- **Sensibilité** : un prompt révèle ton sujet d’intérêt, ton vocabulaire, ton style, ton contexte professionnel.

**Comportements à éviter** : envoyer à un LLM cloud des informations personnelles identifiantes sensibles (numéros, noms de sources, contenus internes confidentiels, dossiers médicaux).

## 34.3 Modes « privacy » des fournisseurs

Plusieurs fournisseurs proposent des options :

- **ChatGPT « Temporary Chat »** : hors historique, sans entraînement, supprimé après 30 jours. À activer à chaque fois. L’entraînement se coupe dans Paramètres > Gestion des données.
- **Claude.ai** : depuis août 2025, les comptes grand public ont un réglage « Aider à améliorer Claude ». Activé : les conversations peuvent servir à l’entraînement et sont gardées jusqu’à **5 ans**. Désactivé : suppression sous 30 jours après effacement. Les conversations privées (*incognito*) sont exclues dans tous les cas[^anthropic].
- **API mode** vs **interface chat** : l’API offre généralement de meilleures garanties contractuelles (pas d’entraînement, rétention configurable). Pour usage pro sérieux.
- **Plans entreprise** : politiques de rétention contrôlées contractuellement.
- **Exception commune** : une conversation signalée comme dangereuse, ou un avis donné par « pouce », peut être conservée bien plus longtemps, quel que soit le réglage.

Lire la politique du fournisseur à jour est indispensable, les choses bougent vite.

## 34.4 LLM locaux : Ollama, LM Studio, llama.cpp

L’alternative privacy : faire tourner un LLM **sur ta machine**. Le prompt ne quitte jamais ton appareil.

- **Ollama** : runner simple pour modèles ouverts (Llama, Mistral, Qwen, etc.). Installation en quelques commandes, modèles téléchargés localement.
- **LM Studio** : interface graphique, profil grand public.
- **llama.cpp** : moteur d’inférence efficace, base de plusieurs solutions.

**Performance** : sur Mac M-series ou laptop avec GPU récent, les modèles de 8 à 30 milliards de paramètres suffisent pour résumer, traduire, reformuler ou classer. Prévoir 16 Go de mémoire au minimum, 32 Go pour être à l’aise. L’écart avec les meilleurs modèles en ligne reste net sur le raisonnement complexe.

**Pour qui** : profils qui traitent des informations confidentielles et veulent rester maîtres. Excellent pour analyse de documents sensibles, brainstorming privé, drafting de notes confidentielles.

**Local ne veut pas dire étanche** :

- l’historique est écrit en clair sur le disque : chiffrement du disque obligatoire ;
- vérifier que l’outil n’a pas de fonctions « cloud » activées, et tester **réseau coupé** ;
- ne pas exposer le serveur local au réseau : des milliers d’instances Ollama sont trouvables sur Internet ;
- télécharger les modèles depuis la source officielle, au format GGUF ou safetensors.

## 34.5 Connecteurs IA (MCP, plug-ins, agents)

L’année 2024-2025 a vu se généraliser les **connecteurs** entre LLM et données utilisateur : MCP (Model Context Protocol), plug-ins, agents qui lisent ton calendrier, tes emails, tes documents.

**Risques** :

- **Élargissement de surface** : l’agent peut accéder à tes données plus largement que tu ne le réalises.
- **Prompt injection** : un document piégé peut faire faire des actions à un agent (exfiltration, modifications, envoi de messages). Aucune parade complète n’existe à ce jour.
- **Persistance** : agent qui s’authentifie une fois et tourne en arrière-plan.
- **Données exposées au fournisseur LLM** : tout ce que l’agent lit, le LLM l’a vu.

**Les trois ingrédients à ne jamais réunir** dans un même agent : accès à des données privées, lecture de contenus venus de l’extérieur (mails, pages web), et moyen d’envoyer quelque chose dehors. Avec les trois, un simple mail piégé suffit à faire sortir tes documents.

**Pratique défensive** :

- Privilégier connecteurs avec accès *en lecture* uniquement quand possible.
- Limiter la portée (scope minimal sur OAuth).
- Audit régulier des autorisations.
- Pour profil sensible : pas de connecteur sur comptes critiques.

## 34.6 Apple Intelligence, Microsoft Copilot, Gemini sur Android

Intégrations IA system-level. Spécificités :

- **Apple Intelligence** : revendique « Private Cloud Compute » avec architecture attestable. Pour requêtes locales (Siri reformulation, etc.) : on-device. Pour les requêtes complexes : serveurs dédiés d’Apple, sans conservation, dont le code est publié pour vérification par des chercheurs. Ce n’est pas du bout en bout au sens d’une messagerie : le serveur traite la demande en clair, dans un environnement contrôlé. Les demandes confiées à un modèle tiers suivent les règles de ce tiers.
- **Microsoft Copilot dans Windows et Recall** : Recall est annoncée comme une fonctionnalité réservée aux **Copilot+ PCs** (matériel récent intégrant un NPU dédié), **opt-in** au niveau de l’utilisateur (la fonctionnalité n’est pas activée par défaut depuis le re-lancement), avec snapshots stockés localement et index présentés par Microsoft comme chiffrés et traités dans une enclave isolée par virtualisation (VBS), déverrouillée par Windows Hello. La fonctionnalité avait été initialement déployée sans ces garanties en 2024, ce qui avait suscité une vague de critiques de chercheurs en sécurité ; Microsoft a suspendu puis re-lancé Recall fin 2024 avec ces protections additionnelles. Les critiques de fond persistent : capture régulière de l’écran indexée par IA crée par construction une base d’informations sensibles, dont la sécurité repose sur cette enclave et sur l’absence de compromission de la session. Pour profils sensibles : laisser Recall désactivé.
- **Gemini sur Android** : intégration profonde aux services Google, transmission cloud par défaut.

**Pour profils sensibles** : désactiver autant que possible les fonctionnalités IA système qui transmettent du contenu hors appareil.

**Désanonymisation par LLM.** Une étude présentée à USENIX Security 2026 montre que des modèles relient automatiquement des comptes pseudonymes à des personnes réelles, à partir du seul contenu publié : jusqu’à 55 % des comptes retrouvés avec 90 % de précision, dans certains jeux de données[^deanon-2]. Ce travail prenait des heures à un enquêteur. Conséquence pour un pseudonyme : **chaque détail biographique compte et s’additionne** (métier, ville, âge des enfants, voyage). Voir Ch 35.4.

## 34.7 Aspiration de données par entraînement

Les modèles LLM ont été entraînés sur des corpus massifs incluant du contenu public (web crawl) et parfois privé (litiges en cours sur sources illégales). Conséquence : il existe des cas documentés où des modèles **regurgitent** verbatim du contenu d’entraînement, y compris des données personnelles.

**Mitigation côté utilisateur** :

- Limiter ta présence publique (Ch 5-8) limite ce qui peut être ingéré.
- Demandes d’opt-out auprès des fournisseurs (parfois disponibles, parfois théoriques).
- Surveiller les outputs sur ton propre nom dans les LLM publics.

## 34.8 Robots.txt, ai.txt, droit à l’opposition au scraping

Pour qui produit du contenu en ligne et veut limiter son ingestion :

- **robots.txt** : standard historique, respecté par Google et Bing, ignoré par certains crawlers d’entraînement.
- **ai.txt** : proposition restée marginale ; les grands robots se bloquent plutôt par leur nom dans `robots.txt` (GPTBot, ClaudeBot, Google-Extended, CCBot).
- **Méta-tags HTML** : `<meta name="robots" content="noai, noimageai">` (convention non officielle, efficacité faible).
- **Cloudflare AI bot blocking** : depuis 2024, option dans Cloudflare pour bloquer les bots IA identifiés.
- **Cadre légal** : le RGPD (art. 21) permet l’opposition au traitement, applicable au scraping pour entraînement selon une lecture progressivement reconnue. La directive sur le droit d’auteur de 2019 (art. 4) prévoit le « opt-out » pour le data mining commercial.

## 34.9 Deepfakes vidéo : état 2025-2026

La qualité des deepfakes vidéo a passé en 2024-2025 le seuil de plausibilité pour observateur non averti. Outils : Veo (Google), Runway, Kling, HeyGen, et de nombreux modèles ouverts, sans garde-fou. Le remplacement de visage **en direct** pendant un appel est accessible à un particulier.

Cas documentés :

- Faux Zelensky annonçant capitulation (2022, peu convaincant à l’époque).
- Fausses vidéos de responsables politiques avant des scrutins, dans presque chaque campagne européenne depuis 2024.
- Sextorsion par deepfake en croissance, particulièrement contre femmes (cf. Sensity, Cyber Civil Rights Initiative).
- Fausse réunion vidéo chez Arup, Hong Kong, début 2024 : environ 25 M$ virés. Les faux collègues étaient des vidéos **préenregistrées**, d’après la police : la victime n’a presque pas interagi.

## 34.10 Deepfakes audio : voice cloning

Encore plus mature que la vidéo. Outils : ElevenLabs, Resemble AI, plus solutions open source. Quelques secondes suffisent pour une imitation reconnaissable, quelques minutes pour une voix difficile à distinguer, surtout au téléphone où le son est dégradé.

Cas en croissance :

- Faux appels « ton enfant a un accident, envoie de l’argent » utilisant la voix clonée.
- Faux PDG demandant virement urgent.
- Phishing vocal personnalisé.

## 34.11 Biométrie vocale et auth téléphonique

Implication : la sécurité par « reconnaissance de la voix » au téléphone (utilisée par certaines banques, services administratifs, serveurs vocaux) est devenue **structurellement faible**. Les institutions qui en dépendent migrent ou doivent.

**Pour toi** : si une institution te propose auth vocale comme seule MFA, refuser. Demander alternative.

## 34.12 Procédures anti-deepfake en réunion

Pour réunions sensibles à distance :

- **Codes hors bande** : convenir en personne d’une question et d’une réponse, à changer après usage. Mieux qu’un mot unique : une **demande imprévue** dont seule la vraie personne a la réponse.
- **Test visuel** : passer la main devant le visage, se mettre de profil, changer la lumière. Utile si cela échoue, **sans valeur si cela réussit** : les outils progressent chaque mois.
- **Rappel sur canal vérifié** : raccrocher et rappeler sur le numéro connu. C’est la seule vérification qui ne dépend pas des progrès de l’IA.

## 34.13 Détection de deepfake : état de l’art

Outils en croissance, fiabilité partielle :

- **Sensity AI, Reality Defender, Truepic** : commerciaux, focalisés enterprise.
- **Académiques** : suite d’outils universitaires (FaceForensics++, DFDC).
- **Limites** : course à l’armement permanente entre génération et détection. Pas de garantie.

**Stratégie défensive** : ne pas dépendre uniquement de détection ; combiner avec vérification hors bande systématique.

## 34.14 Watermarking : C2PA, SynthID

- **C2PA (Coalition for Content Provenance and Authenticity)** : standard de provenance cryptographique d’images, vidéos, documents. Adobe, Microsoft, Sony, BBC. Embarque dans le fichier l’historique signé de capture et de modifications. Présent dans certains appareils photo et téléphones récents, dont les Pixel 10. **Côté OPSEC, c’est aussi une métadonnée** : vérifier ce qui est inscrit avant de publier une image de source. Pour authentifier l’origine d’un contenu.
- **SynthID** (Google DeepMind) : watermark invisible dans contenus générés par IA Google. Détectable par outils dédiés.
- **Limites** : volontaire, supprimable, partiellement déployé. Utile mais pas suffisant.

## 34.15 IA dans la pile attaquant

Du côté offensif :

- **Phishing personnalisé** : un LLM rédige des emails sur mesure à partir d’OSINT préalable. Qualité linguistique, registre, vocabulaire — quasi parfaits.
- **Vocal phishing** : voice cloning + LLM = conversation crédible.
- **Reconnaissance** : LLM analyse vastes corpus de données fuitées pour identifier patterns exploitables.
- **Génération de pretext** : LLM produit scénarios de social engineering convaincants.

**Conséquence** : la qualité moyenne des attaques augmente. Les indicateurs traditionnels (fautes, formulation maladroite) sont moins fiables. Le filtrage se déplace vers le **comportement** et le **canal** plutôt que le contenu.

## 34.16 IA dans la pile défenseur

Du côté défensif :

- **Détection d’anomalies** : LLM dans EDR pour analyse comportementale.
- **Triage automatique** : assistance pour analystes SOC.
- **Génération de leurres** (honeypots intelligents).
- **Aide à la rédaction de procédures, formation, sensibilisation**.

L’asymétrie en 2026 : l’IA aide les deux camps à l’avantage de l’attaquant *à court terme* (l’attaque scale plus facilement que la défense), le défenseur garde l’avantage de connaître son propre terrain, s’il s’équipe.

## 34.17 Cadre éthique : usage de l’IA dans son propre travail

Ce cours postule un usage IA éthique : compréhension, rédaction, analyse, formation. Pas de génération de contenu trompeur, pas d’impersonation, pas d’utilisation pour harceler. En France, la loi du 21 mai 2024 (SREN) punit la diffusion d’un contenu généré par IA représentant une personne sans son accord, si ce n’est pas évident ou signalé (art. 226-8 du Code pénal), et plus sévèrement un montage à caractère sexuel (art. 226-8-1). Le règlement européen sur l’IA impose depuis août 2026 de signaler les deepfakes.

## 34.18 *Fil rouge* — Léa face à un deepfake de sa source

Au neuvième mois de l’enquête, Léa reçoit un appel vidéo Signal d’un **nouveau numéro**. Le visage et la voix sont ceux de Karim, ton paniqué : « Léa, j’ai besoin que tu rendes les documents, ils savent, c’est dangereux pour ma famille. »

Léa ressent le malaise avant même le contenu. Karim n’a jamais utilisé Signal avec elle, et il réclame une action urgente : deux anomalies d’un coup. Elle pose la question convenue entre eux au début de l’enquête. Silence, puis l’appel est coupé. Elle écrit aussitôt à Karim sur leur canal SimpleX, déjà vérifié. Il répond : il n’a pas appelé.

La conclusion la plus grave n’est pas le deepfake. **Quelqu’un sait que Karim est sa source, et connaît le numéro de Léa.** Elle prévient l’avocate et la rédaction, suspend les échanges, puis cherche d’où vient la fuite.

[^oaiord]: OpenAI, [How we’re responding to The New York Times' data demands](https://openai.com/index/response-to-nyt-data-demands/).
[^anthropic]: Anthropic, [How long do you store my data?](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), juillet 2026.
[^deanon-2]: Lermen et al., [Large-scale online deanonymization with LLMs](https://www.usenix.org/conference/usenixsecurity26/presentation/lermen), USENIX Security 2026. Les auteurs n’ont pas testé la méthode sur de vrais comptes anonymes, pour des raisons éthiques.

-----
