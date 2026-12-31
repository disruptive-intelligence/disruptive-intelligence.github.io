---
title: 'Chapitre 28 — Institutions : norme, droit, responsabilité, assurance'
source: IT/09 Technologies & prospective/Systèmes technologiques (vol. 1).md
note: Systèmes technologiques (vol. 1)
up:
- - Systèmes technologiques (vol. 1)
  - ../index.md
- - Partie III — Pourquoi les technologies gagnent, perdent ou stagnent
  - index.md
---

La condition ⑧ est celle que les ingénieurs traitent comme une formalité postérieure et que les praticiens savent être un verrou de premier ordre. Ce chapitre a pour but de la faire passer, dans votre analyse, du statut de détail administratif à celui de contrainte au même titre que la physique.

## 28.1 Certifier : que prouve une certification ?

Une certification atteste qu'un objet, un procédé ou une organisation satisfait un référentiel, vérifié selon une procédure définie, par un organisme habilité.

**Ce qu'elle établit réellement :** la conformité à un référentiel, à une date, sur un périmètre donné.

**Ce qu'elle n'établit pas :** que l'objet est sûr, que le référentiel couvre les risques réels, ni que la conformité perdure. C'est une application directe du chapitre 6 : une certification est une preuve, avec un protocole, donc avec un périmètre.

**Ce que dit exactement un macaron.** Une voiture passe son contrôle technique le 3 mars. Le document établit qu'à cette date, les points prévus par la liste étaient conformes. Il ne dit pas que les freins tiendront jusqu'en décembre, ni que le conducteur ne roulera pas avec des pneus lisses en novembre. Il ne dit rien non plus d'un défaut absent de la liste. Pour autant, retirer ce contrôle ferait circuler beaucoup de véhicules dangereux. Une certification peut donc être limitée et précieuse. L'erreur consiste à lui demander plus que son périmètre, ou à la mépriser parce qu'elle a un périmètre.

**Sa fonction économique est pourtant considérable.** Elle transfère la charge de la vérification : l'acheteur n'a pas à évaluer lui-même, il s'appuie sur un tiers. Sans ce transfert, chaque transaction exigerait une expertise indépendante, et le marché ne fonctionnerait pas. **La certification est une infrastructure de confiance**, au sens du chapitre 26 : elle a un coût de constitution, un délai, et elle manque cruellement quand elle n'existe pas.

**Le cas des technologies nouvelles est structurellement défavorable.** Quand une technologie ne rentre dans aucun référentiel existant, il faut en créer un — ce qui prend des années, exige un consensus entre parties prenantes et suppose une expérience d'exploitation qui n'existe pas encore. La technologie est alors bloquée non par ses performances mais par l'absence d'un cadre permettant de les attester.

## 28.2 La responsabilité

Toute technologie qui agit sur le monde pose la question : **qui répond des dommages ?**

Les régimes classiques répartissent la responsabilité entre le fabricant (défaut du produit), l'exploitant (usage et maintenance) et l'utilisateur (comportement). Cette répartition suppose implicitement qu'on puisse établir *ce qui s'est passé* et *qui a décidé*.

**Les systèmes autonomes brouillent les deux.** Quand la décision est prise par un système, l'utilisateur n'a pas décidé ; l'exploitant a suivi les préconisations ; le fabricant a livré un système qui se comporte statistiquement bien. La question n'est pas insoluble — le droit s'y adapte —, mais elle prend du temps, et pendant ce temps, l'incertitude juridique a un effet économique parfaitement concret : **elle empêche de contracter**.

**Autour d'une table de négociation.** Un entrepôt veut acheter vingt chariots autonomes. Le fabricant garantit le matériel et refuse de répondre des décisions prises par le logiciel dans un environnement qu'il ne maîtrise pas. L'exploitant refuse de répondre d'un logiciel qu'il ne peut pas inspecter. L'intégrateur, qui a relié les deux, craint de se retrouver seul. Les chariots roulent parfaitement dans l'allée voisine pendant que la discussion dure sept mois. On finit souvent par s'accorder sur des faits simples : un enregistreur que les trois parties peuvent lire, une vitesse maximale, des zones fermées aux piétons et un plafond d'indemnisation. La solution est contractuelle et s'appuie sur une petite pièce technique, l'enregistreur, que personne n'avait mise au catalogue.

