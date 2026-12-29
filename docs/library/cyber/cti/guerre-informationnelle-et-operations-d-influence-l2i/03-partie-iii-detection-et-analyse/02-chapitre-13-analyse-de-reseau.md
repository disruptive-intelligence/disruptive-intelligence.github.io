---
title: Chapitre 13 — Analyse de réseau
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie III — Détection et analyse
  - index.md
---

cartographier les opérations coordonnées

## 13.1 Social Network Analysis appliquée aux opérations d'influence

L'analyse de réseau social (SNA — *Social Network Analysis*) est la méthode clé pour cartographier les opérations coordonnées. Elle consiste à construire un graphe d'interactions (qui retweet qui, qui partage les mêmes URLs, qui mentionne qui, qui suit qui) et à analyser sa structure pour identifier des clusters de coordination.

Les métriques classiques de la SNA sont directement exploitables : la **centralité** (quels comptes sont au centre du réseau de diffusion — les amplificateurs clés), la **densité** (les réseaux rudimentaires sont très denses, leurs comptes se partageant entre eux ; les plus récents évitent ces liens et ne se trahissent que par leurs **cibles** ou leurs **URL** communes), les **communautés** (identification de clusters de comptes qui interagissent préférentiellement entre eux — technique de Louvain, Leiden), et les **bridges** (comptes qui relient le réseau inauthentique à des communautés authentiques — les points de passage du fringe au mainstream).

Dans le cadre d'une opération d'influence, l'analyse de réseau vise à répondre à trois questions : le réseau présente-t-il des caractéristiques de coordination inauthentique (synchronicité, densité, homogénéité) ? Quel est le noyau central (les comptes « amplificateurs » qui structurent la diffusion) ? Quels sont les points de contact avec les communautés organiques (les « bridges » par lesquels le narratif pénètre le débat authentique) ?

**Choisir le bon graphe.** Le graphe des partages ne voit que les comptes qui se citent. Pour des comptes qui s'ignorent, construire un graphe de **co-action** : relier deux comptes quand ils publient la même URL, la même image ou le même texte dans une fenêtre courte, et de façon **répétée**. C'est aujourd'hui la méthode la plus robuste contre les réseaux loués.

## 13.2 Analyse temporelle

L'analyse temporelle est souvent le marqueur le plus discriminant. La détection de synchronicité — publications à quelques minutes d'intervalle dans des fenêtres anormalement serrées — est un indicateur fort de coordination. Les horaires d'activité peuvent trahir un autre pays que celui affiché. Indice **faible** : UTC+3 couvre Moscou, mais aussi Minsk, Istanbul, Riyad et Nairobi, ainsi que Kyiv en été. Une publication programmée ne dit rien du tout. Les **jours fériés** et les pauses communes sont plus parlants. Les pics de volume coordonnés, superposés à la timeline des événements, permettent de reconstituer le cycle opérationnel de l'opération.

## 13.3 Analyse d'infrastructure

L'analyse technique des URLs partagées et des domaines associés mobilise les mêmes techniques que l'OSINT technique classique. L'analyse des données d'enregistrement (RDAP, qui a remplacé Whois pour les domaines génériques, et historique commercial), le reverse IP, les certificats TLS (journaux de transparence), l'analyse de l'hébergeur, les records DNS, et l'analyse des patterns d'enregistrement (même registrar, mêmes données de contact, même serveur) permettent d'identifier l'infrastructure sous-jacente.

L'ordre des recherches a son importance, car tous les indices n'ont pas le même pouvoir de discrimination. On commence par ce qui est rare et l'on finit par ce qui est commun :

1. **Date et lot d'enregistrement** : dix sites créés la même heure chez le même bureau.
2. **Identifiants réutilisés** : code de mesure d'audience, compte publicitaire, adresse de contact, favicon.
3. **Fichiers** : noms, métadonnées et langue des images. VIGINUM a relevé des caractères hébreux dans les métadonnées d'un site de *Rokh Solis*[^rokh].
4. **Hébergement** : en dernier, car le plus partagé.

Les opérateurs de CopyCop utilisent des services d'anonymisation de Cloudflare, des hébergeurs peu discriminants, et des templates WordPress quasi systématiquement différents pour gêner la détection. Malgré ces précautions, l'analyse d'infrastructure a permis d'identifier des liens entre les différents sites du réseau.

