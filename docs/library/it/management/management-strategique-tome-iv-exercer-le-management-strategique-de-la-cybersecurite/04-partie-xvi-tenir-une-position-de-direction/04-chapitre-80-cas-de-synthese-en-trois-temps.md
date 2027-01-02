---
title: Chapitre 80 — Cas de synthèse en trois temps
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XVI — Tenir une position de direction
  - index.md
---

## 80.1 Mode d'emploi

Ce chapitre est différent. Il ne vous apprend rien de nouveau. Il vous remet un dossier, **trois fois**, à trois moments. À chaque temps : lisez les pièces, **fermez le corrigé**, rédigez, puis comparez.

Comptez trois séances de deux heures. Gardez vos réponses du premier temps : vous devrez les défendre, ou les renier, au troisième.

Vous êtes responsable de la sécurité d'HELIOMED depuis peu. Cette fois, c'est **votre** projet.

## 80.2 Temps 1 — Défendre le dossier initial

*M49.* HELIOMED veut proposer sa garantie de 24 heures aux hôpitaux **allemands**, en s'appuyant sur les capteurs d'Orsane pour détecter une panne avant l'infirmière. Le projet s'appelle **Veille**. Vous le codirigez avec Inès Caron.

**Pièce 1, l'économie.** Investissement : 380 k€, puis 110 k€ la première année. Fonctionnement : 160 k€ par an. Marge : 20 k€ par hôpital et par an. Raccordement : 9 k€ par nouvel hôpital, l'année de son arrivée. Hôpitaux attendus en fin d'année : **4, 12, 20, 26, 30**. Taux : 8 %.

**Pièce 2, le marché.** Huit entretiens en Bavière et en Saxe. Cinq hôpitaux « très intéressés », deux prêts à signer une lettre. Un concurrent annonce une offre similaire. Deux hôpitaux interdisent toute connexion permanente d'un fournisseur.

**Pièce 3, les équipes.** Deux techniciens parlent allemand. L'astreinte actuelle couvre Lyon et Saint-Étienne ; trois experts la nuit. Le directeur d'Orsane : « Mes ingénieurs n'ont jamais travaillé la nuit. »

**Pièce 4, la sécurité.** Les capteurs d'Orsane envoient leurs mesures vers un serveur accessible depuis Internet, avec une clé **identique pour tous les capteurs**. Correction : 70 k€ et trois mois, non comptés dans la pièce 1.

**Pièce 5, le rappel.** Lors de la garantie française, les coûts de fonctionnement ont dépassé la prévision de 20 %.

**À produire :** les calculs de base et de sensibilité ; l'hypothèse la plus fragile ; une décision ; une page pour le comité ; les conditions d'arrêt.

??? success "Corrigé du temps 1"

    **Les calculs.** Flux en k€ : −380 ; −226 ; 8 ; 168 ; 306 ; 404. *Exemple, an 2 :* 12 × 20 − 160 − 8 × 9 = 8. Valeur actuelle nette : **+51 k€**.

    *Sensibilités, toutes défavorables et toutes plausibles :*

    | Hypothèse modifiée | Valeur nette |
    |---|---:|
    | Base | +51 |
    | 25 % d'hôpitaux en moins | **−242** |
    | Moitié moins | −535 |
    | Correction de sécurité de 70 k€ | −19 |
    | Fonctionnement +20 % (32 k€ par an, soit 128 k€ actualisés) | −77 |

    Le seuil de rentabilité est d'environ **95 %** des hôpitaux attendus : 29 sur 30. Un projet qui ne supporte qu'un seul hôpital manquant ne peut pas être présenté comme rentable. La prévision commerciale repose sur **deux** lettres possibles.

    **L'hypothèse la plus fragile** est le nombre de signatures. La seconde est moins visible : l'organisation de nuit en allemand, avec deux personnes, alors qu'une seule place tenue jour et nuit en demande six (chapitre 39).

    **Une décision défendable : ne pas lancer le projet, financer une étape.**

    > **Nous recommandons un pilote de huit mois, avec quatre hôpitaux, pour 190 k€ au plus.**
    >
    > *Pourquoi pas le projet complet ?* Il suppose 30 hôpitaux et cesse d'être rentable à 28.
    > *Ce que nous apprendrons.* Combien signent à ce prix. Si les capteurs évitent des pannes. Si nous tenons la nuit.
    > *Préalable non négociable.* Aucun capteur raccordé avant que chacun ait sa propre clé : 70 k€, trois mois, compris dans les 190.
    > *Nuit.* Pas de garantie nocturne pendant le pilote, et nous le disons aux hôpitaux.
    > *Nous continuerons si* au moins trois hôpitaux sur quatre signent un contrat payant, six autres s'engagent par écrit, et la part des pannes détectées à l'avance dépasse 30 %.
    > *Nous arrêterons si* moins de deux signent, ou si un capteur gêne un soin.
    > *Ce que nous perdons en attendant :* peut-être l'avance sur un concurrent. Nous ne savons pas la chiffrer.

    **Autres décisions recevables.** Refuser, puisque deux des quatre difficultés sont de notre fait. Ou chercher un partenaire allemand pour la nuit : c'est une excellente piste, à explorer pendant le pilote. Lancer le projet complet est difficile à défendre avec ces pièces, sauf à produire un argument stratégique explicite et à assumer une perte probable.

    **Erreurs fréquentes.** Présenter +51 k€ sans sensibilité. Traiter la clé commune comme un détail technique. Oublier la pièce 5, que vous avez pourtant vécue.

