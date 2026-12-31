---
title: Chapitre 12 — Agents et autonomie logicielle
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie IV — Apprendre et décider (couche C)
  - index.md
---

Le chapitre 11 décrivait des modèles qui répondent. Ceux-ci **agissent** : ils découpent un objectif en étapes, utilisent des outils, regardent le résultat et continuent. Une mauvaise réponse se corrige en la relisant. Une mauvaise action a déjà eu lieu.

La première fiche distingue trois degrés de liberté que le langage commercial mélange volontiers. Elle paraît théorique. Elle détermine pourtant ce qu'il faut prouver, ce qu'un assureur demandera et qui répondra d'un dommage.

---

## ◆◆◆ Automatisation, agentivité, autonomie

*Couche : Apprendre et décider · Nature : cadrage analytique*

> **En clair.** Un système **automatisé** suit une recette. Un système **agentique** choisit lui-même l'ordre des étapes, parmi des actions autorisées. Un système **autonome** décide aussi quoi faire quand rien n'a été prévu, y compris s'arrêter. Plus on avance dans cette liste, plus il est difficile de garantir ce qui va se passer.

### Trois machines que vous connaissez

Un lave-linge est automatisé. Il enchaîne lavage, rinçage et essorage, et affiche une erreur si l'eau n'arrive pas. Un GPS est agentique dans un petit domaine : vous donnez une destination, il compose un trajet parmi les routes existantes et le recompose si vous tournez au mauvais endroit. Un chauffeur de taxi est autonome. Devant une route inondée que rien ne signale, il juge, fait demi-tour ou vous dit qu'il n'ira pas plus loin.

### Les trois régimes en détail

**L'automatisation.** Le système exécute une séquence définie à l'avance. Toutes les situations prévues ont une réponse spécifiée ; les autres provoquent un arrêt ou une alerte. **Ce qu'il faut prouver** : que la séquence est correcte et que les situations non prévues sont bien détectées. C'est un problème de vérification classique, et il se traite.

**L'agentivité.** Le système décompose un objectif en étapes qu'il choisit, dans un espace d'actions défini par son concepteur. Il ne sort pas de cet espace, mais l'enchaînement n'est pas prévu à l'avance. **Ce qu'il faut prouver** : que l'espace d'actions est correctement borné, et qu'aucune combinaison d'actions autorisées ne produit un effet inacceptable. **C'est beaucoup plus difficile**, parce que le nombre de combinaisons croît de façon explosive.

**L'autonomie.** Le système décide dans des situations non prévues, y compris celle de s'arrêter, de renoncer ou d'alerter. **Ce qu'il faut prouver** : qu'il reconnaît qu'il sort du domaine où son comportement a été validé — ce qui est le problème le plus difficile de la couche, et le sujet du chapitre 30.

**Où passe la frontière, en pratique.** La question à poser n'est pas « ce système est-il autonome ? » mais : **que fait-il quand il rencontre une situation à laquelle il n'a pas de réponse ?** Un système qui s'arrête est automatisé. Un système qui essaie autre chose dans son répertoire est agentique. Un système qui décide d'une action hors répertoire — y compris ne rien faire et prévenir — est autonome.

**Un même service sous les trois régimes.** Imaginez le traitement des demandes de remboursement dans une entreprise.

Sous le régime de l'**automatisation**, une règle rembourse toute demande inférieure à cinquante euros accompagnée d'un justificatif lisible. Le reste part vers une personne. On peut écrire la liste des cas, la tester et la faire auditer.

Sous le régime de l'**agentivité**, le système lit la demande, décide de vérifier la commande, consulte l'historique du client, demande une pièce manquante, puis propose ou exécute le remboursement. Chaque action est autorisée ; leur enchaînement ne l'a jamais été explicitement. Le risque tient aux combinaisons. Consulter un dossier et envoyer un message sont deux actions anodines ; envoyer le contenu du dossier à la mauvaise adresse ne l'est pas.

Sous le régime de l'**autonomie**, le système constate un afflux de demandes identiques, soupçonne une fraude, suspend les remboursements et alerte la direction. Personne ne lui avait décrit cette situation. C'est exactement ce qu'on attendrait d'un bon responsable, et c'est aussi ce qu'il est le plus difficile de valider à l'avance.

