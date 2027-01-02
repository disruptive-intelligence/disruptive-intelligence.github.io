---
title: Traiter les alertes de sécurité au quotidien
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
format: cours
revue: '2027-01-02'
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
    - [Chapitre 6 — Le triage en quatre questions](02-partie-ii-la-methode.md#chapitre-6-le-triage-en-quatre-questions)
    - [Chapitre 7 — Gravité et isolement](02-partie-ii-la-methode.md#chapitre-7-gravite-et-isolement)
    - [Chapitre 8 — Garder les preuves avant de nettoyer](02-partie-ii-la-methode.md#chapitre-8-garder-les-preuves-avant-de-nettoyer)
    - [Chapitre 9 — Enquêter sur le poste](02-partie-ii-la-methode.md#chapitre-9-enqueter-sur-le-poste)
    - [Chapitre 10 — Élargir au parc](02-partie-ii-la-methode.md#chapitre-10-elargir-au-parc)
    - [Chapitre 11 — Nettoyer, réinstaller, clore](02-partie-ii-la-methode.md#chapitre-11-nettoyer-reinstaller-clore)
    - [Chapitre 12 — Utilisateur, ticket, escalade](02-partie-ii-la-methode.md#chapitre-12-utilisateur-ticket-escalade)
- [Partie III — Analyser sans sandbox ni rétro-ingénierie](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/index.md)
    - [Chapitre 13 — Les règles avant de toucher à un objet suspect](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/01-chapitre-13-les-regles-avant-de-toucher-a-un-objet.md)
    - [Chapitre 14 — Analyser un fichier suspect](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/02-chapitre-14-analyser-un-fichier-suspect.md)
    - [Chapitre 15 — Analyser un e-mail](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/03-chapitre-15-analyser-un-e-mail.md)
    - [Chapitre 16 — Analyser une pièce jointe](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/04-chapitre-16-analyser-une-piece-jointe.md)
    - [Chapitre 17 — Analyser un lien, un domaine, une IP](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/05-chapitre-17-analyser-un-lien-un-domaine-une-ip.md)
    - [Chapitre 18 — Décoder une commande suspecte](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/06-chapitre-18-decoder-une-commande-suspecte.md)
    - [Chapitre 19 — Savoir s'arrêter](03-partie-iii-analyser-sans-sandbox-ni-retro-ingenier/07-chapitre-19-savoir-s-arreter.md)
- [Partie IV — Procédures : le poste de travail](04-partie-iv-procedures-le-poste-de-travail.md)
    - [Chapitre 20 — Trojan bloqué au téléchargement](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-20-trojan-bloque-au-telechargement)
    - [Chapitre 21 — Menace trouvée par une analyse planifiée](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-21-menace-trouvee-par-une-analyse-planifiee)
    - [Chapitre 22 — L'antivirus réagit à une clé USB](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-22-lantivirus-reagit-a-une-cle-usb)
    - [Chapitre 23 — Malware exécuté sur le poste](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-23-malware-execute-sur-le-poste)
    - [Chapitre 24 — Crack, logiciel indésirable, outil de piratage](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-24-crack-logiciel-indesirable-outil-de-piratage)
    - [Chapitre 25 — PowerShell, Office ou outil Windows détourné](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-25-powershell-office-ou-outil-windows-detourne)
    - [Chapitre 26 — ClickFix : l'utilisateur a collé une commande](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-26-clickfix-lutilisateur-a-colle-une-commande)
    - [Chapitre 27 — Infostealer : le vol de mots de passe et de cookies](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-27-infostealer-le-vol-de-mots-de-passe-et-de-cookies)
    - [Chapitre 28 — Outil d'accès distant et faux support](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-28-outil-dacces-distant-et-faux-support)
    - [Chapitre 29 — Rançongiciel : les premières minutes](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-29-rancongiciel-les-premieres-minutes)
    - [Chapitre 30 — Protection désactivée, exclusion ajoutée, agent muet](04-partie-iv-procedures-le-poste-de-travail.md#chapitre-30-protection-desactivee-exclusion-ajoutee-agent-muet)
- [Partie V — Procédures : messagerie, web et réseau](05-partie-v-procedures-messagerie-web-et-reseau.md)
    - [Chapitre 31 — Phishing signalé, personne n'a cliqué](05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-31-phishing-signale-personne-na-clique)
    - [Chapitre 32 — L'utilisateur a cliqué, ou saisi son mot de passe](05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-32-lutilisateur-a-clique-ou-saisi-son-mot-de-passe)
    - [Chapitre 33 — Pièce jointe ouverte](05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-33-piece-jointe-ouverte)
    - [Chapitre 34 — Domaine malveillant ou C2 bloqué](05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-34-domaine-malveillant-ou-c2-bloque)
    - [Chapitre 35 — Transfert de données inhabituel](05-partie-v-procedures-messagerie-web-et-reseau.md#chapitre-35-transfert-de-donnees-inhabituel)
- [Partie VI — Procédures : identité et active directory](06-partie-vi-procedures-identite-et-active-directory.md)
    - [Chapitre 36 — Connexion suspecte](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-36-connexion-suspecte)
    - [Chapitre 37 — Boîte aux lettres compromise](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-37-boite-aux-lettres-compromise)
    - [Chapitre 38 — Échecs d'authentification en rafale](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-38-echecs-dauthentification-en-rafale)
    - [Chapitre 39 — Compte créé ou ajouté à un groupe d'administration](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-39-compte-cree-ou-ajoute-a-un-groupe-dadministration)
    - [Chapitre 40 — Vol d'identifiants dans LSASS](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-40-vol-didentifiants-dans-lsass)
    - [Chapitre 41 — Mouvement latéral](06-partie-vi-procedures-identite-et-active-directory.md#chapitre-41-mouvement-lateral)
- [Partie VII — S'entraîner et durer](07-partie-vii-s-entrainer-et-durer.md)
    - [Chapitre 42 — Cas n° 1 : la clé USB de l'accueil](07-partie-vii-s-entrainer-et-durer.md#chapitre-42-cas-n-1-la-cle-usb-de-laccueil)
    - [Chapitre 43 — Cas n° 2 : la facture en pièce jointe](07-partie-vii-s-entrainer-et-durer.md#chapitre-43-cas-n-2-la-facture-en-piece-jointe)
    - [Chapitre 44 — Cas n° 3 : « prouvez que vous êtes humain »](07-partie-vii-s-entrainer-et-durer.md#chapitre-44-cas-n-3-prouvez-que-vous-etes-humain)
    - [Chapitre 45 — Tenir dans la durée](07-partie-vii-s-entrainer-et-durer.md#chapitre-45-tenir-dans-la-duree)
- [Annexes](08-annexes.md)
    - [Annexe A — Le premier geste par type d'alerte](08-annexes.md#annexe-a-le-premier-geste-par-type-dalerte)
    - [Annexe B — Journaux et événements à connaître](08-annexes.md#annexe-b-journaux-et-evenements-a-connaitre)
    - [Annexe C — Modèles prêts à copier](08-annexes.md#annexe-c-modeles-prets-a-copier)
    - [Annexe D — Actions qui modifient un système](08-annexes.md#annexe-d-actions-qui-modifient-un-systeme)
    - [Annexe E — Glossaire](08-annexes.md#annexe-e-glossaire)
    - [Annexe F — Pour aller plus loin](08-annexes.md#annexe-f-pour-aller-plus-loin)
- [Sources](09-sources.md)
