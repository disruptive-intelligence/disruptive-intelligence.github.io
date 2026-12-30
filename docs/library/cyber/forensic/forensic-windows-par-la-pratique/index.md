---
title: Forensic Windows par la pratique
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
format: cours
revue: '2026-12-30'
---

*Créer ses propres traces, les recueillir, les lire, puis conclure*

**Cours complet — 21 chapitres • 4 parties • 7 annexes** — *à jour au 30 décembre 2026*

*Laboratoire • Collecte • Artefacts • Chronologie • Rapport*

---

## Avant de commencer

Quand un ordinateur a été compromis, la question n'est presque jamais « y a-t-il des traces ? ». Windows en garde partout, souvent sans que personne ne l'ait demandé. La vraie question est de savoir où elles se trouvent, comment les recueillir sans les abîmer, et surtout ce qu'elles permettent d'affirmer. Un fichier présent sur le disque ne dit pas qu'il a été lancé. Un programme lancé ne dit pas par qui. Une date ne dit pas toujours ce que l'on croit.

Ce cours apprend le métier en le pratiquant. On part de zéro : aucune expérience d'enquête n'est nécessaire, seulement une aisance minimale avec Windows et l'envie de taper quelques commandes. On monte un petit laboratoire, on y joue soi-même une fausse attaque sans danger, puis on enquête sur ce que l'on vient de faire. Cette façon de travailler a un grand avantage : comme on connaît la vérité, on peut vérifier à chaque étape si la trace dit bien ce que l'on pense, ou si l'on est en train de se tromper.

### À qui s'adresse ce cours

Il s'adresse à un technicien, un administrateur ou un analyste qui devra un jour répondre à « que s'est-il passé sur ce poste ? ». Il convient aussi à un étudiant qui prépare un poste en réponse à incident. Les premiers chapitres expliquent tout depuis le début. À partir de la troisième partie, on descend dans le détail des fichiers, du registre et des journaux, jusqu'à un niveau utilisable en situation réelle.

