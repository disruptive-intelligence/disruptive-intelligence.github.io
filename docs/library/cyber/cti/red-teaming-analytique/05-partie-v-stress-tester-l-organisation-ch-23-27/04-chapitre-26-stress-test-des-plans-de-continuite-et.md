---
title: Chapitre 26 — Stress-test des plans de continuité et de reprise (PCA/PRA)
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie V — Stress-tester l'organisation (ch.23-27)
  - index.md
---

## Synopsis

Spécificité du stress-test PCA/PRA dans un contexte cyber : ces plans sont souvent conçus pour des sinistres physiques (incendie, inondation) et ne couvrent pas les spécificités d'un incident cyber.

Hypothèses PCA/PRA à tester : sauvegardes intègres et restaurables (testé quand pour la dernière fois ?), site de repli opérationnel (avec quel délai, quelle capacité ?), processus métiers sans IT pendant X heures/jours (vérifié avec les métiers ?), reconstruction AD maîtrisée (avec quel processus, quels outils, quel personnel ?), reprise dans un environnement sain (comment s'assurer que l'attaquant n'est pas dans l'environnement restauré ?).

Le scénario **worst case réaliste** : ransomware + exfiltration + destruction des sauvegardes en ligne + compromission de l'AD + indisponibilité du prestataire habituel (mobilisé sur un autre incident).

## Pourquoi un incendie est plus simple

L'incendie détruit une salle, laisse le reste intact et ne revient pas. On sait qu'il a eu lieu, et à quelle heure. L'intrusion n'offre aucune de ces certitudes. Elle peut toucher les deux sites, puisque le même annuaire les relie. Elle a commencé avant d'être découverte, si bien que les copies récentes contiennent peut-être la porte dérobée. Et l'auteur observe la reconstruction.

Un plan conçu pour l'incendie basculera donc fidèlement vers un second site déjà contaminé. Le stress-test doit poser la question que l'ancien plan ne contient pas : **« Comment saurons-nous que ce que nous restaurons est sain ? »**

## Calculer une reprise au lieu de l'annoncer

Prenez un service et additionnez. Décision et mobilisation : 6 heures. Enquête suffisante pour choisir une date de sauvegarde : 48 heures. Préparation d'un environnement propre : 24 heures. Restauration de 12 téraoctets au débit réellement mesuré : 20 heures. Contrôles et corrections : 12 heures. Tests par le métier : 8 heures. Le total atteint 118 heures, soit près de cinq jours, sans aucun imprévu et pour un seul service. Le document en promettait 24.

L'intérêt n'est pas de critiquer celui qui avait écrit 24. Ce chiffre venait probablement d'une restauration après une panne, et il était alors exact. Le calcul permet d'ouvrir la bonne discussion : le métier peut-il tenir cinq jours, et avec quels moyens ? Sinon, quelle étape accepte-t-on de payer pour raccourcir ?

## Faire parler les métiers

Réunissez trois personnes d'un service et retirez-leur les écrans pendant une heure. Que font-elles pour le premier client, puis pour le vingtième ? Où trouvent-elles l'adresse, le prix et l'historique ? On apprend souvent que le mode dégradé existait dix ans plus tôt et que les formulaires ont été jetés lors d'un déménagement. Imprimer une liste hebdomadaire de quelques informations essentielles paraît démodé. C'est parfois la mesure de continuité la moins chère de tout le programme.

Pensez également au retour. Chaque opération réalisée sur papier devra être saisie ensuite, sans oubli ni doublon. Si personne n'a prévu qui le fera, la crise se prolongera pendant plusieurs semaines après la remise en marche.

![Pile de cartouches de sauvegarde LTO dans leurs boîtiers en plastique](../../../../assets/red-teaming-analytique-cartouches-lto.webp)

*Une bande rangée sur une étagère ne peut pas être chiffrée à distance. Photo : [Hannes Grobe](https://commons.wikimedia.org/w/index.php?curid=22033197), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).*

> **🪞 MIRRORGATE — Épisode 26 :** « Combien de temps pour reconstruire l'AD de zéro ? » — « On n'a jamais fait l'exercice. Le PRA prévoit une restauration depuis la sauvegarde. » — « Et si la sauvegarde est chiffrée ? » Silence. « Vous avez un PRA qui fonctionne si les sauvegardes fonctionnent. Pas un PRA pour le cas où elles ne fonctionnent pas. »

---
