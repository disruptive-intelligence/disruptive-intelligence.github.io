---
title: Chapitre 22 — Établir la situation de référence
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

## 22.1 « Nous sommes à 92 % »

M2. Le tableau de bord d'Olivier Sarre affiche en vert : **92 % des demandes traitées dans le délai contractuel de 72 heures**. Pierre Vasseur en conclut : *« Si nous sommes à 92 % à 72 heures, nous ne devons pas être loin pour 24. »*

Vous avez les cinquante demandes chronométrées, et l'extraction complète du mois. Que lui répondez-vous ?

## 22.2 Pourquoi mesurer avant

La **situation de référence** (*baseline*) est la mesure de ce qui existe avant d'y toucher. Elle rend trois services. Elle corrige les impressions. Elle permettra, plus tard, de dire si quelque chose a changé. Et elle protège l'équipe du projet, à qui l'on reprochera tôt ou tard un défaut qui existait déjà.

Elle a une propriété cruelle : **on ne peut la mesurer qu'une fois**. Le jour de la bascule, l'ancien système disparaît avec ses données. Le chapitre 59 montrera que la plupart des projets incapables de prouver leur effet le sont parce qu'il n'y avait rien à quoi les comparer.

## 22.3 La moyenne, la médiane et la queue

Voici vingt demandes critiques, en heures, classées.

> 9 · 11 · 14 · 15 · 18 · 19 · 22 · 24 · 27 · **30 · 32** · 35 · 38 · 41 · 44 · 52 · 66 · 70 · 140 · 210

La **moyenne** est de 45,9 heures. Elle est tirée vers le haut par deux cas, et aucun hôpital ne vit « 45,9 heures ».

La **médiane** est de 31 heures : une demande sur deux prend moins, une sur deux prend plus. Elle décrit bien le cas ordinaire.

Le **percentile** dit combien d'heures suffisent pour une part donnée des demandes. Ici, 90 % sont réglées en 70 heures ou moins : c'est le 90e centile. Pour en couvrir 95 %, il faut 140 heures.

Un engagement contractuel se joue dans cette dernière zone. HELIOMED ne paiera pas de pénalités sur la médiane. Elle les paiera sur les 140 et les 210.

| Ce que l'on veut savoir | La mesure adaptée |
|---|---|
| Que vit un client ordinaire ? | Médiane |
| Que peut-on promettre ? | 90e ou 95e centile |
| Combien de ressources faut-il ? | Moyenne × volume |
| Où sont les drames ? | Les cinq pires cas, lus un par un |

Et la réponse à Pierre ? Dans cet échantillon, 18 demandes sur 20 tiennent en 72 heures, ce qui est cohérent avec les 92 % affichés. Mais **8 sur 20 seulement tiennent en 24 heures, soit 40 %**. Passer de 72 à 24 ne consiste pas à gagner un peu. C'est changer la façon de travailler pour plus d'une demande sur deux.

## 22.4 Ce qu'il faut mesurer, et pas davantage

Six dimensions couvrent la plupart des services. On n'en retient qu'une ou deux mesures chacune.

| Dimension | Mesure d'HELIOMED | Valeur en M2 |
|---|---|---|
| Délai | Médiane et 90e centile, *vus par l'hôpital* | 31 h et 70 h |
| Qualité | Demandes rouvertes dans les sept jours | 11 % |
| Coût | Coût par demande, prestataires compris | 214 € |
| Charge | Nuits d'astreinte par personne et par mois | 2 à 9 |
| Accessibilité | Demandes impossibles à faire en ligne par un client | 17 % |
| Sécurité | Interventions sans identité nominative | 26 % |

La ligne « charge » montre pourquoi une moyenne ne suffit pas. L'astreinte moyenne est de quatre nuits. Elle va en réalité de deux à neuf, et la personne qui en fait neuf est celle que tout le monde appelle parce qu'elle sait.

Chaque mesure s'accompagne d'une **fiche d'identité** : définition exacte, début et fin du chronomètre, source, période, exclusions, personne qui la produit. C'est fastidieux et décisif. « Délai de traitement » peut commencer à l'appel, à l'ouverture du dossier ou à l'affectation, et finir à la réparation, à la clôture ou à la confirmation du client. Entre la plus courte et la plus longue de ces définitions, HELIOMED trouve 14 et 31 heures *pour les mêmes demandes*.

## 22.5 Les pièges de la période

Mesurer en août ne dit rien de novembre. La période doit contenir la variation normale de l'activité, et signaler les événements exceptionnels. Trois pièges reviennent souvent.

*La période choisie parce qu'elle est mauvaise.* Un projet démarre souvent après une crise. Or un trimestre exceptionnellement mauvais est généralement suivi d'un trimestre meilleur, sans aucune intervention. Les statisticiens parlent de **régression vers la moyenne**. Prendre la crise comme référence garantit un succès apparent.

*La mesure qui change les comportements.* Dès que l'on chronomètre, les gens accélèrent. On laisse passer quelques semaines.

*Les données que l'outil ne contient pas.* Les demandes reçues par téléphone et réglées « entre nous » n'existent nulle part. Le nouvel outil les enregistrera, et le volume *semblera* exploser. Il faut les estimer dès maintenant.

## 22.6 Les échelles de maturité

Un cabinet propose d'évaluer la « maturité numérique » d'HELIOMED de 1 à 5. L'idée vient du logiciel : le modèle de maturité de l'université Carnegie Mellon, né vers la fin des années 1980 pour évaluer des fournisseurs, puis décliné partout sous le nom de CMMI.

**Ce que ces échelles apportent.** Une liste ordonnée de bonnes pratiques, un vocabulaire commun, un point de départ quand on ne sait pas quoi regarder.