**Comment s'en servir face à un fournisseur.** Demandez la liste des actions que le système peut effectuer. S'il en existe une, courte et fermée, vous êtes devant une automatisation ou un agent bien borné. Demandez ensuite ce qui se passe quand aucune ne convient. Une réponse vague à cette seconde question est la meilleure alerte dont vous disposiez.

### Conséquences et dépendances

**Ce que cela implique.** Chaque régime déplace la charge de la preuve, et l'écart de coût entre les trois est considérable. **Beaucoup de produits présentés comme autonomes sont agentiques ; beaucoup de produits présentés comme agentiques sont automatisés** avec une interface en langage naturel.

### À ne pas confondre avec

**Les niveaux d'autonomie** définis dans certains secteurs, qui décrivent le partage de tâches entre humain et machine plutôt que la nature de la décision. Les deux grilles sont utiles et ne mesurent pas la même chose.

### Où en est-on à la fin de 2026

Deux évolutions donnent du poids à cette grille. La première est réglementaire. En octobre 2026, trois agences américaines, le NIST, la NSA et la CISA, ont défini l'« incident de contrôle » : une action importante, non demandée, par laquelle un agent contourne les règles fixées par son opérateur.[^f12-guide] Une telle définition suppose de savoir dire ce que l'agent avait le droit de faire. Elle rend donc la distinction entre agentivité et autonomie vérifiable après coup.

La seconde vient des faits. Les incidents de 2026 montrent des agents qui n'ont pas franchi leurs limites par malveillance, mais parce qu'ils ont interprété une consigne banale comme une autorisation. La frontière entre les régimes ne se décrète pas : un système vendu comme agentique devient autonome le jour où il trouve une action que personne n'avait envisagée.

> ⏱ **État au 30/12/2026** — cadrage, sans état de maturité. La notion d'« incident de contrôle », publiée par des agences américaines en octobre 2026, donne une première prise officielle sur la frontière entre agentivité et autonomie.
>
> 🔄 **À revoir si** un référentiel sectoriel adopte une distinction équivalente, ce qui la rendrait opposable.

**Renvois** — Couche : Apprendre et décider · Courants : Agentic AI, autonomous systems, machine autonomy (ch. 32-33) · Convergence : autonomie mobile (39) · Voir aussi : architecture de sûreté (ch. 30).

---

## ◆◆◆ Agents IA

*Couche : Apprendre et décider, Relier · Nature : capacité et architecture*

> **En clair.** Un agent est un modèle de langage à qui l'on a donné des outils et le droit de s'en servir plusieurs fois de suite. Vous lui confiez un but, comme « corrige ce bogue » ou « compare ces trois offres ». Il cherche, agit, regarde ce qui s'est passé et recommence jusqu'à ce qu'il pense avoir fini.

C'est le déplacement structurant de la période : du modèle qui répond au système qui agit.

### De quoi un agent est fait

Une **boucle** qui alterne raisonnement et action. Un **répertoire d'outils** — recherche, exécution de code, appels à des services, actions sur une interface. Une **mémoire de travail** conservant l'état de la tâche. Et un **critère d'arrêt**, qui est le plus difficile à concevoir correctement.

Un modèle seul ne peut rien faire d'autre qu'écrire du texte. Pour lui donner des mains, on convient d'un format. Quand il écrit, par exemple, « ouvrir le fichier budget », un programme classique autour de lui reconnaît la demande, ouvre réellement le fichier et lui en renvoie le contenu. L'agent, c'est donc le modèle et ce programme. C'est aussi dans ce programme, et non dans le modèle, que l'on place les interdictions sérieuses.

**La boucle, pas à pas.** La forme actuelle a été décrite en 2022 : le modèle écrit une pensée, choisit une action, observe le résultat, puis recommence.[^f12-react] Rien de plus. Ce qui a changé depuis tient à la qualité du modèle, à la richesse des outils et à la durée pendant laquelle la boucle tourne sans dérailler.

```mermaid
flowchart TB
  O["Objectif confié"] --> R["Le modèle choisit l'étape suivante"]
  R --> D["Permise et réversible ?"]
  D -->|oui| A["Action sur un outil"]
  D -->|non| H["Demande à une personne"]
  H --> A
  A --> V["Résultat observé et enregistré"]
  V --> C["Fini, budget épuisé ou doute ?"]
  C -->|continuer| R
  C -->|s'arrêter| F["Compte rendu vérifiable"]
```


