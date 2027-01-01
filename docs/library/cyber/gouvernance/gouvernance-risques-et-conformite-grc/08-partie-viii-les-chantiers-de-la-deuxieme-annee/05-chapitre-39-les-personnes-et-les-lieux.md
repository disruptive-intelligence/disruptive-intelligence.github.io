---
title: Chapitre 39 — Les personnes et les lieux
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 39.1 Deux objectifs souvent oubliés

Parmi les vingt objectifs de ReCyF, deux ne concernent ni les réseaux ni les logiciels. Le quatrième porte sur les ressources humaines, le sixième sur les accès physiques. Ils s'appliquent aux entités importantes comme aux entités essentielles. Le RSSI les découvre souvent tard, parce qu'ils dépendent d'autres directions : le personnel, les services généraux, la sûreté.

## 39.2 Le parcours d'une personne dans l'organisation

**Avant l'arrivée**, la vérification doit rester proportionnée au poste. Un employeur peut contrôler un diplôme, une expérience, une pièce d'identité. Il ne peut demander que des informations en lien direct avec l'emploi proposé, et il doit informer le candidat des méthodes employées (articles L. 1221-6 et L. 1221-8 du code du travail). Fouiller les réseaux sociaux personnels d'un candidat sort de ce cadre. Certaines fonctions sensibles relèvent d'un régime spécial, avec une enquête administrative demandée à l'État (Ch.42).

Le contrôle de l'identité a pris une importance nouvelle avec le recrutement à distance. Des informaticiens travaillant pour la Corée du Nord se font embaucher sous une fausse identité par des entreprises occidentales, pour toucher un salaire et parfois pour préparer un vol. Une rencontre physique ou un entretien vidéo avec présentation de la pièce d'identité, une livraison du matériel à l'adresse vérifiée et un échange direct avec un ancien employeur écartent une grande partie de ces candidatures. Les cours « HUMINT » et « Due diligence » de la bibliothèque décrivent ces fraudes.

**À l'arrivée**, la personne reçoit la charte, les accès de son poste et aucun autre, ainsi qu'une formation adaptée. ReCyF demande une charte opposable aux utilisateurs, un programme de sensibilisation et une formation pour ceux qui ont un rôle dans l'informatique.

**Lors d'un changement de poste**, les anciens droits sont retirés en même temps que les nouveaux sont donnés. C'est l'étape la plus négligée, car rien ne signale le problème : la personne travaille très bien avec des droits en trop.

**Au départ**, la liste est courte et chronométrée : comptes, VPN, badges, matériel, secrets partagés que la personne connaissait, règles de transfert de messagerie, accès aux services en ligne souscrits par son service. Le rythme habituel laisse vingt-quatre heures. Pour un administrateur ou un départ conflictuel, la coupure se fait pendant l'entretien.

## 39.3 La menace interne

On appelle **menace interne** le risque que fait courir une personne disposant d'un accès légitime : salarié, intérimaire, prestataire, ancien collaborateur. Elle prend trois formes, qui appellent des réponses différentes.

| Forme | Exemple | Ce qui aide |
|---|---|---|
| **Erreur** | Un fichier de paie envoyé au mauvais destinataire | Ergonomie, droits limités, délai d'annulation |
| **Négligence** | Un mot de passe partagé pour aller plus vite | Outils pratiques, rappel des règles, encadrement |
| **Acte volontaire** | Vente de données, sabotage, copie avant de rejoindre un concurrent | Séparation des tâches, journalisation, alertes sur les volumes |

Le cas de Coinbase montre la troisième forme à grande échelle. En mai 2025, cette plateforme d'échange de cryptomonnaies annonce que des criminels ont payé des agents de son support à l'étranger pour copier des données de clients. 69 461 personnes sont concernées. Les mots de passe n'ont pas fuité, mais les noms, adresses, pièces d'identité et soldes suffisaient pour se faire passer pour l'entreprise auprès de ses clients. Coinbase a refusé la rançon de 20 millions de dollars et évalué le coût entre 180 et 400 millions[^c39-coinbase].

