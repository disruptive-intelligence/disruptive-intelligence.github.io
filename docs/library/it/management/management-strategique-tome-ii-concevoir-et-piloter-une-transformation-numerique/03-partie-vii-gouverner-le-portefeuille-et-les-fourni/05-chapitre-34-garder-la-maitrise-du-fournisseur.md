---
title: Chapitre 34 — Garder la maîtrise du fournisseur
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VII — Gouverner le portefeuille et les fournisseurs
  - index.md
---

## 34.1 La lettre rassurante

M12. Le fournisseur pressenti, **Orméa**, répond à vos questions par un courrier signé de son directeur. *« Nous confirmons que l'ensemble de nos infrastructures sera pleinement opérationnel à la date convenue, et que nos partenaires sont mobilisés dans cette perspective. »*

Le courrier est élégant. Karim Lebrun le range dans le dossier, rassuré.

Relisez-le. Que confirme-t-il exactement ?

## 34.2 Lire une promesse

Il ne confirme rien de présent. Tout est au futur. Les « partenaires » ne sont ni nommés, ni cités sur un point précis.

Cet exercice de lecture n'a rien de théorique. Avant la migration de TSB, le prestataire informatique SABIS, qui appartenait au même groupe, avait adressé une lettre à la banque. Le superviseur britannique relève qu'elle reposait en partie sur des déclarations d'intention tournées vers l'avenir, et que les confirmations des sous-traitants n'avaient pas été vérifiées comme elles auraient dû l'être. La liste des risques présentée aux instances n'en contenait aucun qui fût propre à SABIS[^c34-tsb].

Deux règles en découlent. **Une confirmation porte sur un fait passé ou présent, avec une preuve** : *« Le 12 mars, le test de charge a atteint 140 % du volume prévu ; rapport joint. »* Et **l'appartenance au même groupe ne dispense de rien**. Elle rend au contraire la question plus difficile à poser.

## 34.3 Les quatre dépendances

On parle souvent d'« enfermement » (*lock-in*) au singulier. Il en existe quatre formes, et chacune appelle une protection différente.

| Dépendance | Signe | Protection |
|---|---|---|
| **Technique** | Seul leur produit lit nos données | Format documenté, restitution **essayée** chaque année |
| **De savoir** | Seuls leurs ingénieurs savent comment cela marche | Deux personnes de chez nous formées et qui pratiquent ; documentation relue par un tiers |
| **Économique** | Partir coûte plus que rester, même mal servi | Prix de sortie fixé à la signature, durée d'engagement limitée |
| **De preuve** | En cas de litige, seules *leurs* traces font foi | Accès direct aux journaux, copie chez nous, mesure indépendante |

La quatrième est la moins connue. L'affaire Horizon l'illustre tristement. Le juge relève que le Post Office dépendait de Fujitsu pour savoir si un écart provenait du système, et que certaines données détaillées d'audit ne s'obtenaient que contre paiement[^c34-bates]. Une organisation qui ne peut pas vérifier le système dont elle se sert ne peut pas non plus protéger ceux qu'il accuse.

Faut-il alors tout craindre ? Une dépendance peut être un bon choix. Vous dépendez de votre fournisseur d'électricité sans chercher à produire la vôtre. Le problème naît quand la dépendance est **forte, invisible et non choisie**.

## 34.4 Ce qu'un contrat doit contenir

Un juriste rédige. Vous devez savoir ce qu'il faut demander.

**Le niveau de service** (*service level agreement*). Il dit quoi mesurer, où, sur quelle période, et avec quelle conséquence. « Disponibilité de 99,5 % » autorise près de **44 heures** d'arrêt par an. Mesurée au mois, elle en autorise 3 h 40, ce qui est très différent si l'arrêt tombe un jour d'affluence. Précisez aussi ce qui n'est *pas* compté : les maintenances prévues cachent parfois la moitié des arrêts.

**Les pénalités.** Elles n'indemnisent presque jamais le dommage. Leur utilité est d'attirer l'attention du fournisseur. Une pénalité dérisoire est une autorisation tarifée. Une pénalité excessive est intégrée au prix, ou conduit le fournisseur à contester chaque incident au lieu de le réparer.

