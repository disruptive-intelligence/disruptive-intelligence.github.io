---
title: Chapitre 16 — Systèmes sans équipage
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Périmètre de ce chapitre.** Il traite les plateformes sans équipage sous l'angle **technologique, industriel, économique et de gouvernance**. Il ne fournit aucun paramètre d'emploi, aucune méthode de mise en œuvre offensive, aucune technique de perturbation ou de contre-mesure — y compris lorsque ces informations sont publiquement accessibles. Cette règle s'applique phrase par phrase.
>
> **Ce que le chapitre ajoute.** Les chapitres 14 et 15 traitaient de machines opérant dans des espaces bornés. Celui-ci traite de machines qui opèrent **loin de leur opérateur**, ce qui introduit une contrainte nouvelle : la liaison.
>
> **Cinq entrées.**

---

## ◆◆◆ Drones aériens

**Niveau** — plateforme · **Couche** — agir, percevoir, relier

**En une phrase.** Des aéronefs sans équipage à bord, allant de quelques centaines de grammes à plusieurs tonnes, dont le point commun est d'être pilotés à distance ou de suivre un plan de vol automatique.

**Pourquoi on en parle.** Parce que **le mot désigne une vingtaine d'objets sans commune mesure** — et parce que dans la plupart des applications civiles, le verrou n'est pas technique.

**Comment ça fonctionne — et pourquoi les classes comptent.** La masse et le mode de sustentation déterminent presque tout : l'autonomie, la charge utile, le domaine de vol, et surtout le régime réglementaire applicable.

Un **multirotor** décolle verticalement, tient en vol stationnaire, et paie cette capacité par une autonomie qui se compte en dizaines de minutes — la sustentation consomme en permanence. Une **voilure fixe** est bien plus efficace en croisière, avec des autonomies d'un ordre de grandeur supérieures, mais exige une zone de décollage et ne peut pas stationner. Les architectures **hybrides** combinent les deux au prix d'une masse et d'une complexité accrues.

**La contrainte de la couche s'applique intégralement** : la boucle masse-énergie est ici la plus sévère de tout l'atlas, puisque toute masse ajoutée doit être sustentée en permanence.

**Où vous rencontrerez le terme.** Au civil, vous rencontrerez des drones dans l'inspection de ponts, de lignes électriques et d'éoliennes, la topographie, l'agriculture, le cinéma, les secours et quelques services de livraison. La défense est devenue le premier moteur industriel du secteur.

**Ce que ça permet.** Le drone offre un point de vue aérien pour une fraction du prix d'un hélicoptère. Il permet d'inspecter sans échafaudage ni arrêt d'exploitation et de couvrir rapidement une zone étendue, par exemple pour chercher une personne disparue.

**Ce qui bloque — et c'est le point principal.** Dans la majorité des applications civiles à valeur, **le verrou dominant est le cadre d'autorisation du vol hors vue directe de l'opérateur**. Tant qu'un opérateur doit garder la machine en vue, l'économie reste celle d'un travail humain déplacé ; l'automatisation ne devient intéressante qu'au-delà.

S'y ajoutent **l'assurabilité**, qui suit la maturité du cadre plus que celle de la technique ; **l'autonomie énergétique**, qui borne les missions ; **la détection et l'évitement** d'autres aéronefs, condition technique de l'autorisation ; et **l'intégration à l'espace aérien**, qui est un problème de coordination et non de plateforme.

**Ce que cela implique.** C'est un cas d'école du volume 1 : une technologie mûre, peu coûteuse, dont la diffusion est bornée par une condition institutionnelle. **La grandeur à surveiller n'est pas la performance des machines mais le nombre d'autorisations de vol hors vue délivrées** et les conditions qui les accompagnent.

**Sûreté et sécurité.** Un drone est un objet volant, et sa chute a des conséquences. Sa liaison de commande est une dépendance critique, et sa navigation repose souvent sur un signal satellitaire dont le chapitre 6 a montré la fragilité. Il est aussi une caméra connectée : l'origine du matériel et la destination des images font partie de l'analyse. Ces points sont traités ici au niveau du principe.

