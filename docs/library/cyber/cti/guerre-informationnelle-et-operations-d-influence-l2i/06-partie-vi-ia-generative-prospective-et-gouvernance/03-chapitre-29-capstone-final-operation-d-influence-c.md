---
title: 'Chapitre 29 — Capstone final : opération d''influence complète'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie VI — IA générative, prospective et gouvernance
  - index.md
---

**Exercice intégrateur.** Comptez une demi-journée. Vous recevez un journal de collecte fictif, sans lien avec BROUILLARD, et vous rendez une note de deux pages à un préfet. Elle dit ce qui est établi, ce qui est probable, ce que l'on ignore, et ce qu'il faut faire aujourd'hui.

La note respecte la grammaire de la prudence attributive : niveaux de confiance explicites, faits séparés des hypothèses, limites écrites.

## Première enveloppe — le journal de collecte

Une rumeur circule à Valmorin, ville fictive de 40 000 habitants : la maternité fermerait en juin.

| N° | Heure | Source | Relevé |
|---|---|---|---|
| P01 | 7 h 52 | Canal Telegram « Valmorin libre », 3 400 abonnés | « On nous cache la fermeture de la maternité. » Aucune source citée |
| P02 | 8 h 31 | Forum local | Une habitante pose la même question, avec la photo illisible d'un courrier |
| P03 | 8 h 45 à 9 h | Outil de collecte | **Interruption** : quota atteint, aucune donnée sur X ni Telegram |
| P04 | 9 h 00 | Agence régionale, dépêche | « La maternitée de Valmorin fermera en juin », avec cette faute |
| P05 à P10 | 9 h 02 | Six sites d'information | Même titre, même faute |
| P11 à P21 | 9 h 08, en 40 secondes | Onze comptes X | Même phrase, lien vers l'un des six sites. Sept comptes créés en mars, quatre entre 2016 et 2021 |
| P22 | 9 h 20 | Un élu | Partage le lien : « Inadmissible » |
| P23 | 9 h 41 | Hôpital, communiqué | « Aucune décision n'est prise. Une fermeture de trois semaines en août est à l'étude. » |
| P24 | 10 h 05 | Agence régionale | Correctif : « pourrait fermer cet été » |
| P25 | 10 h 30 | Les six sites | Quatre ont corrigé, deux non |
| P26 | 11 h 15 | Un compte X, 52 000 abonnés | Reprend la première version. 310 000 vues affichées, 1 900 partages |
| P27 | 14 h 00 | Canal « Valmorin libre » | Sondage : 2 140 votes, 88 % « ne font plus confiance à l'hôpital » |
| P28 | 16 h 00 | valmorin-verite.example | Copie de l'article, sans mentions légales. Nom de domaine déposé la **veille** à 22 h 14 |
| P29 | 18 h 00 | Presse locale | Une quarantaine de personnes devant l'hôpital |

Rédigez votre note avant de lire la suite.

## Seconde enveloppe — ce que l'on apprend le lendemain

- **E1.** Les six sites achètent le même service, qui publie automatiquement les dépêches de l'agence deux minutes après leur envoi.
- **E2.** Les quatre comptes anciens republient automatiquement ce que publie l'un des six sites. Les sept comptes de mars ont été ouverts lors d'un atelier public d'une association de patients, qui leur a fourni un outil de publication groupée. Elle l'écrit sur son site.
- **E3.** L'agence a travaillé à partir d'une note interne de l'hôpital, reçue la veille à 21 h 50 d'un expéditeur anonyme. La note est authentique. Elle parle d'une « hypothèse de fermeture en août ».

Corrigez votre note. Marquez ce qui change, et ce qui tient.

Votre note peut différer du corrigé, car deux analystes peuvent aboutir à des niveaux de confiance différents avec les mêmes données. Le barème aide à s'évaluer seul. Il récompense la rigueur du raisonnement plus que la conclusion :

