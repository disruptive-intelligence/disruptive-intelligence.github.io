---
title: Chapitre 45 — Les dépendances que personne n'a décidées
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XIV — Quand une frontière change le système
  - index.md
---

Personne n'a voté pour que les hôpitaux, les banques et les réseaux électriques dépendent de l'heure donnée par des satellites. Chacun a fait un choix raisonnable, et l'addition de ces choix a créé un point faible commun. Ce chapitre apprend à repérer ce genre de dépendance avant la panne.

## ① Ce qui devient abondant

**Les briques communes réutilisables**, disponibles à un coût si faible que les reconstruire n'est jamais le choix rationnel : une référence de temps et de position, un jeu de primitives cryptographiques, une identité machine, un modèle de fondation tiers, une bibliothèque, une capacité de calcul louée.

**Et c'est une bonne chose** — c'est même le mécanisme de diffusion décrit au chapitre 1. Chaque réutilisation est individuellement rationnelle, économe et sans alternative défendable au moment où elle est faite.

**Précision nécessaire, et elle définit le chapitre.** Il ne traite pas des dépendances **choisies** — un fournisseur, un contrat, un risque identifié et arbitré. Il traite de celles qui se constituent **par agrégation** : le chapitre 2 les nomme *infrastructures*, au sens de ce dont d'autres dépendent sans l'avoir choisi ni le contrôler. **Personne ne les a décidées, et pourtant elles existent.**

**Le volume 1 avait signalé ce phénomène comme un angle mort de sa propre méthode**, parce qu'une grille qui interroge une technologie à la fois ne peut pas voir une dépendance qui n'appartient à aucune d'entre elles. L'atlas en a produit cinq cas : positionnement et temps, congestion orbitale, cryptographie déployée, identité machine, modèles de fondation tiers.

---

## ② Ce qui devient rare

**La substituabilité.**

**Le mécanisme.** Une brique réutilisée par tout le monde cesse d'avoir des concurrents, non parce qu'elle les élimine, mais parce que **personne n'a plus intérêt à financer une alternative dont le seul usage serait de ne pas servir.** Le repli existe parfois techniquement — la navigation sans référence satellitaire en est l'exemple documenté au chapitre 6 — mais il est rarement entretenu, rarement exercé, et son coût réapparaît entièrement le jour où il faudrait s'en servir.

**L'exemple de la roue de secours.** Beaucoup de voitures neuves n'en ont plus. La décision est raisonnable : elle allège le véhicule, libère de la place et sert rarement. Au fil des ans, les conducteurs perdent l'habitude de changer une roue, les ateliers vendent moins de crics et les dépanneurs deviennent indispensables. Le jour où ils ne répondent plus, personne ne sait plus se débrouiller. Aucune de ces étapes n'était une erreur. Le repli a disparu parce que tout le monde avait raison séparément.

**La connaissance de sa propre dépendance.** Peu d'organisations savent dire de quelles briques leurs systèmes dépendent au troisième niveau. **Ce n'est pas de la négligence** : la dépendance est invisible dans les performances, elle n'apparaît dans aucune spécification, et elle ne se manifeste qu'à la défaillance.

**Le temps de sortie.** La cryptographie déployée en est le cas d'école : le chapitre 29 a établi qu'une migration porte sur un parc, des protocoles, des certifications et des produits embarqués dont la durée de vie dépasse la décennie. **Ce qui a été adopté en quelques années se remplace en quelques décennies** — et la crypto-agilité est précisément la reconnaissance de ce déséquilibre.

**Et l'autorité de gestion, dont le degré varie fortement selon les cas.** Le spectre fait exception : il dispose de régimes d'allocation et d'autorités de régulation nationales et internationales dotées d'un pouvoir contraignant réel. **Les quatre autres cas en sont dépourvus ou n'en ont qu'une forme coordinatrice sans sanction.** Les débris orbitaux le montrent sur un bien physique : chaque acteur a intérêt à utiliser la ressource, aucun n'a intérêt à en financer l'entretien, et la dégradation est le résultat agrégé de comportements dont aucun n'est fautif — **c'est un problème de bien commun mal gouverné, pas d'absence universelle de gouvernance.**

---

## ③ Ce qui ne change pas

**La structure d'incitation.** Prendre la brique la moins coûteuse reste, pour chaque acteur pris isolément, la bonne décision — y compris pour celui qui a parfaitement compris le mécanisme décrit ici. **Aucun progrès technique ne modifie cela**, parce que le problème n'est pas dans la brique.

**L'asymétrie entre constitution et sortie.** Une dépendance se constitue sans coordination, gratuitement, par addition de choix indépendants. Se défaire en suppose une : quelqu'un doit payer un coût présent et certain contre un risque futur et diffus, sans en tirer d'avantage compétitif. **Ce n'est pas une difficulté technique, c'est une difficulté d'agrégation** — et elle est aussi ancienne que la notion de bien commun.