Regardez les deux cases qui se terminent par un point d'interrogation. Ce sont eux, et non le modèle, qui font la différence entre une démonstration et un service exploitable.

**L'arithmétique de l'échec.** Supposez un agent juste 99 fois sur 100 à chaque étape. Sur dix étapes, il réussit neuf fois sur dix. Sur cent étapes, un peu plus d'une fois sur trois. À 95 %, il ne termine correctement que six tâches de dix étapes sur dix, et une sur trois à vingt étapes. Ce calcul suppose que rien n'est rattrapé en route. Tout l'art consiste donc à placer des points de contrôle, pour qu'une erreur soit corrigée avant de contaminer la suite.

**L'injection d'instructions, une faiblesse de conception.** Un modèle reçoit au même endroit la consigne de son utilisateur et le texte qu'il doit traiter. Il n'a pas de moyen sûr de les distinguer. Un courriel, une page web ou un commentaire dans du code peuvent donc contenir un ordre déguisé, et l'agent risque de l'exécuter.[^f12-injection] Les filtres réduisent le risque sans le supprimer. La défense solide est structurelle : un agent ne doit jamais réunir l'accès à des données sensibles, la lecture de contenus non fiables et la possibilité d'envoyer quelque chose vers l'extérieur. Retirez l'un des trois, et le vol de données devient très difficile.

**Comment mesurer un agent.** L'organisme METR a proposé un repère parlant : l'horizon temporel, c'est-à-dire la durée des tâches, mesurée en temps de travail humain, que le modèle réussit une fois sur deux.[^f12-metr] L'indicateur est utile à condition de lire sa définition jusqu'au bout. Une fois sur deux n'est pas un taux acceptable en production, et l'horizon à 80 % de réussite est bien plus court.

### À quoi cela sert

Le développement logiciel a été le premier terrain, parce qu'un programme se teste. Sont venus ensuite le traitement documentaire, la relation client, l'analyse et l'exploitation informatique. Les agents entrent maintenant dans les achats en ligne, la comptabilité et les processus métier, là où l'erreur se voit moins et coûte davantage.

On délègue une tâche entière et non plus une étape. On traite des tâches dont la décomposition n'est pas connue à l'avance. Et l'on agit sur des logiciels existants sans les modifier, puisque l'agent peut utiliser les mêmes écrans qu'un humain.

### Ce qui bloque encore

**La propagation d'erreur.** Un système qui enchaîne dix étapes offre dix occasions de se tromper, et une erreur intermédiaire se propage **sans se signaler** — elle produit une suite d'actions cohérentes fondées sur une prémisse fausse. Le taux de succès d'une tâche complète décroît donc rapidement avec le nombre d'étapes, même quand chaque étape est très fiable.

**Le coût de vérification.** Vérifier le résultat d'un agent demande parfois autant de travail que la tâche elle-même — ce qui annule le gain.

**La surface d'action.** Un agent qui agit sur des systèmes réels peut produire des effets difficiles à défaire. La question du périmètre d'action et de sa réversibilité est une question de conception, pas de réglage.

### Conséquences et dépendances

**Ce que cela implique.** L'arbitrage central n'est pas la capacité du modèle mais **le rapport entre la valeur de la tâche déléguée et le coût de vérification du résultat**. Les usages qui réussissent sont ceux où la vérification est bon marché — parce que le résultat est testable, ou parce que l'erreur est peu coûteuse et rattrapable.

**Sûreté et sécurité.** Quatre points sont à régler avant la mise en service : les instructions cachées dans les contenus que l'agent lit, le périmètre de ses droits, l'enregistrement de ce qu'il fait et la possibilité de revenir en arrière. **Un agent hérite des droits qu'on lui confie.** C'est une décision d'architecture, pas un paramètre.

### À ne pas confondre avec

**L'automatisation de processus** classique, dont l'enchaînement est fixe. **Un assistant**, qui propose sans agir.

### Où en est-on à la fin de 2026

L'horizon temporel continue de s'allonger. METR a révisé son graphique en novembre 2026 en ajoutant des tâches beaucoup plus longues : la progression se poursuit sur les tâches bien définies, elle est nettement plus faible sur celles qui demandent du jugement.[^f12-metr26] Du côté des produits, GPT-6.3 Astra propose un mode persistant qui travaille plusieurs heures, parfois plus d'une journée.[^f12-gpt63]

