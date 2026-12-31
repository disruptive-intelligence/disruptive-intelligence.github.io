---
title: Partie VII — Sept affaires types
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - index.md
---

Les chapitres qui suivent appliquent la méthode à des situations fréquentes. Chacun indique ce que l'on préserve en premier, les hypothèses à ne pas oublier et l'erreur la plus courante. Ils ne remplacent pas un plan d'enquête ; ils aident à l'écrire plus vite.


## Chapitre 43 — Une information a fuité

Un prix, un plan, une décision ou une liste de clients se retrouve chez quelqu'un qui n'aurait pas dû l'avoir. On pense aussitôt à un traître. Les explications les plus fréquentes sont plus modestes : une pièce jointe envoyée à la mauvaise personne, un dossier partagé trop largement, une conversation dans un train.

**Commencer par l'information elle-même.** Quelle version exacte est sortie ? Une version porte une signature involontaire : une faute de frappe corrigée ensuite, un arrondi, une note de bas de page. Elle désigne un moment, et ce moment réduit la liste des personnes et des systèmes concernés. Chez Arvel, le concurrent s'est aligné sur le prix **final**, arrêté le 6 octobre au soir. Tout ce qui s'arrête avant cette heure est hors de cause.

**Dresser la liste des accès, puis la contester.** Le tableau officiel compte sept personnes. La réalité en compte douze : une stagiaire, une assistante en remplacement, l'administrateur, le prestataire de traduction, la boîte partagée du service.

**Fermer la fuite.** On retire les partages inutiles, on renouvelle les accès exposés, on vérifie les règles de transfert et les applications autorisées à lire la messagerie. On évalue les obligations de prévenir un client ou une autorité.

**L'erreur courante** consiste à tendre un piège en distribuant des versions légèrement différentes à chaque personne. La technique existe. Elle peut être disproportionnée et déloyale, elle détruit la confiance si elle se sait, et une version piégée finit un jour dans un vrai contrat. Elle ne se décide pas sans juriste.


## Chapitre 44 — Un collaborateur part avec des fichiers

Le mois qui précède un départ est une période sensible. Une personne copie ses modèles, ses contacts, parfois un projet entier. Elle ne se voit pas toujours comme une voleuse. « C'est moi qui l'ai fait » est une phrase que l'on entend dans presque toutes ces affaires.

**Préserver.** Dès l'annonce du départ, on évite de réinitialiser l'ordinateur trop vite. On garde les journaux des espaces partagés, des supports externes et des envois volumineux, dans les limites déjà annoncées aux salariés.

**Comparer à l'habitude.** Trois cents fichiers téléchargés un dimanche ne veulent rien dire sans la moyenne des dimanches précédents. La personne préparait peut-être sa passation. On regarde la **nature** des fichiers, leur rapport avec son travail du moment et la destination.

**Distinguer l'intention du dommage.** Des photos personnelles et un modèle vide se règlent par une conversation. Un fichier de clients envoyé à un futur employeur peut constituer un abus de confiance ou une atteinte au secret des affaires. Pour ce dernier, la loi demande que l'entreprise ait pris des mesures raisonnables de protection. Un document accessible à tous, sans mention ni règle, se défend mal.

**L'erreur courante** est de négliger l'entretien de départ. On y rappelle les obligations, on récupère le matériel, on demande quels documents subsistent sur des appareils personnels et l'on propose une façon honnête de les rendre. La DGSI recommande d'ailleurs de s'assurer que la personne a restitué tous ses accès.[^dgsi-2] Beaucoup d'affaires s'arrêtent là, sans juge.