**La règle européenne en trois lignes.** L'Union européenne classe les vols selon le risque et non selon l'usage. La catégorie **ouverte** couvre les vols simples, à vue, sans autorisation préalable. La catégorie **spécifique** demande une étude de risque et, le plus souvent, une autorisation. La catégorie **certifiée** rejoint les exigences de l'aviation habitée. L'essentiel de la valeur économique se trouve dans la deuxième, et c'est là que se joue la vitesse du marché.[^f16-easa]

**Pourquoi la vue directe change tout.** Un technicien inspecte dix kilomètres de ligne électrique. S'il doit garder l'appareil en vue, il se déplace tous les cinq cents mètres et passe sa journée sur la route. S'il peut voler hors vue depuis un poste fixe, il inspecte plusieurs centaines de kilomètres. L'appareil est le même. La règle a multiplié sa valeur.

**À ne pas confondre avec.** **Un aéronef autonome**, qui décide ; la plupart des drones exécutent un plan de vol et ne décident de rien. **Un modèle réduit**, dont le régime réglementaire et l'usage diffèrent.

**Termes voisins.** *UAV*, *UAS* — ce dernier désignant le système complet, plateforme, station sol et liaison, ce qui est plus juste.

**Où en est-on à la fin de 2026.** Les deux grandes juridictions avancent sans avoir terminé. Aux États-Unis, la règle générale sur le vol hors vue a franchi l'examen de la Maison-Blanche le 22 décembre 2026 ; elle n'était pas encore publiée à la date de cette fiche et n'autorise donc rien de nouveau.[^f16-faa] En Europe, la méthode d'étude de risque a été modernisée, et l'agence compétente travaille à alléger les cas les plus courants.[^f16-easa2]

L'origine des appareils est devenue un critère d'achat. L'armée allemande a annoncé en novembre qu'elle cesserait d'utiliser des drones chinois, par crainte de fuites de données.[^f16-bundeswehr] Les composants suivent la même logique : la fibre optique, utilisée par certains drones pour échapper au brouillage, manque parce que les centres de données en absorbent une grande partie.[^f16-fibre] Deux secteurs sans rapport apparent se disputent la même bobine, ce qui est l'une des leçons constantes de cet atlas.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Règle américaine sur le vol hors vue finalisée mais non publiée ; simplification européenne en cours ; l'origine des composants devient un critère d'achat.
>
> 🔄 **À revoir si** une juridiction majeure ouvre le vol hors vue à un régime déclaratif plutôt qu'à autorisation individuelle.

**Renvois** — Couche : agir · Courant : drone economy (ch. 33) · Convergence : autonomie mobile (39).

---

## ◆ Systèmes terrestres sans équipage

**Niveau** — plateforme · **Couche** — agir

**En une phrase.** Des véhicules terrestres opérant sans conducteur à bord, hors du réseau routier ouvert.

**Où vous rencontrerez le terme.** Vous rencontrerez ces véhicules dans les mines et les carrières, l'agriculture, la logistique des grands sites, l'inspection de zones dangereuses et la défense.

**Ce que ça permet.** On retire les conducteurs des zones exposées, on fait rouler des engins jour et nuit sur des trajets répétitifs et l'on transporte des charges là où un camion ordinaire ne passe pas.

**Ce qui bloque.** **La mobilité en terrain non préparé** reste difficile et coûteuse en énergie. Et le domaine souffre d'une comparaison défavorable : là où l'environnement est structuré, un robot mobile d'entrepôt suffit ; là où il ne l'est pas, la difficulté croît fortement. **La zone où ces plateformes sont économiquement pertinentes est donc étroite** — sites industriels étendus, agriculture, environnements dangereux.

**Ce que cela implique.** Le déploiement le plus avancé se situe dans les mines à ciel ouvert : environnement clos, trajets répétitifs, conducteurs coûteux et exposés. C'est la configuration qui réunit toutes les conditions favorables.

