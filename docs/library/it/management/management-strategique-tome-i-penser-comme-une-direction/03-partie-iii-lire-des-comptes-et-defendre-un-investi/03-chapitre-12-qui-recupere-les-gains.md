---
title: Chapitre 12 — Qui récupère les gains ?
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie III — Lire des comptes et défendre un investissement
  - index.md
---

## 12.1 Trois mille heures

M6. Le dossier de la refonte ciblée annonce 3 000 heures économisées par an dans les services clients. À 38 euros l'heure, cela fait **114 000 euros**. Ajoutée aux autres gains, cette ligne fait passer le projet de « correct » à « excellent ».

Karim Lebrun pose son stylo sur la ligne. *« Dites-moi sur quel compte je verrai arriver ces 114 000 euros. »*

Olivier Sarre répond qu'il n'est pas question de supprimer des postes. Marianne Tissot approuve. Tout le monde regarde la ligne. Que faut-il en faire ?

## 12.2 Cinq sortes de gains

Un gain se juge à ce qu'il change, et pour qui. Cinq familles se présentent sous le même mot.

**La marge supplémentaire.** On vend plus, ou mieux. Le gain n'est pas le chiffre d'affaires mais ce qu'il en reste. HELIOMED estime à 20 k€ par an la marge apportée par un établissement gagné ou conservé, entre la maintenance, les pompes et les consommables.

**La dépense évitée.** Une facture ne sera plus payée. Moins de déplacements de prestataires, deux licences résiliées. Ce gain se vérifie dans les comptes, à condition que quelqu'un résilie.

**La capacité libérée.** Des personnes disposent d'heures. Aucun euro n'apparaît tant que l'on n'a pas décidé quoi en faire.

**La qualité de service.** Le client attend moins, les erreurs diminuent. L'effet financier existe peut-être, plus tard, par la fidélité.

**La réduction d'une exposition.** Un événement grave devient moins probable ou moins coûteux. C'est la famille de la cybersécurité, et la plus difficile à chiffrer.

Les deux premières sont des gains **budgétaires**. Les trois autres sont réelles sans l'être. Le tort consiste à les additionner.

## 12.3 Que deviennent les heures ?

Les 3 000 heures représentent 1,9 emploi à temps plein (3 000 / 1 607, la durée annuelle légale en France). Réparties sur 62 personnes, cela fait 48 heures par personne et par an, **un peu moins d'une heure par semaine**.

Or une heure par semaine, dispersée en morceaux de dix minutes, n'est pas récupérable. Elle se dissout dans la journée. Elle améliorera peut-être le travail, ce qui est souhaitable, et personne ne pourra la montrer.

Pour qu'une heure libérée devienne quelque chose, il faut qu'elle soit **regroupée**, puis **affectée**. Quatre destinations sont possibles.

```mermaid
flowchart TD
    H["3 000 heures libérées"] --> R{"Peut-on les regrouper<br/>en journées ou en postes ?"}
    R -- non --> D["Confort et qualité diffus :<br/>réels, à ne pas chiffrer"]
    R -- oui --> Q{"Qu'en fait-on ?"}
    Q --> Q1["Absorber plus de demandes<br/>sans embaucher : dépense évitée FUTURE"]
    Q --> Q2["Réduire heures supplémentaires ou sous-traitance :<br/>dépense évitée MAINTENANT"]
    Q --> Q3["Faire un travail nouveau :<br/>gain à prouver séparément"]
    Q --> Q4["Supprimer ou ne pas remplacer un poste :<br/>économie, décision sociale à assumer"]
```


*Seules les branches qui modifient une ligne du budget peuvent entrer dans le calcul financier, et à la date où elles la modifient.*

Chez HELIOMED, la discussion aboutit à ceci. Les heures se concentrent sur la qualification des demandes, assurée par onze personnes à Lyon : là, elles sont regroupables. Olivier s'engage à ne pas remplacer, à l'an 3, un départ à la retraite déjà connu. Le gain budgétaire est donc d'**un** poste, à partir de l'an 3, et seulement si le volume de demandes n'augmente pas. Il choisit de ne pas l'inscrire dans le calcul central, parce qu'il pense que le volume augmentera. Le reste est affecté à l'astreinte et au rappel des clients. C'est écrit, avec son nom.

