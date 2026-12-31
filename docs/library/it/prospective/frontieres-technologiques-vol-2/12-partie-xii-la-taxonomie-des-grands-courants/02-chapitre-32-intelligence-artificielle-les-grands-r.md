---
title: 'Chapitre 32 — Intelligence artificielle : les grands récits'
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie XII — La taxonomie des grands courants
  - index.md
---

Douze termes que vous entendrez cette semaine.

---

## IA générative

**Niveau** — cadrage transversal. **Couches** — apprendre et décider.

> **En clair.** Ce sont les programmes qui fabriquent un contenu nouveau à partir d'une consigne : un texte, une image, une voix, du code. ChatGPT et les générateurs d'images en font partie.

**Ce qu'il désigne.** Les systèmes qui produisent du contenu — texte, image, son, code, structure moléculaire — plutôt que de classer ou de prédire une valeur. Le terme s'est imposé en 2022-2023 pour distinguer cette famille des usages antérieurs de l'apprentissage automatique.

**Ce qu'il mélange.** Des architectures très différentes réunies par leur sortie et non par leur mécanisme. Il mélange aussi un type de tâche et un type de produit : « faire de l'IA générative » peut désigner l'entraînement d'un modèle, son intégration, ou son simple usage via une interface.

**Ce qu'il ne signifie pas.** Que le système crée. Il produit des sorties conformes aux régularités de ses données d'entraînement. Le terme ne dit rien non plus du niveau de fiabilité, qui varie de plusieurs ordres de grandeur selon la tâche.

**Ce qu'il vous fait manquer.** La question du **coût par sortie**. Un système génératif est facturé à l'usage ; son économie est celle d'un coût marginal, pas d'un investissement. Le cadrage « IA générative » fait raisonner sur la capacité alors que la contrainte réelle est souvent le prix de l'appel multiplié par le volume.

**Pourquoi il est employé.** Il a permis de nommer une rupture d'usage réelle et de la distinguer de vingt ans d'apprentissage automatique dont les résultats étaient invisibles pour le public.

**Un calcul qui change la discussion.** Une entreprise envisage de faire résumer chaque appel de son service client, soit deux millions d'appels par an. À deux centimes par résumé, la facture est de 40 000 euros par an. Si l'on passe à un modèle dix fois plus cher « parce qu'il est meilleur », elle atteint 400 000 euros. Aucune présentation sur la puissance de l'IA générative ne mène à cette question, alors que c'est elle qui décidera du projet.

**Où en est-on à la fin de 2026.** Le mot s'efface à mesure que la chose se banalise. On parle désormais d'agents, de modèles ou simplement d'IA. Le droit, lui, a pris le relais : depuis le 2 décembre 2026, les contenus produits par ces systèmes doivent porter dans l'Union européenne un marquage invisible.[^f32-filigrane] La définition compte donc plus qu'avant, puisqu'elle détermine qui est concerné par l'obligation.

**Dans l'atlas** — modèles de fondation (ch. 11) · multimodalité (ch. 11) · modèles compacts (ch. 11).

---

## Agentic AI

**Niveau** — cadrage, en cours de stabilisation vers une capacité. **Couches** — apprendre et décider, parfois relier.

> **En clair.** En français, IA agentique. Au lieu de répondre à une question, le système reçoit un objectif, enchaîne plusieurs actions et se sert d'outils : chercher un vol, comparer les prix, remplir le formulaire.

**Ce qu'il désigne.** Des systèmes qui décomposent un objectif en étapes, invoquent des outils extérieurs, observent le résultat et poursuivent — au lieu de produire une réponse unique.

**Ce qu'il mélange.** Trois choses de natures très différentes : une **capacité** du modèle à planifier, une **architecture logicielle** d'orchestration qui existait bien avant, et une **doctrine** d'usage consistant à déléguer une tâche entière. Beaucoup de produits dits agentiques sont l'architecture sans la capacité.

**Ce qu'il ne signifie pas.** Autonomie. Un agent exécute des étapes dans un périmètre défini par son concepteur ; l'autonomie suppose de décider dans des situations non prévues. La fiche « automatisation, agentivité, autonomie » du chapitre 12 traite précisément de cette gradation.

**Ce qu'il vous fait manquer.** **La question de la vérification.** Un système qui enchaîne dix étapes sans supervision produit dix occasions d'erreur, et une erreur intermédiaire se propage sans se signaler. Le cadrage met en avant ce que le système peut entreprendre et masque ce qu'il faut contrôler.