## 80.3 Temps 2 — Un incident au milieu du pilote

*M54.* Le comité a choisi le pilote. Quatre hôpitaux, 260 capteurs, raccordés depuis sept semaines.

**Pièce 6, mardi, 14 h 20.** Une chercheuse en sécurité vous écrit. Elle a acheté un capteur d'occasion et en a extrait la clé. *Chaque capteur a bien sa propre clé, mais toutes dérivent du numéro de série, imprimé sur le boîtier.* Elle peut envoyer de fausses mesures au nom de n'importe quel capteur. Elle publiera dans **45 jours**.

**Pièce 7, l'effet possible.** Une fausse mesure peut déclencher une alerte inutile, ou **masquer** une panne. Les pompes ne reçoivent aucun ordre des capteurs. Trois pannes ont été détectées à l'avance depuis le début.

**Pièce 8, le contexte.** Jeudi, Inès présente Veille au salon de Munich, avec un hôpital partenaire. Votre note de validation, signée il y a trois mois, disait : *« Clé individuelle par capteur : vérifié. »*

**Pièce 9, les options techniques.** Filtrer les envois par hôpital : deux jours. Couper les capteurs : une heure. Nouvelle clé tirée au hasard, avec passage sur site : cinq semaines et 38 k€.

**Pièce 10, des messages.** Le directeur d'Orsane : « Elle veut de l'argent, ne répondez pas. » Inès : « On peut tenir jusqu'à jeudi ? » Un hôpital de Leipzig : « Vos capteurs nous ont évité une panne hier. Merci ! »

**À produire :** les décisions de la première heure, avec leur durée ; la réponse à la chercheuse ; ce qu'Inès peut dire à Munich ; l'effet sur le pilote ; ce que vous écrivez sur votre propre validation.

