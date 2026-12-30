---
title: 'Chapitre 26 — Social engineering et IA : la révolution en cours'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie VI — Dimensions avancées
  - index.md
---

## 26.1 Le phishing AI-powered

Les LLM (*Large Language Models*) transforment le phishing sur trois points. **La langue** d'abord : la barrière qui protégeait les cibles francophones, les phishings en mauvais français, a disparu. Une faute reste un indice, son absence n'en est plus un. Le modèle adapte aussi le registre et les conventions au contexte culturel de la cible : un email destiné à un cadre allemand ne ressemblera pas à celui destiné à un ingénieur japonais.

**La personnalisation** ensuite. Le profil public de la cible (poste, publications, projets) alimente un message sur mesure en quelques secondes. Dans une expérience sur 101 volontaires, les messages entièrement produits par IA ont obtenu 54 % de clics, autant que ceux d'experts humains, contre 12 % pour des messages génériques.[^heiding-3]

**Le coût**, enfin, change qui est visé : ce niveau de personnalisation, autrefois réservé aux cibles de valeur, devient rentable pour tout le monde.

Mesure partielle de l'effet : l'IC3 a reçu en 2025 plus de 22 000 plaintes mentionnant l'IA, pour 893 millions de dollars de pertes déclarées, sur près de 21 milliards au total.[^ic3-3] L'IA amplifie des fraudes connues plus qu'elle n'en crée.

Unit 42 le constate aussi en réponse à incident : les acteurs de la menace ont utilisé l'IA générative pour créer des leurres hautement personnalisés à partir d'informations publiques, avec un niveau de ton et de timing qui nécessitait auparavant un opérateur humain qualifié.

**Implications pour la défense** : les marqueurs linguistiques de phishing (fautes, registre inapproprié, formulations inhabituelles) ne sont plus des indicateurs fiables. La défense doit se reporter sur les indicateurs structurels (domaine d'expéditeur, headers, comportement de l'email) et les processus de vérification (callback, double validation).

## 26.2 Le vishing deepfake

Le clonage de voix fonctionne avec quelques secondes à quelques minutes d'enregistrement, par des services commerciaux ou des modèles libres. Deux usages sont à distinguer. **Le message ou l'extrait préparé** est simple et courant. Il suffit pour un message vocal, ou pour une phrase d'accroche avant de passer à l'écrit.

**La conversion en direct** va plus loin : l'attaquant parle, et sa voix est transformée au fil de la conversation. Plus exigeante, elle demande un opérateur qui connaît le contexte et les tournures de la personne imitée.

La limite de l'attaque n'est donc plus la voix, mais la connaissance de la personne et des habitudes de l'entreprise.

Les cas d'utilisation offensifs documentés incluent : fraude au président par deepfake vocal (l'attaquant clone la voix du DG à partir d'interviews publiques et appelle le DAF), confirmation téléphonique pour renforcer un BEC email (le « DG » rappelle pour confirmer son email de demande de virement), et vishing de helpdesk avec la voix d'un employé légitime.

**Détection** : ni l'oreille ni les outils automatiques ne sont fiables au téléphone (7.5). La parade reste de vérifier la **demande** par un canal choisi par la cible.

## 26.3 La vidéo deepfake en temps réel

L'affaire Arup est souvent présentée comme une visioconférence truquée en direct. Les éléments donnés par la police décrivent surtout des séquences préparées, avec presque pas d'échange (7.5). Le remplacement de visage en direct existe pourtant, et il est observé dans les faux entretiens d'embauche.

**Signes d'une vidéo préparée** : pas de réponse aux questions imprévues, réunion courte, instructions données par d'autres, passage rapide à l'écrit, coupure invoquée dès que l'on demande quelque chose. **Signes d'un trucage en direct** : décalage entre lèvres et son, contours instables quand la tête tourne ou qu'une main passe devant le visage. Une mauvaise connexion masque ces défauts, et sert souvent d'excuse.

**Défense** : demander un geste imprévu aide encore parfois, mais un test réussi ne prouve rien. L'ordre à retenir est l'inverse : d'abord la procédure (rappel sur un numéro connu, mot de passe convenu, seconde validation), ensuite seulement l'observation.

## 26.4 Les chatbots de social engineering

L'IA agentic appliquée au social engineering représente la prochaine frontière. Des agents conversationnels autonomes, capables de maintenir des conversations cohérentes sur des jours ou des semaines, de s'adapter au style de leur interlocuteur, de gérer les objections et de progresser méthodiquement vers un objectif (collecte d'identifiants, élicitation d'information, construction d'une relation de confiance), permettent le passage à l'échelle de techniques qui étaient auparavant limitées par la disponibilité d'opérateurs humains qualifiés.

Unit 42 classait en 2025 l'IA dite « agentique » comme une couche émergente : reconnaissance automatisée sur plusieurs plateformes, envois coordonnés, rares opérations autonomes de bout en bout. L'usage a progressé depuis, avec des campagnes d'hameçonnage par code d'appareil dont les étapes sont automatisées (Ch.10).

Les implications sont considérables pour les romance scams (un seul opérateur peut gérer des centaines de « relations » simultanées via des chatbots IA), pour l'élicitation (des agents conversationnels capables de mener des conversations d'élicitation structurées en salon professionnel virtuel), et pour le phishing conversationnel (des agents qui répondent aux questions de la cible et adaptent leur prétexte en temps réel).

**Une nouvelle cible : l'assistant IA de l'entreprise.** Un assistant relié à la messagerie et aux fichiers peut être trompé par une consigne cachée dans un email ou un document (injection de prompt). C'est l'équivalent de l'ingénierie sociale appliqué à une machine : même logique de fausse autorité, sans le doute humain. Limiter ses droits et faire confirmer ses actions par une personne. Le sujet est traité dans les cours IA et sécurité.

## 26.5 La course aux armements

La défense face à la menace IA s'organise autour de trois axes : la détection (analyse comportementale des communications, détection d'anomalies dans le style d'écriture, détecteurs de deepfake audio et vidéo, tous avec des erreurs fréquentes en conditions réelles), les processus (vérification out-of-band, double validation, codes de confirmation préétablis — les défenses procédurales sont agnostiques à la technologie utilisée par l'attaquant), et la sensibilisation (former les employés à la réalité de la menace deepfake et IA, sans verser dans l'alarmisme — l'objectif est la vigilance, pas la paranoïa).

On lit souvent que « l'attaquant n'a besoin de réussir qu'une fois ». C'est vrai du premier contact, pas de la suite : pour voler de l'argent ou des données, il doit franchir plusieurs étapes, et le défenseur n'a besoin d'en bloquer qu'une. Encore faut-il que ces étapes existent. La réponse durable est de construire des processus qui fonctionnent **même quand la manipulation est parfaite**, c'est-à-dire qui ne reposent pas sur la capacité d'une personne isolée à détecter une tromperie.

[^heiding-3]: F. Heiding et al., [Evaluating Large Language Models' Capability to Launch Fully Automated Spear Phishing Campaigns](https://arxiv.org/abs/2412.00586), 2024.
[^ic3-3]: FBI, IC3 : [synthèse de l'American Bankers Association](https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/) et [The Register](https://www.theregister.com/2026/04/07/cybercrime_losses_reach_alltime_high/), avril 2026, sur le rapport annuel 2025.

---
