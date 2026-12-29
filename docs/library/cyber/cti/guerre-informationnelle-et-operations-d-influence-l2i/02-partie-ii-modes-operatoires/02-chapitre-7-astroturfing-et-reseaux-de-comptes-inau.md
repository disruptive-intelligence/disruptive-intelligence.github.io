---
title: Chapitre 7 — Astroturfing et réseaux de comptes inauthentiques
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

## 7.1 Définition et mécanique

L'astroturfing — du nom du gazon synthétique Astroturf — désigne la création artificielle d'une apparence de mobilisation populaire spontanée. Dans le contexte des opérations d'influence, il s'agit de faire croire qu'un narratif, une pétition, un hashtag ou une cause bénéficie d'un soutien large et organique alors qu'il est porté par un réseau de comptes coordonnés inauthentiques.

Le terme de *Coordinated Inauthentic Behavior* (CIB), popularisé par Meta dans ses rapports de transparence, est devenu la terminologie de référence. Il désigne des réseaux qui agissent ensemble sous de **fausses identités** pour tromper sur leur origine. Depuis 2017, Meta en a démantelé qui visaient au moins 135 pays[^metah2-4]. Le concept met l'accent sur le comportement (inauthenticité, coordination) plutôt que sur le contenu — ce qui permet d'éviter le piège de l'arbitrage de la vérité.

VIGINUM utilise le « mode opératoire informationnel » (MOI, Ch.3), défini comme un ensemble de comportements, d'outils, de tactiques, techniques et procédures et de ressources adverses mis en œuvre par un acteur ou un groupe d'acteurs malveillants dans le cadre d'une ou de plusieurs opérations informationnelles numériques. Ce concept est plus large que le CIB de Meta, car il ne se limite pas aux réseaux sociaux et intègre l'ensemble de la chaîne d'influence (sites web, newsletters, médias, relais physiques).

## 7.2 Techniques de création de comptes

La création de comptes inauthentiques a considérablement évolué. Les « fermes de comptes » rudimentaires (profils avec des photos volées, des noms incohérents et un historique vide) sont de moins en moins efficaces face à la détection automatisée des plateformes. Les opérations contemporaines utilisent des techniques plus sophistiquées.

Les **comptes générés** associent une photo créée par IA, un nom calibré pour la zone cible, une biographie plausible et un historique factice de publications non controversées (photos de nourriture, commentaires sportifs, mèmes), avant l'activation dans une opération.

Les portraits issus des premiers générateurs, les GAN, se trahissaient par des yeux toujours placés au même endroit, des boucles d'oreilles dépareillées ou un arrière-plan incohérent. Les modèles de diffusion ne laissent plus ces traces. Meta décrit désormais des personas « complets », avec photo, vidéos du même visage inventé, biographie et articles générés ensemble.[^metah2-4]

La photo n'est donc plus un bon point d'entrée. Mieux vaut partir du comportement, des liens et de l'infrastructure. Les détecteurs automatiques de photos générées restent des signaux exploratoires, pas des verdicts (Ch.15 et cours OSINT).

Les **comptes achetés** sur des places de marché spécialisées offrent l'avantage d'un historique réel, d'abonnés authentiques et d'une ancienneté qui résiste aux vérifications de surface. Ce marché est actif et structuré, avec des prix variant selon la plateforme, l'ancienneté, le nombre d'abonnés et le pays. En amont, des fermes de cartes SIM fournissent les numéros nécessaires à la validation des comptes. L'opération européenne **SIMCARTEL** (octobre 2025) a démantelé un service qui avait permis d'ouvrir plus de 49 millions de comptes.[^simcartel] Le chiffre donne la mesure du problème : derrière les opérations politiques, il y a d'abord une industrie de la fraude, dont elles sont clientes.

Les **comptes dormants réactivés** sont des comptes créés longtemps à l'avance, maintenus avec une activité minimale, puis activés au moment d'une opération. Le compte qui a porté la fausse vidéo contre Tim Walz avait un an (Ch.6).

## 7.3 Techniques d'amplification

L'amplification est le mécanisme par lequel un contenu initialement diffusé par un nombre limité de comptes atteint une audience massive. Plusieurs techniques sont documentées.

