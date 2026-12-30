---
title: Chapitre 1 — Ce qu'est une trace, et ce qu'elle prouve
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie I — Comprendre avant de toucher
  - index.md
---

## 1.1 Toute action laisse quelque chose

Au début du XXe siècle, à Lyon, Edmond Locard fonde l'un des premiers laboratoires de police scientifique. On résume son idée par une phrase devenue célèbre : tout contact laisse une trace. Le cambrioleur emporte de la poussière du lieu et y laisse un cheveu.

![Portrait ancien d'Edmond Locard, en noir et blanc](../../../../assets/forensic-windows-par-la-pratique-locard.webp)

*Edmond Locard, pionnier lyonnais de la police scientifique. Image : auteur inconnu, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kriminalisten_Locard.jpg), domaine public.*

L'idée se transpose très bien à un ordinateur. Quand Léa double-clique sur un programme, Windows doit lire le fichier, créer un processus, charger des bibliothèques, afficher une fenêtre. Pour aller plus vite la prochaine fois, il note ce que le programme a chargé. Pour proposer les applications les plus utilisées, il compte les lancements. Pour assurer la compatibilité, il recense les programmes rencontrés. Aucun de ces mécanismes n'a été conçu pour l'enquête, et c'est justement ce qui les rend précieux : l'attaquant en oublie presque toujours un.

On appelle **artefact** une de ces traces laissées par le fonctionnement normal du système. Le mot vient de l'archéologie, et l'image est juste : un tesson de poterie n'a pas été posé là pour nous renseigner, mais il raconte quelque chose à celui qui sait le lire.

## 1.2 Trace, interprétation, preuve

Il faut séparer trois niveaux que l'on mélange facilement.

La **trace** est l'observation brute. « Le fichier `MAJFACTURE.EXE-1A2B3C4D.pf` existe dans le dossier Prefetch, et il contient la date du 17 novembre à 9 h 14 UTC. » Deux enquêteurs qui regardent le même disque doivent obtenir la même phrase.

L'**interprétation** explique ce que cette observation signifie. « Le programme `majfacture.exe` a été lancé sur ce poste le 17 novembre vers 9 h 14 UTC. » Elle suppose une connaissance : il faut savoir que Windows crée ce fichier au lancement d'un programme.

La **preuve** est une interprétation solide au regard d'une question précise. Elle demande en général plusieurs traces indépendantes qui vont dans le même sens, et l'examen des autres explications possibles.

Beaucoup d'erreurs viennent d'un passage trop rapide de la première à la troisième. On trouve un nom de programme quelque part, on écrit « exécuté », et toute la suite du raisonnement repose sur une affirmation fausse. Tout au long du cours, on prendra donc l'habitude d'écrire l'observation d'abord, puis ce que l'on en déduit.

## 1.3 Les quatre questions à poser à un artefact

Devant n'importe quelle trace, quatre questions suffisent à éviter la plupart des contresens.

- **Qui l'a écrite ?** Windows, une application, l'antivirus, ou l'utilisateur ? Une trace écrite par le système est plus difficile à falsifier qu'un fichier texte.
- **Quand a-t-elle été écrite ?** Au moment de l'action, dix secondes après, à l'arrêt de la machine, ou lors d'une tâche nocturne ? Certaines traces n'existent pas encore quand on arrive.
- **Que signifie exactement la date ?** Date de lancement, de dernière modification du fichier, d'écriture de la clé ? C'est la source d'erreurs la plus fréquente.
- **Combien de temps vit-elle ?** Certaines durent des années, d'autres quelques heures. Une absence ne se lit qu'en connaissant cette durée.

La dernière question mérite que l'on s'y arrête. **L'absence de trace n'est pas la preuve d'une absence.** Si un journal ne remonte qu'à trois jours, il ne dit rien de la semaine précédente. On n'écrit donc jamais « il n'y a pas eu de connexion le 2 novembre ». On écrit « le journal disponible commence le 9 novembre ; aucune conclusion n'est possible avant cette date ».

## 1.4 Présent, exécuté, réussi, attribué

Pour un programme, quatre affirmations se suivent, de la plus facile à la plus difficile à établir.