**L'invisibilité tant que cela fonctionne.** Une infrastructure qui tient ne produit aucun signal. **La qualité d'une dépendance ne se lit jamais dans le fonctionnement nominal**, ce qui est la raison pour laquelle la Partie I recommandait d'interroger explicitement les briques d'une capacité plutôt que ses performances.

**Et le fait que le stock physique d'un bien commun ne s'étend pas.** Le nombre d'orbites utiles et la largeur du spectre sont bornés par la physique. **Ce qui augmente n'est pas le stock, c'est le service qu'on en tire** : efficacité spectrale, réutilisation spatiale des fréquences, coordination d'usage. Cette marge est réelle et considérable — elle repousse la contrainte, elle ne la supprime pas, et elle se paie en complexité de coordination, c'est-à-dire en gouvernance.

---

## ④ Le rythme imposé

**Constitution : quelques années.** Le temps qu'une brique devienne le choix par défaut.

**Révélation : instantanée.** La dépendance devient visible au moment exact où elle défaille, et pas avant.

**Sortie : de quelques mois à plusieurs décennies**, selon ce qui porte la dépendance. Une brique purement logicielle peut se remplacer vite quand une alternative existe ; **dès qu'un parc matériel, un protocole déployé ou une certification sont en jeu, l'ordre de grandeur devient la décennie**, et c'est le cas des cinq exemples traités ici.

**La conséquence est le résultat central du chapitre.** La fenêtre où l'on pourrait décider quelque chose est ouverte **avant** l'incident, quand rien ne l'indique ; elle se referme quand l'incident survient, puisqu'il ne reste alors que la durée de sortie. **L'attention et la décision sont systématiquement en décalage de phase**, et c'est structurel : ce n'est pas un défaut d'organisation, c'est la forme du problème.

---

## ⑤ Les positions en présence

**Le marché produira les alternatives.** Argument : dès qu'une dépendance devient une rente ou un risque assurable, un fournisseur concurrent apparaît. **Hypothèse sous-jacente** : le coût de commutation reste franchissable et l'alternative peut atteindre l'échelle où elle devient crédible — ce qui est plausible pour un service logiciel, douteux pour une constellation ou une référence de temps.

**Il faut une obligation publique de résilience.** Argument : le coût est présent, le bénéfice est diffus, donc seul un mandat le fait porter. **Hypothèses sous-jacentes**, au nombre de deux : qu'un régulateur puisse imposer un coût certain contre un risque incertain, et que le périmètre réglementaire coïncide avec celui de la dépendance — or il ne coïncide pas, puisqu'elle est transnationale par construction.

**Un petit calcul sur l'indépendance.** Deux fournisseurs tombent en panne un jour sur cent chacun. S'ils sont vraiment indépendants, ils tombent ensemble un jour sur dix mille, soit une fois tous les vingt-sept ans. Supposons maintenant qu'ils utilisent la même brique, elle-même en panne un jour sur deux cents. Les deux s'arrêtent alors ensemble au moins une fois tous les deux cents jours. Le second fournisseur a doublé la facture et presque rien changé au risque. Avant de payer une redondance, il faut donc demander ce que les deux solutions ont en commun.

**La redondance technique suffit.** Argument : doubler les sources traite le problème. **Hypothèse sous-jacente** : les redondances sont indépendantes. **Elle est fausse dès qu'elles partagent une brique commune** — deux constellations distinctes peuvent dépendre de la même référence de temps, deux fournisseurs distincts d'un même modèle sous-jacent. La redondance apparente est le mode de défaillance le plus fréquent de ce chapitre.

**Ce que ce volume constate.** Les cinq cas ont été identifiés séparément, dans des couches différentes, et présentent **le même mécanisme** : agrégation de décisions individuellement rationnelles, absence d'autorité, invisibilité jusqu'à la défaillance, asymétrie entre constitution et sortie. C'est un constat, pas une position.

**Et il faut signaler le déséquilibre de preuve.** L'existence des dépendances est documentée et vérifiable cas par cas. **L'efficacité comparée des remèdes ne l'est pas** : aucun des trois n'a été mis à l'épreuve à l'échelle où il prétend agir.

---

## ⑥ Ce qu'il faudrait observer

**L'exercice réel d'un repli**, et non son existence sur le papier : une opération conduite sans référence satellitaire, une bascule vers un fournisseur alternatif effectivement réalisée. **Un plan de continuité non exercé n'est pas une information.**

**La part d'un parc effectivement migrée** vers des primitives cryptographiques de remplacement, par secteur. C'est la grandeur la plus directement mesurable du chapitre, et elle mesure une vitesse de sortie.

**Le nombre d'acteurs capables de fournir une brique**, à distinguer soigneusement du nombre d'offres commerciales : plusieurs offres peuvent reposer sur un fournisseur unique.

