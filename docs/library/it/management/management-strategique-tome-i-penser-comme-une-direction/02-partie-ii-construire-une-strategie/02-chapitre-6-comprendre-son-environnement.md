---
title: Chapitre 6 — Comprendre son environnement
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie II — Construire une stratégie
  - index.md
---

## 6.1 « Et si le marché change ? »

M2. Karim Lebrun a lu le noyau stratégique. Il vous renvoie une seule phrase : *« Vous pariez que les hôpitaux paieront pour la continuité. Qu'est-ce qui pourrait nous donner tort ? »*

Vous ouvrez un modèle d'analyse trouvé en ligne, avec six cases à remplir. Une heure plus tard, vous avez quarante lignes : vieillissement de la population, inflation, intelligence artificielle, tensions géopolitiques. Tout est exact. Rien ne répond à la question.

Comment passer d'un inventaire du monde à une réponse pour Karim ?

## 6.2 L'outil le plus mal utilisé : PESTEL

**PESTEL** est une liste de six familles de facteurs extérieurs sur lesquels l'organisation n'a pas de prise directe : politiques, économiques, sociaux, technologiques, environnementaux et légaux. C'est un aide-mémoire contre les oublis. Il ne contient aucune théorie et ne produit aucune conclusion.

Il devient utile si on le remplit à l'envers, en partant de la décision. Pour chaque facteur : *s'il évolue d'ici trois ans, changerions-nous notre choix ?* Si la réponse est non, on ne l'écrit pas. Le tableau des quarante lignes se réduit alors à cinq.

| Facteur | Ce qui peut bouger | Effet sur la garantie de 24 h | Ce que l'on surveille |
|---|---|---|---|
| Politique | Financement des hôpitaux publics | Un budget d'investissement réduit favorise l'abonnement ; un budget de fonctionnement réduit le tue | Les arbitrages budgétaires annuels |
| Économique | Achats groupés entre hôpitaux | Moins d'acheteurs, plus gros, qui imposent leurs clauses | La part de nos ventes passant par des groupements |
| Social | Difficulté à recruter des techniciens, chez nous et chez eux | Accroît le besoin du client *et* notre difficulté à le servir | Le délai d'embauche d'un technicien |
| Technologique | Diagnostic à distance proposé par les concurrents | Notre différence disparaît | Les réponses gagnantes aux appels d'offres |
| Légal | Règles sur les dispositifs médicaux et la cybersécurité | Élève le coût d'entrée, protège ceux qui sont déjà conformes | Les textes et leurs dates d'effet |

La ligne sociale est la plus intéressante. Le même facteur augmente la demande et détruit la capacité d'y répondre. Un inventaire l'aurait rangée en « opportunité » ou en « menace » ; elle est les deux, et c'est elle qui décidera du succès.

La ligne légale demande de la précision, car les erreurs y coûtent cher. Le règlement européen sur la cyberrésilience, souvent cité dès que l'on parle de produits connectés, exclut de son champ les produits auxquels s'applique le règlement 2017/745 sur les dispositifs médicaux, au motif que celui-ci contient déjà des exigences de sécurité informatique[^c6-cra]. La PX-40 n'en relève donc pas, mais HelioMove, application de bien-être, peut en relever. Dire au comité « nos produits sont soumis au même règlement » serait faux dans les deux sens. C'est le genre de question que l'on pose à Hélène Fabre avant la réunion, pas pendant.

## 6.3 Les cinq forces : qui capte la valeur ?

Porter a proposé en 1979 un second outil, qui contient cette fois une idée : dans un secteur, la rentabilité dépend moins de la croissance que du **rapport de force entre ceux qui se partagent la valeur**[^c6-porter79]. Cinq forces s'exercent sur une entreprise.

```mermaid
flowchart TD
    E["Nouveaux entrants<br/>sont-ils freinés par la réglementation, le capital ?"] --> R
    F["Fournisseurs<br/>peuvent-ils imposer leurs prix ?"] --> R["Rivalité entre<br/>concurrents en place"]
    R --> C["Clients<br/>peuvent-ils négocier ou changer facilement ?"]
    S["Substituts<br/>le besoin peut-il être satisfait autrement ?"] --> R
```


*Plus ces forces sont intenses, moins il reste de marge aux entreprises du secteur.*

Appliquons l'outil à HELIOMED pour *tester la décision*, et non pour décrire le secteur.