| Critère | Points |
|---|---|
| Faits, inférences et hypothèses séparés | 25 |
| Hypothèse organique testée sérieusement | 20 |
| Preuves archivées et reproductibles | 15 |
| Attribution par niveaux, avec confiance | 15 |
| Portée notée sans la confondre avec l'effet | 10 |
| Recommandation applicable et proportionnée | 10 |
| Angles morts écrits | 5 |

??? success "Corrigé argumenté"
    **Ce qui est établi.** Le titre de 9 h est faux : aucune fermeture en juin n'était décidée. Il déforme une information vraie, la fermeture étudiée pour août. L'agence et quatre sites ont corrigé. Une quarantaine de personnes se sont déplacées.

    **Les six titres identiques.** Après la première enveloppe, la simultanéité et la faute commune suggèrent une coordination. Elles prouvent seulement une **origine commune**, et la dépêche de 9 h en est déjà une. E1 le confirme : six reprises, une seule source.

    **Les onze comptes.** L'action est coordonnée, mais l'association l'assume publiquement. Parler de réseau *inauthentique* serait une erreur. Il reste possible de relever que les messages ne mentionnaient pas l'association.

    **Ce qui reste ouvert.** Qui a envoyé la note à l'agence, et pourquoi un site a-t-il été préparé avant la dépêche ? L'envoi à 21 h 50 et le dépôt à 22 h 14 se suivent. C'est un rapprochement à vérifier, pas un lien. La collecte interrompue empêche aussi de dire que la dépêche a tout déclenché : quelque chose a pu circuler entre 8 h 45 et 9 h.

    **La portée.** 310 000 vues affichées comptent des affichages, pas des personnes, et encore moins des habitants convaincus. Le sondage interroge les volontaires d'un canal militant : il ne dit rien de la population.

    **Attribution.** Aucune pièce ne permet de nommer un commanditaire ni d'évoquer une opération étrangère. Lanceur d'alerte, concurrence locale, manœuvre politique : les trois restent possibles, avec une confiance faible.

    **Ce qu'il faut faire.** L'hôpital publie une page datée avec ce qui est décidé, ce qui est étudié et la date de la décision. Il demande un correctif aux deux derniers sites. On surveille le domaine et l'on conserve les captures. On ne « dément » pas en bloc : la fermeture d'août est réellement à l'étude, et un démenti trop large nourrirait le soupçon.

    **Erreurs fréquentes.** Compter six sources là où il y en a une. Oublier le trou de collecte. Traiter une association comme un réseau caché. Conclure à un effet à partir des vues.

**Matière réelle pour s'entraîner** : les annexes techniques des rapports de VIGINUM (Storm-1516, Rokh Solis) donnent des domaines et des chronologies. Refaire le raisonnement avant de lire la conclusion.

> **🔵 BROUILLARD — Épisode final**
> Post-élection. Aucun effet mesurable sur le résultat n'est démontré, et Élise l'écrit ainsi : « non démontré » n'est pas « nul ». Ce qui est établi : le faux a été cité par deux médias et un élu, et des groupes locaux doutent encore du scrutin. Élise rédige le retex de l'opération BROUILLARD. Ce qui a fonctionné : la détection précoce (14 jours entre le premier signal et la qualification), la coordination inter-agences (VIGINUM, ARCOM, partenaires européens), le partage d'éléments techniques avec les plateformes (30 comptes supprimés). Ce qui n'a pas fonctionné : les retraits, sans effet sur Telegram et WhatsApp, la communication gouvernementale tardive (le communiqué est sorti 48h après la viralisation du deepfake audio), l'absence de stratégie de prebunking en amont (aucune campagne d'inoculation n'avait été déployée avant la période électorale). Recommandations pour le prochain cycle : investir dans le prebunking, ouvrir une ligne de signalement pour les messageries privées, raccourcir la chaîne de décision communication, développer des exercices de simulation réguliers.

---