**Point à retenir :** l'incertitude sur la responsabilité bloque le déploiement même lorsque tout le reste fonctionne. Ce n'est pas un frein moral, c'est un obstacle contractuel.

## 28.3 L'assurance : le verrou le plus sous-estimé

Un acteur économique ne déploie pas à grande échelle une activité dont il ne peut pas assurer le risque. C'est une contrainte pratique, quasi universelle, et presque jamais mentionnée dans les analyses technologiques.

**Ce dont un assureur a besoin pour tarifer un risque :** un historique de sinistres, une population comparable, une compréhension des modes de défaillance, une estimation du sinistre maximal possible, et un cadre juridique stable définissant ce qui est couvert.

**Une technologie nouvelle ne fournit aucun de ces cinq éléments.** Pas d'historique, pas de population comparable, des modes de défaillance mal caractérisés, un sinistre maximal difficile à borner, et un régime de responsabilité en cours de construction.

**Les conséquences sont progressives et reconnaissables :** prime élevée, ou exclusions étendues, ou plafonds bas, ou refus. Dans tous les cas, l'économie du déploiement change avant que la technique n'ait bougé.

**Le phénomène est observable en ce moment.** Depuis janvier 2026, des formulaires types proposés aux assureurs américains permettent d'exclure de la responsabilité civile générale des entreprises les dommages liés à l'IA générative. Certaines compagnies vont plus loin, avec une exclusion qui couvre à peu près tout usage de l'IA.[^g28-assurance] Une entreprise peut donc utiliser un assistant tous les jours et découvrir, le jour du litige, que son contrat habituel ne la couvre plus. Aucun incident majeur n'a été nécessaire : l'incertitude a suffi. En sens inverse, des contrats dédiés apparaissent, comme ils sont apparus il y a une vingtaine d'années pour le risque informatique. Exclusion d'abord, produit spécialisé ensuite : c'est un parcours habituel. Relisez votre propre contrat au prochain renouvellement, avec cette seule question.

**Les mécanismes de sortie, dans l'ordre de fréquence :** l'auto-assurance par un acteur très capitalisé pendant la phase initiale ; les pools de mutualisation entre acteurs d'un même secteur ; les fonds de garantie ou plafonnements de responsabilité institués par la loi pour les risques que le marché ne veut pas porter ; et enfin la constitution progressive d'un historique par un déploiement contrôlé.

**Question à ajouter à votre grille.** Devant toute technologie qui agit sur le monde physique ou traite des données sensibles : *est-elle assurable aujourd'hui, à quelles conditions, et par qui ?* La réponse est souvent le meilleur indicateur avancé de la date de déploiement réel — bien meilleur que les annonces techniques.

## 28.4 La commande publique et la réglementation créatrice de marché

Le chapitre 23 a montré qu'une technologie sans demande solvable ne se déploie pas. Les institutions peuvent créer cette demande, et c'est un mécanisme, pas une opinion politique.

**Les instruments observés :** la commande publique directe, qui garantit un volume initial et permet d'amorcer la boucle de coût du chapitre 22 ; l'obligation d'équipement, qui crée une demande par la contrainte ; la norme de performance, qui impose un résultat sans dicter la solution ; le tarif garanti, qui sécurise le revenu d'un investissement ; et la fiscalité différenciée, qui modifie le calcul de bascule du chapitre 27.

**Résultat ou moyen : une nuance qui change tout.** « Toute nouvelle école devra consommer moins de cinquante kilowattheures par mètre carré et par an » laisse l'architecte choisir entre l'isolation, l'orientation, la ventilation ou le chauffage. « Toute nouvelle école devra être équipée du système X » lui retire ce choix. La seconde règle est plus simple à contrôler, et elle fait naître rapidement une filière. La première laisse une place à la meilleure idée, y compris celle qu'on n'a pas encore eue. Un décideur peut légitimement préférer l'une ou l'autre. L'analyste doit remarquer laquelle a été retenue.

