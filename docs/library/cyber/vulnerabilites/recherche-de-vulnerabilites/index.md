---
title: Recherche de vulnérabilités
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
format: cours
revue: '2027-01-01'
---

*Lire le code, l'analyser, le bombarder d'entrées, comprendre ce qui casse, puis signaler et corriger : la méthode complète, avec ce que l'IA y change.*

**Cours complet — 23 chapitres • 7 parties • 6 annexes**

*recherche de vulnérabilités • audit de code • analyse statique • CodeQL • fuzzing • corruption mémoire • divulgation coordonnée • IA*

---

## Avant-propos

Une vulnérabilité n'est pas une formule magique. C'est un endroit où le programme fait confiance à tort. Il croit une longueur annoncée, une adresse qu'il a déjà rendue, un nom de fichier venu de l'extérieur, un utilisateur qui se dit administrateur. Chercher des failles consiste à repérer ces confiances, puis à demander poliment : « Et si c'était faux ? »

Ce métier change vite. Pendant longtemps, la découverte était rare et lente. Des outils automatiques, puis des agents fondés sur des modèles d'IA, la rendent abondante. Les équipes d'OpenSSH écrivent, dans leurs notes de version de décembre 2026, recevoir un grand nombre de rapports issus de ces outils et publier plus souvent pour suivre. La difficulté se déplace : trouver coûte moins cher, **vérifier, corriger et déployer** restent des travaux d'humains.

Ce cours donne la méthode complète. Lire le code, l'analyser, le bombarder d'entrées, comprendre ce qui casse, juger de la gravité, signaler correctement, corriger la cause. Il s'adresse à qui développe, audite, maintient des systèmes ou veut comprendre ce qu'il y a derrière un numéro de CVE.

[Assembleur](../../../it/scripting/assembleur/index.md) donne les bases de lecture du code machine. [Sécurité applicative (AppSec)](../../hardening/securite-applicative-appsec/index.md) traite du développement sûr au quotidien. [Vulnerability intelligence](../vulnerability-intelligence/index.md) explique comment suivre les failles trouvées par les autres.

> **Cadre.** On ne cherche des failles que dans ce que l'on possède, dans un logiciel étudié sur sa propre machine, ou avec une autorisation écrite. Ce cours explique les mécanismes d'exploitation pour les comprendre et les empêcher ; il ne fournit pas de code d'attaque. Les programmes Python ont été exécutés. L'atelier en C l'a été avec GCC 15.2 sous Linux. Les exemples CodeQL, Semgrep et libFuzzer viennent des documentations et n'ont pas été rejoués ici.

## Fil rouge : Opération BASSE MER

`libmaree` lit des fichiers de relevés de marée. Trois mille lignes de C écrites en 2009, un mainteneur bénévole, Malo Rivoal, et un logo dessiné par sa nièce. Personne ne s'en soucie, jusqu'au jour où l'on découvre qu'elle se trouve dans les écluses de quatre ports, deux applications de plaisance et un simulateur militaire.

Anouk Ferrand est auditrice. Un port lui demande de regarder « vite fait » son logiciel d'écluse. Elle ouvre la liste des dépendances et trouve, à la ligne 41, un nom qu'elle ne connaît pas.

---

## Sommaire

