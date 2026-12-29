---
title: Chapitre 17 — Veille, monitoring continu et angles morts analytiques
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie III — Détection et analyse
  - index.md
---

## 17.1 Architecture d'un dispositif de veille informationnelle

Un dispositif de veille informationnelle complet s'organise en trois couches : les **sources** (réseaux sociaux, médias, Telegram, forums, blogs, dark web, publicités en ligne), les **outils** (agrégateurs, plateformes de monitoring social, alertes par mots-clés, crawlers, APIs), et les **flux de traitement** (collecte → enrichissement → triage → analyse → archivage).

Le dimensionnement dépend des moyens. VIGINUM (67 équivalents temps plein en 2026) se concentre sur ce qui vise le débat public français. Le SEAE couvre l'action extérieure de l'UE. Laboratoires, ONG et médias complètent, de façon inégale selon les langues.

**Une petite équipe** ne peut pas reproduire ces dispositifs, et n'en a pas besoin. Un socle réaliste tient en cinq éléments :

- 5 à 10 récits suivis en permanence, pas « toute la désinformation » ;
- une liste de chaînes Telegram d'amorçage et de sites déjà attribués ;
- la surveillance des domaines proches du nom de l'organisation ;
- les bibliothèques publicitaires, une fois par semaine ;
- une adresse où les collègues et partenaires signalent.

Le premier point est le plus important, et le plus difficile à tenir. Vouloir suivre « toute la désinformation » garantit de ne rien voir à temps, alors qu'une liste courte de récits, revue chaque mois, permet de reconnaître une variation dès qu'elle apparaît.

## 17.2 Indicateurs d'alerte

Les indicateurs d'alerte sont les anomalies qui justifient d'interrompre le travail en cours pour ouvrir une fiche. Les plus utiles sont les suivants :

- pic de volume **sans événement** qui l'explique ;
- récit nouveau, présent partout le même jour ;
- comptes synchronisés de façon **répétée** ;
- domaines récents cités par beaucoup de comptes ;
- engagement disproportionné pour un contenu pauvre ;
- tournures traduites, style identique chez des comptes supposés indépendants ;
- **média usurpé** : logo d'une rédaction sur une vidéo introuvable chez elle.

Aucun de ces signaux ne vaut qualification. Ils ont tous une explication innocente possible, et c'est leur répétition ou leur combinaison qui compte. Le dernier fait un peu exception : quand une rédaction confirme qu'une vidéo portant son logo n'est pas d'elle, le caractère trompeur est acquis d'emblée, et il ne reste plus qu'à chercher qui l'a diffusée.

## 17.3 Monitoring de Telegram

Telegram est devenu l'espace central de l'amplification des opérations d'influence et un espace de coordination pour les opérateurs. Trois raisons : des canaux sans limite d'abonnés, le transfert en un geste d'un canal à l'autre, et une modération faible, un peu renforcée depuis 2024.

Pour l'analyste, c'est aussi un terrain favorable : les canaux publics se lisent par l'**API officielle**, avec l'historique, le nombre de vues et l'origine des transferts.

Le monitoring de Telegram nécessite des techniques spécifiques qui sont détaillées dans le cours OSINT Mastery (Ch.8). Côté outils : la bibliothèque Telethon pour l'API, des solutions commerciales, et le suivi manuel pour les canaux sur invitation.

Cette facilité a une limite : un message supprimé avant la collecte est perdu. Il faut donc collecter souvent, et archiver les médias en même temps que les textes. La sécurité de l'analyste compte tout autant. Le compte et le numéro utilisés doivent être dédiés, jamais personnels (cours OPSEC). Entrer dans un groupe fermé, enfin, n'est plus de la simple lecture : c'est un acte d'enquête, soumis au cadre juridique de l'employeur.

## 17.4 Les angles morts analytiques

messageries privées et espaces non observables

Une partie de l'influence circule là où personne n'observe. Ces **angles morts** doivent être écrits dans chaque note.

Les **messageries privées** (WhatsApp, Signal, iMessage, messagerie privée de Facebook) constituent le principal angle mort. Les contenus de désinformation circulent massivement par partage interpersonnel — un message WhatsApp transféré de groupe en groupe peut toucher des millions de personnes sans qu'aucun analyste ne puisse l'observer. Ce phénomène a été massivement documenté pendant la pandémie de COVID-19 (la « désinfodémie ») et dans plusieurs élections (Brésil, Inde).

Parade partielle : des **lignes de signalement**, où le public transmet lui-même les messages reçus.

**Discord** est un espace croissant d'organisation et de coordination — des serveurs Discord fermés sont utilisés pour la coordination de campagnes de brigading, de raids et de diffusion coordonnée. L'analyse est limitée par le caractère fermé des serveurs.

Les **groupes Facebook privés** sont un autre espace semi-observable — les contenus ne sont visibles que par les membres du groupe, ce qui rend le monitoring systématique impossible.

Les **assistants d'IA** forment l'angle mort le plus récent. La réponse est privée, différente pour chacun, et ne laisse aucune trace publique. La seule méthode est l'audit : poser régulièrement la même liste de questions, dans plusieurs langues, et noter les sources citées (Ch.27).

La conséquence opérationnelle est que la **diffusion observée** (sur les espaces publics — X, Telegram canaux publics, sites web) ne représente qu'une fraction de la **diffusion réelle**. La pénétration d'un narratif dans les conversations interpersonnelles — les « dark social » — est le vrai indicateur d'impact mais il est quasi impossible à mesurer.

Le praticien doit donc distinguer entre **espace observable** (où la détection et l'analyse sont possibles) et **espace d'influence réel** (qui inclut les espaces privés). Les indicateurs indirects de pénétration dans les espaces privés incluent : les captures d'écran de conversations privées qui réapparaissent dans des espaces publics, l'émergence de narratifs dans des sondages d'opinion sans source publique identifiable, et les reprises cross-platform (un narratif qui apparaît simultanément sur des plateformes non connectées, suggérant une diffusion via des espaces de transit privés).

## 17.5 Le défi du volume

Le volume de données à traiter est un défi opérationnel majeur. Le SEAE a documenté 540 incidents FIMI en 2025, impliquant 10 500 canaux et sites web. Le défi n'est pas de collecter des données mais de trier des milliers de signaux pour identifier les campagnes coordonnées dans le bruit organique. Les outils de traitement automatisé (NLP, classificateurs, détecteurs d'anomalies) sont indispensables mais produisent un volume de faux positifs qui nécessite un triage humain.

> **🔵 BROUILLARD — Épisode 6**
> L'infrastructure technique est tracée. Les trois domaines des sites de réinformation sont enregistrés chez le même registrar (Njalla, registrar connu pour son offre de confidentialité) et hébergés sur un serveur partagé chez un hébergeur identifié dans des rapports antérieurs. L'historique d'enregistrement révèle qu'un des domaines a été enregistré avec une adresse email qui apparaît dans l'annexe d'un rapport technique antérieur — liée à une entité identifiée dans des opérations antérieures. L'attribution technique est posée avec une confiance modérée : les éléments d'infrastructure convergent vers un acteur documenté, mais des explications alternatives (réutilisation d'infrastructure par un acteur différent, faux flag) ne peuvent être exclues. Élise rédige la note d'analyse avec la grammaire appropriée : « Les éléments d'infrastructure identifiés sont cohérents avec les TTPs documentés du MOI X. Attribution technique : confiance modérée. Attribution stratégique : confiance faible — les éléments disponibles sont compatibles avec l'implication d'un acteur étatique Y mais ne la démontrent pas de manière autonome. »

---
