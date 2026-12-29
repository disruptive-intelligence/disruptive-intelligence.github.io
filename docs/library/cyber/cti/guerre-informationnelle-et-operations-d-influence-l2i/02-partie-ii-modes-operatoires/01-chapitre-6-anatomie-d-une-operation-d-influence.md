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

**Phase 1 — Reconnaissance.** L'opérateur cartographie l'environnement informationnel cible : fractures sociétales exploitables, sujets de polarisation, personnalités influentes, écosystème médiatique, fonctionnement algorithmique des plateformes, calendrier politique ou judiciaire. Cette phase est analogue à la reconnaissance en cybersécurité : elle vise à identifier les vulnérabilités de l'espace informationnel. Une opération crée rarement une fracture ; elle cherche celles qui sont déjà ouvertes. Storm-1516 adapte ainsi ses récits au pays visé : l'immigration en France, la corruption supposée de l'Ukraine aux États-Unis, l'énergie et les réfugiés en Allemagne.

**Phase 2 — Préparation.** L'infrastructure est mise en place avant la première publication. L'opérateur crée des comptes, avec photo de profil générée, biographie construite et historique factice de publications anodines. Il enregistre des noms de domaine pour des sites d'information inventés ou des clones de médias. Il ouvre des canaux d'amplification, sur Telegram ou par newsletter, et recrute des influenceurs. Il produit enfin les contenus : articles, vidéos avec acteurs, deepfakes, mèmes.

La préparation peut s'étaler sur plusieurs mois. Certains comptes de Storm-1516 ont été créés jusqu'à **un an** avant leur emploi.[^s1516-3] Une date de création ancienne ne prouve donc rien, alors qu'elle rassure instinctivement celui qui vérifie un compte.

**Phase 3 — Déploiement (injection).** Les narratifs sont injectés dans l'espace informationnel. Cette phase est critique, et c'est souvent le point le plus vulnérable de l'opération : le **primo-diffuseur** est peu protégé et son compte dit beaucoup. Storm-1516 utilise trois vecteurs. Il emploie des comptes jetables sur X, abandonnés après usage. Il paie des tiers pour publier une vidéo qui leur est fournie. Il s'appuie enfin sur les faux sites du réseau CopyCop. La primo-diffusion est souvent discrète et repose sur un nombre limité de comptes, ce qui la rend facile à manquer.

> **Geste clé.** Archiver le premier message **dans l'heure** (capture, URL, identifiant numérique du compte, horodatage). Il est souvent supprimé dès que la reprise a pris.

**Phase 4 — Amplification et blanchiment.** Le contenu primo-diffusé est ensuite poussé par un réseau coordonné. L'étape clé est le blanchiment (*laundering*), par lequel il passe de sources manifestement suspectes à des sources présentables. Dans le cas de Storm-1516, l'enchaînement est le suivant :

1. compte jetable ;
2. média étranger payé, blog d'opinion ou influenceur ;
3. relais liés à la Fondation pour combattre l'injustice (FCI) ou à l'Association des journalistes des BRICS (BJA) ;
4. médias d'État russes et chaînes Telegram ;
5. parfois, une personnalité politique ou un grand média.

À chaque étape, la citation remonte à l'étape précédente et non à la source. C'est ce qui rend le récit « sourcé » : chacun peut montrer d'où il tient l'information, et personne ne voit que la première marche est vide.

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

Les **indicateurs comportementaux** sont les plus solides, parce qu'un réseau peut changer de noms et d'images plus facilement que d'habitudes de travail. On recherche :

- création de nombreux comptes dans une fenêtre courte ;
- publications synchronisées à quelques minutes ou secondes d'intervalle ;
- ratio d'engagement anormal : un compte de 50 abonnés dont un message obtient 5 000 partages ;
- horaires incompatibles avec le pays affiché ;
- messages identiques, traduits ou reformulés, sur de nombreux comptes ;
- réponses systématiques à des rédactions ou à des vérificateurs pour leur « demander de vérifier » (marque de Matriochka).

Les **indicateurs d'infrastructure** relient des sites ou des comptes qui prétendent ne pas se connaître :

- domaines récents, enregistrés le même jour ou par lots ;
- hébergeurs complaisants, ou réseau de diffusion masquant l'origine (Cloudflare) ;
- certificat, identifiant de mesure d'audience ou favicon partagé entre des sites sans lien apparent ;
- gabarits WordPress identiques, métadonnées d'images communes ;
- redirections filtrées par pays ou par appareil (marque de Doppelgänger).

Ils demandent de la prudence. Un certificat Cloudflare partagé, un registrar populaire ou un thème WordPress gratuit ne valent **rien** seuls : des millions de sites les ont en commun. C'est la rareté de l'élément partagé qui fait sa valeur, et il faut donc toujours se demander combien d'autres sites le présentent.

Les **indicateurs de contenu** sont les plus visibles et les plus fragiles, car l'IA en efface une partie :

- récit qui apparaît partout en même temps, sans discussion préalable ;
- calques et erreurs typiques d'une langue source ;
- restes de consigne d'IA (« voici l'article réécrit »), présents dans des pages de CopyCop ;
- documents « fuités » sans provenance ;
- logo d'un média réel sur une vidéo que ce média n'a jamais publiée.

La détection repose sur la convergence de ces indicateurs — un indicateur isolé est un signal faible, un faisceau d'indicateurs convergents est un signal exploitable. La qualification comme opération d'influence suppose une analyse approfondie qui distingue la coordination inauthentique d'une mobilisation organique intense (Ch.12).

## 6.4 Le rapport coût/impact

On lit souvent que les opérations d'influence sont l'arme la plus rentable du spectre hybride. Elles coûtent effectivement une fraction infinitésimale d'un budget de défense. Le projet Lakhta dépensait plus de 1,25 million de dollars par mois en 2016, pour l'ensemble de ses cibles,[^ira-2] et une opération de type Storm-1516 demande quelques opérateurs, des outils d'IA accessibles et une infrastructure web modeste.

Le **rendement**, lui, est difficile à prouver. L'effet de l'opération de 2016 sur le vote n'a jamais été démontré. Il faut aussi se méfier d'une source trompeuse : les opérateurs eux-mêmes, qui **gonflent leurs résultats** pour garder leur financement. Les documents internes de la Social Design Agency présentent chaque réaction occidentale comme un succès, et OpenAI a vu les opérateurs de *Dark Clark* s'attribuer des événements sans rapport avec eux.[^openai-2] Citer ces documents comme preuve d'efficacité revient à faire leur publicité.

Le vrai gain est souvent ailleurs que dans la persuasion : occuper les défenseurs, faire douter de tout, alimenter la propagande intérieure.

L'asymétrie est structurelle : créer et diffuser une fausse information est rapide et peu coûteux. La détecter, la qualifier, l'attribuer et la contrer demande infiniment plus de temps, de compétences et de ressources. C'est le « dilemme du défenseur » informationnel — un concept qui résonne directement avec le même dilemme en cybersécurité.

La défense cherche donc à **augmenter le coût** pour l'attaquant. Plutôt que de courir après chaque message, elle frappe les maillons communs à plusieurs opérations : prestataires, hébergeurs, moyens de paiement, fermes de cartes SIM (Ch.18).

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