La **coordination temporelle** est le marqueur comportemental le plus caractéristique : les comptes publient ou partagent le même contenu dans des fenêtres temporelles serrées. VIGINUM l'a relevé dans les opérations liées au Baku Initiative Group.

![Dix comptes publient presque la même phrase à quelques minutes d’intervalle](../../../../assets/guerre-informationnelle-et-operations-d-influence-l2i-bots-meme-message.webp)

*Dix comptes, une seule phrase, trois minutes : la coordination saute aux yeux (Twitter, novembre 2016). Image : Mikko Paananen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Twitter_bots_2016-11-13.png), domaine public.*

Il n'existe pas de seuil universel : une alerte de presse, un match ou une consigne militante produisent aussi des pics. Comparer toujours à un **échantillon témoin** pris sur un sujet voisin, à la même heure.

Le **hashtag hijacking** consiste à s'emparer d'un hashtag existant (populaire ou lié à un événement en cours) pour y injecter du contenu manipulé, ou à créer un hashtag dédié et le propulser dans les tendances par la coordination de comptes inauthentiques.

L'**achat d'engagement** (likes, followers, vues, retweets) est un service commercial facilement accessible qui permet de gonfler artificiellement la visibilité et la crédibilité apparente d'un contenu ou d'un compte. Les tarifs sont dérisoires : quelques dizaines d'euros pour des milliers de likes ou de followers.

Les **publicités** contournent le besoin d'abonnés. Doppelgänger a acheté en masse des annonces sur Facebook pour envoyer vers des clones de médias. En 2026, ses annonces ne contiennent plus aucun lien, seulement une image et une phrase, ce que Meta appelle des « mèmes vers nulle part ». La plupart sont bloquées avant diffusion[^metah2-4].

Depuis l'interdiction des annonces politiques par Meta et Google dans l'UE (octobre 2025), un opérateur déclare simplement sa publicité comme **non politique**. Chercher dans la bibliothèque publicitaire par mot-clé et par page, sans se limiter à la catégorie « politique ».

**L'amplification par commentaires automatiques** progresse : des comptes branchés sur l'API d'un modèle d'IA répondent en masse, avec des phrases toutes différentes et adaptées au contexte. La recherche de copier-coller ne les voit plus.

## 7.4 Plateformes spécifiques

Chaque plateforme a des caractéristiques qui influencent la manière dont les opérations s'y déploient.

**X (ex-Twitter)** concentre 88 % de l'activité observée par le SEAE. Ce chiffre contient un biais : X est aussi la plateforme que les chercheurs savent le mieux observer, parce que son API a longtemps permis une collecte systématique. Ce n'est plus vrai depuis 2023. L'API est devenue payante et la collecte par les chercheurs est entravée, ce qui est l'un des motifs de l'amende européenne de décembre 2025.[^xfine-2]

Deux détails servent à l'analyste. La coche bleue s'achète : elle ne vérifie pas l'identité, mais augmente la visibilité. Et depuis novembre 2025, X affiche le **pays de création et de connexion** approximatif d'un compte. C'est un indice utile, qu'un simple VPN suffit à fausser.

**TikTok** est un terrain d'opération croissant en raison de son algorithme de recommandation : un contenu peut devenir viral sans que son auteur ait d'abonnés. En Roumanie, en 2024, la campagne pour Călin Georgescu a combiné comptes dormants réactivés, influenceurs payés sans mention et commentaires en masse (Ch.25). L'accès aux données reste limité, et la recherche par mot-clé ne donne qu'une image partielle.

Aux États-Unis, le service est exploité depuis le 22 janvier 2026 par une coentreprise menée par des investisseurs américains, qui annonce réentraîner la recommandation sur des données locales. Les constats faits sur la version européenne ne s'y transposent donc plus automatiquement.

**Telegram** est devenu la base arrière des opérations : coordination, stockage de vidéos, diffusion vers les audiences russophones. Ses canaux publics diffusent à sens unique, sans limite d'abonnés, et se lisent sans compte dans un navigateur (`t.me/s/…`).