**Ce qu'on leur reproche.** Elles supposent un chemin unique, du niveau 1 au niveau 5, valable pour tous. Elles mesurent surtout l'existence de documents. Elles reposent en général sur une auto-évaluation. Et la preuve que « monter d'un niveau » améliore un résultat est rarement apportée.

Deux usages se défendent : comparer une organisation *à elle-même* dans le temps avec des preuves identiques, ou ouvrir une discussion entre services qui n'ont pas le même avis. Un usage est à proscrire : fixer « niveau 4 » comme objectif. On obtiendra des documents de niveau 4. HELIOMED a besoin d'un délai garanti la nuit, et aucune échelle générale ne lui dira si elle y parvient.

Le score moyen est encore plus trompeur. Une organisation notée 5 pour la documentation et 1 pour les sauvegardes obtient 3, et perdra ses données.

## 22.7 Une méthode : la référence en dix jours

1. **Choisir** quatre à six mesures qui pourraient *infirmer* le succès du projet.
2. **Écrire** leur fiche d'identité, et la faire relire par ceux qui produisent la donnée.
3. **Extraire** six à douze mois d'historique, et tirer 50 dossiers au hasard.
4. **Vérifier à la main** ces 50 dossiers : combien d'heures, de statuts ou de motifs sont faux ?
5. **Publier** les résultats avec leur marge d'erreur, y compris ce qui n'a pas pu être mesuré.
6. **Geler** : un fichier daté, conservé hors de l'ancien système, dont une seule personne est responsable.

Chez HELIOMED, l'étape 4 révèle que 9 dossiers sur 50 portent une heure de fin arrondie ou postérieure à la réparation. On ne peut pas corriger l'historique. On peut le dire, et prévoir que le nouvel outil, plus exact, affichera peut-être des délais différents *pour un travail identique*.

```mermaid
flowchart TD
    M["Mesures qui pourraient<br/>démentir le projet"] --> D["Définition relue<br/>par ceux qui produisent la donnée"]
    D --> H["Six à douze mois d'historique"]
    H --> V["50 dossiers vérifiés à la main"]
    V --> Q{"Les erreurs changent-elles<br/>la conclusion ?"}
    Q -- oui --> R["Publier une fourchette,<br/>ou changer de mesure"]
    Q -- non --> P["Publier, marge d'erreur comprise"]
    R --> G["Geler, hors de l'ancien système"]
    P --> G
```


*Le gel vient en dernier et ne se rattrape pas. Après la bascule, l'ancien système et ses données auront disparu.*

**Là où la méthode se retourne.** Quand il y a urgence vitale ou légale, mesurer avant d'agir serait une faute. On agit, et l'on conserve ce que l'on peut. Chez Atelier Martin, trois chiffres notés au crayon pendant un mois valent mieux qu'un tableau de bord. Et à Rivemont, la mesure la plus importante manque par nature : les habitants qui n'ont *rien demandé*. Une référence complète y exige d'aller voir ailleurs que dans les dossiers de la ville, par exemple auprès des associations.

## 22.8 Exercice : deux services

Deux équipes de support comparent leurs résultats sur dix tickets, en heures.

- *Équipe A :* 3, 4, 4, 5, 5, 5, 6, 6, 7, 55
- *Équipe B :* 8, 8, 9, 9, 10, 10, 11, 11, 12, 12

**À produire :** moyenne et médiane des deux équipes ; laquelle est la meilleure ? Laquelle peut promettre « moins de 24 heures » ? Que faites-vous du ticket à 55 heures ?

??? success "Corrigé"

    *A :* somme 100, moyenne **10**, médiane **5**. *B :* somme 100, moyenne **10**, médiane **10**.

    Les moyennes sont identiques et les services très différents. L'équipe A est deux fois plus rapide dans le cas ordinaire et imprévisible. L'équipe B est régulière.

    B peut promettre 24 heures au vu de ces dix tickets. A en a manqué un sur dix. Mais dix observations ne permettent pas de promettre quoi que ce soit sérieusement : avec dix réussites sur dix, le véritable taux d'échec de B pourrait encore dépasser 20 %. Il faut plus de données.

    Le ticket à 55 heures se lit, il ne s'élimine pas. S'il s'agissait d'un cas que personne ne savait traiter, c'est la donnée la plus utile du lot.

    La « meilleure » équipe dépend du besoin. Pour des utilisateurs bureautiques, A. Pour un contrat avec pénalités, B.

    **Erreur fréquente.** Écarter 55 comme « valeur aberrante » et annoncer que A tourne à 5 heures.

## 22.9 À retenir

Une référence se mesure avant et ne se rattrape pas après. La médiane décrit l'ordinaire, les centiles élevés disent ce que l'on peut promettre. Une définition précise vaut mieux qu'un chiffre précis. Les échelles de maturité ouvrent une discussion et font un mauvais objectif. On publie aussi ce que l'on n'a pas su mesurer.

**Question de transfert.** Si votre principal projet de sécurité se terminait demain, avec quel chiffre d'avant pourriez-vous le comparer ?

**Pour continuer.** Chapitre 37 pour les seuils du pilote, chapitre 59 pour attribuer un effet. [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) discute la maturité en sécurité au chapitre 29.

**Bibliographie commentée.** *Modèle :* CMMI, aujourd'hui porté par l'ISACA. *Statistique élémentaire :* n'importe quel manuel convient pour les centiles ; la difficulté est dans la définition des données, rarement dans le calcul. Le plafond de 20 % cité dans le corrigé vient de la probabilité d'observer dix réussites de suite : 0,8<sup>10</sup> ≈ 11 %, ce qui n'a rien d'exceptionnel.

---
