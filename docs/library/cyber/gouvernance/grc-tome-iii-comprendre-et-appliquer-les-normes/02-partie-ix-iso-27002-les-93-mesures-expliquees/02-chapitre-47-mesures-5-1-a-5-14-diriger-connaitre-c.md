---
title: 'Chapitre 47 — Mesures 5.1 à 5.14 : diriger, connaître, classer'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

Ces quatorze mesures répondent à une question de base : sait-on qui décide, ce que l'on possède, et ce qui mérite d'être protégé ? Une entreprise qui les saute achète des outils pour protéger des choses qu'elle n'a pas identifiées.

## 47.1 Diriger : 5.1 à 5.4

**5.1 Politiques de sécurité.** Le but est que les règles soient connues, approuvées et à jour. Une politique générale signée par la direction est complétée par quelques politiques thématiques, chacune validée par le responsable du sujet, et relue au moins une fois par an. *Preuve :* la version signée, la trace de diffusion, la date de la dernière relecture. *Erreur fréquente :* une politique magnifique que personne n'a lue. Demandez à trois salariés où elle se trouve.

**5.2 Rôles et responsabilités.** Le but est que chaque sujet ait un nom. On écrit qui est responsable de quoi, et on prévoit un remplaçant. *Preuve :* un tableau des rôles et des fiches de poste cohérentes avec lui. *Erreur fréquente :* attribuer une responsabilité à un service entier. Quand tout un service est responsable, personne ne se lève.

**5.3 Séparation des tâches.** Le but est qu'une seule personne ne puisse pas commettre une fraude ou une erreur grave et la cacher. Celui qui crée un fournisseur ne valide pas le paiement. Celui qui administre un serveur ne peut pas effacer ses propres journaux. Dans une petite équipe, on compense par un contrôle a posteriori. *Preuve :* une matrice des droits incompatibles et la liste des exceptions suivies. *Erreur fréquente :* l'avoir prévue sur le papier, puis donner tous les droits « pour dépanner pendant les vacances ».

**5.4 Responsabilités de la direction.** Le but est que les managers exigent le respect des règles de leurs équipes. Cela passe par les objectifs, les entretiens, l'exemple. *Preuve :* un rappel du manager, un point sécurité dans une réunion d'équipe, un arbitrage en faveur de la règle. *Erreur fréquente :* le directeur qui demande une dérogation pour lui-même. Tout le monde l'apprend en une journée.

## 47.2 Rester en contact : 5.5 à 5.8

**5.5 Relations avec les autorités.** Le but est de savoir qui appeler avant d'en avoir besoin. On liste l'ANSSI et son CERT, la CNIL, la police ou la gendarmerie, l'autorité sectorielle, avec les délais et les comptes ouverts sur les portails de déclaration. *Preuve :* une fiche à jour, testée lors d'un exercice. *Erreur fréquente :* découvrir pendant la crise que le compte du portail appartient à un salarié parti.

**5.6 Relations avec des groupes spécialisés.** Le but est d'apprendre des autres. On rejoint un club de RSSI, le CERT de son secteur, une communauté d'utilisateurs d'un produit. *Preuve :* une adhésion, des comptes rendus, une alerte reçue par ce canal et traitée. *Erreur fréquente :* payer la cotisation et n'envoyer personne.

**5.7 Renseignement sur la menace.** Le but est de savoir qui attaque des organisations comme la nôtre, et comment. On choisit peu de sources, on désigne quelqu'un pour les lire, et on écrit ce que l'on en fait. *Preuve :* une note courte qui a modifié une règle de détection ou une priorité. *Erreur fréquente :* s'abonner à un flux de 10 000 indicateurs par jour que personne n'utilise. Le cours de CTI de la bibliothèque traite le sujet en profondeur.

**5.8 Sécurité dans les projets.** Le but est de penser à la sécurité avant d'avoir signé. Chaque projet reçoit quelques questions dès l'idée, puis un avis adapté à l'enjeu (chapitre 15). *Preuve :* la fiche sécurité de trois projets récents, dont un petit. *Erreur fréquente :* arriver la veille de la mise en service avec quarante remarques.

## 47.3 Connaître ce que l'on a : 5.9 à 5.11

**5.9 Inventaire.** Le but est simple : on ne protège pas ce que l'on ignore. L'inventaire couvre les informations et ce qui les porte, avec un propriétaire pour chaque entrée. *Preuve :* un échantillon croisé, dans les deux sens. L'auditeur prend une ligne et demande à voir la machine, puis prend une machine et cherche la ligne. *Erreur fréquente :* un fichier parfait, daté d'il y a deux ans.

**5.10 Utilisation correcte.** Le but est que chacun sache ce qu'il peut faire des outils et des données. C'est la charte, avec des règles de manipulation selon la sensibilité (annexe H). *Preuve :* la charte opposable et sa trace de remise. *Erreur fréquente :* une charte juridique de vingt pages, signée sans être lue.

**5.11 Restitution des biens.** Le but est de récupérer le matériel, les badges, les données et les connaissances au départ d'une personne ou à la fin d'un contrat. *Preuve :* la fiche de départ complète de cinq personnes tirées au sort. *Erreur fréquente :* penser à l'ordinateur et oublier le téléphone, le jeton de signature et les fichiers sur l'ordinateur personnel d'un prestataire.

## 47.4 Classer et transmettre : 5.12 à 5.14

**5.12 Classification.** Le but est de proportionner la protection. Trois ou quatre niveaux suffisent, avec des exemples tirés de l'entreprise (chapitre 11). *Preuve :* des informations réellement classées et un propriétaire capable d'expliquer son choix. *Erreur fréquente :* six niveaux dont personne ne connaît la différence. Tout finit « confidentiel ».

**5.13 Marquage.** Le but est que le niveau soit visible, par un humain et par une machine. Un pied de page, une étiquette dans la messagerie, un nom de dossier. *Preuve :* dix documents sensibles pris au hasard. *Erreur fréquente :* marquer le contrat et oublier l'export tableur qui contient les mêmes données.

**5.14 Transfert d'information.** Le but est de protéger ce qui circule, par courriel, par clé, par téléphone, par porteur. On définit quel canal est permis pour quel niveau, et on propose un outil simple. *Preuve :* la règle, l'outil et quelques envois réels. *Erreur fréquente :* interdire la pièce jointe sans rien proposer. Les équipes se tournent vers un service gratuit de transfert, et la règle a aggravé le risque.

> **📋 COMPLIANCE — la mesure la moins chère**
>
> Marine teste la 5.9 elle-même, un mardi. Elle choisit cinq machines dans la salle serveur. Trois figurent à l'inventaire. La quatrième est un serveur de sauvegarde remplacé l'an dernier, toujours allumé, plein de dossiers de patients. La cinquième n'appartient à personne. Elle héberge le site d'un événement de 2022. Une heure de marche vient de supprimer deux portes d'entrée.