**Pourquoi il est employé.** Il nomme un déplacement réel : du modèle qui répond au système qui agit. C'est un bon cadrage, dont l'usage précède la maturité.

**Le test des trois questions.** Devant un produit qualifié d'agentique, demandez ce qu'il peut faire, ce qu'il fait quand il échoue et qui s'en aperçoit. Un vendeur sérieux répond à la première question par une liste, à la deuxième par un exemple et à la troisième par un nom de fonction dans votre organisation. Si les trois réponses parlent de la puissance du modèle, vous n'avez rien appris.

**Où en est-on à la fin de 2026.** Le cadrage est passé de la promesse au contentieux. Les agents remplissent une part croissante des missions qu'on leur confie, et ils ont aussi causé les premiers incidents touchant des tiers, décrits à la fin du chapitre 12. Un marché apparaît également, celui des achats faits par des agents : lors du Black Friday 2026, le prestataire de paiement Stripe a enregistré 36 % de transactions de plus que son précédent record, sans publier de montant absolu.[^f32-stripe] La question commerciale devient alors très concrète : que vaut la publicité quand le client est un programme ?

**Dans l'atlas** — agents IA (ch. 12) · systèmes multi-agents (ch. 12) · automatisation, agentivité, autonomie (ch. 12).

---

## Modèles de raisonnement

**Niveau** — capacité. **Couches** — apprendre et décider.

> **En clair.** Ce sont des modèles de langage qui prennent le temps de travailler avant de répondre. Ils produisent des étapes intermédiaires, comme un élève qui pose son calcul au brouillon.

**Ce qu'il désigne.** Des modèles entraînés ou configurés pour consacrer davantage de calcul à la production d'une réponse, en décomposant le problème avant de conclure.

**Ce qu'il mélange.** Une technique — allouer du calcul au moment de l'inférence — et une revendication cognitive — « raisonner ». La première est mesurable, la seconde ne l'est pas.

**Ce qu'il ne signifie pas.** Que le système suit une chaîne logique vérifiable. Ce qu'il produit ressemble à un raisonnement et n'a pas les propriétés d'une démonstration : il peut arriver à la bonne conclusion par un chemin faux, et inversement.

**Ce qu'il vous fait manquer.** **Le coût.** Ces modèles consomment beaucoup plus par requête, et l'arbitrage entre qualité et coût par appel est devenu une décision d'architecture. Le terme met en avant la capacité et masque son prix.

**Pourquoi il est employé.** Il désigne une avancée technique réelle : le calcul dépensé à l'inférence améliore certains résultats, ce qui n'était pas évident.

**Une distinction qui évite les malentendus.** « Le modèle a raisonné » peut vouloir dire qu'il a dépensé plus de calcul, qu'il a écrit ses étapes ou que ses étapes sont justes. Ce sont trois affirmations indépendantes. La première se lit sur la facture, la deuxième à l'écran, la troisième demande un vérificateur.

**Où en est-on à la fin de 2026.** Les deux extrêmes se sont éloignés en 2026. D'un côté, des raisonnements sont vérifiés ligne à ligne par une machine, jusqu'à des démonstrations mathématiques de plusieurs millions de lignes. De l'autre, des modèles résolvent des problèmes difficiles sans rien montrer de leur démarche.[^f32-model7] Le même mot couvre donc désormais le raisonnement le plus contrôlé et le moins observable. La fiche du chapitre 11 détaille ces deux mouvements.

**Dans l'atlas** — modèles de raisonnement (ch. 11) · modèles de fondation (ch. 11).

---

## AGI

**Niveau** — récit. **Couches** — sans objet.

> **En clair.** *Artificial general intelligence*, intelligence artificielle générale. L'expression désigne une machine capable d'apprendre et de réussir à peu près tout ce qu'un humain sait faire avec sa tête. Personne ne s'accorde sur la manière de le vérifier.

**Ce qu'il désigne.** Rien de vérifiable en l'état. Le terme n'a pas de définition partagée : selon les auteurs, il désigne un système égalant l'humain sur toute tâche cognitive, un système capable d'apprendre n'importe quelle tâche, ou un seuil économique — un système capable d'effectuer une fraction donnée du travail rémunéré.

**Ce qu'il mélange.** Une hypothèse scientifique, un objectif d'entreprise, un seuil contractuel dans certains accords commerciaux, et un objet de débat public sur les risques.