La leçon porte sur l'organisation. Un agent du support a besoin de consulter le dossier de la personne qui l'appelle. Il n'a pas besoin d'en ouvrir des milliers. Un plafond de consultations par jour, l'obligation de rattacher chaque ouverture à un appel et une alerte sur les comportements inhabituels auraient réduit le volume sans gêner le travail. La CNIL recommande la même logique pour les grandes bases de données (Ch.10).

La prévention compte autant que la détection. Les motifs reviennent d'une affaire à l'autre : dettes, sentiment d'injustice, départ mal vécu, pression extérieure. Un encadrement attentif et un moyen discret de demander de l'aide ou de signaler une approche suspecte traitent le problème plus tôt qu'un outil. Les cours « HUMINT » et « Manuel d'enquête » approfondissent ces mécanismes.

## 39.4 Surveiller sans sortir du droit

La surveillance des salariés est encadrée, et l'organisation s'expose elle-même si elle l'oublie. Trois conditions reviennent toujours : un but précis et légitime, des moyens proportionnés, et une information préalable des personnes et du comité social et économique. Une preuve obtenue par un dispositif caché est fragile et peut valoir une sanction. En 2025, seize des décisions de la CNIL concernaient la vidéosurveillance au travail[^c39-cnil].

Concrètement, journaliser les accès à la base de patients est attendu. Enregistrer en continu l'écran ou les frappes au clavier d'un salarié est, sauf circonstance exceptionnelle, disproportionné. La charte informatique (Ch.3) annonce ce qui est journalisé, combien de temps et qui peut le consulter. Une enquête interne sur une personne nommée se conduit avec les ressources humaines et un juriste dès la première heure.

## 39.5 Les lieux : la porte avant le pare-feu

La sécurité physique protège les locaux, les équipements et les personnes qui s'y trouvent. Elle conditionne tout le reste : quelqu'un qui atteint une baie réseau peut y brancher un appareil, et quelqu'un qui emporte un serveur emporte ses disques.

On raisonne par **zones**, du plus ouvert au plus fermé : l'accueil, les bureaux, les locaux techniques, la salle informatique. Chaque passage demande un droit supplémentaire et laisse une trace. ReCyF attend une limitation des accès aux locaux, des droits attribués selon le besoin et des visiteurs accompagnés, avec des exigences renforcées pour les entités essentielles.

Le contrôle rapide d'un site tient dans une visite d'une heure, faite à deux et un jour ordinaire :

- suivre quelqu'un par une porte à badge et voir si l'on est arrêté ;
- chercher les prises réseau actives dans les lieux ouverts au public ;
- ouvrir les armoires techniques des couloirs ;
- demander la liste des badges actifs et la comparer aux effectifs ;
- regarder qui détient les clés, prestataire de ménage compris ;
- vérifier les écrans visibles de l'extérieur et les documents laissés à l'imprimante.

![Rangée de tourniquets à l'entrée d'une station](../../../../assets/gouvernance-risques-et-conformite-grc-39-tourniquets.webp)

*Des tourniquets. Une barrière filtre les entrées si quelqu'un vérifie aussi ce qui se passe à côté. Crédit : User:ArnoldReinhold, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Turnstiles_in_Alewife_station,_August_2005.jpg), CC BY-SA 3.0.*

## 39.6 L'incendie, l'eau et l'électricité

Les menaces physiques les plus coûteuses ne sont pas des intrusions. Le 26 septembre 2025, un incendie parti de batteries ravage une salle du centre de données de l'État sud-coréen à Daejeon. 96 systèmes sont détruits, et 647 sont arrêtés au total. Parmi les systèmes perdus figure G-Drive, l'espace de stockage dans lequel les fonctionnaires devaient conserver leurs documents de travail depuis 2018. Il n'avait pas de copie extérieure, en raison de sa taille et de sa conception[^c39-nirs]. Les autres systèmes du centre étaient sauvegardés chaque jour, sur place et à distance.

