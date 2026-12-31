---
title: Chapitre 29 — Anti-patterns
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VI — Programme, anti-patterns et culture (ch.28-31)
  - index.md
---

pourquoi les programmes de red teaming échouent

## Synopsis

**Chapitre dédié et dense.** Un programme de red teaming analytique qui ne produit pas de vérités inconfortables n'apporte rien. Or la tendance naturelle des organisations est de neutraliser l'inconfort. Ce chapitre identifie les dix anti-patterns les plus destructeurs, leurs symptômes, leurs causes profondes, et les contre-mesures.

**Anti-pattern 1 — L'exercice cosmétique.** Symptôme : le scénario est calibré pour que Blue « réussisse ». Les injects sont mous, les dilemmes absents, le Red joue sans conviction. Cause profonde : la peur du CEO d'être mis en difficulté publiquement, ou la culpabilité de « stresser les équipes ». Contre-mesure : mandat explicite d'inconfort dès la lettre de cadrage, validation du scénario par un tiers qui n'a pas intérêt au succès.

**Anti-pattern 2 — Le COMEX spectateur.** Symptôme : les dirigeants assistent mais ne participent pas. Ils écoutent les équipes opérationnelles simuler la crise, puis repartent en disant « impressionnant ». Cause profonde : les dirigeants considèrent que leur temps est trop précieux pour un exercice, ou craignent de montrer qu'ils ne savent pas quoi faire. Contre-mesure : tabletop stratégique dédié où le COMEX est la Blue Team et doit prendre les décisions qu'il aurait à prendre en vrai. Le SOC n'est pas dans la salle — seul le RSSI fait l'interface.

**Anti-pattern 3 — Le scénario trop simple.** Symptôme : tous les dilemmes ont une réponse évidente, tous les injects sont gérés sans friction, le débrief conclut que « l'organisation est prête ». Cause profonde : peur de l'humiliation, ou facilitateur qui cherche à plaire. Contre-mesure : chaque scénario doit contenir au minimum trois dilemmes sans bonne réponse évidente, et au moins un inject qui force un conflit entre objectifs légitimes (sécurité vs. continuité, transparence vs. confidentialité, rapidité vs. précision).

**Anti-pattern 4 — L'absence de suivi des recommandations.** Symptôme : chaque exercice produit un rapport, mais 18 mois plus tard, 90 % des recommandations ne sont pas implémentées. L'exercice suivant redécouvre les mêmes problèmes. Cause profonde : personne n'est propriétaire du suivi, ou le suivi n'est pas dans la gouvernance formelle. Contre-mesure : chaque recommandation a un propriétaire nommé, une échéance, et un statut revu trimestriellement devant le COMEX. Le taux d'implémentation est une métrique du programme.

**Anti-pattern 5 — La confusion entre animation et apprentissage.** Symptôme : l'exercice est bien animé, les participants sortent contents (« c'était intéressant »), mais rien n'est documenté de manière exploitable. Pas de rapport, pas de recommandations, pas de suivi. Cause profonde : le facilitateur est un bon animateur mais pas un analyste. Contre-mesure : séparer les rôles (facilitateur + observateur analyste dédié), et imposer un livrable écrit structuré dans les 5 jours ouvrés.

**Anti-pattern 6 — La culture punitive.** Symptôme : les erreurs révélées par l'exercice conduisent à des sanctions contre les personnes concernées. Conséquence : à l'exercice suivant, les participants se protègent — ils donnent les « bonnes réponses » qu'ils sont censés donner, pas leurs vraies réponses. L'exercice perd toute valeur. Cause profonde : confusion entre évaluation individuelle et évaluation du dispositif. Contre-mesure : règle explicite dès le cadrage — « les constatations de l'exercice concernent les processus et l'organisation, pas les personnes ». Les rapports ne nomment pas les individus.

**Anti-pattern 7 — La recherche du « show » plutôt que de la vérité utile.** Symptôme : l'exercice devient un événement médiatique interne — scénario spectaculaire, déploiement théâtral, communiqué post-exercice louant la performance. Cause profonde : l'exercice sert les ambitions politiques internes du RSSI ou du responsable du programme. Contre-mesure : séparer la fonction de communication interne (un sujet à part) et la fonction d'apprentissage (le cœur du programme). Les rapports d'exercice sont classifiés et diffusés restrictivement.