**Le droit de savoir** : incidents de sécurité sous un délai fixé, liste des sous-traitants et préavis de changement, rapports d'audit, accès aux journaux.

**Le droit de vérifier** : essais, visites, tests de sécurité, dans des conditions définies d'avance.

**La sortie** : format, délai, prix, durée d'assistance, effacement **prouvé**, et obligation de coopérer avec le successeur.

**La fin anticipée** : ce qui permet de partir, comme un changement de propriétaire, des manquements répétés ou la fin du produit.

Pour les services de traitement de données, notamment en nuage, le règlement européen sur les données encadre désormais le changement de fournisseur. Le contrat doit prévoir un préavis d'au plus deux mois et, sauf impossibilité technique justifiée, une transition d'au plus trente jours, puis une période de récupération des données d'au moins trente jours. À partir du 12 janvier 2027, les fournisseurs concernés ne peuvent plus facturer de frais de changement[^c34-data]. Ce droit facilite le départ. Il ne reconstitue pas une compétence que vous n'avez plus.

Dans les marchés publics informatiques, le cahier des clauses administratives générales dédié (CCAG-TIC) prévoit un plan de réversibilité, une vérification d'aptitude, puis une vérification de service régulier. Celle-ci s'observe en principe pendant trente jours[^c34-ccag]. Il ne s'applique que si le marché s'y réfère. Son idée mérite d'être reprise ailleurs : **on n'accepte pas un service le jour où il s'allume, mais après l'avoir vu fonctionner**.

## 34.5 Surveiller, ou faire confiance ?

Une première école contrôle tout : indicateurs, pénalités, audits. Une seconde construit une relation : des rencontres régulières, un intérêt commun, la transparence. La première reproche à la seconde sa naïveté. La seconde répond qu'un fournisseur traité en suspect ne signale plus rien.

L'observation qui départage est **ce que fait le fournisseur quand quelque chose tourne mal sans que vous puissiez le savoir**. S'il vous prévient, la relation fonctionne. Pour le découvrir, il n'est pas nécessaire d'attendre : pendant les essais, demandez-lui la liste de ses trois derniers incidents importants, et ce qu'il a changé. Orméa a répondu « aucun à signaler ». L'autre finaliste a envoyé deux pages. Vous avez choisi l'autre, et il s'appelle **Calyx**.

Le contrat et la relation ne jouent pas le même rôle. Le contrat sert le jour où la relation échoue. Entre-temps, c'est la relation qui fait avancer.

## 34.6 Une méthode : l'essai de sortie

La clause de réversibilité est la plus souvent signée et la moins souvent essayée. Faites-le **pendant le pilote**, quand le fournisseur est encore attentif.

1. Demandez la restitution complète, sans prévenir de la date plus de dix jours à l'avance.
2. Chronométrez.
3. Confiez le fichier à quelqu'un qui n'a pas participé au projet, avec la seule documentation fournie.
4. Demandez-lui de répondre à trois questions réelles : *quelles interventions sur l'hôpital X en mars ? quelle version sur la pompe Y ? qui a autorisé l'accès Z ?*
5. Notez ce qui manque. Ce sont en général les pièces jointes, l'historique des modifications et les liens entre les fiches.

Résultat de HELIOMED : restitution en six jours, deux questions sur trois résolues. L'identité de celui qui avait *autorisé* un accès n'était pas exportée. Calyx l'a ajoutée en trois semaines. Après la signature définitive, cela aurait été une évolution payante.

```mermaid
flowchart TD
    C["Clause de sortie signée"] --> E["Demander une restitution réelle,<br/>pendant le pilote"]
    E --> T["La confier à quelqu'un<br/>qui ne connaît pas l'outil"]
    T --> Q{"Répond-il à trois<br/>questions réelles ?"}
    Q -- non --> M["Noter ce qui manque,<br/>le faire ajouter avant la signature finale"]
    M --> E
    Q -- oui --> R["Noter la durée et le coût,<br/>refaire l'essai chaque année"]
```


