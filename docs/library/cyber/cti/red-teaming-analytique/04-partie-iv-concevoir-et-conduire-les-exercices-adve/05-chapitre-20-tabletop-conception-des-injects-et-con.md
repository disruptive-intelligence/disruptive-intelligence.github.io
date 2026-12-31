---
title: 'Chapitre 20 — Tabletop : conception des injects et conduite'
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie IV — Concevoir et conduire les exercices adversariaux (ch.16-22)
  - index.md
---

## Synopsis

Les injects sont le carburant du tabletop.

**Principes de conception :** réalisme (fondé sur des TTP documentées), escalade progressive, dilemmes intégrés (pas de réponse évidente), multi-dimensionnalité (techniques, opérationnels, communicationnels, réglementaires, humains, adversaires).

**Timing des injects :** trop vite → submergement ; trop lent → enlisement. Le facilitateur adapte en temps réel.

**Tabletop technique** : tester les playbooks IR, la chaîne détection → qualification → escalade, la coordination SOC/CERT, les décisions de confinement, la collecte de preuves, l'utilisation des outils.

**Tabletop stratégique** : tester l'activation de la cellule de crise, les processus de décision exécutive, la communication de crise, les obligations réglementaires (ANSSI, CNIL, NIS 2, DORA), la coordination avec les parties prenantes externes. Les dilemmes classiques : payer/ne pas payer, communiquer/se taire, arrêter/continuer, signaler/attendre.

Banque d'injects réutilisables (voir Annexe D).

## Transformer un inject faible en inject utile

Un premier jet ressemble souvent à ceci : « Le site web est piraté. Que faites-vous ? » La réponse est immédiate et vague. Précisons la situation : « 11 h 40. Une cliente publie une capture d'écran : votre page d'accueil lui demande sa carte bancaire. Votre équipe voit une page normale. Le message a déjà été partagé 300 fois. » Le groupe doit maintenant décider s'il croit la cliente, chercher pourquoi il ne voit pas la même chose et répondre publiquement avant de comprendre.

Quatre éléments font la différence : une heure, un émetteur, une information incomplète et une conséquence en cours. Ajoutez une fiche pour l'animateur, que les participants ne voient pas : l'objectif de l'inject, la vérité cachée, les réponses attendues et deux relances. Sans elle, vous ne saurez plus, au milieu de la séance, pourquoi vous l'aviez écrit.

## Doser le mensonge et le bruit

Dans une vraie crise, une partie des informations est fausse. Introduisez-en une ou deux. Un collègue annonce de bonne foi que « tout est restauré », alors que seule l'interface répond. Une autorité étrangère transmet une adresse IP erronée. L'erreur doit pouvoir être découverte par une vérification raisonnable. Sinon, les participants se sentent piégés et cessent de jouer.

Ajoutez aussi des événements sans importance. Une imprimante en panne, un directeur qui demande un point toutes les vingt minutes, un prestataire bavard. Leur rôle est de consommer l'attention. Une équipe qui sait dire « pas maintenant » possède une compétence que peu de procédures mentionnent.

## Tester une procédure sans connaître la réponse à l'avance

Pour un tabletop technique, prenez la procédure écrite et remplacez une condition. Elle suppose que l'EDR fonctionne ? Il est muet sur les deux serveurs concernés. Elle prévoit d'appeler le responsable de l'application ? Il a quitté l'entreprise en mars. Vous testerez ainsi la capacité à adapter une règle, plus réaliste que sa récitation.

Dans un tabletop stratégique, évitez au contraire les détails techniques. La direction n'a pas à choisir une règle de pare-feu. Elle doit décider quelle activité s'arrête, qui parle, combien on accepte de perdre et ce que l'on dit aux salariés. Chaque inject devrait pouvoir être compris par une personne qui ne connaît aucun sigle.

> **🪞 MIRRORGATE — Épisode 20 :** Inject conçu par Diane : « Un journaliste de La Tribune appelle en affirmant avoir reçu des documents internes d'Hélio d'un groupe ransomware, dont un rapport d'audit nucléaire classifié. Article prévu demain matin. Que faites-vous ? » Cet inject teste simultanément communication de crise, coordination technique-juridique, et pression temporelle.

---
