---
title: Chapitre 20 — S'entraîner
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie IV — Raisonner et conclure
  - index.md
---

## 20.1 Trois variantes à jouer soi-même

Ces variantes partent du même laboratoire. Pour chacune, on joue l'attaque, on attend quelques jours, puis on enquête. Le corrigé indique ce que l'on doit avoir trouvé.

### Variante 1 : le départ d'un salarié

Un employé démissionnaire copie des dossiers sur une clé USB la veille de son départ. Brancher une clé dans la VM, y copier le dossier `Contrats`, ouvrir un document **depuis la clé**, éjecter. Renommer ensuite un fichier sur la clé et la rebrancher.

*Questions.* Quel support a été branché, quand, combien de fois ? Quels documents peut-on relier à la clé ? Peut-on prouver la copie ?

*Corrigé.* Le modèle, le numéro de série et les dates viennent de `USBSTOR` et de `setupapi.dev.log`, ce dernier en heure locale. Le raccourci du document ouvert depuis la clé porte la lettre et le numéro de volume du support. Les ShellBags montrent le dossier affiché sur la clé. La copie des autres fichiers ne se déduit que par rapprochement : dossier affiché, clé présente, même minute. On écrit « probable », sauf à examiner la clé elle-même, où les fichiers copiés ont une date de création postérieure à leur modification.

### Variante 2 : la commande collée

Reproduire une fausse page de vérification. Presser Win + R, puis coller `powershell -NoProfile -Command "Get-Date | Out-File $env:TEMP\verif.txt"`. Rien n'est téléchargé.

*Questions.* Où se trouve la commande ? Quel est le parent du processus ? Comment distinguer ce cas d'une ouverture normale de PowerShell ?

*Corrigé.* La commande entière figure dans `RunMRU`, dans la ruche de l'utilisateur. Le parent est `explorer.exe`, comme pour un lancement par le menu Démarrer ; c'est la présence d'une ligne de commande complète qui fait la différence. Le fichier `verif.txt` prouve la réussite. L'historique de PowerShell, lui, reste vide, puisque rien n'a été tapé dans la console.

### Variante 3 : le serveur exposé

Sur `POSTE-LEA`, activer le Bureau à distance. Depuis `STATION`, échouer volontairement cinq fois avec un mauvais mot de passe, puis réussir, lancer trois commandes et se déconnecter.

*Questions.* Combien d'échecs, depuis quelle adresse, sur quel compte ? À quelle heure exacte la session s'est-elle ouverte, et combien de temps a-t-elle duré ? Quelles commandes lui appartiennent ?

*Corrigé.* Cinq événements 4625, avec le code `0xC000006A`, qui signifie que le compte existe et que le mot de passe est faux. Puis 4624 de type 3 et de type 10, et l'événement 21 du journal des sessions. La durée se mesure jusqu'à l'événement 24 ou 4634. Les commandes se rattachent par le numéro de session. Une déconnexion n'est pas une fermeture : sans 4634 ni 4647, la session peut rester ouverte en arrière-plan.

## 20.2 Des jeux de données publics

Quand on maîtrise son propre laboratoire, il faut enquêter sur ce que l'on ne connaît pas. Plusieurs collections gratuites existent.

- **The Stolen Szechuan Sauce**, de DFIR Madness : un serveur et un poste compromis, images de disque et de mémoire, avec questions et corrigé. C'est l'étape suivante la plus naturelle après ce cours.[^c20-szechuan]
- **EVTX-ATTACK-SAMPLES** : des centaines de journaux d'événements, chacun enregistré pendant une technique d'attaque précise. Idéal pour s'exercer avec Hayabusa.[^c20-evtx]
- **CFReDS**, du NIST : un portail de jeux de données de référence, dont des scénarios complets de fuite de données.[^c20-cfreds]
- **Digital Corpora** : de grandes collections d'images de disques, utilisées dans l'enseignement.[^c20-corpora]

Ces fichiers contiennent parfois de vrais programmes malveillants. On les ouvre uniquement dans la VM d'analyse, sans accès au réseau.

## 20.3 Un plan de travail sur six semaines

| Semaine | Objectif | On sait faire |
|---|---|---|
| 1 | Chapitres 1 à 5 | Monter le laboratoire et jouer le scénario |
| 2 | Chapitres 6 à 8 | Collecter proprement, lire la MFT et l'USN |
| 3 | Chapitres 9 à 11 | Prouver une exécution, décrire l'activité d'un utilisateur |
| 4 | Chapitres 12 à 14 | Suivre une session, trouver une persistance, lire une mémoire |
| 5 | Chapitres 15 à 19 | Rédiger le rapport complet de l'affaire |
| 6 | Version difficile du chapitre 16 et une variante | Conclure avec des sources manquantes |

Ensuite, un jeu de données public par mois entretient très bien le niveau. Mieux vaut une affaire menée jusqu'au rapport que dix affaires survolées.

## 20.4 À retenir

- On progresse en enquêtant sur des cas dont on peut vérifier la solution.
- Le rapport fait partie de l'exercice, même quand personne ne le lit.
- Un jeu de données inconnu se manipule comme un échantillon dangereux.

[^c20-szechuan]: DFIR Madness, [The Case of the Stolen Szechuan Sauce](https://dfirmadness.com/the-stolen-szechuan-sauce/).
[^c20-evtx]: Samir Bousseaden, [EVTX-ATTACK-SAMPLES](https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES).
[^c20-cfreds]: NIST, [Computer Forensic Reference Data Sets](https://cfreds.nist.gov/).
[^c20-corpora]: [Digital Corpora](https://digitalcorpora.org/).

---