**Pourquoi la mine a dix ans d'avance.** Le terrain est privé, les piétons en sont absents, les trajets se répètent, la carte appartient à l'exploitant et une heure de conducteur y coûte très cher. Retirez une seule de ces conditions, et l'équation se complique. Ajoutez-les une à une à votre propre projet pour estimer la distance qui vous en sépare.

**À ne pas confondre avec.** **Les véhicules autonomes routiers** (ch. 17), dont la contrainte principale est la cohabitation avec des humains non prévenus.

**Où en est-on à la fin de 2026.** La logistique militaire tire désormais le domaine. Aux États-Unis, un premier contrat de production de 606 millions de dollars prévoit d'équiper des camions de convoi d'un kit de conduite autonome.[^f16-convoi] Le choix est instructif : on n'achète pas un véhicule neuf, on transforme l'existant. En Europe, des essais de robots terrestres armés sont annoncés, avec un degré réel d'autonomie dans la décision de tir qui n'est pas précisé par les sources.[^f16-arx]

> ⏱ **État au 30/12/2026** — 🏭 déployé en site clos, 🔬 émergent ailleurs. Les kits qui rendent autonomes des camions existants entrent en production pour la logistique militaire.
>
> 🔄 **À revoir si** une plateforme terrestre autonome atteint un coût d'exploitation compétitif en terrain agricole ouvert.

**Renvois** — Couche : agir.

---

## ◆◆ Systèmes maritimes et sous-marins

**Niveau** — plateforme · **Couche** — agir, relier

**En une phrase.** Des navires et engins submersibles opérant sans équipage, en surface ou en immersion.

**Pourquoi on en parle.** Parce que le milieu impose une contrainte que ne connaît aucune autre plateforme : **sous l'eau, les ondes électromagnétiques ne se propagent pratiquement pas**.

**Comment ça fonctionne.** En surface, un navire sans équipage relève d'une problématique proche de celle des autres plateformes : navigation, perception, liaison satellitaire, avec des temps de réaction longs et un environnement peu encombré — ce qui rend la tâche plus facile que sur route.

**En immersion, tout change.** Pas de positionnement satellitaire, pas de liaison radio, pas de retour vidéo à distance. La navigation repose sur l'inertiel recalé par des méthodes acoustiques ou par appariement de terrain, et la communication passe par l'acoustique, dont le chapitre 7 a rappelé qu'elle est lente et à très faible débit. **Un engin submersible est donc autonome par nécessité**, non par choix.

**Ce que ça permet.** On inspecte des ouvrages immergés sans plongeur, on cartographie les fonds, on surveille des câbles et des pipelines et l'on effectue de longs transits sans équipage à nourrir, à relever ni à exposer.

**Ce qui bloque.** **L'énergie**, avec des missions bornées par la batterie et une recharge difficile. **La récupération** : une plateforme perdue est perdue, ce qui impose une fiabilité élevée. **La communication**, qui interdit toute supervision continue et impose de faire confiance à la machine pendant toute la mission. Et **le cadre juridique** de la navigation sans équipage, encore en construction.

**Ce que cela implique.** C'est le domaine où **l'autonomie n'est pas une ambition mais une contrainte** — et c'est ce qui en fait un observatoire utile : les questions de mode dégradé, de décision hors supervision et de comportement en cas de perte de contact y sont traitées depuis longtemps.

**Faire confiance pendant trois semaines.** Un engin immergé qui part pour vingt jours ne peut ni appeler, ni être rappelé. Ses concepteurs doivent donc écrire à l'avance ce qu'il fera s'il perd sa position, s'il s'accroche dans un filet ou si sa batterie faiblit plus vite que prévu. Le plus souvent, la bonne réponse est modeste : remonter, signaler, attendre. Toute équipe qui conçoit un système autonome gagnerait à faire cet exercice.