La doctrine OpenCTI de VIGINUM documente l'utilisation d'observables spécifiques (adresses email, adresses IP, médias, URLs, noms de domaine) pour tracer l'infrastructure des opérations informationnelles et les relier à des acteurs identifiés.

## 13.4 Outils

Le paysage d'outils pour l'analyse de réseau a significativement évolué entre 2023 et 2026, principalement du fait des restrictions d'accès aux données des plateformes.

**Gephi** reste la référence open source pour la visualisation et l'analyse de graphes — gratuit, puissant, mais avec une courbe d'apprentissage significative et des limites de performance sur les très grands graphes. **Gephi Lite** tourne dans le navigateur pour les petits graphes. **NodeXL** (module Excel) convient aux analyses de taille modérée. **Graphistry** offre des capacités de visualisation GPU-accelerée pour les graphes massifs. **Maltego** est utilisé pour l'enrichissement et la visualisation des données d'investigation.

**CrowdTangle**, l'outil de suivi de Facebook et Instagram, a fermé le 14 août 2024. La **Meta Content Library** le remplace, dans un environnement contrôlé et sur dossier. Les rédactions n'y ont en général pas accès.

**Botometer** ne note plus les comptes X depuis la fermeture de l'API gratuite en 2023 ; seules des données anciennes restent consultables. La leçon demeure : aucun score « bot ou humain » ne vaut verdict, et beaucoup de faux comptes sont tenus **par des humains**.

Les **APIs des plateformes** sont de plus en plus restreintes. L'API de X (ex-Twitter) est devenue payante et coûteuse depuis 2023, ce qui a sévèrement limité les capacités de recherche académique et opérationnelle. Le DSA ouvre deux voies : données publiques (art. 40.12) et, depuis le 29 octobre 2025, données internes pour les chercheurs agréés (art. 40.4). Les délais se comptent en mois : utile pour l'étude, pas pour l'alerte.

## 13.5 Visualisation et restitution

La présentation des résultats d'analyse de réseau à un décideur non technique est un enjeu opérationnel majeur. Un graphe de réseau brut est incompréhensible pour un non-spécialiste. La restitution doit inclure : un graphe simplifié et annoté (avec les clusters identifiés, les nœuds centraux étiquetés, les connexions clés mises en évidence), une description narrative du réseau (taille, structure, comportements caractéristiques), les indicateurs quantitatifs clés (nombre de comptes, volume de publications, engagement total, fenêtres temporelles), et les conclusions avec niveaux de confiance.

![Graphe social dense, sans légende ni couleur](../../../../assets/guerre-informationnelle-et-operations-d-influence-l2i-graphe-brut.webp)

*Un graphe brut : l’analyste y voit une communauté dense et des grappes. Un décideur n’y voit rien. Il faut colorer, nommer et n’en garder que l’essentiel. Image : DarwinPeacock, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sna_large.png), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

> **🔵 BROUILLARD — Épisode 5**
> La cartographie du réseau est complète. Élise et son équipe ont reconstitué un graphe de relations impliquant plus de 200 comptes X, 50 comptes Facebook, 12 canaux Telegram, 3 sites web de réinformation et une newsletter. L'analyse de réseau identifie un cluster central de 30 comptes « amplificateurs » qui structurent la diffusion — ces comptes sont les premiers à partager les contenus publiés sur les sites de réinformation et les canaux Telegram, et les autres comptes du réseau les retweet dans des fenêtres de 5 à 15 minutes. L'analyse temporelle confirme la coordination : les pics d'activité sont systématiquement synchronisés, avec une activité concentrée entre 8 h et 17 h UTC+3. Élise note l'indice comme **faible** : ce fuseau couvre Moscou, mais aussi Istanbul ou Nairobi. L'infrastructure des trois sites web est tracée par les données d'enregistrement et les certificats. Le rapport visuel — graphe annoté, timeline, tableau d'indicateurs — est préparé pour le briefing hebdomadaire.

[^rokh]: VIGINUM, *Rokh Solis : analyse technique d'un mode opératoire informationnel visant les élections municipales*, 11 juin 2026 ([liste des publications](https://www.sgdsn.gouv.fr/viginum/publications)).

---