**Anti-pattern 8 — L'instrumentalisation politique.** Symptôme : le red teaming est utilisé pour pousser un agenda (justifier un investissement, discréditer un projet concurrent, évincer un responsable). Cause profonde : le red teaming est perçu comme un outil, pas comme une discipline. Contre-mesure : indépendance du red teamer vis-à-vis des lignes managériales impliquées, validation des scénarios par un comité multi-parties, rotation des facilitateurs.

**Anti-pattern 9 — La paralysie par l'analyse.** Symptôme inverse des précédents : le programme produit tellement de recommandations que plus rien n'est décidé ni implémenté. Chaque décision est bloquée par « on devrait d'abord faire un pre-mortem ». Cause profonde : le red teaming devient un outil de blocage plutôt que d'amélioration. Contre-mesure : calibrage de la profondeur analytique (un pre-mortem dure 2-3h, pas 3 semaines), règle de priorisation des recommandations (top 5 seulement), et acceptation explicite qu'une décision puisse être prise malgré des risques identifiés.

**Anti-pattern 10 — Le red teaming « deux jours par an ».** Symptôme : le red teaming est réduit à un événement annuel spectaculaire, sans continuité, sans ancrage dans les décisions quotidiennes. Cause profonde : vision événementielle plutôt que culturelle. Contre-mesure : micro-exercices réguliers (voir Ch.31), intégration des TAS dans les revues de décision, formation transversale.

**La boussole pour détecter la dérive :** trois questions simples à poser trimestriellement au programme.

1. Le dernier exercice a-t-il produit des résultats que le COMEX ne voulait pas entendre ? (Si non, il y a un problème.)
2. Combien de recommandations de l'exercice n-1 sont implémentées aujourd'hui ? (Si < 40 %, il y a un problème.)
3. Un observateur externe lisant nos rapports aurait-il une vision fidèle de nos vulnérabilités, ou une vision flatteuse ? (Si la seconde, il y a un problème.)

## Comment réagir quand la dérive commence

La neutralisation n'est presque jamais annoncée. Elle prend la forme d'une demande aimable. « Pourrait-on retirer ce point du rapport ? Il est déjà connu. » « Le directeur préférerait un scénario moins négatif. » « Repoussons l'exercice, l'équipe est très occupée. » Chacune peut être légitime. Leur répétition ne l'est plus.

Répondez en gardant l'objectif et en acceptant de discuter la forme. On peut réduire la durée, changer la date, reformuler une phrase blessante ou présenter le résultat d'abord en petit comité. On ne retire pas un fait exact, et l'on n'annonce pas la solution aux participants. Notez les modifications demandées. Leur liste, relue au bout d'un an, fournit parfois le constat le plus important du programme.

## L'auteur du programme peut lui aussi dériver

Les anti-patterns précédents accusent surtout l'organisation. Le red teamer possède les siens. Il s'attache à son scénario favori. Il prend l'inconfort des autres pour une preuve de sa réussite. Il ne remarque plus les progrès, parce que son métier l'oblige à chercher les défauts. Il finit par connaître si bien la maison qu'il partage ses angles morts.

Prévoyez donc un contrôle. Une fois par an, demandez à une personne extérieure de soumettre *votre* programme à un pre-mortem : « Dans deux ans, il a été supprimé et personne ne le regrette. Pourquoi ? » Les réponses vous apprendront beaucoup. Faites également tourner les animateurs, et conservez la liste de vos prédictions inexactes. Celui qui teste les certitudes des autres doit pouvoir montrer comment il corrige les siennes.

> **🪞 MIRRORGATE — Épisode 29 :** À 10 mois, Diane reçoit une alerte. Le RSSI lui demande « d'assouplir » le scénario du prochain tabletop stratégique parce que « le COMEX a eu des retours difficiles du dernier exercice ». Diane reconnaît l'anti-pattern n°1. Elle refuse, propose au DG un entretien direct sur la valeur comparée de l'inconfort en exercice vs. en incident réel. Le DG maintient le mandat initial. Le programme survit à sa première tentative de neutralisation.

---
