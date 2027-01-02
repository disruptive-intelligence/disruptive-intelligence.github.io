---
title: 'Chapitre 48 — Mesures 5.15 à 5.23 : les accès et les fournisseurs'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

Ces neuf mesures ont un point commun. Elles parlent de ceux que l'on laisse entrer : les collaborateurs, puis les entreprises à qui l'on confie une partie du travail.

## 48.1 Ouvrir la bonne porte : 5.15 à 5.18

**5.15 Contrôle d'accès.** Le but est de fixer la règle avant de distribuer les clés. On décide qui a besoin de quoi, selon le métier, en partant de rien et en ajoutant. *Preuve :* une politique d'accès, et une application dont les droits lui correspondent. *Erreur fréquente :* copier les droits d'un collègue pour aller plus vite. Le nouvel arrivé hérite de dix ans d'accumulation.

**5.16 Gestion des identités.** Le but est qu'un compte corresponde à une seule personne, ou à un seul programme, pendant toute sa vie. Les comptes partagés sont exceptionnels et justifiés. Les comptes techniques ont un propriétaire. *Preuve :* la liste des comptes rapprochée de celle des salariés et des prestataires. *Erreur fréquente :* oublier les identités des machines. Elles sont souvent plus nombreuses que les humains, et personne ne les voit partir.

**5.17 Informations d'authentification.** Le but est de protéger les mots de passe, clés et jetons, de leur création à leur remplacement. On remet un secret par un canal sûr, on impose son changement initial, on fournit un coffre. *Preuve :* la procédure de remise, le coffre utilisé, les règles conformes aux recommandations de la CNIL et de l'ANSSI. *Erreur fréquente :* imposer un changement tous les 30 jours. Les gens ajoutent un chiffre à la fin.

**5.18 Droits d'accès.** Le but est que les droits suivent la vraie situation de la personne. On accorde sur demande validée, on modifie lors d'une mobilité, on retire au départ, on revoit régulièrement. *Preuve :* une revue signée, avec la liste des droits réellement retirés. *Erreur fréquente :* une revue où tout est reconduit en deux minutes. Si rien n'a été retiré, personne n'a regardé. Le chapitre 16 détaille cette organisation.

## 48.2 Choisir ceux à qui l'on confie : 5.19 à 5.22

**5.19 Sécurité dans la relation avec les fournisseurs.** Le but est de maîtriser le risque que l'on prend en confiant une activité. On classe les fournisseurs selon ce qu'ils touchent, et l'on adapte l'effort. *Preuve :* la liste classée, et la règle qui a servi à classer. *Erreur fréquente :* envoyer le même questionnaire de 200 lignes au fleuriste et à l'hébergeur.

**5.20 Sécurité dans les contrats.** Le but est d'avoir des engagements que l'on peut faire respecter : protection des données, délai d'alerte, droit d'audit, sous-traitance, fin de contrat (chapitre 90). *Preuve :* trois contrats récents. *Erreur fréquente :* négocier les clauses après la signature. Le fournisseur n'a alors plus aucune raison de céder.

**5.21 Chaîne d'approvisionnement informatique.** Le but est de regarder derrière le fournisseur : ses composants, ses propres sous-traitants, ses bibliothèques logicielles. On demande d'où vient le produit, comment ses mises à jour sont signées, comment les failles sont annoncées. *Preuve :* une nomenclature logicielle, des engagements transmis en cascade. *Erreur fréquente :* croire que la responsabilité s'arrête au premier maillon.

**5.22 Surveillance et changements des services fournis.** Le but est de vérifier que la promesse tient dans le temps. On revoit les rapports, on suit les incidents, on examine les changements importants, comme un rachat ou un déménagement de données. *Preuve :* un compte rendu de revue de moins d'un an pour chaque fournisseur critique. *Erreur fréquente :* relire le contrat uniquement quand il y a un litige.

## 48.3 Le cloud : 5.23

**5.23 Services en nuage.** Le but est de savoir, pour chaque service, ce que fait le fournisseur et ce qu'il nous laisse. Cette frontière est écrite avant la souscription, avec les critères de choix, la configuration minimale, la localisation des données et la manière de partir. *Preuve :* la liste des services autorisés, le partage des responsabilités, une configuration vérifiée. *Erreur fréquente :* supposer que le fournisseur sauvegarde vos données. Beaucoup garantissent la disponibilité du service, pas la restauration d'un dossier effacé par erreur il y a trois mois.

La mesure vise aussi les services que personne n'a déclarés. Un relevé de carte bancaire professionnelle les révèle mieux qu'un sondage. Chez Néoforma, l'exercice a fait apparaître 31 services, dont un outil de transcription qui recevait des réunions contenant des noms de patients.
