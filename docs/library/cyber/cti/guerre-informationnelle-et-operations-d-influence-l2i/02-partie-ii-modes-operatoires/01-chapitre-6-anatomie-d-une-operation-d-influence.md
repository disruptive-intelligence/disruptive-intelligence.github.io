---
title: Chapitre 6 — Anatomie d'une opération d'influence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

le cycle opérationnel

## 6.1 Le modèle en 5 phases

Une opération d'influence structurée suit un cycle opérationnel qui peut être décomposé en cinq phases, inspiré du modèle kill chain adapté au domaine informationnel.

**Phase 1 — Reconnaissance.** L'opérateur cherche les fractures déjà ouvertes :

- sujets de polarisation, personnalités influentes, écosystème médiatique ;
- fonctionnement de la recommandation sur chaque plateforme ;
- calendrier : élections, crises, procès, commémorations.

Storm-1516 adapte ainsi ses récits au pays : immigration en France, corruption supposée de l'Ukraine aux États-Unis, énergie et réfugiés en Allemagne.

**Phase 2 — Préparation.** Tout ce qui se met en place avant la première publication :

- **comptes** : photo générée, biographie, historique factice de publications anodines ;
- **domaines** : sites d'information ou clones de médias ;
- **canaux d'amplification** : Telegram, newsletters, influenceurs sous contrat ;
- **contenus** : articles, vidéos avec acteurs, deepfakes, mèmes.

Certains comptes de Storm-1516 ont été créés **un an** avant leur emploi[^s1516-3]. Une date de création ancienne ne prouve donc rien.

**Phase 3 — Injection.** Le récit entre dans l'espace public. C'est le moment le plus fragile pour l'opérateur : le **primo-diffuseur** est peu protégé et son compte dit beaucoup. Storm-1516 emploie trois vecteurs :

- des comptes jetables sur X, abandonnés après usage ;
- des tiers rémunérés pour publier une vidéo fournie ;
- les faux sites de CopyCop.

> **Geste clé.** Archiver le premier message **dans l'heure** (capture, URL, identifiant numérique du compte, horodatage). Il est souvent supprimé dès que la reprise a pris.

**Phase 4 — Amplification et blanchiment.** Le contenu passe de sources suspectes à des sources présentables :

1. compte jetable ;
2. média étranger payé, blog d'opinion ou influenceur ;
3. relais liés à la Fondation pour combattre l'injustice (FCI) ou à l'Association des journalistes des BRICS (BJA) ;
4. médias d'État russes et chaînes Telegram ;
5. parfois, une personnalité politique ou un grand média.

À chaque étape, la citation remonte à l'étape précédente et non à la source. C'est ce qui rend le récit « sourcé ».

**Phase 5 — Exploitation.** L'opérateur capitalise sur l'impact : le narratif a pénétré le débat public, des médias mainstream en parlent (même pour le contester), des personnalités politiques le relayent ou le commentent, la perception publique est modifiée. Des récits de Storm-1516 ont été repris par des élus du Congrès américain pour contester l'aide à l'Ukraine. L'exploitation peut aussi inclure l'alimentation de la propagande interne — les narratifs anti-occidentaux de Storm-1516 sont systématiquement repris par des canaux Telegram russophones pour alimenter le récit domestique russe.

## 6.2 Le framework DISARM

Le framework DISARM (*Disinformation Analysis and Risk Management*) est le principal langage de description des opérations d'influence. Né en 2019 sous le nom d'AMITT, il reprend la logique de la matrice MITRE ATT&CK en cybersécurité : une matrice de tactiques, techniques et procédures (TTPs) adaptée au domaine informationnel.

Il range les opérations en **quatre phases** (planifier, préparer, exécuter, évaluer) et **seize tactiques**, elles-mêmes déclinées en techniques numérotées. Exemple : la tactique « Élaborer les récits » (TA14) contient « Exploiter des récits existants » (T0003), « Développer des récits contradictoires » (T0004), « Exploiter des récits complotistes » (T0022) ou « Intégrer les vulnérabilités du public visé » (T0083).

La version 1.6 (novembre 2024) a beaucoup étoffé la description des **moyens** : personas (T0097), comptes (T0146), infrastructures (T0149), communautés (T0151). Le dépôt public n'a pas reçu d'évolution notable depuis février 2025[^disarm] : vérifier la version avant de citer un identifiant.

VIGINUM a fait le choix stratégique d'exploiter DISARM pour standardiser ses pratiques et faciliter le partage de la connaissance au sein de la communauté de la lutte contre les manipulations de l'information. Le service a publié en février 2024 une traduction française de la matrice Red Team, déposée sur GitHub. Le SEAE utilise également DISARM dans le cadre STIX (*Structured Threat Information eXpression*) pour encoder les incidents FIMI de manière interopérable.

L'intérêt opérationnel de DISARM est double : il fournit un **langage commun** pour décrire les opérations (essentiel pour la coopération inter-agences et internationale) et il permet l'**analyse comparative** des TTPs entre différents acteurs et opérations, facilitant l'attribution (un acteur a un « style » opérationnel caractéristique). L'annexe B de ce cours présente la matrice de référence avec le mapping vers les chapitres.

> **Limite.** DISARM décrit **comment**, pas **qui**. Deux opérations partageant dix techniques ne partagent pas forcément un opérateur : presque toutes créent des personas et des faux sites. Ce qui discrimine, ce sont les **procédures** : gabarit de site, chaîne de redirection, ordre des relais, erreurs récurrentes.

## 6.3 Les indicateurs d'opération (IOI)

Par analogie avec les IoC (Indicators of Compromise) en cybersécurité, les IOI (*Indicators of Information Operations*) sont les marqueurs observables d'une opération d'influence. Ils portent sur trois dimensions.