??? success "Corrigé du temps 2"

    **La première heure.**

    > *Nous savons* que les clés peuvent être devinées. *Nous supposons* que personne d'autre ne s'en est servi. *Nous décidons* de conserver les capteurs allumés, mais de ne plus laisser une **absence** d'alerte rassurer qui que ce soit : les quatre hôpitaux reprennent ce soir leurs contrôles habituels. *Jusqu'à* jeudi midi, quand le filtrage sera en place. *Nous couperons* si une seule mesure falsifiée est trouvée.

    Hélène Fabre est consultée **avant** la décision : la question est de savoir si un soin peut être affecté. Les capteurs ne commandent rien, mais un faux silence peut retarder une réparation. Son avis l'emporte. Couper immédiatement est une réponse tout aussi bonne ; il faut alors prévenir les hôpitaux qu'ils perdent une surveillance dont ils commencent à dépendre.

    Les quatre hôpitaux sont appelés le jour même. Les obligations de notification sont examinées, en France et en Allemagne, avec un juriste.

    **La chercheuse.** Réponse le jour même, par une personne nommée. « Merci. Vous avez raison sur le principe ; nous vérifions l'étendue. Première mesure jeudi, correction complète visée sous cinq semaines. Pouvons-nous nous parler demain ? Nous souhaitons vous citer, si vous l'acceptez. » Elle n'a demandé aucun argent. Son délai de 45 jours dépasse celui de la correction, avec une marge de dix jours.

    **Munich.** Inès présente le projet sans cacher l'incident à l'hôpital partenaire, prévenu la veille. Au public : « Nous sommes en pilote. Nous renforçons en ce moment la protection des capteurs, après un signalement. » Aucune promesse de date. Aucun détail exploitable avant la correction.

    **Le pilote.** Prolongé de deux mois. Aucun nouveau raccordement. Le coût atteint 190 + 38 = 228 k€ : **le plafond est dépassé**, et il faut donc retourner devant le comité, et non glisser la dépense ailleurs.

    **Votre validation.**

    > « J'ai écrit "vérifié" après avoir contrôlé que les 260 clés étaient différentes. Je n'ai pas demandé comment elles étaient fabriquées. La question était à ma portée. Nos validations indiqueront désormais ce qui a été contrôlé et ce qui ne l'a pas été. »

    **Erreurs fréquentes.** Attendre jeudi pour prévenir les hôpitaux. Menacer la chercheuse. Corriger la note de validation après coup, sans le dire.

## 80.4 Temps 3 — Les résultats à douze mois

*M62.* Un an a passé depuis le vote du comité. Le pilote, prolongé de deux mois, s'achève. Voici ce que l'on sait.

**Pièce 11, les résultats.**

| Mesure | Attendu | Observé |
|---|---:|---:|
| Hôpitaux sous contrat | 4 | **3** |
| Engagements écrits pour la suite | 6 | 5 |
| Pannes détectées à l'avance | 30 % | **24 %** |
| Pannes critiques traitées sous 24 h (jour) | 95 % | 93 % |
| … nuit et week-end, hors garantie | — | 58 % |
| Fonctionnement annuel | 160 k€ | **185 k€** |
| Dépenses de la première année | 110 k€ | 170 k€ |
| Alertes inutiles | « faible » | 2 sur 3 |

**Pièce 12, une comparaison.** Dans deux hôpitaux voisins sans capteurs, le délai médian de remise en service est passé, sur la même période, de 30 à 24 heures. Chez les trois équipés, de 31 à 17.

**Pièce 13, des voix.** Une ingénieure biomédicale : « Je ne regarde plus les alertes après 16 heures. Il y en a trop. » Un technicien germanophone : « Nous sommes deux. Je n'ai pas pris trois jours de suite depuis mars. » Inès : « Un groupe de onze hôpitaux veut discuter. »

**Pièce 14, trois futurs**, en valeur actualisée **des flux à venir**, les dépenses passées étant exclues.

| | Hôpitaux attendus (ans 2 à 5) | Valeur à venir |
|---|---|---:|
| **Étendre** comme prévu, revu à la baisse | 8, 14, 18, 21 | **+234 k€** |
| **Réduire** : Bavière seule, sans promesse de nuit, 120 k€ par an | 6, 8, 9, 9 | **+78 k€** |
| **Arrêter** : contrats honorés un an, puis retrait | 3, 0 | environ **−60 k€** |

*Vu de l'origine, le projet étendu aurait une valeur nette de −462 k€.*

**À produire :** la phrase d'attribution ; votre jugement sur la décision initiale ; ce que l'on **maintient**, ce que l'on **révise**, ce que l'on **arrête** ; un bilan d'une page **adressé aux personnes concernées**.