**Ce que l'analyse doit vérifier, sans porter de jugement sur l'opportunité de ces politiques :**

**La durée.** Une demande garantie interrompue avant que la boucle de coût soit auto-entretenue laisse une filière à mi-chemin, avec des capacités construites et pas de marché.

**La cible.** Une obligation portant sur un résultat laisse ouverte la solution ; une obligation portant sur une technologie particulière verrouille un choix, avec le risque du chapitre 27.

**L'effet sur la concurrence.** Une demande garantie peut protéger des acteurs peu performants et neutraliser l'apprentissage qu'elle était censée déclencher.

## 28.5 Réglementation qui bloque, réglementation qui crée

Ces deux effets coexistent, souvent dans le même texte, et l'analyse doit les distinguer plutôt que trancher globalement.

**Elle bloque** quand elle exige une preuve qui n'est pas encore productible, quand elle s'applique à un objet qu'elle n'avait pas anticipé, quand elle impose un délai d'instruction long à un secteur à cycle rapide, ou quand elle fragmente un marché en exigences nationales divergentes.

**Elle crée** quand elle établit une confiance sans laquelle personne n'achèterait, quand elle rend un marché comparable et donc concurrentiel, quand elle protège les premiers entrants d'une concurrence par le moins-disant, ou quand elle fournit la sécurité juridique nécessaire à l'investissement.

**Position du cours.** Le débat sur le niveau souhaitable de réglementation est un débat politique légitime, sur lequel ce cours ne prend pas position. Ce que ce cours affirme est plus étroit et plus solide : **le cadre institutionnel est une condition de diffusion au même titre que le coût ou la fiabilité, et une analyse qui l'omet est incomplète.**

## 28.6 Le cas difficile : certifier un système qui apprend

Toute la mécanique précédente suppose implicitement qu'un objet certifié reste ce qu'il était. Un système apprenant met cette hypothèse en défaut, et c'est le problème institutionnel ouvert le plus important de la période.

**Les quatre difficultés, toutes structurelles :**

**La spécification.** On certifie normalement la conformité à une spécification. Un système appris est utilisé précisément parce qu'on ne sait pas spécifier la tâche.

**L'exhaustivité.** Le chapitre 21 l'a établi : on ne peut pas énumérer les entrées d'un système ouvert sur le monde. La vérification exhaustive est impossible, et il faut donc lui substituer autre chose — statistique, surveillance en exploitation, ou limitation du domaine d'emploi.

**La mise à jour.** Une certification porte sur une version. Un système qui évolue doit-il être recertifié à chaque changement ? Si oui, l'amélioration devient prohibitive ; si non, la certification perd son sens.

**L'explication.** Plusieurs régimes juridiques exigent de pouvoir expliquer une décision. Ce que « expliquer » signifie pour un système statistique reste débattu.

**Comment d'autres secteurs contournent la difficulté.** On ne certifie pas la conduite d'une personne en testant toutes les routes. On vérifie des connaissances, on observe une conduite réelle, on délivre un permis limité dans un premier temps, et l'on peut le retirer. Les règles mondiales sur la conduite automatisée, adoptées sous l'égide des Nations unies en juin 2026, suivent une logique voisine. Elles exigent un niveau au moins égal à celui d'un conducteur humain compétent, un dossier de sûreté examiné par l'autorité, un enregistreur et un suivi en exploitation.[^g28-onu] Dans le transport maritime, un code international pour les navires autonomes de charge s'applique depuis juillet 2026, d'abord sans caractère obligatoire ; la version contraignante est attendue plus tard, une fois l'expérience acquise.[^g28-omi] Dans les deux cas, on a renoncé à prouver une fois pour toutes. On organise une confiance qui se gagne, se mesure et se perd.

### Cas documenté — le calendrier du règlement européen sur l'IA