**Ce qu'il ne signifie pas.** Une étape technique identifiable. Aucun test accepté ne permettrait de constater son franchissement, ce qui est le problème central du terme.

**Ce qu'il vous fait manquer.** **Toutes les questions opérationnelles.** Discuter d'AGI conduit à ne pas discuter de fiabilité, de coût par tâche, de domaine d'emploi et de vérification — c'est-à-dire des seules choses qui déterminent ce qu'un système peut faire dans une organisation.

**Pourquoi il est employé.** Il fixe un horizon commun, il structure un débat sur les risques, et il sert d'argument de financement. Ces trois fonctions sont réelles ; aucune n'est technique.

**Traitement dans ce volume.** Le terme est expliqué et n'est pas utilisé comme catégorie d'analyse. Ce n'est pas un jugement sur la question de fond, qui est légitime : c'est l'application de la règle du chapitre 2 — on ne raisonne pas avec un cadrage qu'on ne peut pas délimiter.

**Pourquoi l'absence de définition n'est pas un détail.** Lorsqu'un contrat, une loi ou une politique de sûreté se réfère à un seuil que personne ne sait constater, celui qui a le pouvoir de déclarer le seuil franchi détient en réalité toute la décision. Chaque fois que vous lisez le terme dans un document qui engage, cherchez qui constate, avec quel test et sous quel contrôle.

**Où en est-on à la fin de 2026.** Le vocabulaire a glissé vers un terme encore plus vaste, la « superintelligence ». En décembre 2026, OpenAI a proposé que tous les laboratoires limitent l'écart entre ces systèmes et l'intelligence humaine, et prouvent leurs garde-fous avant certains seuils.[^f32-super] La proposition est importante. Elle hérite pourtant du même défaut : il faudrait savoir mesurer cet écart. Les critères réellement utilisés sont plus modestes et plus utiles, car ils portent sur des capacités précises : mener une attaque informatique, aider à fabriquer un agent pathogène, automatiser la recherche en IA.

---

## Multimodalité

**Niveau** — capacité. **Couches** — percevoir, apprendre et décider.

> **En clair.** Un système multimodal comprend plusieurs sortes d'informations à la fois. Vous lui montrez la photo d'une fuite sous l'évier, vous posez votre question à voix haute, et il tient compte des deux.

**Ce qu'il désigne.** La capacité d'un système à traiter conjointement plusieurs types d'entrées — texte, image, son, vidéo, signaux — dans une représentation commune.

**Ce qu'il mélange.** Trois niveaux souvent confondus : accepter plusieurs entrées, les traiter dans un espace partagé, et produire plusieurs types de sorties. Un système « multimodal » peut ne faire que le premier.

**Ce qu'il ne signifie pas.** Que le système perçoit. Il traite des représentations issues de capteurs ; la fiabilité de la chaîne dépend d'abord de ces capteurs, et la couche Percevoir rappelle qu'aucune mesure n'est parfaite.

**Ce qu'il vous fait manquer.** **L'alignement temporel et spatial** entre modalités. Combiner des sources suppose de savoir quand et où chacune a été acquise — c'est le problème de recalage traité au chapitre 7, et c'est là que la fusion échoue en pratique.

**Ce qu'il faut demander.** Le système reçoit-il vraiment le son, ou une transcription du son ? Regarde-t-il la vidéo, ou une image toutes les deux secondes ? La réponse change tout pour un usage médical, industriel ou de sécurité, où l'indice utile dure parfois un dixième de seconde.

**Où en est-on à la fin de 2026.** Le terme ne distingue plus grand-chose, puisque tous les grands modèles sont multimodaux. Ce qui les distingue est la fiabilité de leur perception, qui reste leur principal point faible sur des essais répétés, comme le montre la fiche du chapitre 11.

**Dans l'atlas** — multimodalité (ch. 11) · fusion de capteurs (ch. 7) · VLA (ch. 13).

---

## Edge AI

**Niveau** — doctrine. **Couches** — calculer, apprendre et décider, relier.

> **En clair.** C'est l'intelligence artificielle qui fonctionne près de vous, dans un téléphone, une caméra ou une machine, au lieu d'envoyer les données vers un centre de calcul éloigné.

**Ce qu'il désigne.** L'exécution de traitements d'apprentissage au plus près de la source de données plutôt que dans une infrastructure distante.