- [Partie I — Comprendre ce que l'on cherche](01-partie-i-comprendre-ce-que-l-on-cherche.md)
    - [Chapitre 1 — Défaut, faille, exploitation](01-partie-i-comprendre-ce-que-l-on-cherche.md#chapitre-1-defaut-faille-exploitation)
    - [Chapitre 2 — Les grandes familles](01-partie-i-comprendre-ce-que-l-on-cherche.md#chapitre-2-les-grandes-familles)
    - [Chapitre 3 — Choisir une cible, préparer un laboratoire](01-partie-i-comprendre-ce-que-l-on-cherche.md#chapitre-3-choisir-une-cible-preparer-un-laboratoire)
- [Partie II — Lire le code](02-partie-ii-lire-le-code/index.md)
    - [Chapitre 4 — Lire comme un attaquant](02-partie-ii-lire-le-code/01-chapitre-4-lire-comme-un-attaquant.md)
    - [Chapitre 5 — L'analyse statique](02-partie-ii-lire-le-code/02-chapitre-5-l-analyse-statique.md)
- [Partie III — Le fuzzing](03-partie-iii-le-fuzzing.md)
    - [Chapitre 6 — Bombarder intelligemment](03-partie-iii-le-fuzzing.md#chapitre-6-bombarder-intelligemment)
    - [Chapitre 7 — Un bon point d'entrée](03-partie-iii-le-fuzzing.md#chapitre-7-un-bon-point-dentree)
    - [Chapitre 8 — Rendre la faute visible](03-partie-iii-le-fuzzing.md#chapitre-8-rendre-la-faute-visible)
    - [Chapitre 9 — Réduire et trier](03-partie-iii-le-fuzzing.md#chapitre-9-reduire-et-trier)
- [Partie IV — La mémoire](04-partie-iv-la-memoire.md)
    - [Chapitre 10 — Ce qui peut mal tourner](04-partie-iv-la-memoire.md#chapitre-10-ce-qui-peut-mal-tourner)
    - [Chapitre 11 — Un cas complet en C](04-partie-iv-la-memoire.md#chapitre-11-un-cas-complet-en-c)
    - [Chapitre 12 — De la faute à la prise de contrôle](04-partie-iv-la-memoire.md#chapitre-12-de-la-faute-a-la-prise-de-controle)
    - [Chapitre 13 — Supprimer la famille entière](04-partie-iv-la-memoire.md#chapitre-13-supprimer-la-famille-entiere)
- [Partie V — Chercher ailleurs que dans la mémoire](05-partie-v-chercher-ailleurs-que-dans-la-memoire.md)
    - [Chapitre 14 — Les failles de logique](05-partie-v-chercher-ailleurs-que-dans-la-memoire.md#chapitre-14-les-failles-de-logique)
    - [Chapitre 15 — Lire sans le code source](05-partie-v-chercher-ailleurs-que-dans-la-memoire.md#chapitre-15-lire-sans-le-code-source)
- [Partie VI — L'IA dans la recherche](06-partie-vi-l-ia-dans-la-recherche.md)
    - [Chapitre 16 — Ce qui a changé](06-partie-vi-l-ia-dans-la-recherche.md#chapitre-16-ce-qui-a-change)
    - [Chapitre 17 — Construire une chaîne qui vérifie](06-partie-vi-l-ia-dans-la-recherche.md#chapitre-17-construire-une-chaine-qui-verifie)
    - [Chapitre 18 — Chercher les sœurs d'une faille](06-partie-vi-l-ia-dans-la-recherche.md#chapitre-18-chercher-les-surs-dune-faille)
    - [Chapitre 19 — Le nouveau goulot](06-partie-vi-l-ia-dans-la-recherche.md#chapitre-19-le-nouveau-goulot)
- [Partie VII — Juger, signaler, corriger](07-partie-vii-juger-signaler-corriger.md)
    - [Chapitre 20 — Évaluer la gravité](07-partie-vii-juger-signaler-corriger.md#chapitre-20-evaluer-la-gravite)
    - [Chapitre 21 — Signaler](07-partie-vii-juger-signaler-corriger.md#chapitre-21-signaler)
    - [Chapitre 22 — Recevoir un signalement](07-partie-vii-juger-signaler-corriger.md#chapitre-22-recevoir-un-signalement)
    - [Chapitre 23 — Installer la recherche dans une organisation](07-partie-vii-juger-signaler-corriger.md#chapitre-23-installer-la-recherche-dans-une-organisation)
- [Annexes](08-annexes.md)
    - [Annexe A — Fiche réflexe : j'ai trouvé une faute](08-annexes.md#annexe-a-fiche-reflexe-jai-trouve-une-faute)
    - [Annexe B — Auto-évaluation d'un projet](08-annexes.md#annexe-b-auto-evaluation-dun-projet)
    - [Annexe C — Atelier : trouver, comprendre, corriger](08-annexes.md#annexe-c-atelier-trouver-comprendre-corriger)
    - [Annexe D — Exercices et corrigés](08-annexes.md#annexe-d-exercices-et-corriges)
    - [Annexe E — Glossaire](08-annexes.md#annexe-e-glossaire)
    - [Annexe F — Pour aller plus loin](08-annexes.md#annexe-f-pour-aller-plus-loin)