**Les faits.** Le règlement européen sur l'intelligence artificielle est entré en vigueur le 1ᵉʳ août 2024, avec une application échelonnée : les obligations relatives aux systèmes à haut risque relevant de l'annexe III devaient s'appliquer à compter du 2 août 2026. La Commission a présenté le 19 novembre 2025 un texte de simplification proposant de reporter ces échéances. Après des négociations qui ont échoué une première fois le 28 avril 2026, un accord politique provisoire a été trouvé début mai, endossé par le Parlement le 16 juin et approuvé par le Conseil le 29 juin 2026. Le règlement modificatif a été publié au *Journal officiel* le 24 juillet 2026 et est entré en vigueur le 27 juillet 2026 — **six jours avant l'échéance qu'il reportait**. Les obligations relatives aux systèmes autonomes à haut risque sont décalées au 2 décembre 2027, et celles portant sur l'IA intégrée dans des produits déjà couverts par la législation sectorielle au 2 août 2028. Les obligations de transparence, en revanche, n'ont pas été reportées.

**La raison invoquée est ce qui rend ce cas précieux.** Le report a été motivé notamment par le fait que les éléments nécessaires à la conformité n'étaient pas prêts : les **normes harmonisées** permettant de démontrer la conformité n'étaient pas finalisées, et les autorités nationales compétentes n'étaient pas toutes désignées.

**Ce que ce cas enseigne, et il enseigne trois choses.**

**Premièrement : le calendrier institutionnel glisse pour les mêmes raisons que le calendrier technique.** Le chapitre 6.6 a identifié trois mécanismes — estimation par la partie connue, découverte de la difficulté à l'exécution, asymétrie des incitations. Ils s'appliquent identiquement ici. Une date inscrite dans un texte de loi n'est pas une garantie d'exécution : c'est une intention, avec un statut de preuve comparable à celui d'une feuille de route industrielle.

**Deuxièmement : une obligation juridique dépend d'une infrastructure technique.** Sans normes harmonisées, une entreprise ne sait pas *comment* démontrer sa conformité. La norme est ici un complément au sens du chapitre 26 — et son absence a bloqué le dispositif entier. Le cadre institutionnel n'est donc pas une couche posée au-dessus de la technique : il en dépend.

**Troisièmement : le report est partiel, et c'est le piège de lecture.** Une partie des obligations est décalée, une autre non. Résumer l'événement par « la réglementation a été repoussée » est faux, et cette imprécision a un coût opérationnel direct pour qui s'y fie.

**Neutralité.** Deux lectures de cet épisode coexistent dans le débat public : un ajustement pragmatique rendu nécessaire par l'impréparation des outils de conformité, ou un recul obtenu sous pression des acteurs concernés. Ces deux lectures reposent sur des appréciations différentes des intentions, que les faits disponibles ne tranchent pas. Ce cours n'arbitre pas ; il note que **les deux lectures sont compatibles avec le même mécanisme observable** — un dispositif institutionnel dont les compléments techniques n'étaient pas prêts à la date prévue.

**Ce qui s'applique réellement à la fin de 2026.** Les obligations de transparence sont en vigueur depuis le 2 août : une personne doit pouvoir savoir qu'elle parle à une machine, et un contenu trompeur doit être signalé. Pour les systèmes déjà présents sur le marché avant cette date, le marquage technique des contenus générés est exigé depuis le 2 décembre 2026.[^g28-transparence] Les échéances des systèmes à haut risque restent fixées au 2 décembre 2027 et au 2 août 2028. Du côté des normes, la première à avoir atteint l'enquête publique, à l'automne 2025, porte sur le management de la qualité ; la Commission ne signalait pas encore, fin novembre 2026, d'ensemble complet prêt à l'emploi.[^g28-normes] L'infrastructure technique dont dépend l'obligation est donc toujours en construction, un an avant la première échéance.

**Ce que cela change pour une organisation.** Un report n'est pas une dispense. Une entreprise qui attend décembre 2027 pour commencer devra inventorier ses systèmes, réunir la documentation de fournisseurs qui l'auront égarée et former des gens, le tout en quelques mois. Une entreprise qui commence aujourd'hui par un inventaire et par la qualité de ses données fait un travail utile quelle que soit la forme finale des normes. Face à une règle dont le détail reste incertain, on avance sur ce qui servira dans tous les cas.

