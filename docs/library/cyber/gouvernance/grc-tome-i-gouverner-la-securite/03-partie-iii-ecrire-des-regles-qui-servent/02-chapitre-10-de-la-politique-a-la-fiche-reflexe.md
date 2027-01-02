---
title: Chapitre 10 — De la politique à la fiche réflexe
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome I, Gouverner la sécurité.md
note: GRC — Tome I, Gouverner la sécurité
up:
- - GRC — Tome I, Gouverner la sécurité
  - ../index.md
- - Partie III — Écrire des règles qui servent
  - index.md
---

construire ses documents

Un opérateur reçoit une alerte à 22 h 10. Il ouvre la procédure « Gestion des incidents, version 4.2 ». Page 1, l'historique des versions. Page 2, les définitions. Page 5, le périmètre. Page 11, enfin, un numéro de téléphone. Il est 22 h 24, et ce numéro est celui d'une personne partie en avril.

## 10.1 Un document pour un lecteur

On commence par trois questions. Qui va le lire ? À quel moment ? Pour faire quoi ? Le même sujet donne ainsi plusieurs documents, courts et différents.

| Lecteur | Moment | Document | Longueur |
|---|---|---|---|
| Direction | Une fois par an | Politique | 2 à 15 pages |
| Chef de projet | Au lancement | Règles du sujet | 2 à 4 pages |
| Technicien | Pendant l'action | Procédure ou mode opératoire | 1 à 3 pages |
| Opérateur de nuit | Dans l'urgence | Fiche réflexe | 1 page |
| Salarié | Au quotidien | Consigne, affiche, message | Quelques lignes |

Un document qui veut servir tout le monde ne sert à personne.

## 10.2 Écrire une règle

Une bonne règle dit **qui** fait **quoi**, **quand**, et **comment on le prouve**.

| À éviter | À écrire |
|---|---|
| « Les accès doivent être revus régulièrement. » | « Chaque responsable d'application revoit la liste des accès en mars et en septembre. Il signe la liste corrigée. » |
| « Il est important de protéger les mots de passe. » | « Les mots de passe se conservent dans le coffre fourni. Ils ne s'envoient ni par courriel ni par messagerie. » |
| « Dans la mesure du possible, les correctifs seront appliqués rapidement. » | « Un correctif critique sur un service exposé s'applique sous 72 heures. Sinon, une dérogation est signée. » |

On chasse les adverbes confortables : régulièrement, rapidement, suffisamment, le cas échéant. Chacun cache une décision que l'on n'a pas prise.

On relit aussi la règle avec les yeux de celui qui devra l'appliquer. Peut-il le faire lundi matin, avec ses outils et ses droits ? Si la réponse est non, on vient d'écrire une future infraction.

## 10.3 Le modèle d'une procédure

Un titre qui dit l'action. Le déclencheur : dans quel cas l'ouvrir. Le responsable et son remplaçant. Les étapes numérotées, un verbe chacune. Les points où l'on s'arrête pour demander. Le résultat attendu. La trace à garder. Et tout en bas, en petit, la version, la date et l'auteur.

L'essai est simple. On donne la procédure à quelqu'un du service qui ne l'a jamais vue. On se tait et on regarde. Chaque hésitation est une correction à faire.

## 10.4 La fiche réflexe

Elle se lit debout, sous tension. Dix lignes, de grands caractères, les numéros en premier. Elle dit ce qu'il faut faire, et surtout ce qu'il **ne faut pas** faire : ne pas éteindre, ne pas brancher la sauvegarde, ne pas répondre à l'attaquant, ne rien publier. Elle existe sur papier. Une fiche sur un serveur chiffré est une ironie, pas une aide.

## 10.5 La vie d'un document

On écrit, quelqu'un d'autre relit, le responsable approuve, on diffuse, on s'assure que c'est compris, on révise, on retire. La phase la plus négligée est le **retrait**. Une ancienne version qui traîne est dangereuse, parce qu'elle est plausible.

Trois règles suffisent à une petite structure : un seul endroit, une seule version visible, une date de relecture avec un nom. On ajoute au registre des documents une colonne « utilisé quand pour la dernière fois ? ». Un document que personne n'a ouvert en un an est inutile, introuvable ou inconnu. Les trois cas appellent une action.

## 10.6 L'aide de l'IA, avec ses limites

Un assistant produit en dix secondes une politique de sécurité de vingt pages, très propre. Elle décrit une entreprise qui n'existe pas. L'auditeur en lit trois lignes, demande à voir la « cellule de gouvernance des accès » du paragraphe 7, et personne ne sait de quoi il parle.

On peut l'utiliser pour reformuler, raccourcir, traduire, repérer une contradiction entre deux documents. On écrit soi-même ce qui engage : les rôles, les délais, les exceptions. Et l'on ne lui confie ni schéma de réseau, ni liste de failles, sauf si l'outil est autorisé pour cela.