Les **clients** sont puissants : les hôpitaux achètent de plus en plus par l'intermédiaire de groupements. La garantie leur offre-t-elle un moyen de nous comparer ? Oui, si elle se résume à un nombre d'heures. Le concurrent annoncera 20 heures et la discussion reviendra au prix.

Les **fournisseurs** comprennent des acteurs inattendus. Les trois prestataires régionaux détiennent l'accès physique aux clients et une partie du savoir-faire. Si la garantie repose sur eux, ils pourront en réclamer une part. L'offre *augmente* le pouvoir de Norélis.

Les **substituts** ne sont pas les pompes concurrentes, mais ce qui rend la garantie inutile : un hôpital qui garde trois pompes de réserve par service n'a pas besoin d'un dépannage en 24 heures. À quel prix la réserve devient-elle moins chère que l'abonnement ? Voilà une donnée à obtenir.

Les **entrants** sont freinés par la certification des dispositifs médicaux. Mais une société de maintenance biomédicale, qui ne fabrique rien, pourrait proposer la même garantie sur toutes les marques.

La **rivalité** se joue entre trois fabricants de taille comparable. Une innovation facile à copier sera copiée.

L'analyse a produit trois questions nouvelles, et c'est à cela qu'on la juge.

## 6.4 Ce que le secteur explique, et ce qu'il n'explique pas

Quelle est la part du résultat d'une entreprise qui tient à son secteur, et celle qui tient à ce qu'elle fait ? Anita McGahan et Michael Porter ont décomposé les écarts de rentabilité entre activités d'entreprises américaines. Le secteur en explique environ 19 %, l'appartenance à un groupe 4 %, l'année 2 %, et les caractéristiques propres à l'activité 32 %[^c6-mcgahan]. Le reste n'est pas expliqué.

Deux lectures s'opposent. L'une, dite du **positionnement**, retient que le secteur pèse lourd et qu'il faut choisir son terrain. L'autre, dite des **ressources**, retient que le facteur propre à l'entreprise pèse davantage, et qu'il faut d'abord cultiver ce que l'on sait faire. Les auteurs notent que l'effet du secteur est plus faible dans l'industrie que dans les services ou le commerce. Et une synthèse ultérieure montre que les proportions changent avec la méthode statistique. Le constat prudent est que les deux comptent, et que l'environnement ne dicte pas la réponse. Le chapitre 7 prend l'autre côté.

## 6.5 Les scénarios : se préparer sans prédire

Quand l'avenir dépend de deux ou trois facteurs incertains et importants, la prévision unique est trompeuse. Un **scénario** est une description cohérente d'un avenir possible. On ne cherche pas le plus probable, mais ceux qui demanderaient des décisions différentes.

La méthode la plus simple croise deux incertitudes indépendantes. Ici : *les hôpitaux auront-ils de l'argent pour le fonctionnement courant ?* et *nos concurrents proposeront-ils vite une garantie équivalente ?*

| | Concurrents lents | Concurrents rapides |
|---|---|---|
| **Budgets de fonctionnement préservés** | *L'avance.* La garantie se vend, et il faut recruter vite | *La course aux heures.* La durée devient banale ; il faut se distinguer par la preuve et la sécurité |
| **Budgets comprimés** | *Le luxe.* Bonne offre, peu d'acheteurs ; cibler les services critiques seulement | *La guerre des prix.* La garantie devient gratuite et chaque pénalité est une perte |

On met ensuite la décision à l'épreuve de chaque case. Une équipe d'experts réunie sous une même direction et un accès distant propre servent **dans les quatre**. Un logiciel à 1,9 M€ dimensionné pour de gros volumes n'est justifié que dans *L'avance*. Une garantie sans plafond de pénalité est dangereuse dans *La guerre des prix*.

On appelle parfois **sans regret** les actions bonnes dans tous les scénarios. Elles se font tout de suite. Les autres attendent un signal, et c'est la liste de ces signaux qui a de la valeur : le premier appel d'offres où un concurrent annonce une garantie, par exemple.

Voici la réponse à Karim : *« Deux choses peuvent nous donner tort : des hôpitaux sans budget de fonctionnement, et des concurrents qui copient en moins d'un an. Dans les deux cas, l'accès distant et l'équipe unique restent utiles. Le gros logiciel, non. Je propose de commencer par ce qui sert partout. »*