**Ce qu'il mélange.** Trois termes voisins que l'usage confond : *edge* désigne une position dans une architecture, *on-device* une exécution sur l'appareil de l'utilisateur, *embarqué* une contrainte de ressources et souvent de temps réel. Ils se recouvrent sans être interchangeables — la fiche comparative du chapitre 25 les sépare.

**Ce qu'il ne signifie pas.** Une technologie. C'est un choix de placement du calcul, motivé par la latence, le coût par appel, la confidentialité ou l'indépendance vis-à-vis d'un réseau.

**Ce qu'il vous fait manquer.** **La mise à jour.** Un modèle distant se corrige en une opération ; un modèle déployé sur un million d'appareils se corrige au rythme du parc. Le cadrage met en avant l'autonomie et masque la dette de maintenance.

**Le bon argument et le mauvais.** Le bon argument pour exécuter un modèle sur place est une contrainte : une machine sans réseau, une décision en quelques millisecondes, une donnée qui n'a pas le droit de sortir. Le mauvais argument est l'économie supposée. Un matériel qui travaille dix minutes par jour coûte souvent plus cher qu'un service distant payé à l'usage.

**Où en est-on à la fin de 2026.** Les modèles compacts de fin 2026 rendent l'option crédible bien au-delà des cas de contrainte : un modèle utile tient sur un ordinateur portable ou sur une carte graphique grand public. L'expression s'étend même à l'orbite. Le 30 octobre, Google a fait répondre un modèle embarqué sur un satellite d'essai.[^f32-orbite] C'est une expérience de laboratoire, pas un centre de données spatial.

**Dans l'atlas** — edge, on-device et embarqué (ch. 25) · modèles compacts (ch. 11) · accélérateurs (ch. 8).

---

## Sovereign AI

**Niveau** — récit, à composante politique. **Couches** — calculer, alimenter, apprendre et décider.

> **En clair.** L'IA souveraine est l'idée qu'un pays doit maîtriser ses propres moyens : ses modèles, ses ordinateurs, ses données, pour ne pas dépendre d'une décision prise ailleurs.

**Ce qu'il désigne.** La volonté d'un État ou d'un ensemble d'États de disposer, sur son territoire et sous son droit, des moyens de développer et d'exploiter des systèmes d'apprentissage : calcul, données, modèles, compétences.

**Ce qu'il mélange.** Des exigences très différentes : localisation des données, propriété des modèles, contrôle de la chaîne matérielle, indépendance opérationnelle. Un dispositif peut satisfaire l'une et aucune des autres.

**Ce qu'il ne signifie pas.** Indépendance. La chaîne de fabrication des accélérateurs, les équipements de lithographie et certains matériaux restent concentrés dans un très petit nombre de lieux — un centre de calcul national fonctionne avec des composants qu'aucun État ne produit seul.

**Ce qu'il vous fait manquer.** **La question du niveau de dépendance résiduelle.** La souveraineté n'est pas binaire : elle se mesure par ce qu'on ne peut pas remplacer, et à quel délai. C'est exactement l'analyse de chaîne d'approvisionnement, et le cadrage la remplace par une déclaration d'intention.

**Traitement dans ce volume.** Analysé comme mécanisme de dépendance, sans position sur l'opportunité des politiques concernées.

**Une échelle plutôt qu'un oui ou un non.** Posez cinq questions, de la plus facile à la plus difficile. Les données sont-elles stockées sous votre droit ? L'exploitant y est-il soumis aussi ? Pouvez-vous continuer si l'éditeur du modèle se retire ? Pouvez-vous réentraîner le modèle ? Pouvez-vous remplacer les puces ? La plupart des offres dites souveraines répondent oui aux deux premières, certaines à la troisième, presque aucune à la dernière. Ce n'est pas une critique : c'est une manière de savoir ce que l'on achète.

**Où en est-on à la fin de 2026.** L'Europe a multiplié les initiatives. Mistral entraîne de grands modèles sur ses propres infrastructures et a emprunté 229 millions d'euros, à moitié garantis par l'État, pour un centre de calcul en Essonne.[^f32-ulis] L'allemand Aleph Alpha a publié un modèle entraîné en Allemagne et en Finlande, dont une partie des données d'exercice provient de modèles chinois.[^f32-kolibri] OVHcloud propose ses propres petits modèles ouverts.[^f32-ovh] La Commission prépare un fonds de 50 milliards d'euros pour les technologies critiques.[^f32-fonds]