**Un chiffre pour sentir la difficulté.** Une liaison acoustique transmet au mieux quelques dizaines de kilobits par seconde, souvent beaucoup moins. Une seule photo y prend plusieurs minutes. Aucune supervision vidéo n'est donc possible, et l'autonomie n'est pas un choix de conception.

**À ne pas confondre avec.** Les engins **filoguidés**, reliés à un navire par un câble qui fournit énergie et liaison — ils ne sont pas autonomes et couvrent la majorité des interventions actuelles.

**Où en est-on à la fin de 2026.** La condition de révision de cette fiche est en partie remplie. L'Organisation maritime internationale a adopté en mai 2026 le premier code de sécurité des navires de surface autonomes. Il est entré en application le 1er juillet, sans être obligatoire. Une version contraignante est visée pour 2030, avec une entrée en vigueur prévue en 2032.[^f16-imo] Entre-temps, les États doivent tester le texte et partager leur expérience.

Les marines militaires vont plus vite. Un grand drone de surface a rejoint pour la première fois un groupe aéronaval américain en octobre,[^f16-seahawk] et 30 navires de taille moyenne ont été commandés pour environ 40 millions de dollars pièce.[^f16-musv] La France a lancé la réalisation d'un démonstrateur de drone sous-marin de combat.[^f16-ucuv]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour l'inspection et l'hydrographie, en accélération en défense. Premier code international non obligatoire en application depuis juillet 2026, version contraignante visée pour 2032.
>
> 🔄 **À revoir si** un cadre juridique international pour la navigation commerciale sans équipage entre en vigueur.

**Renvois** — Couche : agir · Voir aussi : acoustique sous-marine (ch. 7), navigation sans référence satellitaire (ch. 6).

---

## ◆◆◆ Essaims et coordination distribuée

**Niveau** — système et doctrine · **Couche** — agir, décider, relier

**En une phrase.** Faire opérer ensemble un grand nombre de plateformes dont le comportement collectif émerge de règles locales, sans coordination centrale.

**Pourquoi on en parle.** Parce que le terme est employé pour désigner tout regroupement nombreux — alors que **ce qui définit un essaim est l'absence de centre**, avec les propriétés et les difficultés que cela implique.

**Où vous rencontrerez le terme.** Vous rencontrerez le mot dans les spectacles lumineux, qui n'en sont pas puisque chaque appareil suit une trajectoire calculée au sol, dans la mesure environnementale, dans la recherche et dans les annonces de défense.

**Comment ça fonctionne.** Chaque unité observe son voisinage immédiat, applique des règles simples — maintenir une distance, suivre une direction moyenne, éviter une collision — et n'a de connaissance ni du plan d'ensemble, ni de l'état global. Le comportement collectif n'est programmé nulle part : il résulte des interactions locales.

**Ce que cela donne.** Une **robustesse remarquable** : la perte d'unités ne détruit pas le collectif, puisqu'aucune n'est indispensable. Une **scalabilité** : ajouter des unités ne complexifie pas la coordination, chacune ne dialoguant qu'avec ses voisines. Et une **absence de point unique de défaillance**.

**Ce que cela coûte, et c'est le point mal compris.** **La prévisibilité.** Un comportement émergent n'est pas spécifié : on peut le constater, difficilement le garantir. Vérifier qu'un collectif ne produira jamais un comportement indésirable est un problème ouvert, et c'est ce qui bloque l'emploi dans des contextes à conséquence.

S'y ajoute **la communication**, qui est le vrai verrou technique : une coordination locale suppose des échanges, donc de la bande passante, de l'énergie et une tolérance à la latence. Le cadrage biologique masque ce coût en suggérant que la coordination est gratuite — elle ne l'est pas.

**Ce que ça permet.** On couvre une grande surface avec des machines modestes, on poursuit une mission malgré des pertes et l'on adapte la formation sans revenir à un centre de décision.