*Avant la signature finale, ce qui manque est une condition. Après, c'est une évolution payante.*

**Là où la méthode se retourne.** Un petit client n'imposera rien à un géant du logiciel. Sa protection est ailleurs : exporter soi-même, régulièrement, et garder la possibilité de travailler quelques jours sans l'outil. C'est ce que fait Atelier Martin, en imprimant chaque vendredi le planning de la semaine suivante. Et attention au piège opposé : multiplier les fournisseurs pour ne dépendre d'aucun crée des coutures que personne ne surveille, et qui exigent plus de compétence interne encore.

## 34.7 Exercice : la pénalité

Un contrat d'hébergement coûte 10 000 € par mois. Il garantit 99,5 % de disponibilité, mesurée par an. Pénalité : 5 % de la facture mensuelle par tranche de 0,5 point manquante. Un arrêt de 30 heures survient le jour de la clôture comptable et coûte 80 000 € à l'entreprise. C'est le seul de l'année.

**À produire :** la pénalité due, trois corrections du contrat, et la question que le contrat ne règle pas.

??? success "Corrigé"

    Une année compte 8 760 heures. 30 heures représentent 0,34 %. La disponibilité est de **99,66 %** : l'engagement est tenu. **Pénalité : zéro.**

    Même à 99,0 %, la pénalité serait de 500 €.

    *Corrections.* Mesurer **par mois** : 30 heures sur 730 font une disponibilité de 95,9 %, très en dessous de l'engagement. Définir des **périodes critiques**, comme la clôture, avec un engagement propre. Ajouter une **durée maximale par incident** : quatre heures pour le rétablissement. On peut aussi prévoir un droit de résiliation après deux manquements graves.

    *Ce que le contrat ne règle pas :* comment l'entreprise fait-elle sa clôture sans ce système pendant trente heures ? Aucune pénalité ne répond à cela. C'est l'objet des chapitres 38, 39 et 77.

    Réclamer une indemnisation de 80 000 € est une piste juridique, limitée en général par la clause qui plafonne la responsabilité du fournisseur. Lisez cette clause avant de signer.

    **Erreur fréquente.** Négocier une pénalité plus forte sans changer la façon de mesurer.

## 34.8 À retenir

Une confirmation porte sur un fait vérifié, non sur un futur. La dépendance peut être technique, économique, de savoir ou de preuve, et la dernière est la plus discrète. La mesure choisie compte davantage que le taux affiché. Une clause de sortie qui n'a pas été essayée n'existe pas encore. Le contrat sert quand la relation échoue.

**Question de transfert.** Si votre principal fournisseur de sécurité fermait demain, qui saurait encore lire vos propres journaux ?

**Pour continuer.** Chapitre 40 pour la fin d'un système, chapitre 72 pour la maintenance par un tiers. [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) développe l'évaluation et les clauses de sécurité des fournisseurs.

**Bibliographie commentée.** *Décision de sanction :* l'avis de la PRA, pour son analyse de la lettre de SABIS. *Décision de justice :* le jugement de 2019, § 991 et 995. *Texte applicable :* le règlement sur les données, chapitre VI, à lire avec ses définitions, car tous les logiciels n'y entrent pas.

[^c34-tsb]: Prudential Regulation Authority, [*Final Notice, TSB Bank plc*](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-tsb-bank.pdf), décembre 2022.
[^c34-bates]: *Bates & Others v Post Office Limited (No 6: Horizon Issues)*, [2019] EWHC 3408 (QB), § 991-995.
[^c34-data]: Règlement (UE) 2023/2854 du 13 décembre 2023, articles 23 à 31, en particulier 25 et 29. [Texte](https://eur-lex.europa.eu/eli/reg/2023/2854/oj?locale=fr). Des exceptions existent, notamment pour certains services construits sur mesure.
[^c34-ccag]: Arrêté du 30 mars 2021 portant approbation du CCAG des marchés publics de techniques de l'information et de la communication, [articles 32 et 33](https://www.code-commande-publique.com/ccag-tic-2021-article-32) pour les vérifications. Les délais peuvent être modifiés par les documents du marché.

---