Karim accepte. Ce qu'il refusait n'était pas le gain. C'était un chiffre sans propriétaire.

## 12.4 Le même euro compté deux fois

Les doubles comptes se glissent partout, toujours de bonne foi.

- *« Nous évitons 600 déplacements »* et *« nous économisons le temps des techniciens qui ne se déplacent plus »* : si ce sont les prestataires qui se déplaçaient, le temps est déjà dans leur facture.
- *« Le délai baisse »* et *« nous gagnons des clients grâce au délai »* : le premier est la cause du second. On chiffre l'un ou l'autre.
- *« La sécurité réduit le risque de 200 k€ »* dans le dossier des accès distants, puis de nouveau dans celui du bastion : deux projets se partagent un même effet.

Le contrôle est simple. Pour chaque gain, écrivez **le compte ou la mesure où il apparaîtra, et la personne qui le constatera**. Deux gains qui pointent vers la même ligne n'en font qu'un.

Voici les gains que retient finalement HELIOMED pour la refonte ciblée, en k€.

| | An 1 | An 2 | An 3 | An 4 | An 5 | Où on le verra |
|---|---:|---:|---:|---:|---:|---|
| Établissements gagnés ou conservés | 0 | 10 | 20 | 26 | 30 | Liste des contrats |
| Marge correspondante (20 k€ chacun) | 0 | 200 | 400 | 520 | 600 | Marge des contrats |
| Déplacements évités (180 € chacun) | 36 | 108 | 108 | 108 | 108 | Factures des trois prestataires |
| Deux licences résiliées | 0 | 60 | 60 | 60 | 60 | Budget de la DSI |
| **Total** | **36** | **368** | **568** | **688** | **768** | |

*À part, non additionnés :* 3 000 heures par an à partir de l'an 2, des accès nominatifs et tracés, un délai médian plus court pour tous.

On remarque aussitôt que **78 % du gain de l'an 5 dépend d'une seule hypothèse**, les trente établissements. C'est elle qu'il faudra éprouver, et non les déplacements, que l'on connaît bien.

## 12.5 Chiffrer la sécurité sans tricher

Le dispositif d'accès distant coûte 65 k€, puis 26 k€ par an. Qu'apporte-t-il ? Deux mauvaises réponses : « il évite une attaque à quatre millions », qui suppose l'attaque certaine, et « ça ne se chiffre pas », qui le condamne dès que l'on coupe dans les budgets.

Une voie honnête consiste à **retourner la question**. Combien ce dispositif devrait-il éviter de pertes, en moyenne par an, pour se payer ? Avec le taux de 8 % qu'on expliquera au chapitre suivant, 65 k€ plus 26 k€ par an pendant cinq ans valent environ 169 k€ aujourd'hui, soit 42 k€ par an. Si une intrusion par un compte de prestataire coûtait 4 millions d'euros à HELIOMED, il suffirait que le dispositif en réduise la probabilité annuelle d'**environ un point**, par exemple de 3 % à 2 %.

On ne sait pas mesurer cette probabilité. Mais la question posée au comité a changé. On ne lui demande plus de croire un chiffre ; on lui demande : *« Pensez-vous que fermer 38 accès anonymes réduit ce risque d'au moins un point ? »* C'est une question de jugement, et elle est répondable. On parle d'analyse **au seuil** (*break-even* ou *threshold analysis*). Le chapitre 66 en fait la base de l'arbitrage d'un portefeuille de sécurité.

## 12.6 Une méthode : la fiche de bénéfice

Une ligne par gain, six colonnes.

| Élément | Exemple |
|---|---|
| Le gain, en une phrase vérifiable | 600 déplacements de prestataires en moins par an |
| Nature | Dépense évitée |
| Où il apparaîtra | Factures de Norélis, Médivia et Sud-Assistance |
| Condition pour qu'il arrive | Les contrats passent au paiement à l'acte avant M12 |
| Propriétaire | Olivier Sarre |
| Date de la première vérification | M15 |