**Ce qui bloque.** Quatre verrous se cumulent. La **vérification** du comportement collectif reste un problème ouvert. La **communication** devient fragile dès que l'environnement est encombré ou brouillé. Le **coût unitaire** pèse lourd, puisque l'approche repose sur le nombre. La **gouvernance**, enfin, est délicate : un système sans centre est difficile à interrompre proprement.

**Ce que cela implique.** L'essaim est un compromis explicite : **on échange de la prévisibilité contre de la robustesse**. Ce compromis convient à des missions tolérantes à l'incertitude du résultat — couverture, recherche, mesure distribuée — et convient mal là où le comportement doit être garanti.

**Traitement dual.** Les applications de défense de la coordination distribuée sont réelles et documentées. Ce volume les traite au niveau industriel, économique, doctrinal et de gouvernance — notamment la question de l'économie de l'attrition, abordée au chapitre 44 — et ne fournit aucun élément d'emploi.

**Trois règles suffisent, et c'est bien le problème.** Dès 1987, un programme reproduisait le vol d'un groupe d'oiseaux avec trois consignes : ne pas heurter ses voisins, aller à la même vitesse qu'eux, rester près d'eux.[^f16-boids] La beauté du résultat fait oublier la contrepartie. Changez légèrement une distance, et le groupe se fige, se scinde ou tourne en rond. Personne n'a écrit ce comportement, donc personne ne peut le relire dans le programme.

**Un test pour démasquer un faux essaim.** Coupez la station au sol. Si le groupe continue sa mission, c'est un essaim. S'il s'arrête ou rentre, c'est une flotte pilotée de façon centralisée, ce qui est souvent un meilleur choix, plus sûr et plus facile à autoriser.

**À ne pas confondre avec.** **Une flotte coordonnée depuis un centre**, qui est le cas le plus fréquent et n'est pas un essaim. **Les systèmes multi-agents** logiciels (ch. 12), dont l'architecture est généralement dirigée.

**Où en est-on à la fin de 2026.** Les organisations suivent la technique. Les États-Unis ont annoncé un commandement consacré à la guerre autonome, qui doit être opérationnel en octobre 2027.[^f16-command] La régulation, elle, n'avance pas : à Genève, en novembre 2026, la Russie, les États-Unis et Israël se sont opposés à l'ouverture de négociations sur un traité encadrant les armes létales autonomes.[^f16-geneve] La vérification du comportement collectif devient donc plus nécessaire au moment même où aucune règle commune ne l'exige.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Investissements militaires en forte hausse, applications civiles limitées ; pas de méthode de vérification établie ni de négociation internationale ouverte.
>
> 🔄 **À revoir si** une méthode de vérification permet de garantir des propriétés de sûreté sur un collectif à comportement émergent.

**Renvois** — Couche : agir, décider, relier · Courant : swarm intelligence (ch. 33) · Voir aussi : perception distribuée (ch. 7).

---

## ◆◆ Autonomie supervisée

**Niveau** — doctrine · **Couche** — décider

**En une phrase.** Une machine décide et agit ; un humain surveille et peut intervenir.

**Pourquoi on en parle.** Parce que **c'est le régime réel de la quasi-totalité des systèmes déployés**, et parce que son économie dépend d'un paramètre rarement publié.

**Où vous rencontrerez le terme.** Vous rencontrerez ce régime partout : robotaxis, drones d'inspection, centres de supervision, agents logiciels, salles de contrôle industrielles.

**Comment ça fonctionne — trois configurations à distinguer.**

**Humain dans la boucle** : la machine propose, l'humain valide avant exécution. Sûr, mais le débit est borné par l'humain.

**Humain sur la boucle** : la machine agit, l'humain observe et peut interrompre. C'est le régime le plus courant, et le plus délicat.

**Humain en réserve** : la machine agit seule et sollicite l'humain uniquement en cas de blocage. C'est le régime qui permet à un opérateur de superviser plusieurs machines — et donc le seul qui produise un gain économique net.