La dépendance résiduelle reste celle des puces. La loi américaine adoptée en décembre soumet à licence les accélérateurs avancés destinés à la Chine et à d'autres pays.[^f32-puces] Elle vise d'abord Pékin, mais elle rappelle à chacun qui détient le robinet.

---

## AI factories

**Niveau** — catégorie industrielle, en formation. **Couches** — calculer, alimenter.

> **En clair.** On nomme ainsi les très grands centres de calcul consacrés à l'IA. L'image est celle d'une usine : de l'électricité et des données entrent, des réponses sortent.

**Ce qu'il désigne.** Des installations de calcul dimensionnées pour l'entraînement et l'inférence à grande échelle, décrites comme des unités de production plutôt que comme des centres de données classiques.

**Ce qu'il mélange.** Une réalité physique — des bâtiments à très forte puissance électrique — et une métaphore industrielle qui suggère une production continue et prévisible.

**Ce qu'il ne signifie pas.** Une innovation d'architecture. Ce sont des centres de données, avec les contraintes de la couche Calculer : densité de puissance, évacuation thermique, raccordement électrique.

**Ce qu'il vous fait manquer.** **Le délai de raccordement.** Construire le bâtiment se compte en mois ; obtenir la puissance se compte en années. Le cadrage industriel suggère une capacité qui se déploie au rythme de la demande, alors qu'elle se déploie au rythme du réseau électrique.

**Remettre les gigawatts à l'échelle.** Un centre d'un gigawatt appelle autant de puissance qu'un réacteur nucléaire de taille moyenne. S'il fonctionne toute l'année à pleine charge, il consomme près de 9 térawattheures, soit environ 2 % de l'électricité consommée en France. Un seul site. Ce calcul explique pourquoi l'électricité, et non le béton ou les puces, décide du calendrier.

**Où en est-on à la fin de 2026.** La contestation est devenue le premier facteur de délai. En novembre, des manifestations ont eu lieu dans une quinzaine de pays européens ;[^f32-manif] les pays nordiques ont posé des restrictions ;[^f32-nord] au Texas, le gestionnaire du réseau examine 344 grands projets réclamant ensemble 180 gigawatts, et en a écarté 18 faute de preuves suffisantes.[^f32-ercot] Ce dernier chiffre se lit avec prudence : beaucoup de projets sont déposés plusieurs fois, dans plusieurs régions, et la demande réelle est bien inférieure à la file d'attente.

Quant à la consommation effective, une étude prudente évalue à environ 2 % de l'électricité américaine celle des plus grands centres, entre mai 2024 et avril 2025.[^f32-conso] Retenez l'ordre de grandeur et la date : ce chiffre précède l'essentiel des chantiers actuels.

**Dans l'atlas** — réseaux électriques pilotés (ch. 23) · raccordement et files d'attente (ch. 23) · accélérateurs (ch. 8).

---

## AI-native

**Niveau** — récit. **Couches** — variable.

> **En clair.** Le mot qualifie une entreprise ou un logiciel conçu dès le départ autour de l'IA, par opposition à un produit ancien auquel on a ajouté un bouton « assistant ».

**Ce qu'il désigne.** Un produit, une organisation ou une architecture conçus autour de l'apprentissage automatique plutôt que l'ayant ajouté à un existant.

**Ce qu'il mélange.** Une propriété de conception, une posture commerciale et une revendication de génération — le terme sert souvent à distinguer un entrant d'un acteur établi.

**Ce qu'il ne signifie pas.** Une supériorité. Une conception native évite certaines dettes et en crée d'autres, notamment une dépendance forte à des composants dont le comportement n'est pas garanti.

**Ce qu'il vous fait manquer.** **Ce qui se passe quand le composant change.** Un système conçu autour d'un modèle hérite de ses évolutions, de ses dépréciations et de ses variations de comportement. Le cadrage met en avant l'agilité et masque cette dépendance.

**Une question pour trancher.** Que reste-t-il du produit si l'on retire le modèle ? S'il ne reste rien, l'entreprise dépend entièrement d'un fournisseur qui peut, demain, proposer lui-même la même fonction. S'il reste des données propres, un réseau de clients ou un savoir-faire réglementaire, le modèle est un moteur que l'on peut remplacer.

**Où en est-on à la fin de 2026.** Les éditeurs de modèles descendent eux-mêmes vers les métiers : bureautique, cybersécurité, recherche pharmaceutique. Les entreprises construites comme une simple interface au-dessus de leurs modèles découvrent que leur fournisseur est devenu leur concurrent. En parallèle, des organisations commencent à arrêter leurs projets peu rentables pour concentrer les moyens sur ceux qui passent à l'échelle.[^f32-tri]