La ligne « condition » est la plus instructive. Ici, les contrats actuels prévoient un forfait de 50 déplacements par mois *quoi qu'il arrive*. Sans renégociation, éviter des déplacements n'économiserait rien. Le gain ne dépend pas du logiciel mais d'un avenant.

**Là où la méthode se retourne.** À Rivemont, le chapitre 9 avait dégagé 1 496 heures d'agents. Exiger une économie budgétaire pousserait à supprimer un poste au moment où 192 habitants abandonnent. Dans un service public, réaffecter la capacité est souvent le but, et la fiche doit l'accepter comme un résultat à part entière, à condition de dire *à quoi*. À l'inverse, chez Atelier Martin, si l'informaticien à mi-temps gagne trois heures par semaine, le patron le voit dès le lundi suivant. Il n'a besoin d'aucune fiche.

## 12.7 Exercice : le dossier de l'assistant automatique

Un prestataire propose à un centre d'appels de 40 personnes un assistant qui rédige les comptes rendus. Son argumentaire annonce : *(1)* 4 minutes gagnées sur chacun des 180 000 appels annuels, soit 12 000 heures ; *(2)* à 30 € l'heure, 360 000 € par an ; *(3)* 25 % de productivité en plus ; *(4)* des clients plus satisfaits, donc 1 % de résiliations en moins, soit 90 000 € ; *(5)* un coût de 110 000 € par an.

**À produire :** ce que vous gardez, ce que vous retirez, et les trois questions à poser.

??? success "Corrigé"

    Le calcul (1) est exact : 180 000 × 4 / 60 = 12 000 heures, soit 7,5 emplois à temps plein. Le (2) en est la conversion, pas un gain supplémentaire. Le (3) est une troisième façon de dire la même chose. On ne garde donc qu'**un** gain, en heures. Le (4) n'est soutenu par aucune pièce : il reste une hypothèse, à tester.

    *Ce que cela vaut en argent* dépend de la destination des heures. Si le centre recourt à l'intérim lors des pics, une partie devient une dépense évitée. S'il refuse de réduire l'équipe et que le volume est stable, la valeur budgétaire est nulle et le coût est de 110 000 €.

    *Questions.* Combien de temps faut-il pour relire le compte rendu, et qui répond d'une erreur ? Les 4 minutes sont-elles une moyenne mesurée chez vous, ou une démonstration ? Combien d'heures d'intérim avons-nous payées l'an dernier ?

    Une décision favorable sans économie budgétaire est recevable : si les agents enchaînent 30 appels par jour et que les départs coûtent cher, rendre 4 minutes entre deux appels peut être le vrai bénéfice. Il faut alors mesurer les départs, et non la productivité.

    **Erreur fréquente.** Additionner 360 000 et 90 000, soustraire 110 000, et annoncer 340 000 € de gain annuel.

## 12.8 À retenir

Une heure économisée n'est pas un euro. Elle le devient si elle est regroupée, affectée et si quelqu'un modifie une ligne de budget. Chaque gain a un lieu où il apparaît, une condition et un propriétaire. Un même effet ne se compte qu'une fois. Pour la sécurité, on cherche le seuil à partir duquel la dépense se justifie, plutôt qu'un montant faussement précis.

**Question de transfert.** Le dernier outil d'automatisation installé dans votre équipe a libéré combien d'heures ? Où sont-elles passées ?

**Pour continuer.** Chapitre 60 pour vérifier les bénéfices après coup, chapitre 66 pour l'arbitrage de sécurité. [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) présente la méthode FAIR de quantification du risque.

**Bibliographie commentée.** *Guide public :* HM Treasury, *The Green Book*, distingue explicitement les économies qui libèrent de la trésorerie de celles qui n'en libèrent pas, et demande de monétiser, puis de quantifier, puis de décrire ce qui reste. *Conseil :* les gains annoncés par les fournisseurs sont des documents commerciaux ; lisez-les comme les pièces d'une partie au procès, utiles et orientées.

---