**Indicateurs de comportement :**

- création de nombreux comptes dans une fenêtre courte ;
- publications synchronisées à quelques minutes ou secondes d'intervalle ;
- ratio d'engagement anormal : un compte de 50 abonnés dont un message obtient 5 000 partages ;
- horaires incompatibles avec le pays affiché ;
- messages identiques, traduits ou reformulés, sur de nombreux comptes ;
- réponses systématiques à des rédactions ou à des vérificateurs pour leur « demander de vérifier » (marque de Matriochka).

**Indicateurs d'infrastructure :**

- domaines récents, enregistrés le même jour ou par lots ;
- hébergeurs complaisants, ou réseau de diffusion masquant l'origine (Cloudflare) ;
- certificat, identifiant de mesure d'audience ou favicon partagé entre des sites sans lien apparent ;
- gabarits WordPress identiques, métadonnées d'images communes ;
- redirections filtrées par pays ou par appareil (marque de Doppelgänger).

> Un certificat Cloudflare partagé, un registrar populaire ou un thème WordPress gratuit ne valent **rien** seuls : des millions de sites les ont en commun.

**Indicateurs de contenu :**

- récit qui apparaît partout en même temps, sans discussion préalable ;
- calques et erreurs typiques d'une langue source ;
- restes de consigne d'IA (« voici l'article réécrit »), présents dans des pages de CopyCop ;
- documents « fuités » sans provenance ;
- logo d'un média réel sur une vidéo que ce média n'a jamais publiée.

La détection repose sur la convergence de ces indicateurs — un indicateur isolé est un signal faible, un faisceau d'indicateurs convergents est un signal exploitable. La qualification comme opération d'influence suppose une analyse approfondie qui distingue la coordination inauthentique d'une mobilisation organique intense (Ch.12).

## 6.4 Le rapport coût/impact

Les opérations d'influence coûtent peu face à un budget de défense, mais leur rendement est **difficile à prouver** :

- Lakhta dépensait plus de 1,25 million de dollars par mois en 2016, pour l'ensemble de ses cibles[^ira-2]. L'effet sur le vote n'a jamais été démontré.
- Les opérateurs **gonflent leurs résultats** pour garder leur financement. Les documents internes de la Social Design Agency présentent chaque réaction occidentale comme un succès. OpenAI a vu les opérateurs de *Dark Clark* s'attribuer des événements sans rapport avec eux[^openai-2].
- Le vrai gain est souvent ailleurs : occuper les défenseurs, faire douter de tout, alimenter la propagande intérieure.

La défense vise donc à **augmenter le coût** : frapper les prestataires, les hébergeurs, les paiements et les fermes de cartes SIM plutôt que chaque message (Ch.18).

L'asymétrie est structurelle : créer et diffuser une fausse information est rapide et peu coûteux. La détecter, la qualifier, l'attribuer et la contrer demande infiniment plus de temps, de compétences et de ressources. C'est le « dilemme du défenseur » informationnel — un concept qui résonne directement avec le même dilemme en cybersécurité.

## 6.5 Cas concret détaillé : reconstruction d'une opération documentée

Exemple reconstitué : une opération Storm-1516 d'octobre 2024, décrite par VIGINUM. Une fausse vidéo accuse Tim Walz, colistier de Kamala Harris, d'avoir agressé un ancien élève.

**Préparation.** La vidéo met en scène un homme se présentant comme un ancien élève bien réel, dont le visage a sans doute été repris de ses réseaux sociaux. Le compte X qui la porte avait été créé en octobre 2023, **un an plus tôt**.

**Injection.** La vidéo est publiée sur ce compte, puis poussée par des comptes jetables.

**Amplification.** Des influenceurs liés à la FCI et à la BJA la reprennent, puis des médias pro-russes et Telegram. Elle dépasse cinq millions de vues sur X en moins de 24 heures[^s1516-3].

**Exploitation.** Le récit visait à discréditer le ticket démocrate à quelques semaines du scrutin. Les démentis lui ont aussi donné de la visibilité : c'est le **dilemme de l'amplification** (Ch.18), qu'on ne règle ni en répondant à tout, ni en se taisant toujours.

**Ce que l'analyste pouvait voir tôt :** un compte ancien mais presque vide, une première publication très grave, aucune trace locale (police, presse régionale, établissement), et des relais déjà connus.

[^s1516-3]: VIGINUM, [Analyse du mode opératoire informationnel russe Storm-1516](https://www.sgdsn.gouv.fr/publications/analyse-du-mode-operatoire-informationnel-russe-storm-1516), 6 mai 2025.
[^disarm]: DISARM Foundation, [DISARM Red Framework](https://github.com/DISARMFoundation/DISARMframeworks/blob/main/generated_pages/disarm_red_framework.md), dépôt consulté en décembre 2026.
[^ira-2]: Département de la Justice, [acte d'accusation contre l'Internet Research Agency](https://www.justice.gov/d9/fieldable-panel-panes/basic-panes/attachments/2018/02/16/internet_research_agency_indictment.pdf), 16 février 2018. Chiffres Facebook : [commission du renseignement de la Chambre des représentants](https://democrats-intelligence.house.gov/social-media-content/).
[^openai-2]: Rapport d'OpenAI du 8 octobre 2026 sur les opérations *Dark Clark* et *Bogus Bylines*, d'après [Qazinform](https://qazinform.com/news/openai-disrupts-russian-iranian-ai-enabled-influence-operations-e46004) et [BusinessToday](https://www.businesstoday.in/technology/news/story/openai-bans-russian-and-iranian-accounts-over-ai-powered-fake-news-campaigns-targeting-global-audiences-560608-2026-10-09).

---