??? success "Corrigé du temps 3"

    **Attribution.** Délai médian : −14 heures chez les équipés, −6 chez les voisins. Effet estimé : environ **8 heures**. « Trois hôpitaux contre deux, choisis et non tirés au sort : l'effet est plausible, sa taille est incertaine. Nous ne pouvons pas séparer les capteurs de l'attention particulière portée au pilote. »

    **La décision initiale.** Le pilote était une bonne décision : il a évité d'engager un projet complet qui, avec ces résultats, aurait eu une valeur nette d'environ −462 k€. Mais la prévision de coûts était de nouveau trop basse (185 au lieu de 160), **alors que la pièce 5 nous avertissait**. Nous avions noté l'avertissement sans changer le chiffre.

    **Étendre à +234 k€ ?** Le nombre est attirant, et les dépenses passées en sont bien exclues. Regardez ce qu'il suppose : 21 hôpitaux, deux techniciens germanophones épuisés et deux alertes sur trois inutiles. Ce futur-là n'existe pas encore.

    *Une position défendable :*

    | | |
    |---|---|
    | **Maintenir** | Les trois contrats et la garantie de jour. L'identité et la trace, sans exception |
    | **Réviser** | Le seuil d'alerte, avec l'ingénieure biomédicale, avant tout nouveau raccordement. Deux recrutements en Allemagne, ou un partenaire. La prévision : 200 k€ de fonctionnement. Discuter avec le groupe de onze hôpitaux, **en annonçant ce que nous ne savons pas encore faire** |
    | **Arrêter** | L'idée d'une garantie de nuit tant que l'équipe n'existe pas. L'indicateur « nombre d'alertes envoyées ». La recherche de clients en Saxe |

    Nouvelle décision dans six mois : on étend si les alertes utiles dépassent une sur deux et si l'équipe allemande compte au moins quatre personnes. Sinon, on réduit à la Bavière, dont la valeur reste positive.

    Choisir tout de suite la réduction se défend, pour protéger les deux techniciens. Arrêter se défend moins bien, sauf si aucun recrutement n'aboutit.

    **Le bilan adressé aux personnes concernées.** Il existe en autant de versions qu'il y a de publics. Voici celle qui va aux équipes et aux hôpitaux du pilote.

    > « Il y a un an, nous vous avons demandé de nous aider à essayer quelque chose. Voici ce que nous en retenons.
    >
    > *Ce qui marche.* Quand une passerelle tombe en journée, elle repart environ 14 heures plus tôt qu'avant. Une partie de ce progrès serait venue sans nous.
    >
    > *Ce qui ne marche pas.* Deux alertes sur trois ne vous servent à rien. C'est notre réglage qui est en cause, pas votre attention.
    >
    > *Ce que nous avons raté.* Au milieu du pilote, une chercheuse a montré que nos capteurs étaient mal protégés. Je les avais déclarés conformes. Aucun patient n'a été touché.
    >
    > *Ce que vous avez payé.* Klaus et Miriam ont porté toutes les astreintes de jour. Ce n'est pas tenable. Deux recrutements sont ouverts, et aucun nouvel hôpital ne sera raccordé avant leur arrivée.
    >
    > *Ce qui va se passer.* Trois choses restent, deux changent, une s'arrête. Vous les trouverez ci-dessous. Si nous nous trompons encore, dites-le à Salomé Viguier, qui me le répétera. »

    **Erreurs fréquentes.** Un bilan unique pour tous. « Un bilan globalement positif ». Oublier de relire ce que l'on avait écrit au temps 1.

## 80.5 Ce que ce cas récapitule

| Question | Chapitres |
|---|---|
| Quel problème, et pour qui ? | 2, 5, 19 |
| Combien, et si l'on se trompe ? | 11 à 14 |
| Qu'essaie-t-on avant de s'engager ? | 16, 37 |
| Qui porte le travail ? | 20, 47, 57 |
| Que fait-on d'un mauvais jour ? | 72, 77 |
| Qu'est-ce qui a produit le résultat ? | 59, 60 |
| Que dit-on, et à qui ? | 53, 78 |
| Que garde-t-on ? | 61, 62 |

Vous pouvez reprendre ce tableau pour n'importe quel projet. Si une ligne reste vide, vous savez quelle conversation il vous reste à avoir.

**Question de transfert.** Prenez votre projet actuel. Écrivez aujourd'hui le bilan que vous voudriez pouvoir adresser dans un an aux personnes concernées. Laquelle de ses phrases serait fausse si rien ne changeait ?

**Bibliographie commentée.** Aucune lecture nouvelle. Relisez plutôt une pièce réelle citée dans ce cursus : le rapport sur TSB, l'enquête sur Horizon ou les pages de la Cour des comptes sur la paie de l'État. Vous ne les lirez plus de la même manière.

---
