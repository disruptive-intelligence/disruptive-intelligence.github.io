---
title: Chapitre 21 — Du laboratoire au terrain
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie IV — Raisonner et conclure
  - index.md
---

## 21.1 Ce qui change

Le laboratoire est petit, propre et bienveillant. Sur le terrain, le poste a trois ans, des centaines de programmes, un utilisateur inquiet et un responsable qui demande des réponses avant midi. La méthode reste la même ; ce sont les priorités qui changent.

Le premier réflexe n'est pas de tout collecter mais de poser la question du jour. « Peut-on rebrancher ce poste ? » et « Qu'est-ce qui est sorti ? » n'appellent pas les mêmes artefacts. La première se traite avec la persistance et les comptes, la seconde avec SRUM, le navigateur et les journaux du réseau.

## 21.2 Un poste en trente minutes

Quand il faut une première réponse vite, cet ordre donne le plus d'information par minute.

1. Période couverte par les journaux, heure et fuseau de la machine.
2. Hayabusa sur tous les journaux, niveaux élevé et critique.
3. Programmes au démarrage, tâches, services, comptes administrateurs.
4. Prefetch et PCA triés par date, sur la période suspecte.
5. Marques du web présentes dans la MFT, donc tous les téléchargements.
6. Historique PowerShell et `RunMRU` de chaque compte.
7. SRUM, trié par octets envoyés.

On sait alors presque toujours si l'affaire est sérieuse et par où continuer.

## 21.3 Les serveurs

Un serveur se distingue d'un poste sur plusieurs points. Le Prefetch y est généralement absent. L'activité des utilisateurs y est rare, si bien qu'une session interactive y est intéressante en elle-même. Les journaux tournent vite, parfois en quelques heures sur un contrôleur de domaine : on les collecte en premier, et l'on vérifie qu'une copie existe ailleurs. Enfin, un serveur s'arrête difficilement ; la collecte à chaud devient la règle, et l'on prévient son responsable.

Windows Server possède aussi une source propre, la base **SUM**, qui enregistre pendant plusieurs années quels comptes et quelles adresses ont utilisé chaque rôle du serveur. Elle se trouve dans `C:\Windows\System32\LogFiles\Sum` et se lit avec SumECmd.[^c21-sum] Elle remonte bien plus loin que le journal `Security`.

## 21.4 Le nuage et l'identité

Une part croissante des intrusions ne touche pas le poste. L'attaquant vole une session de navigateur, puis agit directement dans la messagerie ou l'espace de stockage en ligne. Le poste ne montre alors que le vol, ou rien du tout. Il faut demander les journaux du service en ligne, dont la durée de conservation est souvent courte. Dans notre affaire, la messagerie de Léa serait la prochaine étape.

## 21.5 Travailler avec un EDR

Quand le parc est équipé d'un EDR, une bonne partie de la télémétrie est déjà centralisée et hors d'atteinte de l'attaquant. On commence par là, et les artefacts du disque servent à combler les trous : période antérieure à l'installation, contenu des fichiers, activité de l'utilisateur. Les deux approches se complètent, et [DFIR avec l'EDR](../../dfir-avec-l-edr/index.md) détaille la première.

## 21.6 Préparer la prochaine enquête

Tout ce qui a manqué dans une enquête devient une liste d'améliorations. Les plus rentables sont connues.

- Agrandir le journal `Security` et envoyer une copie des journaux vers une autre machine.
- Activer le 4688 avec la ligne de commande, les blocs de script PowerShell, et si possible Sysmon.
- Garder les clés BitLocker accessibles à l'équipe d'intervention.
- Tenir une référence des postes types : programmes, tâches et services normaux.
- Préparer un disque de collecte prêt à l'emploi, avec des outils à jour, et s'exercer deux fois par an.

Une organisation qui a fait ces cinq choses répond en quelques heures à des questions qui en demandent sinon plusieurs semaines, quand elles trouvent une réponse.

## 21.7 Rester à jour

Windows change deux fois par an, et ses traces avec lui. Un artefact apparaît, un autre se déplace, un format change. Trois habitudes suffisent : relancer la mise à jour des outils avant chaque affaire, lire leur journal des modifications, et rejouer le scénario de ce cours sur chaque nouvelle version de Windows. En une demi-journée, on sait par soi-même ce qui a bougé.

## 21.8 À retenir

- On part de la question, pas de la liste des artefacts.
- Un serveur n'est pas un gros poste de travail.
- Quand le poste ne dit rien, l'intrusion est peut-être ailleurs.
- La meilleure enquête se prépare avant l'incident.

[^c21-sum]: Eric Zimmerman, [SumECmd](https://github.com/EricZimmerman/Sum).

---