| Ce que l'on affirme | Ce qu'il faut | Exemple |
|---|---|---|
| Il était **présent** | Une trace du fichier | Une ligne dans la table des fichiers |
| Il a été **exécuté** | Une trace de lancement | Un fichier Prefetch, un événement de création de processus |
| Il a **réussi** son action | Une trace de l'effet | Un compte créé, un fichier produit, un volume envoyé |
| Il a été lancé **par telle personne** | Une session, puis un lien avec la personne | Un compte, une session ouverte, un badge, un témoignage |

La dernière marche est la plus haute. Un poste informatique ne connaît que des comptes. Dire « le compte `lea` a lancé ce programme » est une constatation. Dire « Léa a lancé ce programme » est une conclusion d'une autre nature, qui demande de sortir de l'ordinateur : était-elle présente, son mot de passe était-il connu d'un collègue, quelqu'un contrôlait-il le poste à distance ?

## 1.5 Les heures : tout en UTC

Une enquête est avant tout une affaire de temps. Or les dates de Windows sont stockées de plusieurs façons. Les fichiers NTFS, le registre et les journaux d'événements enregistrent l'heure **UTC**, c'est-à-dire l'heure de référence mondiale. L'interface de Windows, elle, affiche presque tout en heure **locale**. En France, l'écart est d'une heure en hiver et de deux heures en été.[^c1-temps]

Le piège se referme quand on mélange les deux : un document semble avoir été copié avant l'arrivée du programme qui l'a volé, simplement parce qu'une colonne est en UTC et l'autre en heure locale. La règle est simple et sans exception : on travaille en UTC du début à la fin, et l'on ne convertit que dans le rapport, en précisant toujours le fuseau.

Il faut aussi connaître la justesse de l'horloge. Un poste peut avancer de quatre minutes. Au moment de la collecte, on note donc l'heure affichée par la machine et celle d'une horloge fiable. L'écart sera appliqué au moment de comparer avec un autre équipement.

## 1.6 Ne pas abîmer ce que l'on examine

Enquêter sur une machine allumée la modifie. Brancher une clé USB crée des clés de registre. Lancer un outil crée un fichier Prefetch, et peut en effacer un ancien. Ouvrir un document change des listes de fichiers récents.

On ne peut pas éviter toute modification ; on peut la limiter et la documenter. C'est l'objet du **journal d'enquête**, un simple fichier où l'on écrit chaque action avec son heure. Si l'on retrouve plus tard un lancement de `kape.exe` à 14 h 02, le journal dira que c'était l'enquêteur. Sans lui, on risque de perdre une heure à soupçonner sa propre trace, et un lecteur extérieur pourra mettre en doute tout le travail.

De là découle la méthode générale. On collecte le plus vite et le plus légèrement possible, on calcule une empreinte de chaque fichier recueilli, puis on travaille sur une copie, ailleurs. La machine d'origine n'est plus touchée.

## 1.7 Avant de commencer : a-t-on le droit ?

Dans le laboratoire, la machine vous appartient et aucune question ne se pose. Dans une entreprise, il faut un mandat clair : qui demande l'examen, sur quel poste, pour quelle raison, jusqu'où. Les fichiers identifiés comme personnels et la correspondance privée sont protégés, et une collecte sans cadre peut rendre le dossier inutilisable, voire exposer celui qui l'a faite. Le cadre français est traité en détail dans [Investigation numérique (forensic)](../../investigation-numerique-forensic/index.md). Retenir ici le réflexe : pas de mandat écrit, pas de collecte.

Il existe aussi un cas où l'on s'arrête. Si l'on découvre des faits graves étrangers à la mission, par exemple des contenus pédocriminels, on ne copie rien, on ne diffuse rien, on préserve la machine en l'état et l'on alerte immédiatement la direction juridique, qui saisit les autorités.

## 1.8 À retenir

- Une trace s'observe, une interprétation s'argumente, une preuve se corrobore.
- Présent, exécuté, réussi et attribué sont quatre affirmations différentes.
- Tout se date en UTC, et l'on mesure le décalage de l'horloge.
- L'absence de trace ne prouve rien si l'on ne connaît pas sa durée de vie.
- Le journal d'enquête s'ouvre avant la première commande.

[^c1-temps]: Microsoft, [File Times](https://learn.microsoft.com/en-us/windows/win32/sysinfo/file-times) : NTFS enregistre les dates en UTC, par pas de 100 nanosecondes depuis le 1er janvier 1601.

---
