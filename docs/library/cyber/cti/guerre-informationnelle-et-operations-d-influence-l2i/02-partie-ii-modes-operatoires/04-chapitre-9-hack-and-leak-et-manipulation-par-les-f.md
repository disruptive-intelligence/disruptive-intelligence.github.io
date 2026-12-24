---
title: Chapitre 9 — Hack-and-leak et manipulation par les fuites
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

## 9.1 Le modèle hack-and-leak

Le hack-and-leak combine une opération cyber (compromission d'un système d'information, exfiltration de données) et une opération d'influence (publication stratégique des données pour maximiser l'impact informationnel). Il se situe à l'intersection de la cybersécurité et de la guerre informationnelle, ce qui explique qu'il mobilise des compétences hybrides — techniques (forensic, CTI) et analytiques (narrative, géopolitique).

Quatre étapes :

1. **Compromission** : hameçonnage, vulnérabilité, ingénierie sociale. Souvent la messagerie **personnelle** de la cible, moins protégée.
2. **Exfiltration.**
3. **Préparation** : tri, mise en scène, ajout éventuel de faux.
4. **Diffusion** par un canal qui cache l'origine : persona, faux hacktiviste, journaliste approché. La chaîne de dissémination est critique : publier des documents volés sur un forum anonyme n'a pas le même impact que les faire parvenir à un média mainstream.

## 9.2 Cas fondateurs

L'opération **DNC/Podesta 2016** (GRU → DCLeaks → Guccifer 2.0 → WikiLeaks) est le cas de référence. APT28, rattaché au GRU, a compromis au printemps 2016 le Comité national démocrate et le directeur de campagne de Hillary Clinton, exfiltré des dizaines de milliers d'e-mails, puis organisé leur publication via des personnages et plateformes écrans (Guccifer 2.0, DCLeaks) et le relais de WikiLeaks. L'analyse détaillée de cette opération est présentée au Ch.23.

Les **Macron Leaks** (5 mai 2017) transposent le modèle en Europe, avec un résultat limité par la période de réserve. Des faux étaient mêlés aux documents authentiques. L'équipe visée avait elle-même glissé de **faux documents pièges** dans ses comptes pour ralentir les pirates, ce qui a compliqué la vérification pour tout le monde.

La **campagne Trump** (2024) montre que la presse a appris. Des pirates iraniens, attribués aux Gardiens de la révolution, ont proposé des documents internes à plusieurs rédactions. Celles-ci ont **révélé le piratage sans publier le contenu**. Trois membres présumés du groupe ont été inculpés aux États-Unis en septembre 2024. Sans relais, la fuite n'a presque pas eu d'effet.

## 9.3 Le timing de publication comme arme

Le choix du moment de publication est un paramètre opérationnel déterminant. Le schéma idéal pour l'attaquant est la publication dans une fenêtre où le temps de vérification est compressé : avant un scrutin, pendant un débat, au moment d'une décision critique. Les e-mails du Comité national démocrate sont sortis le 22 juillet 2016, **trois jours avant** la convention. Ceux de John Podesta, le 7 octobre, moins d'une heure après une vidéo gênante pour Donald Trump. Les Macron Leaks, quelques heures avant la réserve électorale.

La défense face au timing exploite la même logique inversée : anticiper le risque, préparer les contre-narratifs, réduire le temps de réaction. Le fait que l'équipe Macron avait anticipé et préparé sa communication pré-positionnée explique en partie le moindre impact de l'opération.

## 9.4 Manipulation des documents fuités : le poison pill

La technique du *poison pill* consiste à injecter des documents falsifiés dans un corpus de vrais documents exfiltrés. L'objectif est multiple : ajouter du contenu incriminant fabriqué, rendre la vérification de l'ensemble du corpus plus difficile (chaque document doit être vérifié individuellement), et, paradoxalement, permettre à la cible de contester l'authenticité de l'ensemble en s'appuyant sur les faux documents identifiés.

Un document fuité n'est ni authentique ni faux par défaut. Chaque pièce s'évalue séparément :

- **Métadonnées** : auteur, logiciel, langue, dates. En 2017, des traces en cyrillique ont été relevées dans des fichiers des Macron Leaks ; elles peuvent être une erreur comme un leurre.
- **Signature DKIM** des e-mails : si elle est valide, le message et sa date n'ont pas été modifiés depuis l'envoi. C'est le test le plus solide sur une fuite de messagerie, tant que la clé publique du domaine reste connue.
- **Comparaison** avec des documents de référence : gabarit, police, numérotation, circuit de signature.
- **Recoupement** avec un fait vérifiable et non public au moment de la rédaction.
- **Ce qui manque** : une fuite est toujours un choix. Noter les périodes et les expéditeurs absents.

## 9.5 La chaîne de laundering : du fringe au mainstream

Un hack-and-leak ne produit d'effet que si les documents atteignent une audience large. La chaîne de blanchiment informationnel (*narrative laundering*) est le mécanisme par lequel un contenu d'origine clandestine acquiert progressivement une légitimité perçue.

Le processus typique suit une progression par couches. L'**injection initiale** se fait dans un espace peu contrôlé : forum anonyme (4chan, 8kun), canal Telegram, site marginal. Des **relais idéologiques** — influenceurs, blogs d'opinion, médias alternatifs — reprennent le contenu, lui apportant une première couche de crédibilité perçue. Des **influenceurs semi-authentiques** — personnalités publiques qui ne sont pas nécessairement complices mais qui trouvent le contenu utile à leur cause — l'amplifient vers des audiences plus larges. Des **médias alternatifs ou pseudo-médias** le publient sous une forme journalistique. Enfin, des **médias mainstream** couvrent l'histoire — ne serait-ce que pour la contester — ce qui achève de l'inscrire dans le débat public.

La distinction entre reprise opportuniste, reprise sincère mais manipulée, et amplification coordonnée est souvent difficile à établir. À propos de Storm-1516, VIGINUM juge la plupart des reprises occidentales opportunistes ou involontaires, sans exclure que certains relais soient directement activés par les opérateurs[^s1516-4]. Cette ambiguïté est structurelle et doit être documentée dans l'analyse — pas résolue par une attribution prématurée.

Le rôle des **relais sincères** est souvent sous-estimé. Un compte militant qui partage un narratif injecté par une opération d'influence n'est pas nécessairement un compte opéré par l'opération — il peut être un acteur sincère qui trouve le narratif utile à sa cause. La frontière entre « relais manipulé » et « acteur autonome convergeant » est analytiquement fondamentale et souvent impossible à trancher sans renseignement complémentaire (voir Ch.16 sur les limites de l'attribution).

## 9.6 Défense

La défense tient en trois temps :

- **Prévention** : clés de sécurité matérielles sur les messageries professionnelles **et personnelles** des personnes exposées, durée de conservation courte, cloisonnement des accès.
- **Préparation** : inventaire de ce qui ferait mal, réponses prêtes, contacts des rédactions et des plateformes, exercice avant la campagne.
- **Réponse** : dire vite ce qui est arrivé, prévenir que des faux sont probables, ne pas confirmer ni démentir pièce par pièce sous la pression, déposer plainte.

Base pénale : atteinte à un système de traitement automatisé de données (articles 323-1 et suivants du code pénal) et recel. Aggravation possible quand les faits servent une puissance étrangère (art. 411-12).

[^s1516-4]: VIGINUM, [Analyse du mode opératoire informationnel russe Storm-1516](https://www.sgdsn.gouv.fr/publications/analyse-du-mode-operatoire-informationnel-russe-storm-1516), 6 mai 2025.

---