On croit souvent Telegram opaque. C'est au contraire l'une des plateformes les plus **faciles à collecter**, car son interface officielle donne accès à l'historique, aux vues et aux transferts des canaux publics. Seuls les groupes privés restent fermés. Le champ « transféré de » est particulièrement précieux, puisqu'il permet de reconstruire la chaîne de diffusion ; c'est souvent la meilleure donnée du dossier.

Sa régulation reste un angle mort. Telegram déclare moins de 45 millions d'utilisateurs dans l'UE et échappe donc au régime des très grandes plateformes ; la Belgique le supervise. Son fondateur, mis en examen à Paris en août 2024, a été entendu une quatrième fois en juillet 2026, et l'instruction est toujours ouverte.

**Facebook et Instagram (Meta)** restent importants pour les groupes locaux, les diasporas et la publicité ciblée. Meta publie un rapport semestriel sur les réseaux démantelés, avec des indicateurs techniques sur GitHub. En 2025, l'entreprise a remplacé aux États-Unis les vérificateurs professionnels par des notes de la communauté (Ch.20).

**D'autres espaces sont trop souvent oubliés.** Sur **YouTube**, des chaînes montées en série utilisent une voix synthétique, puis changent de nom. Les chaînes publiques de **WhatsApp** dépassent 45 millions d'utilisateurs dans l'UE et relèvent désormais du régime renforcé du DSA.[^vlop] **Bluesky, Threads, Reddit et Discord** sont moins suivis, ce qui en fait autant d'angles morts.

Les **assistants d'IA**, enfin, sont devenus une source d'information à part entière. Ils répondent à des questions d'actualité et citent parfois des sites de propagande (Ch.27). ChatGPT a été désigné très grand moteur de recherche au titre du DSA le 31 août 2026, avec 159 millions d'utilisateurs mensuels dans l'UE.[^vlop]

## 7.5 Limites et contre-mesures

Les plateformes détectent et suppriment régulièrement des réseaux de CIB — les *takedowns* sont documentés dans les rapports de transparence. Cependant, la reconstitution des réseaux après suppression est rapide et peu coûteuse. Un réseau de comptes supprimé sur X peut être remplacé en quelques jours. Le déplacement vers des plateformes moins modérées (Telegram, Rumble, Odysee, VKontakte) est une réponse classique aux takedowns.

La coopération entre VIGINUM et les plateformes, bien que renforcée en 2024, reste « objectivement en-deçà des attentes légitimes » selon le rapport d'activité de VIGINUM, notamment sur l'accès aux APIs nécessaires à l'identification des ingérences.

> **🔵 BROUILLARD — Épisode 3**
> L'analyse approfondie des 47 comptes initiaux révèle un réseau plus étendu. Parmi les comptes identifiés, 38 ont des photos de profil présentant des caractéristiques compatibles avec une génération par IA — mais l'analyse est nuancée : les détecteurs automatiques donnent des résultats contradictoires sur certains profils. L'analyse manuelle identifie des artefacts subtils (texture de l'arrière-plan, incohérence de la ligne des cheveux) sur la majorité des images. Neuf comptes sont des comptes anciens avec un changement de nom récent — probablement achetés. En élargissant la recherche par analyse de réseau (qui retweet qui, qui partage les mêmes URLs), le réseau s'étend à plus de 200 comptes sur X, 50 comptes Facebook, 12 canaux Telegram, et 3 sites web de réinformation avec une newsletter commune. Élise documente les indicateurs d'opération dans sa fiche d'analyse.

[^metah2-4]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.
[^simcartel]: Europol, [Cybercrime-as-a-service takedown: 7 arrested](https://www.europol.europa.eu/media-press/newsroom/news/cybercrime-service-takedown-7-arrested), 17 octobre 2025.
[^xfine-2]: Commission européenne, [Commission fines X €120 million under the Digital Services Act](https://digital-strategy.ec.europa.eu/en/news/commission-fines-x-eu120-million-under-digital-services-act), 5 décembre 2025.
[^vlop]: Commission européenne, [liste des très grandes plateformes et moteurs de recherche désignés](https://digital-strategy.ec.europa.eu/en/policies/list-designated-vlops-and-vloses), consultée en décembre 2026.

---
