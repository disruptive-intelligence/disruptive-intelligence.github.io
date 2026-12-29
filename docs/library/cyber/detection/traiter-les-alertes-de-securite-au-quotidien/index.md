---
title: Traiter les alertes de sécurité au quotidien
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
format: cours
revue: '2026-12-29'
---

*Lire • Vérifier • Contenir • Nettoyer • Clore*

**45 chapitres • 7 parties • 6 annexes**

Une clé USB fait réagir l'antivirus. L'EDR signale un PowerShell étrange. Un utilisateur transfère un mail douteux avec une pièce jointe. Le SIEM remonte cinquante échecs de connexion. Ce cours répond à une seule question : **concrètement, qu'est-ce qu'on fait ?**

Il s'adresse à la personne qui ouvre la console le matin : analyste SOC, ingénieur cybersécurité, administrateur chargé de la sécurité. Il couvre l'antivirus et l'EDR, mais aussi la messagerie, le web, le réseau et l'identité.

**Le point de départ est volontairement modeste** : pas de sandbox, pas de rétro-ingénierie, des compétences forensiques limitées. Tout ce qui est décrit se fait avec la console, Windows et quelques outils gratuits. Quand il faut plus, le cours dit où s'arrêter et à qui passer la main.

## Comment lire ce cours

| Besoin | Où aller |
|---|---|
| Une alerte vient de tomber, là, maintenant | Annexe A : le premier geste par type d'alerte |
| Comprendre ce que dit la console | Partie I (chapitres 1 à 5) |
| Apprendre la méthode une fois pour toutes | Partie II (chapitres 6 à 12) |
| Analyser un mail, une pièce jointe, un lien, un fichier | Partie III (chapitres 13 à 19) |
| Suivre la procédure d'un cas précis | Parties IV à VI (chapitres 20 à 41) |
| S'exercer | Partie VII (chapitres 42 à 45) |

Chaque procédure suit le même plan : **En bref**, **Vérifier d'abord**, **Enquêter**, **Décider**, **Clore**.

Ce que ce cours ne refait pas :

- l'organisation d'un SOC et l'écriture des règles de détection : [Analyste SOC](../analyste-soc/index.md) ;
- la conduite d'un incident majeur, la crise, la communication : [Réponse à incident](../reponse-a-incident/index.md) ;
- l'analyse approfondie d'un disque ou d'une mémoire : [Investigation numérique (forensic)](../../forensic/investigation-numerique-forensic/index.md).

!!! note "Conventions"
    Les adresses en `203.0.113.x` et les domaines en `.example` sont fictifs. Les liens malveillants sont **désamorcés** : `hxxps://site[.]example`. Les commandes PowerShell sont en lecture seule, sauf mention contraire. Faits et outils vérifiés en décembre 2026.

---

## Sommaire

- [Partie I — Comprendre l'alerte](01-partie-i-comprendre-l-alerte/index.md)
    - [Chapitre 1 — Le travail quotidien sur les alertes](01-partie-i-comprendre-l-alerte/01-chapitre-1-le-travail-quotidien-sur-les-alertes.md)
    - [Chapitre 2 — Qui a levé l'alerte ?](01-partie-i-comprendre-l-alerte/02-chapitre-2-qui-a-leve-l-alerte.md)
    - [Chapitre 3 — Lire une alerte](01-partie-i-comprendre-l-alerte/03-chapitre-3-lire-une-alerte.md)
    - [Chapitre 4 — Les notions indispensables](01-partie-i-comprendre-l-alerte/04-chapitre-4-les-notions-indispensables.md)
    - [Chapitre 5 — Vrai ou faux positif ?](01-partie-i-comprendre-l-alerte/05-chapitre-5-vrai-ou-faux-positif.md)
- [Partie II — La méthode](02-partie-ii-la-methode.md)
- [Partie III — Analyser sans sandbox ni rétro-ingénierie](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/index.md)
    - [Chapitre 13 — Les règles avant de toucher à un objet suspect](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/01-chapitre-13-les-regles-avant-de-toucher-a-un-objet.md)
    - [Chapitre 14 — Analyser un fichier suspect](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/02-chapitre-14-analyser-un-fichier-suspect.md)
    - [Chapitre 15 — Analyser un e-mail](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/03-chapitre-15-analyser-un-e-mail.md)
    - [Chapitre 16 — Analyser une pièce jointe](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/04-chapitre-16-analyser-une-piece-jointe.md)
    - [Chapitre 17 — Analyser un lien, un domaine, une IP](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/05-chapitre-17-analyser-un-lien-un-domaine-une-ip.md)
    - [Chapitre 18 — Décoder une commande suspecte](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/06-chapitre-18-decoder-une-commande-suspecte.md)
    - [Chapitre 19 — Savoir s'arrêter](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/07-chapitre-19-savoir-s-arreter.md)
- [Partie IV — Procédures : le poste de travail](04-partie-iv-procedures-le-poste-de-travail.md)
- [Partie V — Procédures : messagerie, web et réseau](05-partie-v-procedures-messagerie-web-et-reseau.md)
- [Partie VI — Procédures : identité et active directory](06-partie-vi-procedures-identite-et-active-directory.md)
- [Partie VII — S'entraîner et durer](07-partie-vii-s-entrainer-et-durer.md)
- [Annexes](08-annexes.md)
- [Sources](09-sources.md)