**L'apparition d'un mandat de gestion contraignant** sur un bien commun — orbites, spectre, source de temps. **Ce serait l'événement le plus significatif de ce chapitre**, et il n'est pas survenu.

**Le prix de l'assurance** couvrant l'indisponibilité d'une brique commune, quand il existe : un assureur estime ce qu'un discours de résilience ne dit pas.

**Signaux non informatifs.** Les annonces de souveraineté. Le nombre de fournisseurs listés dans un catalogue. Les déclarations d'indépendance technologique non assorties d'un calendrier de migration.

---

## Le chapitre relu à la fin de 2026

Peu de chapitres ont reçu une illustration aussi concentrée. En une semaine de novembre 2026, plusieurs systèmes très utilisés se sont arrêtés, et des responsables américains ont dû expliquer devant le Parlement qu'aucun indice ne désignait une attaque.[^f45-serie]

**Une brique commune : la messagerie et l'identité.** Dans la nuit du 12 au 13 novembre, les services de Microsoft ont connu une panne mondiale. Un défaut introduit en juillet était resté invisible. Une hausse de trafic l'a révélé, puis la redirection automatique a surchargé les serveurs encore sains.[^f45-microsoft] Voici la phrase du chapitre en situation réelle : la qualité d'une dépendance ne se lit jamais dans le fonctionnement normal.

**Une brique ancienne : les communications du contrôle aérien.** Le lendemain, tous les décollages ont été suspendus aux États-Unis pendant environ cinq heures, pour la troisième fois de l'histoire. Le ministre a mis en cause des équipements vieux de plusieurs décennies ; la cause précise n'avait pas été publiée.[^f45-faa] Le rythme de sortie se mesure ici en décennies, comme prévu.

**Une brique louée : le nuage d'un tiers.** En octobre, des paiements et des virements de la banque en ligne Revolut se sont arrêtés. Selon Reuters, un incident chez Google Cloud en était la cause.[^f45-revolut] Le client connaît sa banque. Il ne connaît pas l'hébergeur de sa banque, et encore moins ce que cet hébergeur partage avec d'autres.

**Une brique venue du ciel : la position et l'heure.** Le 3 novembre, un brouillage du GPS d'une ampleur record a dessiné une ligne d'environ 2 000 kilomètres le long des frontières orientales de l'OTAN. Aucun gouvernement n'en a revendiqué l'origine.[^f45-gps] Les systèmes de secours étudiés aux chapitres 6 et 27 cessent alors d'être une précaution théorique.

**Une brique contrôlée par un seul acteur.** En décembre, SpaceX a reconnu avoir réduit la vitesse à laquelle ses terminaux fonctionnaient en Ukraine, en invoquant une utilisation contraire au contrat.[^f45-spacex] Cette dépendance avait été acceptée dans l'urgence, car elle rendait un service immense. Le débat ultérieur sur la souveraineté porte moins sur la qualité du service que sur la personne qui peut l'interrompre.

**Ce que ces cinq cas ajoutent à l'analyse.** Aucune de ces pannes n'a demandé d'attaquant. L'ancienneté, une mise à jour, une surcharge ou une clause de contrat ont suffi. Un plan de continuité qui ne prévoit que la malveillance passe donc à côté du plus fréquent. L'exercice le plus utile reste simple : choisir une brique, la débrancher un matin dans un cadre préparé, et noter tout ce qui s'arrête sans que personne ne l'ait prévu.

[^f45-serie]: The Record, [des responsables américains interrogés sur une série de pannes](https://therecord.media/tech-disruptions-house-homeland-committee-testimony), novembre 2026.
[^f45-microsoft]: BleepingComputer, [les causes de la panne mondiale de Microsoft 365](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage/), novembre 2026.
[^f45-faa]: Ars Technica, [le troisième arrêt national des décollages](https://arstechnica.com/tech-policy/2026/11/faa-orders-third-nationwide-ground-stop-in-its-history/), novembre 2026.
[^f45-revolut]: INCYBER, [la panne de Revolut liée à Google Cloud](https://incyber.org/article/revolut-une-panne-majeure-liee-a-un-incident-chez-google-cloud/), octobre 2026.
[^f45-gps]: Spécial Défense, [un brouillage du GPS d'une ampleur record](https://specialdefense.over-blog.com/2026/11/guerre-en-ukraine-le-brouillage-gps-atteint-des-sommets-une-ligne-de-front-de-2000-km-identifiee-le-long-des-frontieres-de-l-otan.html), novembre 2026.
[^f45-spacex]: Breaking Defense, [SpaceX reconnaît avoir ralenti des terminaux ukrainiens](https://breakingdefense.com/2026/12/spacex-admits-to-slowing-ukrainian-starshield-speeds-citing-contract-violations/), décembre 2026.

---