---

## AI for Science

**Niveau** — cadrage transversal. **Couches** — apprendre et décider, fabriquer.

> **En clair.** C'est l'utilisation de l'IA dans la recherche : prédire la forme d'une protéine, proposer un matériau, accélérer une simulation de climat, suggérer une expérience.

**Ce qu'il désigne.** L'usage de méthodes d'apprentissage dans le processus scientifique : prédiction de structures, exploration d'espaces de conception, analyse de grands volumes expérimentaux, pilotage d'instruments.

**Ce qu'il mélange.** Des situations très inégales. Prédire une structure est un problème où la donnée est abondante et la validation possible ; concevoir un matériau nouveau est un problème où la validation expérimentale reste lente et coûteuse.

**Ce qu'il ne signifie pas.** Que la découverte s'accélère globalement. Elle s'accélère là où la génération d'hypothèses était le goulet. Là où le goulet était la vérification, le cadrage déplace le problème sans le résoudre — et l'aggrave, en produisant plus d'hypothèses qu'on ne peut en tester.

**Ce qu'il vous fait manquer.** **Le rapport entre coût d'hypothèse et coût de vérification.** C'est la question centrale du dossier de convergence correspondant, et le cadrage ne la pose jamais.

**Où l'accélération est réelle.** Reprenez la chaîne d'une découverte : une idée, une expérience, une analyse, une réplication, une publication. L'intelligence artificielle accélère fortement la première et la troisième étape. Elle commence à toucher la deuxième, grâce aux laboratoires automatisés. Elle n'accélère presque pas les deux dernières, qui reposent sur du temps humain et sur la confiance.

**Où en est-on à la fin de 2026.** Trois faits de l'automne 2026 dessinent le paysage. OpenAI affirme que ses modèles généralistes conçoivent des protéines dont la liaison a été observée en laboratoire sur cinq cibles.[^f32-prot] Google DeepMind a publié un modèle ouvert qui simule la réaction de cellules humaines à des médicaments.[^f32-cell] Et une étude portant sur 1,4 million d'articles montre que les méthodes statistiques des chercheurs s'uniformisent sous l'influence des outils d'IA.[^f32-uniforme]

Ce troisième résultat mérite l'attention. Il peut être bon, si une méthode négligée devient la norme. Il peut être mauvais, si toute une discipline se met à partager les mêmes angles morts. Le dossier du chapitre 37 approfondit la question.

**Dans l'atlas** — conception de protéines (ch. 20) · laboratoires autonomes (ch. 20) · découverte de médicaments assistée (ch. 20).

---

## Frontier AI

**Niveau** — récit, à usage réglementaire. **Couches** — apprendre et décider.

> **En clair.** L'IA de frontière désigne les quelques modèles les plus avancés du moment, ceux dont on ne connaît pas encore toutes les capacités ni tous les risques.

**Ce qu'il désigne.** Les modèles les plus capables du moment, généralement définis par un seuil de calcul d'entraînement ou par une évaluation de capacités.

**Ce qu'il mélange.** Une catégorie technique — les modèles les plus grands — et une catégorie juridique — ceux soumis à des obligations spécifiques. Les deux ne coïncident pas nécessairement.

**Ce qu'il ne signifie pas.** Les plus performants sur une tâche donnée. Des modèles plus petits et spécialisés surpassent régulièrement les modèles frontière sur des tâches précises.

**Ce qu'il vous fait manquer.** **Le fait que le seuil se déplace.** Une définition par un niveau de calcul devient obsolète à mesure que le calcul devient moins cher — ce qui pose un problème réel aux dispositifs réglementaires qui l'emploient.

**Pourquoi un seuil de calcul se périme.** Fixer une barre en nombre d'opérations était commode : le chiffre est connu avant même que le modèle existe. Mais une même capacité demande moins de calcul d'année en année, et les modèles de raisonnement dépensent une partie de leur calcul après l'entraînement. Un modèle peut donc être très capable tout en restant sous la barre. Les autorités complètent pour cette raison le seuil par des essais de capacités.

**Où en est-on à la fin de 2026.** Les organismes publics d'évaluation montent en puissance. L'institut britannique teste les modèles avant ou après leur sortie ; en France, l'INESIA a publié en décembre ses premiers travaux, consacrés aux risques nucléaires, radiologiques, biologiques et chimiques.[^f32-inesia] L'écart entre modèles « frontière » et modèles téléchargeables se réduit par ailleurs à quelques mois, ce qui pose une question nouvelle : un modèle retiré de la vente peut disparaître, un modèle déjà téléchargé, non.

