---
title: Chapitre 26 — ISO 27005 pas à pas
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VI — Les méthodes
  - index.md
---

ISO 27001 demande d'apprécier les risques, sans dire comment. ISO 27005 répond : voici une façon de s'y prendre, à adapter. Nous allons la suivre jusqu'au bout sur un exemple assez petit pour tenir dans la tête.

**Le cas.** Le cabinet Sorel (fictif) réunit cinq vétérinaires et huit assistants sur deux sites. Il utilise un logiciel de dossiers en ligne, un appareil de radiographie relié au réseau, une messagerie et un partage de fichiers.

## 26.1 Établir le contexte

On décide avant d'évaluer. **Le périmètre** : les deux sites et les services en ligne, pas l'ordinateur personnel des associés. **Les critères d'impact**, en mots du métier.

| Niveau | Soins | Argent | Personnes |
|---|---|---|---|
| 1 | Gêne de quelques heures | Moins de 2 000 € | Désagrément |
| 2 | Une journée de rendez-vous reportée | 2 000 à 10 000 € | Données de quelques clients |
| 3 | Plusieurs jours, urgences déroutées | 10 000 à 50 000 € | Données de tous les clients |
| 4 | Animal en danger par erreur de dossier, arrêt long | Plus de 50 000 € | Préjudice sérieux |

**Les critères de vraisemblance**, avec des repères de temps : 1, moins d'une fois tous les dix ans ; 2, une fois tous les trois à dix ans ; 3, une fois tous les un à trois ans ; 4, chaque année. **Le critère d'acceptation** : tout ce qui dépasse « modéré » exige une action ou une signature des associés.

## 26.2 Identifier : par les événements ou par les actifs

La norme décrit deux approches, que l'on peut combiner.

**Par les événements.** On part de ce qui pourrait arriver aux activités, avec les responsables. Rapide, parlant, moins exhaustif. **Par les actifs.** On liste les actifs, les menaces et les vulnérabilités. Plus complet, plus long, et vite illisible : trente actifs, dix menaces et cinq failles donnent quinze cents lignes.

Le cabinet choisit les événements pour trouver les risques, puis regarde les actifs pour les plus importants. Six risques en sortent, en deux heures.

| N° | Risque |
|---|---|
| R1 | Panne ou fermeture du logiciel en ligne : plus d'accès aux dossiers |
| R2 | Rançongiciel par courriel : postes et partage bloqués |
| R3 | Radiographe infecté ou bloqué, l'appareil n'étant plus mis à jour |
| R4 | Ancien assistant qui garde son accès et consulte ou modifie des dossiers |
| R5 | Fausse facture d'un fournisseur de médicaments, réglée par erreur |
| R6 | Portable volé dans la voiture, avec des dossiers de clients |

## 26.3 Analyser : conséquence, puis vraisemblance

On évalue la **conséquence** d'abord, avec les vétérinaires. Ensuite seulement la **vraisemblance**, avec l'informaticien. L'ordre compte. Si l'on commence par « cela n'arrive jamais », plus personne n'imagine la suite.

| N° | Impact | Vraisemblance | Ce qui justifie la note | Niveau |
|---|:---:|:---:|---|---|
| R1 | 3 | 2 | Deux pannes de plus d'une heure en trois ans, aucune longue | Élevé |
| R2 | 3 | 3 | Trois confrères touchés en deux ans, aucune double authentification | Élevé |
| R3 | 2 | 3 | Système non maintenu, relié au même réseau | Élevé |
| R4 | 4 | 2 | Deux comptes d'anciens trouvés actifs pendant l'étude | Élevé |
| R5 | 2 | 3 | Une tentative reçue au printemps | Élevé |
| R6 | 3 | 2 | Un seul portable concerné, non chiffré | Élevé |

Tout est « élevé ». Voilà un résultat courant et peu utile. L'étape suivante sert à cela.

## 26.4 Évaluer : classer pour décider

On compare deux à deux. « S'il ne restait de l'argent que pour un seul, lequel ? » R4 passe premier : la correction prend une heure et le dommage peut être grave. Puis R2, puis R1, puis R5, R6, R3.

Ce classement utilise le coût de la correction, que la note ignorait. C'est permis. La note dit ce qui est dangereux, la décision dit par où commencer.

## 26.5 Traiter, et regarder ce qui reste

| N° | Décision | Mesure | Reste |
|---|---|---|---|
| R4 | Réduire | Supprimer les comptes, liste relue chaque trimestre | Faible |
| R2 | Réduire | Double authentification, copie hors ligne, postes à jour | Modéré |
| R1 | Réduire et partager | Export hebdomadaire, fiche papier d'urgence, clause de sortie | Modéré |
| R5 | Réduire | Rappel au numéro connu pour tout changement de compte bancaire | Faible |
| R6 | Éviter | Plus aucun dossier sur le portable, accès en ligne seulement | Faible |
| R3 | Accepter pour 12 mois | Isoler l'appareil ; remplacement prévu l'an prochain | Modéré, signé |

Les mesures choisies sont ensuite comparées à l'annexe A d'ISO 27001, pour vérifier que rien d'important n'a été oublié. On découvre ici la journalisation du logiciel en ligne : elle existe, personne ne l'avait activée.

## 26.6 Communiquer, enregistrer, recommencer

Les deux associés signent une page. Les assistants reçoivent trois consignes. On revoit l'étude dans un an, ou avant si le cabinet ouvre un troisième site, change de logiciel ou subit un incident.

Durée totale : une journée et demie. Une analyse ISO 27005 n'a pas besoin d'être plus lourde que l'organisation qu'elle protège.

## 26.7 Ce que la norme laisse à votre charge

Elle ne fournit ni échelle obligatoire, ni calcul, ni liste officielle. Deux analystes obtiendront des résultats différents. On réduit cet écart avec des critères écrits, des notes justifiées et un relecteur qui n'a pas participé. L'auditeur ne demande pas que votre note soit « vraie ». Il demande que l'on puisse refaire le chemin et aboutir à peu près au même endroit.