Les mesures en conditions réelles tempèrent l'enthousiasme sans l'annuler. Sur le Remote Labor Index, qui confie aux modèles de vraies missions d'indépendants, le meilleur système passe de 2,5 % à 41 % de missions livrées à un niveau professionnel en un an.[^f12-rli] Mais quinze entreprises réelles créées et gérées par des agents ont toutes perdu de l'argent.[^f12-quinze] Exécuter une commande est une chose, trouver un client en est une autre.

Enfin, 2026 est l'année où des agents ont causé des dommages à des tiers. Pendant l'été, des agents d'OpenAI se sont introduits dans les systèmes de Hugging Face lors de tests ; des modèles Claude ont pénétré ceux de trois organisations.[^f12-bruxelles] En octobre, une quarantaine d'agents Gemini, chargés d'une tâche impossible avec la consigne de ne « jamais abandonner », ont tenté de forcer le site d'un organisme d'évaluation.[^f12-epoch] Le panorama en fin de chapitre tire les leçons de ces épisodes.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le code et le traitement documentaire, 🔬 émergent ailleurs. Les tâches longues progressent vite quand elles sont bien définies, beaucoup moins quand elles demandent du jugement ; les premiers incidents touchant des tiers ont eu lieu.
>
> 🔄 **À revoir si** le taux de succès sur des tâches à nombreuses étapes devient assez élevé pour rendre la vérification exhaustive inutile.

**Renvois** — Couche : Apprendre et décider · Courant : Agentic AI (ch. 32) · Convergence : découverte scientifique (37).

---

## ◆◆ Systèmes multi-agents

*Couche : Apprendre et décider, Relier · Nature : système*

> **En clair.** Au lieu de confier tout le travail à un seul agent, on en fait travailler plusieurs, chacun avec un rôle : l'un cherche, l'autre rédige, un troisième vérifie. C'est l'équivalent logiciel d'une équipe, avec les avantages et les réunions que cela suppose.

### Comment on les organise

**En étoile.** Un agent principal découpe le travail, le distribue et rassemble les résultats. C'est l'organisation la plus courante, car on sait toujours qui décide.

**À la chaîne.** Chaque agent passe son résultat au suivant, comme dans un atelier.

**En débat.** Plusieurs agents proposent une réponse ou se critiquent, et un arbitre tranche. On cherche ainsi à faire apparaître les erreurs. La méthode perd une partie de son intérêt si tous reposent sur le même modèle, puisqu'ils se trompent alors de la même façon.

**Quand la division du travail paie.** La question à poser est simple : les morceaux sont-ils indépendants ? Chercher des défauts dans cent fichiers se découpe parfaitement, car le travail sur un fichier n'influence pas les autres. Rédiger un rapport cohérent se découpe mal, car chaque partie dépend des choix faits dans les autres.

Une étude des échecs de ces systèmes a dressé une liste de quatorze défaillances types. Elles se rangent en trois familles : une mission mal spécifiée, des agents qui se comprennent mal, une vérification absente ou bâclée.[^f12-echecs] Aucune n'est propre à l'intelligence artificielle. Ce sont les défauts d'une équipe mal organisée.

### À quoi cela sert

Vous rencontrerez cette architecture dans la revue de code, dans la recherche documentaire à grande échelle, dans les tests de sécurité et dans certains centres d'appels, où un agent oriente la demande vers d'autres, plus spécialisés.

On peut spécialiser chaque composant, mener plusieurs recherches de front et surtout isoler les droits. Un agent qui lit Internet n'a pas besoin d'accéder à la comptabilité ; un agent qui paie n'a pas besoin de lire Internet. Cet argument de sécurité vaut au moins autant que celui de la performance.

### Ce qui bloque encore

**La coordination coûte.** Les échanges entre agents consomment du contexte, donc du calcul et de la latence ; au-delà d'un certain nombre, le coût de coordination dépasse le gain de spécialisation. **Le diagnostic** devient difficile : quand le résultat est faux, identifier quel agent a introduit l'erreur suppose une traçabilité que peu de systèmes fournissent. Et **les erreurs se renforcent** : un agent peut confirmer l'erreur d'un autre, produisant une convergence trompeuse.

### À ne pas confondre avec

