---
title: Chapitre 8 — Modélisation de scénarios d'attaque plausibles
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie II — Penser comme l'adversaire
  - index.md
---

## Synopsis

**Point important** : ce chapitre est de la **modélisation analytique**, pas de la conception d'exercice. La conception d'exercice (mise en scène du scénario) est traitée en Partie IV. Ici, on produit la matière première : des scénarios cohérents, fondés, testables.

Structure d'un scénario en 7 éléments : acteur, objectif, vecteur d'accès, chemin d'attaque, actions sur objectif, chronologie, points de décision défenseur.

Calibrage de la plausibilité — scoring basé sur : précédent historique, capacité technique de l'adversaire, motivation, faisabilité dans le contexte spécifique.

Le **portfolio de scénarios** : une organisation ne teste pas un scénario unique mais un portfolio couvrant les menaces prioritaires, aligné sur le Cyber Threat Landscape sectoriel (lien cours Panorama).

Typiquement : un scénario APT/espionnage, un scénario ransomware, un scénario supply chain, un scénario insider, un scénario hybride (cyber + informationnel).

## Un scénario complet, en une page

Voici ce que donnent les sept éléments sur un cas simple.

- **Acteur :** un affilié de rançongiciel, sans intérêt particulier pour notre secteur.
- **Objectif :** obtenir un paiement en moins de deux semaines.
- **Accès :** la session d'un technicien d'un prestataire de maintenance, volée sur son ordinateur personnel et revendue.
- **Chemin :** outil de prise en main à distance, serveur de fichiers, compte de sauvegarde, contrôleur de domaine.
- **Actions :** copie de 300 gigaoctets, effacement des sauvegardes accessibles, chiffrement dans la nuit du vendredi au samedi.
- **Chronologie :** neuf jours entre la première connexion et le chiffrement, dont trois de silence.
- **Décisions du défenseur :** faut-il couper tous les prestataires dès la première alerte ? Qui peut arrêter la production un samedi à 4 heures ?

La dernière ligne distingue un scénario analytique d'un récit. Sans décision à prendre, on raconte une histoire. Avec elle, on peut tester quelque chose.

## Plausible ne veut pas dire déjà arrivé

Le calibrage consiste à éviter deux excès. Si l'on n'accepte que ce qui s'est déjà produit chez nous, on se prépare au passé. Si l'on accepte tout ce qui est imaginable, on ne se prépare à rien. Une règle simple aide à rester entre les deux : chaque étape doit avoir été observée quelque part, même si l'enchaînement complet est nouveau. Citez la source en face de l'étape. Un participant qui déclare « cela n'arrive jamais » recevra ainsi une réponse précise, et la discussion restera courtoise.

## Composer un portefeuille

Cinq scénarios suffisent la première année. Vérifiez qu'ils ne testent pas tous la même chose. Un tableau croisant les scénarios et les fonctions sollicitées (détection, décision, continuité, communication, relation avec les tiers) révèle vite les répétitions. Ajoutez un scénario dans lequel la technique fonctionne parfaitement et où l'organisation échoue quand même. Ajoutez-en un autre qui ne vient d'aucun attaquant, comme la mise à jour défectueuse de CrowdStrike en juillet 2024 : la perturbation est comparable, et personne ne peut se rassurer en pensant qu'il n'est pas une cible.

Révisez l'ensemble tous les six mois. Conservez la moitié des scénarios pour mesurer les progrès et renouvelez l'autre moitié pour empêcher les participants d'apprendre les réponses par cœur.

> **🪞 MIRRORGATE — Épisode 8 :** Premier portfolio de 5 scénarios pour Hélio Group. Le scénario n°1 (retour de l'APT par sous-traitant OT) provoque un débat. Le responsable achats affirme que les sous-traitants sont audités annuellement. Diane : « Audités sur quoi ? Par qui ? Avec quels critères cyber ? » Silence. Premier angle mort identifié.

---