**Ce que ça permet.** Il autorise un déploiement avant que l'autonomie soit parfaite, garde une personne responsable dans la chaîne et permet, quand la machine est assez fiable, de répartir cette personne sur plusieurs systèmes.

**Ce qui bloque — et c'est un problème humain, pas technique.** **La vigilance.** Un opérateur qui surveille un système fiable pendant des heures n'est pas dans un état permettant de reprendre le contrôle en quelques secondes. Plus le système est fiable, moins l'humain est prêt — **la fiabilité dégrade la supervision qu'elle rend nécessaire**.

**Ce paradoxe n'est pas une intuition : il est établi dans la littérature des facteurs humains depuis les années 1980**, sous le nom d'*ironies de l'automatisation* — l'article fondateur de Lisanne Bainbridge, publié en 1983 dans *Automatica*, reste l'une des références les plus citées du domaine. Il décrit trois effets que quarante ans de travaux ont confirmés plutôt qu'infirmés : **la vigilance décroît** lors d'une surveillance prolongée d'un système qui ne défaille pas ; **les compétences s'atrophient** faute d'être exercées, précisément celles qu'exige la reprise ; et **la confiance excessive** conduit à suivre le système quand il se trompe et à ne pas voir qu'il a échoué — un mécanisme attentionnel que l'expérience et la formation ne suppriment pas.

**Ce que la littérature ne dit pas**, et qu'il faut se garder de lui faire dire : elle n'a pas produit de loi quantitative transposable. **Les durées au-delà desquelles la vigilance se dégrade dépendent de la tâche, du taux d'événements et de l'organisation** ; elles se mesurent sur un déploiement, elles ne se lisent pas dans un tableau. La conséquence pratique est en revanche stable : **on conçoit contre ce paradoxe** — par la rotation, la charge de travail maintenue, la conception des alertes — plutôt qu'on ne le résout par un supplément de fiabilité.

S'y ajoute **le délai de reprise** : entre l'alerte et l'action correcte, il faut comprendre la situation, ce qui prend du temps même pour un opérateur attentif.

**Ce que cela implique.** **Le ratio d'opérateurs par machine est la grandeur économique décisive** de tout déploiement autonome. Un ratio de un pour un ne réduit pas le coût du travail : il le déplace, éventuellement vers un lieu moins cher, ce qui est une décision différente de l'automatisation.

**Concevoir une bonne reprise en main.** Quatre pratiques font la différence. La machine alerte tôt, pendant qu'il reste du temps, et pas au moment de l'échec. Elle dit ce qu'elle voit et ce qu'elle ne comprend pas, au lieu d'afficher un simple voyant rouge. Elle se met dans un état sûr si personne ne répond. Enfin, l'opérateur reprend régulièrement la main pour s'entraîner, même quand tout va bien.

**Un calcul de vraisemblance.** Vingt véhicules demandent chacun de l'aide une fois par heure, pour trois minutes. Cela fait soixante minutes d'assistance par heure, soit exactement une personne occupée sans une seconde de répit, et deux demandes simultanées de temps en temps. Le ratio affiché de un pour vingt n'est tenable que si les demandes sont beaucoup plus rares. Exigez toujours la fréquence des demandes avec le ratio.

**À ne pas confondre avec.** **La téléopération** (ch. 15), où l'humain décide. Ici, la machine décide.

**Où en est-on à la fin de 2026.** Le même problème est apparu dans les bureaux. Les agents logiciels travaillent désormais des heures sans intervention, et les personnes chargées de les relire se retrouvent dans la position décrite par Bainbridge : trop de résultats plausibles, trop peu d'erreurs visibles. L'audit mené chez OpenAI, qui a trouvé une part notable d'activité non surveillée, montre que la difficulté touche aussi les organisations les mieux équipées.[^f16-audit]

> ⏱ **État au 30/12/2026** — 🏭 déployé, régime dominant de tous les systèmes autonomes, matériels et désormais logiciels. Les ratios de supervision restent rarement publiés.
>
> 🔄 **À revoir si** des exploitants publient couramment leur ratio de supervision, ce qui rendrait comparables les économies annoncées.

