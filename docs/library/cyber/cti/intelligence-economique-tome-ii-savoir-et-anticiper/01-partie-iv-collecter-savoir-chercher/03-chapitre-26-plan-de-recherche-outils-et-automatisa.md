---
title: Chapitre 26 — Plan de recherche, outils et automatisation
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome II, Savoir et anticiper.md
note: Intelligence économique — Tome II, Savoir et anticiper
up:
- - Intelligence économique — Tome II, Savoir et anticiper
  - ../index.md
- - 'Partie IV — Collecter : savoir chercher'
  - index.md
---

Un veilleur débutant ouvre un moteur de recherche. Un veilleur expérimenté ouvre d'abord un document vide et écrit ce qu'il cherche, où cela devrait se trouver, et quand il s'arrêtera. Ce chapitre décrit ce document, puis les outils qui le servent. Il finit par ce que l'on peut automatiser sans perdre la main.

## 26.1 Le plan de recherche tient sur une page

Le plan de recherche traduit une question de renseignement (24.1) en gestes. Il se construit à l'envers : on part de la réponse attendue, et l'on se demande quelles traces elle laisserait dans le monde.

![Quatre étapes, de « parlez-moi de l'Inde » à un plan de recherche](../../../../assets/intelligence-economique-tome-ii-savoir-et-anticiper-ie-question.svg)

*Le passage difficile est le deuxième : demander quelle décision la réponse doit servir.*

Prenons une question simple : « ce concurrent va-t-il ouvrir une usine en Europe ? » Une usine laisse des traces avant d'exister. Il faut un terrain, donc une promesse de vente. Il faut une autorisation environnementale, donc un dossier public. Il faut des salariés, donc des annonces. Il faut des subventions, donc une délibération de collectivité. Chaque trace désigne une source, et chaque source dit quand regarder.

| Trace attendue | Où la chercher | Quand elle apparaît | Si on ne trouve rien |
|---|---|---|---|
| Dossier environnemental | Sites des préfectures, enquêtes publiques | 12 à 24 mois avant | Peu probable à court terme |
| Aide publique | Délibérations régionales, aides d'État notifiées | 6 à 18 mois avant | Ne prouve rien : toutes les aides ne sont pas notifiées |
| Recrutements | Sites d'emploi, LinkedIn | 3 à 9 mois avant | Argument sérieux contre un projet imminent |
| Discours aux investisseurs | Rapports, conférences de résultats | À tout moment | Neutre |

La dernière colonne est celle que l'on oublie. Une absence d'information n'a de sens que si l'information **aurait dû** être là. Noter à l'avance ce que voudrait dire le silence évite de l'interpréter après coup dans le sens qui arrange.

Le plan fixe enfin une **règle d'arrêt**. On s'arrête quand trois nouvelles sources n'apportent plus rien, quand la date de décision approche, ou quand le coût dépasse l'enjeu. Sans règle d'arrêt, la recherche se termine quand le veilleur est fatigué, ce qui n'est pas une méthode.

## 26.2 Le questionnement : élargir, puis resserrer

Avant de taper une requête, on prépare son vocabulaire. Une technologie a un nom commercial, un nom scientifique, un sigle, un nom dans la langue du concurrent, et parfois un nom ancien. Celui qui ne cherche que le nom français ne voit que ce qui a été écrit en français.

La méthode la plus sûre est une petite **carte mentale** : au centre le sujet, autour cinq branches. Les **mots** (synonymes, sigles, traductions). Les **acteurs** (entreprises, laboratoires, personnes). Les **lieux**. Les **dates**. Les **codes** enfin : les codes sont les meilleurs amis du veilleur, parce qu'ils ne changent pas d'une langue à l'autre.

| Code | À quoi il sert | Exemple d'usage |
|---|---|---|
| **CIB / CPC** | Classe les brevets par technologie | Trouver des brevets chinois ou japonais sans connaître le mot |
| **SH** (système harmonisé) | Classe les marchandises en douane | Suivre les importations d'un produit, pays par pays |
| **CPV** | Classe les marchés publics européens | Voir qui achète, et à qui |
| **NAF / NACE** | Classe les activités des entreprises | Lister les entreprises d'un secteur |
| **CAS** | Identifie une substance chimique | Suivre un produit dans les dossiers réglementaires |

On élargit d'abord, pour découvrir ce que l'on ne savait pas nommer. On resserre ensuite, avec les opérateurs des moteurs (guillemets, exclusion, type de fichier, site). Les techniques générales sont détaillées dans [OSINT — cours complet](../../../osint/osint-cours-complet/index.md).

## 26.3 Choisir ses outils sans se laisser choisir par eux

Les outils de veille se rangent en quatre familles. Aucune ne remplace les autres.

**La collecte** va chercher l'information : lecteurs de flux RSS, alertes de moteurs, surveillance des changements d'une page web, alertes des bases de brevets et de marchés publics. Beaucoup de ces outils sont gratuits ou peu coûteux, et suffisent à une PME.

**Les plateformes de veille** réunissent collecte, tri, archivage et diffusion. Plusieurs éditeurs français existent, dont Digimind, Sindup, KB Crawl ou Curebot. Elles deviennent utiles quand plusieurs personnes veillent ensemble, pas avant.

**Les bases spécialisées** vendent une information que le web ne donne pas, ou pas proprement : presse archivée, liens de capital, brevets enrichis, données douanières nominatives. Leur prix se compare au temps qu'elles économisent, et surtout à la décision qu'elles éclairent.

**Les outils d'analyse** aident à voir : tableur, cartographie de réseaux (chapitre 34), frise, carte.

Trois critères tranchent mieux qu'un catalogue de fonctions :

1. **Couvre-t-il mes sources ?** Un essai de deux semaines sur vos propres axes vaut dix démonstrations. On compte ce que l'outil a manqué, pas ce qu'il a trouvé.
2. **Puis-je repartir avec mes données ?** Un fonds de veille de cinq ans enfermé chez un éditeur est une dépendance (chapitre 47).
3. **Que dit l'outil de moi ?** La liste de mes surveillances décrit ma stratégie. Où est-elle hébergée, et qui peut la lire ?

Le troisième critère est propre à l'intelligence économique. Une entreprise qui confie à un tiers la liste des cibles qu'elle envisage de racheter lui confie son projet.

## 26.4 Automatiser la corvée, garder le jugement

L'automatisation rend service sur ce qui est répétitif et vérifiable : collecter, dédoublonner, traduire une première fois, classer par axe, prévenir quand une page change. Elle est dangereuse sur ce qui demande une décision : juger une source, conclure, recommander.

Une chaîne simple suffit souvent :

```mermaid
flowchart LR
    A["Sources<br/>flux, pages,<br/>alertes"] --> B["Filtre<br/>mots, codes"]
    B --> C["Tri humain<br/>10 minutes<br/>par jour"]
    C --> D["Fiche datée<br/>et cotée"]
    D --> E["Note ou<br/>alerte"]
    C -. "trop de bruit,<br/>ou silence" .-> B
```


La flèche en pointillé est la plus importante. Un filtre se règle toute sa vie. S'il laisse passer trop de bruit, on cesse de le lire. S'il devient silencieux, on croit que rien ne se passe, alors qu'un site a changé d'adresse. Une règle utile consiste à **tester le filtre avec un fait connu** : si l'outil n'a pas remonté la dernière annonce du concurrent, il ne remontera pas la prochaine.

Pour aller plus loin, [Python pour l'OSINT et le scraping](../../../osint/python-pour-l-osint-et-le-scraping/index.md) montre comment écrire ses propres collecteurs. Deux limites s'imposent toujours : respecter les conditions d'utilisation et le droit des bases de données, et ne pas aspirer des données personnelles sans base légale (5.4).

## 26.5 Le journal de recherche

Un journal de recherche note, pour chaque session, la question, les requêtes, les sources consultées, ce qui a été trouvé et **ce qui n'a rien donné**. Il paraît fastidieux. Il rend pourtant trois services.

Il évite de refaire la même recherche six mois plus tard. Il permet à un collègue de reprendre le travail. Et il protège l'analyste : le jour où quelqu'un demande « comment le savez-vous ? », la réponse existe, avec une date et une capture.

> **📋 BANYAN — Épisode 1 : la question du PDG**
>
> Dix-huit mois ont passé depuis SENTINELLE. Jean-Marc Tessier convoque Camille Darras. Une entreprise publique indienne, Suryodaya Turbines Limited (STL), prépare un appel d'offres de 64 millions d'euros pour des carters composites de turbines à gaz. « Faut-il aller en Inde, et avec qui ? »
>
> Inès Vallier, l'analyste qui a rejoint Camille, commence par taper « marché composites Inde ». Elle obtient onze rapports à vendre et aucune réponse. Camille lui fait réécrire la question : *STL achètera-t-elle à un étranger, à quelles conditions, et qui a déjà gagné chez elle ?*
>
> Le plan de recherche tient en quatre lignes : les attributions passées de STL, ses rapports annuels, les importations indiennes du code douanier concerné, et les fournisseurs qui se vantent de la livrer. Règle d'arrêt : six semaines.

---