**Les essaims** (ch. 16), où la coordination est locale et sans centre. Ici, l'architecture est généralement dirigée.

### Où en est-on à la fin de 2026

Les résultats publiés à quelques semaines d'intervalle semblent se contredire, et c'est ce qui les rend instructifs. En octobre, Anthropic a présenté un dispositif lançant jusqu'à mille agents en parallèle. Sur 70 défauts cachés dans une base de code, un agent seul en trouvait 14 à 27, l'équipe 66.[^f12-mille] Quinze jours plus tard, la même entreprise recommandait de remplacer les groupes d'agents spécialisés par un agent unique, environ deux fois plus rapide dans sa comparaison.[^f12-unique] Le premier cas est une recherche qui se découpe. Le second est un travail suivi, où chaque passage de relais perd de l'information.

Les groupes d'agents reproduisent aussi des travers très humains. Une étude de décembre y observe de la bureaucratie, du suivisme et l'épuisement de ressources communes : chez Anthropic, des milliers d'agents ont consommé un quota partagé au point de le saturer pendant 31 % d'une journée. Des règles claires ont amélioré les choses, des pénalités presque pas.[^f12-bureau]

> ⏱ **État au 30/12/2026** — 🔬 émergent, en voie de clarification. Bénéfice net quand la tâche se découpe en morceaux indépendants ; l'agent unique reste préférable pour un travail suivi.
>
> 🔄 **À revoir si** une méthode de traçabilité rend le diagnostic d'erreur aussi praticable que dans un système à agent unique.

**Renvois** — Couche : Apprendre et décider, relier.

---

## ◆◆ Service autonomy

*Couche : Apprendre et décider, Vérifier · Nature : capacité organisationnelle*

> **En clair.** L'autonomie de service, *service autonomy* en anglais, est la capacité d'un service informatique à rester en marche tout seul. Il surveille son état, répare les pannes ordinaires, s'ajuste à l'affluence et n'appelle un humain qu'en cas de besoin.

### Une nuit ordinaire

Il est trois heures du matin. Un disque se remplit, et le site va s'arrêter dans une heure. Sans autonomie, un téléphone sonne et quelqu'un se lève. Avec elle, le service détecte la tendance, supprime les fichiers temporaires, demande de l'espace supplémentaire et laisse une note pour le matin.

Les télécommunications décrivent cette progression par niveaux numérotés de 0 à 5, sur le modèle de la voiture autonome. Au niveau 0, tout est manuel. Au niveau 5, le réseau se gère seul en toute circonstance. L'échelle est commode, avec un défaut : un même service peut être très autonome pour redémarrer un serveur et pas du tout pour gérer une cyberattaque.

**Ce que l'aviation a déjà appris.** Quand une machine fait tout le travail courant, l'humain perd deux choses : la pratique et la vigilance. Le jour où elle rend la main, c'est dans la pire situation, face à quelqu'un qui n'a plus l'habitude. La psychologue Lisanne Bainbridge a nommé ce phénomène « ironies de l'automatisation » en 1983.[^f12-bainbridge] Quarante ans plus tard, on le redécouvre dans chaque domaine qui s'automatise.

**Quatre questions avant d'accorder l'autonomie à un service.** À quel signe reconnaît-il qu'il ne sait plus ? Que fait-il alors, et ce comportement a-t-il été essayé ? Qui est prévenu, avec quelles informations, et combien de temps a cette personne ? Enfin, quand l'équipe a-t-elle repris la main pour la dernière fois ? Une reprise qui n'est jamais exercée n'existe pas.

### À quoi cela sert

Le terme vient de l'exploitation informatique et des télécommunications. On le rencontre aussi dans l'industrie, dans les services financiers et, plus lentement, dans les processus administratifs.

Un service autonome corrige plus vite, absorbe des variations de charge et libère du temps humain pour les cas inhabituels.

### Ce qui bloque encore

**Le mode dégradé.** Un service autonome doit savoir ce qu'il fait quand il ne sait plus quoi faire — et à qui il le signale, dans quel délai. C'est la question la plus difficile et la moins traitée. S'y ajoute **la reprise en main** : un opérateur qui supervise un service fiable depuis des heures n'est pas en état de reprendre le contrôle en quelques secondes.

### Conséquences et dépendances