⏱ **Information hautement périssable** — état arrêté au 30 décembre 2026. Ce passage doit être revérifié à chaque édition. Voir Annexe I.

🗣 **Vocabulaire de réunion**

| Ce que vous entendez | Ce que cela signifie probablement | La question à poser |
|---|---|---|
| « C'est certifié » | conforme à un référentiel, à une date | quel référentiel, quel périmètre, quelle date ? |
| « C'est conforme au règlement » | l'entreprise l'affirme | selon quelle norme harmonisée, et existe-t-elle ? |
| « La réglementation nous bloque » | parfois vrai, souvent commode | quelle exigence précise, et qu'est-ce qui la rend impossible à satisfaire ? |
| « On attend le cadre juridique » | attente parfois indéfinie | qui le produit, à quel horizon, et que fait-on d'ici là ? |
| « L'assureur ne veut pas » | signal fort et rarement mentionné | que demande-t-il pour accepter, et est-ce atteignable ? |

🧪 **Lab 13 — L'obstacle institutionnel**

**Objectif.** Traiter le cadre institutionnel comme une condition de diffusion analysable, et non comme un aléa.
**Durée.** 75 minutes. **Difficulté.** 3/3. **Prérequis.** Chapitres 23, 26, 28.
**Contexte.** Une technologie prête techniquement vous est présentée, avec son marché visé, dans un secteur régulé.
**Travail demandé.** (a) Identifier le référentiel applicable, ou établir qu'il n'en existe pas. (b) Établir la chaîne de responsabilité en cas de dommage : fabricant, exploitant, utilisateur — et dire où elle est incertaine. (c) Répondre aux cinq questions de l'assureur de 28.3 et conclure sur l'assurabilité. (d) Identifier un instrument public qui débloquerait la situation, et un effet indésirable de cet instrument. (e) Estimer un horizon de déploiement fondé sur la condition institutionnelle seule, et le comparer à l'horizon technique annoncé.
**Livrable.** Deux pages.
**Éléments attendus.** En (c), l'absence d'historique de sinistres est la réponse attendue et elle est structurelle, pas conjoncturelle. En (e), l'écart entre les deux horizons est généralement de plusieurs années : c'est le résultat que l'exercice doit produire. Une copie qui conclut que « la réglementation suivra » sans mécanisme identifié n'a pas fait l'exercice — c'est une analyse non réfutable au sens du chapitre 1.

🎓 **À ce stade, vous savez…**

* dire ce qu'une certification établit et ce qu'elle n'établit pas ;
* identifier une incertitude de responsabilité et son effet contractuel concret ;
* évaluer l'assurabilité d'une technologie et l'utiliser comme indicateur avancé ;
* distinguer les instruments par lesquels la puissance publique crée une demande, et les vérifications que l'analyse doit faire ;
* expliquer les quatre difficultés de certification d'un système apprenant ;
* lire un calendrier réglementaire avec la même méthode qu'un calendrier industriel.

**Ce que vous ne savez pas encore :** ce qui se passe quand un accident survient. C'est l'objet du chapitre 29.

[^g28-assurance]: Insurance Journal, [les nouvelles exclusions liées à l'IA et les litiges à venir](https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm), décembre 2026.
[^g28-onu]: Nations unies, [de nouvelles règles mondiales pour les véhicules sans conducteur](https://www.ungeneva.org/en/news-media/news/2026/06/119992/new-global-rules-clear-road-driverless-vehicles), juin 2026.
[^g28-omi]: Organisation maritime internationale, [l'adoption du code sur les navires autonomes](https://www.imo.org/en/mediacentre/pressbriefings/pages/imo-adopts-mass-code.aspx), 2026.
[^g28-transparence]: Goodwin, [les obligations de transparence du règlement européen sont en vigueur](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force), août 2026.
[^g28-normes]: Commission européenne, [la normalisation liée au règlement sur l'IA](https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation), page consultée en décembre 2026.

---
