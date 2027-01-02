---
title: 'Chapitre 93 — Conduire un audit : entretiens, échantillons, constats'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XV — Contrôler et auditer
  - index.md
---

« Faites-vous des sauvegardes ? — Oui. — Sont-elles testées ? — Oui, bien sûr. — Merci. » L'entretien a duré quarante secondes. Il n'a rien appris à personne. Cinq minutes de plus, et l'auditeur aurait vu le message d'erreur sur l'écran derrière lui.

## 93.1 Ouvrir

Dix minutes suffisent. On se présente, on rappelle le but, on explique la prise de notes, on dit comment l'on traitera un sujet grave et l'on demande s'il y a des contraintes. On ajoute une phrase qui change l'ambiance : « Je regarde le fonctionnement, pas votre travail personnel. Si vous ne savez pas, dites-le simplement. »

## 93.2 Poser de vraies questions

On commence large, puis on resserre : raconter, montrer, vérifier, creuser.

- « Racontez-moi la dernière fois que quelqu'un a quitté le service. »
- « Pouvez-vous me montrer la demande ? »
- « Qui reçoit ce message ? Et s'il est en congé ? »
- « Que se passe-t-il quand ce n'est pas possible ? »
- « Si vous deviez tricher, comment feriez-vous ? »

La dernière fait sourire et apprend énormément. On évite les questions qui donnent la réponse, comme « vous revoyez bien les accès, n'est-ce pas ? ». Et l'on accepte le silence. Après trois secondes, les gens ajoutent souvent l'essentiel.

## 93.3 Trois sources valent mieux qu'une

Une affirmation repose sur ce que l'on **entend**, ce que l'on **lit** et ce que l'on **voit**. Quand les trois concordent, on est tranquille. Quand elles divergent, on a trouvé quelque chose.

![Ce que l'on entend, lit et voit mène au constat](../../../../assets/grc-tome-v-controler-prouver-durer-grc-trois-sources.svg)

*L'auditeur croise toujours au moins deux de ces sources.*

On choisit soi-même l'échantillon. Si l'audité choisit, on voit le meilleur. On prend dans la liste complète des éléments récents, anciens et étranges. La section 94.4 montre ce qu'un échantillon permet, et ne permet pas, d'affirmer. Cinq cas bien choisis révèlent un problème courant. Ils ne prouvent jamais son absence.

On remonte aussi la piste **à l'envers**. Plutôt que de partir des tickets de changement pour vérifier qu'ils sont approuvés, on part d'une modification observée sur un serveur et l'on cherche son ticket. C'est ainsi que l'on voit ce qui n'a pas été déclaré.

## 93.4 Écrire un constat que l'on ne peut pas contester

Un constat comprend quatre éléments : l'**exigence**, le **fait**, la **preuve**, la **conséquence**.

> **Exigence.** La procédure P-07 demande de désactiver les comptes le jour du départ.
> **Fait.** Sur 20 départs examinés entre janvier et juin, 4 comptes étaient encore actifs de 9 à 47 jours après.
> **Preuve.** Liste du service du personnel du 2 juillet, comparée à l'extraction de l'annuaire du même jour.
> **Conséquence.** D'anciens salariés pouvaient accéder à la messagerie. L'un des comptes s'est connecté deux fois après le départ.

Aucun adjectif, aucun nom, aucune intention supposée. On n'écrit ni « négligence », ni « laxisme ». Un fait précis fait plus d'effet.

Le **classement** suit une règle connue d'avance. Une **non-conformité majeure** montre que le système ne remplit pas une exigence essentielle, ou jette un doute sérieux sur ses résultats. Une **mineure** est un écart isolé. Une **observation** signale une faiblesse future. On note aussi les **points forts**, quand ils sont réels. Le reste n'en sera que mieux reçu.

## 93.5 Le moment difficile

L'audité conteste. On écoute. S'il apporte une preuve, on corrige sans regret : mieux vaut maintenant que dans le rapport. S'il apporte une explication, on l'ajoute et l'on maintient le fait. S'il s'énerve, on propose une pause.

On ne négocie pas un fait contre une bonne relation. On peut parler du ton, du délai, de l'ordre. Jamais de ce que l'on a vu.

## 93.6 Clore et suivre

La restitution orale a lieu le dernier jour, avant le rapport. Personne ne doit découvrir un constat par écrit. Le rapport tient en quelques pages : le périmètre, ce que l'on n'a **pas** pu voir, l'avis général, les constats, la suite.

L'audité propose la correction immédiate, la **cause** et l'action durable. L'auditeur ne rédige pas le plan à sa place. Il vérifie plus tard que la mesure existe, puis, après quelques mois, qu'elle a eu un effet. Fermer un constat sur la base d'un courriel « c'est fait » relève de l'acte de foi.