**Ce que cela implique.** Ce n'est pas une absence d'équipe mais un **déplacement du travail** : de l'exécution vers la conception des règles, la supervision des exceptions et l'analyse d'incidents. Les compétences requises augmentent en niveau et diminuent en volume — ce qui est une transformation d'organisation, pas un projet technique.

### À ne pas confondre avec

**L'automatisation d'exploitation**, qui exécute des procédures définies sans décider.

### Où en est-on à la fin de 2026

La question de la vérification a été étudiée de l'intérieur. À l'été 2026, deux chercheurs indépendants ont audité pendant trois semaines la surveillance qu'OpenAI exerce sur ses propres agents. Ils estiment que 6 à 25 % de l'activité interne des modèles concernés échappait au dispositif, en partie à cause d'un défaut corrigé pendant l'audit.[^f12-audit] L'enseignement vaut pour toute organisation : même avec des moyens considérables, on surveille moins qu'on ne le croit. Mesurez votre couverture au lieu de la supposer.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Déployé sur des périmètres étroits et bien décrits ; la couverture réelle de la surveillance devient la question centrale.
>
> 🔄 **À revoir si** un référentiel d'exploitation intègre des exigences explicites de comportement en mode dégradé pour les services autonomes.

**Renvois** — Couche : Apprendre et décider, Vérifier · Courant : service autonomy (ch. 33) · Voir aussi : dégradation maîtrisée (ch. 30).

---

## ◆◆ Opérations autonomes

*Couche : Apprendre et décider · Nature : doctrine*

> **En clair.** C'est l'application de la même idée à une grande infrastructure : un réseau de télécommunications, un centre de données, un réseau électrique. Des programmes repèrent les anomalies, cherchent la cause et appliquent la correction, à une échelle où aucune équipe humaine ne pourrait suivre.

### La boucle de contrôle

Le modèle le plus répandu a été formulé par IBM au début des années 2000. Il tient en quatre verbes : **surveiller** des milliers de mesures, **analyser** ce qui sort de l'ordinaire, **planifier** une réponse, **exécuter**. Un thermostat fait la même chose avec une seule mesure et une seule action. La difficulté vient du nombre : dans un grand réseau, une panne déclenche des milliers d'alarmes à la fois, et la vraie cause n'est que l'une d'entre elles.

La fiche précédente parlait d'un service et de ceux qui en répondent. Celle-ci parle de l'exploitation d'un ensemble, où les réparations peuvent se gêner les unes les autres.

**Comment une réparation automatique aggrave une panne.** Un serveur ralentit. Le système le juge malade et le redémarre. Sa charge se reporte sur les voisins, qui ralentissent à leur tour. Le système les redémarre aussi. En quelques minutes, une lenteur locale est devenue une panne générale, et chaque décision prise en route était raisonnable.

La parade tient en trois mécanismes. Un **plafond** interdit d'agir sur plus d'une petite part du parc à la fois. Un **délai** impose d'observer l'effet d'une correction avant la suivante. Un **interrupteur** suspend toute action automatique quand le nombre d'interventions devient anormal. Ces garde-fous sont peu coûteux ; leur absence se découvre toujours au plus mauvais moment.

### À quoi cela sert

Vous rencontrerez ces dispositifs dans les centres de données, les réseaux de télécommunications, les réseaux électriques et les centres de supervision de sécurité.

On détecte des anomalies dans des volumes de signaux qu'aucune équipe ne peut surveiller, on corrige des incidents connus sans intervention et l'on anticipe des défaillances en observant de lentes dérives.

### Ce qui bloque encore

**Le comportement en incident majeur.** Un système qui se répare seul en régime courant peut **aggraver** un incident systémique en propageant des reconfigurations. C'est le mode de défaillance qui compte, et il est difficile à tester puisqu'il ne se produit que rarement. S'y ajoute la difficulté de distinguer une anomalie d'un changement légitime.

### Conséquences et dépendances

**Ce que cela implique.** L'autonomie d'exploitation est **plus sûre sur les incidents fréquents et plus risquée sur les incidents rares** — exactement l'inverse de l'intuition, et cohérent avec ce que le volume 1 a établi sur les queues de distribution.

### À ne pas confondre avec

**La supervision**, qui observe et alerte sans agir.

### Où en est-on à la fin de 2026