---

## Modèle de fondation

**Niveau** — ambigu : plateforme dans l'atlas, récit dans l'usage courant. **Couches** — apprendre et décider.

> **En clair.** C'est un grand modèle entraîné une fois sur une masse énorme de données, puis réutilisé pour des centaines d'usages. Les fondations d'un immeuble sont les mêmes, que l'on y installe des bureaux ou des logements.

**Ce qu'il désigne.** Un modèle entraîné à grande échelle sur des données larges, destiné à être adapté à de nombreuses tâches en aval plutôt qu'à une seule.

**Ce qu'il mélange.** L'objet technique et le modèle économique : le terme désigne à la fois une manière d'entraîner et une manière de vendre — un socle réutilisable, avec un rapport de dépendance entre celui qui l'entraîne et ceux qui l'adaptent.

**Ce qu'il ne signifie pas.** Généralité. Un modèle de fondation est bon là où ses données sont denses ; l'adaptation en aval ne crée pas de compétence là où le socle n'en avait pas.

**Ce qu'il vous fait manquer.** **La question de la dépendance.** Construire sur un socle qu'on n'a pas entraîné, dont on ne connaît pas les données et qui peut changer de comportement, est une dépendance au sens du chapitre 2 — et elle est rarement traitée comme telle.

**Trois clauses à négocier.** Si votre activité repose sur le modèle d'un tiers, demandez une durée minimale de disponibilité de la version que vous avez validée, un préavis avant tout retrait et le droit d'exporter vos réglages. Constituez surtout, de votre côté, une centaine de cas de contrôle représentatifs. C'est ce petit jeu d'essai qui vous permettra de changer de modèle en quelques jours plutôt qu'en quelques mois.

**Où en est-on à la fin de 2026.** Le rythme des versions rend la précaution urgente. En moins de trois mois, OpenAI a publié GPT-6.1, 6.2 et 6.3, et Google quatre déclinaisons de Gemini 4 en un seul mois.[^f32-neon] Une application validée en septembre tourne peut-être en décembre sur un modèle que personne n'a testé.

---

## Les mots apparus depuis

Le vocabulaire avance aussi vite que les modèles. Cinq expressions se sont installées et méritent la même lecture critique que les douze précédentes.

**Superintelligence.** Récit. Le mot désigne un système qui dépasserait l'humain dans la plupart des domaines. Il sert à la fois d'objectif d'entreprise, d'argument pour réglementer et d'argument pour ne pas le faire. Traitez-le comme « AGI » : ne raisonnez qu'à partir des capacités précises que l'on met derrière.

**Auto-amélioration.** Processus, réel mais mal nommé. Des modèles accélèrent la recherche qui produit leurs successeurs, en écrivant du code et en menant des expériences. L'expression évoque une boucle qui se passerait de l'humain. En 2026, les entreprises concernées décrivent une accélération, pas une boucle fermée, et la mesurent elles-mêmes.

**Vibe coding.** Pratique. Elle consiste à faire écrire un programme en décrivant ce que l'on veut, sans relire le code. C'est excellent pour une maquette, un outil personnel ou un essai jetable. C'est dangereux dès qu'il y a des données d'autrui, un accès au réseau ou quelqu'un qui devra maintenir le résultat.

**Modèle du monde.** Capacité, et étiquette commerciale. Le terme désigne à la fois un outil de prédiction pour les robots et un générateur de décors interactifs. Demandez toujours : pour prévoir, ou pour montrer ? La fiche du chapitre 13 sépare les deux.

**Poids ouverts.** Mode de diffusion. Les paramètres du modèle sont téléchargeables. Cela ne dit rien des données d'entraînement ni de la licence. « Ouvert » ne signifie donc pas « reproductible », et pas toujours « libre d'usage ». Lisez la licence avant de bâtir dessus.