**Là où la méthode se retourne.** Les scénarios supposent du temps et une décision que l'on peut étaler. Si l'usine brûle, on ne dessine pas une matrice. Ils supposent aussi que les participants osent imaginer ce qui leur déplaît. Dans une équipe où contredire le chef coûte cher, les quatre scénarios seront quatre variantes du plan officiel. Et à Rivemont, la ville n'a pas de concurrents : les cinq forces n'y ont guère de sens, alors que les scénarios sur la population et les dotations de l'État restent précieux.

## 6.6 Exercice : tester, pas décrire

Une société d'infogérance de 200 personnes envisage de proposer à ses clients une surveillance de sécurité 24 h sur 24. Pièces : *(a)* 80 % de ses clients ont moins de 100 salariés ; *(b)* deux éditeurs vendent déjà cette surveillance comprise dans leur logiciel ; *(c)* elle a mis sept mois à recruter son dernier analyste ; *(d)* la loi étend les obligations de sécurité à de nombreuses entreprises moyennes.

**À produire :** les deux forces qui comptent le plus, une action sans regret, et le signal qui ferait renoncer.

??? success "Corrigé"

    Les **substituts** dominent : les éditeurs fournissent déjà le service aux mêmes clients, sans recrutement. Viennent ensuite les **fournisseurs**, au sens large : des analystes rares qui négocient leur salaire, et ces mêmes éditeurs dont l'entreprise dépendrait pour l'outil. La loi (d) semble favorable, mais elle profite à tout le monde, et elle vise surtout des entreprises plus grandes que les clients de (a).

    *Action sans regret :* prendre en charge la réponse locale aux alertes produites par l'éditeur, autrement dit être celui qui se déplace, isole le poste et rappelle le client. C'est utile que l'on monte ou non un centre de surveillance.

    *Signal de renoncement :* moins de dix clients prêts à signer une lettre d'intention au prix qui couvre cinq analystes, puisqu'une présence permanente en demande au moins autant.

    Une réponse favorable au projet complet se défend si elle s'appuie sur une spécialité que les éditeurs ne couvrent pas, par exemple les machines industrielles des clients.

    **Erreur fréquente.** Compter les opportunités et les menaces. Dix petites opportunités ne compensent pas un substitut gratuit.

## 6.7 À retenir

L'analyse de l'environnement se juge aux questions qu'elle ajoute à la décision. PESTEL évite les oublis, les cinq forces montrent qui capte la valeur, les scénarios préparent à plusieurs avenirs. On lance sans tarder ce qui est utile partout, et l'on associe un signal au reste.

**Question de transfert.** Qui, dans votre environnement, pourrait satisfaire le besoin de vos clients ou usagers en se passant complètement de vous ?

**Pour continuer.** [Intelligence économique](../../../../cyber/cti/intelligence-economique/index.md) pour organiser la veille, [Géopolitique du numérique et souveraineté](../../../prospective/geopolitique-du-numerique-et-souverainete/index.md) pour les dépendances, [Red teaming analytique](../../../../cyber/cti/red-teaming-analytique/index.md) pour mettre une hypothèse à l'épreuve.

**Bibliographie commentée.** *Doctrine :* Porter, 1979, puis sa mise à jour de 2008. *Étude empirique :* McGahan et Porter, 1997 ; données américaines, entreprises cotées. *Texte applicable :* règlement (UE) 2024/2847, article 2 ; une révision du règlement sur les dispositifs médicaux est en discussion, à vérifier au moment de la décision.

[^c6-cra]: Règlement (UE) 2024/2847 du 23 octobre 2024, article 2, paragraphe 2, et considérant 25. [Texte sur EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/2847/oj). La qualification réelle d'un produit relève d'un juriste et du dossier réglementaire ; HelioMove est un exemple fictif.
[^c6-porter79]: M. E. Porter, « How Competitive Forces Shape Strategy », *Harvard Business Review*, mars-avril 1979 ; version révisée : « The Five Competitive Forces That Shape Strategy », janvier 2008.
[^c6-mcgahan]: A. M. McGahan et M. E. Porter, « How Much Does Industry Matter, Really? », *Strategic Management Journal*, vol. 18, n° S1, 1997, p. 15-30. [Notice et résumé](https://ideas.repec.org/a/bla/stratm/v18y1997is1p15-30.html). Discussion méthodologique ultérieure : « How Much Do Industry, Corporation, and Business Matter, Really? A Meta-Analysis », [*Strategy Science*, 2017](https://pubsonline.informs.org/doi/abs/10.1287/stsc.2017.0029).

---