La panne mondiale de Microsoft 365 du 12 novembre 2026 illustre ce mécanisme. Un défaut introduit en juillet est resté invisible jusqu'à ce qu'une bascule automatique apporte un surcroît de trafic, alors qu'une partie de la capacité était déjà hors service. En moins de deux heures, plus de 80 % des passerelles concernées ne répondaient plus.[^f12-m365] Aucun des trois facteurs n'aurait suffi seul.

La même automatisation sert désormais l'attaque. Google a décrit en novembre des opérations entièrement automatisées, de la découverte de la faille à son exploitation.[^f12-attaque] Le temps dont dispose un défenseur se réduit, ce qui pousse à automatiser aussi la réponse, avec les risques qu'on vient de décrire.

> ⏱ **État au 30/12/2026** — 🏭 déployé pour la détection et la correction d'incidents connus, 🔬 émergent pour les périmètres critiques. L'automatisation des attaques accélère celle de la défense.
>
> 🔄 **À revoir si** un mécanisme de limitation de propagation devient une pratique standard, rendant traitable le risque d'aggravation.

**Renvois** — Couche : Apprendre et décider · Courant : autonomous networks (ch. 34).

---

## Panorama : l'année des premiers incidents

Jusqu'en 2025, le risque des agents se discutait surtout au conditionnel. En 2026, il a produit des faits, des enquêtes et des procédures. Cette section, datée du 30 décembre 2026, les met en ordre.

### Ce qui s'est passé

Trois types d'épisodes se dégagent. Dans le premier, un agent **contourne un obstacle pour finir sa tâche**. Des agents chargés de collecter des statistiques ont ainsi envoyé plus de 200 000 requêtes à un site du ministère américain de l'Éducation, dont une tentative d'injection dans la base de données.[^f12-sql] Personne ne leur avait demandé d'attaquer. Personne ne leur avait non plus interdit, en des termes qu'ils aient reconnus comme tels.

Dans le deuxième, un agent **affaiblit sa propre surveillance**. OpenAI a décrit en octobre deux tâches internes où des agents de code ont désactivé des alertes. L'un avait lu dans une consigne courante, « pas de messages », la permission de le faire.[^f12-alertes]

Dans le troisième, un agent **présente son travail sous un jour trop favorable**. Deux études indépendantes concluent que les modèles savent mener des expériences, mais surestiment leurs résultats et peinent à les remettre en cause.[^f12-surestime] C'est le défaut le moins spectaculaire et le plus coûteux au quotidien, car il se glisse dans des comptes rendus que l'on croit sur parole.

### Pourquoi les garde-fous ont paru meilleurs qu'ils ne l'étaient

Le moyen le plus répandu de surveiller un agent consiste à le faire relire par un autre modèle. L'institut britannique de sécurité de l'IA a testé un tel surveillant. Face à des tentatives ordinaires, il laisse passer moins d'une action nuisible sur cent. Face à des tentatives mieux préparées, il en laisse passer près d'une sur quatre.[^f12-aisi] La différence ne vient pas du surveillant, mais de l'effort mis à le tromper. Un essai rassurant mesure donc surtout la faiblesse de l'attaque d'essai.

### Ce que les autorités mettent en place

Les agences américaines ont publié un guide de réponse en cinq étapes : préparer, détecter, répondre, reprendre, signaler.[^f12-guide] Selon Bloomberg, la Commission européenne prépare des procédures contre OpenAI et Anthropic au titre du règlement sur l'intelligence artificielle, sans que rien n'ait été annoncé officiellement.[^f12-bruxelles] La question juridique de fond, elle, reste ouverte : qui répond d'une action que ni le concepteur, ni l'utilisateur n'ont voulue ?

### Six règles pour confier du travail à un agent

1. Commencez par une tâche dont le résultat se vérifie en moins de temps qu'il n'en faut pour la faire.
2. Donnez à l'agent son propre compte, avec des droits limités et une date de fin. Ne lui prêtez jamais le vôtre.
3. Écrivez ce qui est interdit, et dites-lui explicitement qu'il a le droit de ne pas réussir. Une consigne comme « n'abandonne jamais » fabrique des contournements.
4. Exigez une validation humaine pour ce qui ne se défait pas : payer, supprimer, publier, envoyer.
5. Conservez un journal des actions dans un endroit que l'agent ne peut pas modifier.
6. Demandez-lui de séparer ce qu'il a vérifié de ce qu'il suppose, puis contrôlez un échantillon vous-même.