Trois autres notes de la bibliothèque le complètent. [Investigation numérique (forensic)](../investigation-numerique-forensic/index.md) est le cours de référence : il couvre le cadre juridique, la chaîne de preuve, Linux, macOS, le mobile et le cloud. [DFIR avec l'EDR](../dfir-avec-l-edr/index.md) montre comment enquêter avec une console EDR. [Windows en profondeur](../../../it/windows/windows-en-profondeur/index.md) explique le fonctionnement du système lui-même. Ici, on se concentre sur un seul système et sur le geste.

### Comment travailler avec ce cours

Chaque chapitre de la troisième partie suit le même chemin. On explique d'abord pourquoi Windows crée cette trace, car on retient mieux un artefact quand on sait à quoi il sert. On regarde ensuite où elle se trouve et ce qu'elle contient. Puis vient une manipulation, avec ce que l'on doit y trouver. Le chapitre se termine par ce que la trace prouve et ce qu'elle ne prouve pas.

Les manipulations sont signalées par le titre « Manipulation ». Il est conseillé de les faire dans l'ordre, car elles s'appuient toutes sur la même machine. Compter une journée pour monter le laboratoire et jouer le scénario, puis une à deux heures par chapitre.

> **Ce qui a été vérifié, et ce qui ne l'a pas été.** Les commandes de ce cours viennent de la documentation officielle des outils, consultée fin décembre 2026. Le petit serveur de réception, la notation du journal, la commande encodée et le script de chronologie ont été essayés sur Windows 11. Le scénario complet, lui, n'a pas été rejoué de bout en bout sur une machine virtuelle neuve. Les résultats annoncés sont ceux que l'on attend d'après le fonctionnement documenté de Windows : si l'un d'eux diffère, c'est un bon exercice de chercher pourquoi. L'annexe E aide pour les cas fréquents.

---

## Fil rouge : l'affaire MAJFACTURE

Tout le cours tourne autour d'une seule histoire. Léa travaille à la comptabilité d'une petite entreprise. Un mardi matin, elle reçoit un message qui lui demande d'installer « la mise à jour du module de facturation ». Elle télécharge une archive, l'ouvre et lance le programme. Une fenêtre noire apparaît une seconde, puis plus rien. Elle passe à autre chose.

Deux jours plus tard, un fournisseur signale qu'un inconnu lui a envoyé une copie de contrats que seule l'entreprise possédait. On vous confie le poste de Léa, nommé `POSTE-LEA`, avec cinq questions.

1. Un programme malveillant a-t-il été lancé sur ce poste, lequel, et quand ?
2. D'où venait-il ?
3. Peut-il revenir après un redémarrage ?
4. Des documents sont-ils sortis, et lesquels ?
5. Quelqu'un a-t-il cherché à effacer ses traces ?

Vous jouerez les deux rôles. Au chapitre 5, vous serez l'attaquant, avec un programme parfaitement inoffensif. À partir du chapitre 6, vous serez l'enquêteur. Le chapitre 19 donne le corrigé complet et un modèle de rapport.

---

## Sommaire

- [Partie I — Comprendre avant de toucher](01-partie-i-comprendre-avant-de-toucher/index.md)
    - [Chapitre 1 — Ce qu'est une trace, et ce qu'elle prouve](01-partie-i-comprendre-avant-de-toucher/01-chapitre-1-ce-qu-est-une-trace-et-ce-qu-elle-prouv.md)
    - [Chapitre 2 — Windows vu par l'enquêteur](01-partie-i-comprendre-avant-de-toucher/02-chapitre-2-windows-vu-par-l-enqueteur.md)
    - [Chapitre 3 — Monter son laboratoire](01-partie-i-comprendre-avant-de-toucher/03-chapitre-3-monter-son-laboratoire.md)
- [Partie II — Créer les traces, puis les recueillir](02-partie-ii-creer-les-traces-puis-les-recueillir/index.md)
    - [Chapitre 4 — Préparer le poste de Léa](02-partie-ii-creer-les-traces-puis-les-recueillir/01-chapitre-4-preparer-le-poste-de-lea.md)
    - [Chapitre 5 — Jouer l'attaque](02-partie-ii-creer-les-traces-puis-les-recueillir/02-chapitre-5-jouer-l-attaque.md)
    - [Chapitre 6 — Recueillir ce qui va disparaître](02-partie-ii-creer-les-traces-puis-les-recueillir/03-chapitre-6-recueillir-ce-qui-va-disparaitre.md)
    - [Chapitre 7 — Collecter les fichiers utiles](02-partie-ii-creer-les-traces-puis-les-recueillir/04-chapitre-7-collecter-les-fichiers-utiles.md)
- [Partie III — Lire les traces](03-partie-iii-lire-les-traces/index.md)
    - [Chapitre 8 — Le système de fichiers](03-partie-iii-lire-les-traces/01-chapitre-8-le-systeme-de-fichiers.md)
    - [Chapitre 9 — Le registre](03-partie-iii-lire-les-traces/02-chapitre-9-le-registre.md)
    - [Chapitre 10 — Prouver qu'un programme a été lancé](03-partie-iii-lire-les-traces/03-chapitre-10-prouver-qu-un-programme-a-ete-lance.md)
    - [Chapitre 11 — Ce que l'utilisateur a fait](03-partie-iii-lire-les-traces/04-chapitre-11-ce-que-l-utilisateur-a-fait.md)
    - [Chapitre 12 — Les journaux d'événements](03-partie-iii-lire-les-traces/05-chapitre-12-les-journaux-d-evenements.md)
    - [Chapitre 13 — La persistance : comment il revient](03-partie-iii-lire-les-traces/06-chapitre-13-la-persistance-comment-il-revient.md)
    - [Chapitre 14 — La mémoire vive](03-partie-iii-lire-les-traces/07-chapitre-14-la-memoire-vive.md)
    - [Chapitre 15 — Les accès à distance](03-partie-iii-lire-les-traces/08-chapitre-15-les-acces-a-distance.md)
    - [Chapitre 16 — Quand on a voulu effacer les traces](03-partie-iii-lire-les-traces/09-chapitre-16-quand-on-a-voulu-effacer-les-traces.md)
- [Partie IV — Raisonner et conclure](04-partie-iv-raisonner-et-conclure/index.md)
    - [Chapitre 17 — Construire la chronologie](04-partie-iv-raisonner-et-conclure/01-chapitre-17-construire-la-chronologie.md)
    - [Chapitre 18 — Ne pas se tromper](04-partie-iv-raisonner-et-conclure/02-chapitre-18-ne-pas-se-tromper.md)
    - [Chapitre 19 — Le rapport et le corrigé](04-partie-iv-raisonner-et-conclure/03-chapitre-19-le-rapport-et-le-corrige.md)
    - [Chapitre 20 — S'entraîner](04-partie-iv-raisonner-et-conclure/04-chapitre-20-s-entrainer.md)
    - [Chapitre 21 — Du laboratoire au terrain](04-partie-iv-raisonner-et-conclure/05-chapitre-21-du-laboratoire-au-terrain.md)
- [Annexes](05-annexes.md)