**Renvois** — Couche : décider · Convergence : autonomie mobile (39) · Voir aussi : automatisation, agentivité, autonomie (ch. 12).

[^f16-easa]: EASA, [règles applicables aux aéronefs sans équipage, règlement (UE) 2019/947](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-unmanned-aircraft-systems).
[^f16-faa]: AVweb, [la règle Part 108 franchit l'examen de la Maison-Blanche](https://avweb.com/aviation-news/part-108-clears-white-house-review/), décembre 2026.
[^f16-easa2]: EASA, [décision 2026/010/R](https://www.easa.europa.eu/en/document-library/agency-decisions/ed-decision-2026010r) et [consultation NPA 2026-101](https://www.easa.europa.eu/en/document-library/notices-of-proposed-amendment/focused-consultations/npa-2026-101).
[^f16-bundeswehr]: Spécial Défense, [l'armée allemande et les drones chinois](https://specialdefense.over-blog.com/2026/11/berlin-craint-qu-ils-soient-utilises-pour-transmettre-des-informations-sensibles-a-pekin-l-armee-allemande-bannit-l-utilisation-des-drones-chinois.html), novembre 2026.
[^f16-fibre]: Ars Technica, [la fibre optique disputée par les centres de données](https://arstechnica.com/gadgets/2026/11/ukraines-fiber-optic-drones-get-squeezed-by-ai-data-center-demand/), novembre 2026.
[^f16-convoi]: Breaking Defense, [le contrat de Carnegie Robotics](https://breakingdefense.com/2026/12/army-awards-carnegie-robotics-606m-to-develop-autonomous-logistics-vehicles/), décembre 2026.
[^f16-arx]: Spécial Défense, [les essais d'ARX Robotics et de Roboneers](https://specialdefense.over-blog.com/2026/10/guerre-en-ukraine-l-allemagne-fournit-un-robot-de-combat-autonome-pret-a-tirer.html), octobre 2026.
[^f16-imo]: Organisation maritime internationale, [adoption du code MASS](https://www.imo.org/en/mediacentre/pressbriefings/pages/imo-adopts-mass-code.aspx), mai 2026 ; gCaptain, [la version obligatoire visée pour 2032](https://gcaptain.com/imo-sets-course-for-mandatory-autonomous-shipping-rules-by-2032/).
[^f16-seahawk]: Zone Militaire, [un drone de surface dans un groupe aéronaval](https://www.opex360.com/2026/10/19/pour-la-premiere-fois-un-drone-de-surface-va-integrer-un-groupe-aeronaval-de-lus-navy/), octobre 2026.
[^f16-musv]: Breaking Defense, [trente drones de surface pour l'US Navy](https://breakingdefense.com/2026/09/navy-to-purchase-30-musvs-following-at-sea-testing/), septembre 2026.
[^f16-ucuv]: Zone Militaire, [le démonstrateur UCUV](https://www.opex360.com/2026/11/04/le-ministere-des-armees-lance-la-realisation-dun-demonstrateur-du-drone-sous-marin-de-combat-ucuv/), novembre 2026.
[^f16-boids]: C. Reynolds, [Flocks, Herds, and Schools](https://doi.org/10.1145/37401.37406), SIGGRAPH, 1987.
[^f16-command]: Defense One, [l'Autonomous Warfare Command](https://www.defenseone.com/policy/2026/09/hegseth-plans-autonomous-warfare-command/416358/), septembre 2026.
[^f16-geneve]: Le Monde, [l'échec des discussions de Genève](https://www.lemonde.fr/international/article/2026/11/21/a-geneve-la-communaute-internationale-echoue-a-interdire-les-robots-tueurs_6814012_3210.html), novembre 2026.
[^f16-audit]: The Decoder, [audit sur place de la surveillance des agents chez OpenAI](https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/), octobre 2026.

---