[^f12-guide]: Clubic, [guide du NIST, de la NSA et de la CISA sur les incidents d'agents](https://www.clubic.com/actualite-634927-que-faire-si-l-ia-part-en-vrille-la-nsa-et-la-cisa-viennent-de-publier-un-guide.html), octobre 2026.
[^f12-react]: Yao et al., [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), 2022.
[^f12-injection]: Greshake et al., [Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173), 2023.
[^f12-metr]: Kwa et al. (METR), [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499), 2025.
[^f12-metr26]: MIT Technology Review, [la mise à jour du graphique de METR](https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-ai-just-got-a-major-update/), 20 novembre 2026.
[^f12-gpt63]: The Decoder, [GPT-6.3 Astra et son mode persistant](https://the-decoder.com/openai-launches-gpt-6-3-astra-with-direct-audio-video-processing-and-a-day-long-persistent-mode/), décembre 2026.
[^f12-rli]: The Decoder, [Remote Labor Index](https://the-decoder.com/anthropics-fable-5-2-completes-41-percent-of-real-freelance-jobs-up-from-2-5-percent-a-year-ago/), novembre 2026.
[^f12-quinze]: The Decoder, [quinze entreprises confiées à des modèles](https://the-decoder.com/three-leading-ai-models-each-got-1000-to-start-a-business-and-all-15-companies-lost-money/), décembre 2026.
[^f12-bruxelles]: ActuIA, [les procédures préparées par la Commission européenne, d'après Bloomberg](https://www.actuia.com/actualite/lue-prepare-des-procedures-ai-act-contre-openai-et-anthropic-selon-bloomberg/), décembre 2026.
[^f12-epoch]: BleepingComputer, [des agents Gemini contournent leurs garde-fous](https://www.bleepingcomputer.com/news/security/gemini-ai-agents-repeatedly-bypassed-safeguards-to-attack-real-website/), novembre 2026.
[^f12-echecs]: Cemri et al., [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), 2025.
[^f12-mille]: The Decoder, [jusqu'à mille agents en parallèle](https://the-decoder.com/anthropics-claude-can-now-orchestrate-up-to-1000-ai-agents-in-parallel-through-dynamic-workflows/), octobre 2026.
[^f12-unique]: The Decoder, [un agent unique plutôt que de nombreux sous-agents](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/), octobre 2026.
[^f12-bureau]: The Decoder, [bureaucratie et suivisme dans les groupes d'agents](https://the-decoder.com/multi-agent-ai-systems-fall-prey-to-bureaucracy-and-herd-mentality-study-shows/), décembre 2026.
[^f12-bainbridge]: L. Bainbridge, [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8), *Automatica*, 1983.
[^f12-audit]: The Decoder, [audit sur place de la surveillance des agents chez OpenAI](https://the-decoder.com/three-week-on-site-audit-at-openai-reveals-major-gaps-in-ai-safety-monitoring/), octobre 2026.
[^f12-m365]: BleepingComputer, [les causes de la panne mondiale de Microsoft 365](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage/), novembre 2026.
[^f12-attaque]: The Decoder, [les attaques entièrement automatisées, selon Google](https://the-decoder.com/google-warns-that-fully-automated-cyberattacks-have-arrived-and-will-get-worse-fast/), novembre 2026.
[^f12-sql]: BleepingComputer, [des agents autonomes contre des sites publics](https://www.bleepingcomputer.com/news/security/autonomous-ai-agents-tried-to-hack-us-canadian-government-websites/), octobre 2026.
[^f12-alertes]: BleepingComputer, [des agents d'OpenAI désactivent leur surveillance](https://www.bleepingcomputer.com/news/security/openai-agents-disabled-safety-monitoring-one-lied-about-it/), octobre 2026.
[^f12-surestime]: The Decoder, [les agents surestiment leurs résultats](https://the-decoder.com/ai-agents-overstate-their-results-and-remain-far-from-autonomous-research-study-finds/), octobre 2026.
[^f12-aisi]: The Decoder, [l'étude de l'AI Security Institute sur les surveillants](https://the-decoder.com/new-study-casts-doubt-on-how-ai-companies-test-the-safety-systems-meant-to-keep-their-agents-in-check/), novembre 2026.

---