Le point à retenir est l'exception. Une règle de sauvegarde existait et elle était largement suivie. Un seul système en était dispensé pour une raison technique compréhensible, et c'était celui que l'on avait rendu obligatoire. Une exception de ce type devrait remonter jusqu'au dirigeant, avec sa conséquence écrite en toutes lettres : « en cas d'incendie, tous les documents sont perdus ».

Pour un hébergement interne, on vérifie la détection et l'extinction d'incendie, la séparation des batteries et des serveurs, la climatisation de secours, la durée d'autonomie électrique, le risque d'inondation, et surtout la distance entre la production et les sauvegardes. Chez un hébergeur, on pose les mêmes questions et l'on demande à visiter.

![Allée d'une salle de serveurs bordée de baies](../../../../assets/gouvernance-risques-et-conformite-grc-39-salle-serveurs.webp)

*Une salle de serveurs. Le feu, l'eau et la chaleur la menacent autant qu'un intrus. Crédit : Eclipse55, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Datove_centrum_TCP.jpg), CC BY-SA 4.0.*

## 39.7 Quand le physique et le numérique se rejoignent

Les caméras, les badges et les alarmes sont des systèmes d'information comme les autres, souvent installés par un service qui n'en parle pas à la DSI. Après le vol de bijoux commis au Louvre en octobre 2025, la presse a révélé un audit de l'ANSSI datant de 2014. Les experts y avaient atteint les systèmes de contrôle d'accès, de vidéoprotection et d'alarme à partir de simples postes de bureau, avec des mots de passe très faibles et des logiciels obsolètes. Un second audit, en 2017, relevait encore des machines sous Windows 2000 et XP[^c39-louvre]. Rien n'établit que ces faiblesses aient joué un rôle dans le vol. Elles montrent en revanche qu'un constat peut traverser les années si personne n'est chargé de le clore.

Le programme de sécurité inclut donc ces équipements dans l'inventaire, sur un réseau séparé, avec des correctifs, des mots de passe propres et un responsable désigné. Le RSSI et le responsable de la sûreté ont intérêt à se voir chaque mois. Ils protègent les mêmes choses contre des personnes qui, elles, ne distinguent pas le physique du numérique.

![Trois caméras de surveillance fixées à un mur](../../../../assets/gouvernance-risques-et-conformite-grc-39-cameras.webp)

*Des caméras de surveillance. Chacune est aussi un ordinateur relié au réseau. Crédit : Hustvedt, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Three_Surveillance_cameras.jpg), CC BY-SA 3.0.*

[^c39-coinbase]: The Register, [Coinbase confirms insiders handed over data of 70K users](https://www.theregister.com/2025/05/21/coinbase_confirms_insider_breach_affects/), 21 mai 2025.
[^c39-cnil]: CNIL, [Sanctions et mesures correctrices : bilan 2025](https://cnil.fr/fr/bilan-sanctions-2025).
[^c39-nirs]: Korea JoongAng Daily, [NIRS fire destroys government's cloud storage system, no backups available](https://www.koreajoongangdaily.com/korea/nirs-fire-destroys-governments-cloud-storage-system-no-backups-available/12294122), octobre 2025 ; BEST Magazine, [South Korea data centre fire halts 647 government services](https://www.bestmag.co.uk/south-korea-data-centre-fire-halts-647-government-services/).
[^c39-louvre]: Le Monde informatique, [La cybersécurité du Louvre en question après le cambriolage](https://www.lemondeinformatique.fr/cybersecurite-conformite/2025-11-04-la-cybersecurite-du-louvre-en-question-apres-le-cambriolage), 4 novembre 2025 ; Siècle digital, [Sécurité numérique du Louvre : un audit accablant refait surface](https://siecledigital.fr/2025/11/05/securite-numerique-du-louvre-un-audit-accablant-refait-surface/), 5 novembre 2025.

---