[^dgsi-2]: DGSI, « flash ingérence » n° 106 (octobre 2024) sur les vols de données par des collaborateurs, et [n° 116](https://iccf.uca.fr/medias/fichier/flash-ingerence-116-3_1765188591816-pdf) (novembre 2025) sur les approches par les réseaux professionnels.


## Chapitre 45 — Une fraude interne

Un fournisseur imaginaire, des notes de frais gonflées, un stock qui s'évapore, un arrangement avec un acheteur. L'étude internationale de 2026 estime la perte médiane à 104 000 dollars et la durée médiane à douze mois avant la découverte.[^acfe-3] Elle repose sur les cas que des spécialistes ont bien voulu décrire, pas sur un recensement ; l'ordre de grandeur reste instructif.

**Préserver sans prévenir.** On copie la comptabilité et les pièces avant toute question. Un fraudeur a souvent les droits nécessaires pour les modifier.

**Comprendre le contrôle qui a manqué.** Trois conditions se rencontrent souvent : une pression, une occasion et une justification que la personne se donne. L'enquêteur n'a de prise que sur l'occasion. Qui pouvait créer un fournisseur **et** valider son paiement ? Depuis quand ? Qui aurait dû voir ?

**Chiffrer prudemment.** On distingue le montant établi pièce par pièce, le montant probable et l'extrapolation. Confondre les trois offre à la défense sa meilleure plaidoirie.

**Ne pas s'arrêter au premier auteur.** Une fraude durable laisse des gens qui savaient, qui avaient des doutes, ou qui ont signé sans lire. Leur responsabilité n'est pas la même, et le rapport doit le dire.

**L'erreur courante** est l'arrangement discret : la personne rembourse, démissionne, et recommence ailleurs. Il existe parfois de bonnes raisons de transiger. La décision doit être prise avec un juriste, par quelqu'un qui n'est pas embarrassé par l'affaire. Le soupçon de corruption suit en outre des règles propres, décrites dans le guide de l'AFA et du PNF, qui recommande notamment un rapport écrit transmis à l'instance dirigeante lorsque les faits sont confirmés.[^afa-2]

[^acfe-3]: Association of Certified Fraud Examiners, [*Occupational Fraud 2026: A Report to the Nations*](https://www.acfe.com/en-us/-/media/files/acfe/pdfs/rttn/2026/2026-report-to-the-nations.pdf), 2026.
[^afa-2]: AFA et PNF, guide *Les enquêtes internes anticorruption*, mars 2023, présenté par [Jones Day](https://www.jonesday.com/fr/insights/2023/04/france-publishes-new-internal-investigations-guide).


## Chapitre 46 — Un compte a servi à un inconnu

C'est l'affaire d'Arvel, et la plus fréquente à la frontière entre la sûreté et l'informatique. Un compte réel a fait quelque chose que son titulaire dit ne pas avoir fait.

**Croire, et vérifier.** On ne commence pas par « c'est ce qu'ils disent tous ». On regarde l'appareil, le lieu, l'heure, la durée de session, et ce que faisait la personne à ce moment-là. L'attaquant laisse des signes : une règle de messagerie, une application autorisée, un appareil ajouté, un second facteur modifié.

**Traiter l'incident en même temps que l'enquête.** Changer le mot de passe ne suffit pas. Il faut fermer les sessions, supprimer les règles et les autorisations, vérifier les appareils et rechercher d'autres comptes touchés. Le même faux sous-traitant a peut-être écrit à dix personnes. Les cours [Traiter les alertes de sécurité au quotidien](../../detection/traiter-les-alertes-de-securite-au-quotidien/index.md) et [Réponse à incident](../../detection/reponse-a-incident/index.md) donnent les gestes.

**Retourner à la cause.** Chez Arvel, Samia retrouve deux autres destinataires du message de février. L'un d'eux avait signalé une page étrange à l'assistance. Le ticket avait été clos avec la mention « utilisateur ne comprend pas ».

**L'erreur courante** est de sanctionner la personne piégée. Lise a cliqué, comme n'importe qui peut le faire. La sanctionner garantirait qu'à la prochaine page étrange, plus personne n'appellera.


## Chapitre 47 — Un salarié n'est pas celui qu'il prétend

Le collègue à distance ne met jamais sa caméra. Sa voix change. Il travaille à toute heure et rend un code irrégulier. L'imposture existe, on l'a vu au chapitre 41. La timidité, une mauvaise connexion, un handicap et un décalage horaire existent aussi, et bien plus souvent.

**Vérifier l'identité avant l'attitude.** On reprend les pièces d'embauche, l'adresse de livraison, les coordonnées bancaires, les appareils et les lieux de connexion. On cherche des incohérences **factuelles** : un même compte bancaire pour deux salariés, un ordinateur piloté à distance en permanence depuis un autre pays.

**Limiter l'accès pendant la vérification.** Dans les cas documentés, des personnes découvertes ont copié des données et réclamé de l'argent. On prépare donc la coupure des accès avant de poser la question, et l'on associe le juriste : payer une personne visée par des sanctions internationales peut poser un problème en soi.

**L'erreur courante** est de laisser l'équipe technique mener une chasse sur la base d'un accent. Le contrôle doit être identique pour tous et reposer sur des faits.


## Chapitre 48 — Harcèlement, violences, discrimination

Ces enquêtes ne ressemblent pas aux autres. La matière n'est pas un fichier, c'est une relation. Les preuves sont souvent dispersées, et la personne qui parle prend un risque immense.

**Protéger d'abord.** On sépare, on propose un suivi, on interdit les représailles et l'on informe de la possibilité de saisir l'inspection du travail, le Défenseur des droits ou la justice.

**Chercher un ensemble.** Un épisode isolé peut sembler anodin. La répétition, les témoins qui se sont éloignés, les messages tardifs, les changements d'horaire, les arrêts de travail et les confidences faites à l'époque dessinent un tableau. On demande qui a pu voir, qui a pu **entendre parler**, et ce qui a changé dans le travail.

**Ne pas exiger une victime idéale.** Une personne peut avoir attendu, être restée aimable, avoir ri, ou raconter dans le désordre. Rien de cela ne démontre qu'elle ment. Le mis en cause a droit au même sérieux : on lui expose les faits, on l'écoute et l'on vérifie ce qu'il avance.

**Qualifier avec soin.** L'enquêteur établit des faits. Leur qualification juridique demande une formation, et la décision-cadre du Défenseur des droits, avec ses quarante-neuf recommandations, est aujourd'hui le document de référence en français.[^ddd-6]

**L'erreur courante** est la confrontation « pour crever l'abcès ». Elle est à proscrire. Elle remet la personne face à celui qu'elle craint et ne démontre que la capacité de l'un à impressionner l'autre.

[^ddd-6]: Défenseur des droits, [*Décision-cadre n° 2025-019*](https://www.defenseurdesdroits.fr/sites/default/files/2025-02/DDD_decision-cadre_enquete-interne_2025-019_0.pdf), 5 février 2025, « Discrimination et harcèlement sexuel dans l'emploi privé et public : recueil du signalement et enquête interne ».


## Chapitre 49 — Un matériel perdu, une visite étrange

Un ordinateur disparaît d'un hôtel. Un visiteur est retrouvé seul dans un couloir. Un badge fonctionne alors que son titulaire est en congé. Ces petits événements sont presque toujours innocents. On les enregistre tous, justement parce que l'on ne saura qu'après coup lequel ne l'était pas.

**Agir dans l'heure.** On bloque l'accès, on efface à distance si c'est prévu, on établit ce que contenait le matériel et si le disque était chiffré. Cette dernière réponse change tout : un disque chiffré correctement, éteint, est un matériel perdu ; un disque non chiffré est une fuite.

**Recueillir le récit à froid.** On demande à la personne de raconter son trajet, sans reproche. On note qui savait qu'elle voyageait, qui l'a abordée, ce qui a été volé et ce qui ne l'a **pas** été. Un voleur ordinaire prend aussi le portefeuille.

**Relier les événements.** Un registre simple, avec la date, le lieu et la nature des faits, permet de voir que trois incidents sans importance concernent le même projet. Au-delà du doute raisonnable, on contacte la DGSI ou la gendarmerie, qui disposent de correspondants pour les entreprises.

**L'erreur courante** est de gronder. Une personne punie pour avoir déclaré la perte d'un téléphone attendra trois jours la prochaine fois.