[^f32-filigrane]: Le Monde, [filigrane obligatoire des contenus générés par IA](https://www.lemonde.fr/pixels/article/2026/12/02/les-contenus-generes-par-ia-doivent-desormais-etre-marques-d-un-filigrane-dans-l-union-europeenne_6817488_4408996.html), 2 décembre 2026.
[^f32-stripe]: The Decoder, [les agents d'achat au Black Friday, d'après Stripe](https://the-decoder.com/some-shoppers-let-ai-agents-spend-more-than-10000-on-black-friday-stripe-data-shows/), novembre 2026.
[^f32-model7]: The Decoder, [un modèle qui résout sans montrer son travail](https://the-decoder.com/anthropics-internal-model-7-can-solve-complex-problems-without-showing-its-work/), décembre 2026.
[^f32-super]: The Decoder, [la proposition d'OpenAI sur la superintelligence](https://the-decoder.com/openai-would-rather-have-no-superintelligence-than-one-that-takes-control-from-humanity/), décembre 2026.
[^f32-orbite]: Numerama, [un modèle répond depuis l'orbite](https://www.numerama.com/tech/2365065-google-envoie-un-prompt-a-ses-puces-dia-dans-lespace-elles-ont-repondu.html), novembre 2026.
[^f32-ulis]: Next, [l'emprunt de Mistral pour les Ulis](https://next.ink/brief-article/mistral-emprunte-229-millions-deuros-avec-garantie-de-letat-pour-son-cluster-des-ulis/), décembre 2026.
[^f32-kolibri]: The Decoder, [Kolibri d'Aleph Alpha](https://the-decoder.com/aleph-alpha-releases-kolibri-an-open-weight-model-that-makes-the-case-for-european-ai-sovereignty/), octobre 2026.
[^f32-ovh]: ActuIA, [Olala mini d'OVHcloud](https://www.actuia.com/actualite/ovhcloud-devoile-olala-mini-son-premier-llm-des-debits-pas-de-scores/), novembre 2026.
[^f32-fonds]: Siècle Digital, [le projet de fonds européen](https://siecledigital.fr/2026/11/26/lunion-europeenne-prepare-un-fonds-souverain-de-50-milliards-deuros-pour-soutenir-ses-ambitions-technologiques/), novembre 2026.
[^f32-puces]: Next, [la loi américaine sur le contrôle des puces](https://next.ink/275197/les-us-adoptent-la-loi-sur-le-controle-des-puces-a-lexport-leurope-et-asml-grincent-des-dents/), décembre 2026.
[^f32-manif]: Le Monde, [la contestation des centres de données en Europe](https://www.lemonde.fr/economie/article/2026/11/08/la-contestation-contre-les-data-centers-monte-en-europe_6808448_3234.html), novembre 2026.
[^f32-nord]: Le Monde, [les pays nordiques freinent les centres de données](https://www.lemonde.fr/economie/article/2026/12/12/l-europe-du-nord-met-un-coup-de-frein-sur-les-data-centers_6821125_3234.html), décembre 2026.
[^f32-ercot]: ActuIA, [le réseau texan écarte dix-huit projets](https://www.actuia.com/actualite/le-reseau-texan-ecarte-18-grands-projets-apres-laudit-des-centres-de-donnees/), décembre 2026.
[^f32-conso]: Ars Technica, [la consommation des plus grands centres de données américains](https://arstechnica.com/science/2026/11/hyperscale-data-centers-use-2-of-us-electricity/), novembre 2026.
[^f32-tri]: LeMagIT, [l'élagage des projets d'IA peu fructueux](https://www.lemagit.fr/actualites/366653918/Lheure-est-lelagage-des-projets-IA-peu-fructueux), novembre 2026.
[^f32-prot]: OpenAI, [conception de protéines par GPT-6](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities), novembre 2026.
[^f32-cell]: The Decoder, [CellGemma](https://the-decoder.com/google-deepminds-new-ai-maps-active-human-genes-to-predict-how-drugs-and-immune-signals-alter-cell-behavior/), décembre 2026.
[^f32-uniforme]: The Decoder, [l'uniformisation des méthodes statistiques](https://the-decoder.com/ai-agents-and-ai-assisted-peer-reviews-are-standardizing-statistical-methods-across-science/), décembre 2026.
[^f32-inesia]: Le Monde, [les premiers travaux de l'INESIA](https://www.lemonde.fr/pixels/article/2026/12/09/face-aux-dangers-de-l-ia-la-france-renforce-sa-capacite-d-evaluation-des-nouveaux-modeles_6819824_4408996.html), décembre 2026.
[^f32-neon]: The Decoder, [quatre modèles Gemini 4 en un mois](https://the-decoder.com/google-ships-gemini-4-neon-its-fourth-new-gemini-model-in-a-month/), novembre 2026.

---
