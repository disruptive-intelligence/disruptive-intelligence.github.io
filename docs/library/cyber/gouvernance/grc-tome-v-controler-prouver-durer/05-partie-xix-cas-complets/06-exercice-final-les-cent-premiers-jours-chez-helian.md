---
title: Exercice final — Les cent premiers jours chez Hélianthe
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XIX — Cas complets
  - index.md
---

*Temps conseillé : une journée, ou quatre séances de deux heures. Livrables : une carte des obligations, cinq risques, un plan de cent jours, une note d'une page à la direction et dix minutes d'oral. Entreprise, personnes et documents sont fictifs.*

L'exercice réunit les cinq tomes. Il ressemble à ce que l'on vous demandera vraiment : peu de temps, des pièces qui se contredisent, et une direction qui veut savoir quoi décider.

## La demande

**Hélianthe Santé**, à Dijon, exploite un laboratoire d'analyses médicales réparti sur 14 sites et vend à d'autres laboratoires un service en ligne de transmission de résultats, *HéliaNet*. 620 salariés, 71 millions d'euros de chiffre d'affaires, 52 millions de bilan. La directrice générale, **Inès Carpentier**, vous reçoit le premier jour.

> « Un hôpital nous demande un certificat ISO 27001 avant la fin de l'année, sinon il part. Mon directeur informatique dit que tout va bien. Notre assureur m'a envoyé soixante questions. Et l'on me parle de NIS 2 à chaque dîner. J'ai 300 000 euros cette année, pas un de plus. Dites-moi par quoi commencer, et ce que je dois signer. »

## Le dossier

**Pièce 1. L'hôpital.** Il représente 6,2 millions d'euros par an. Son courrier demande « une certification ISO 27001 ou, à défaut, un engagement daté accompagné de preuves ». Il rappelle que le contrat prévoit une alerte sous 24 heures en cas d'incident.

**Pièce 2. L'architecture.** HéliaNet tourne chez un hébergeur lyonnais, **Nuvéa**. Son certificat ISO 27001 est valide. Son certificat HDS a expiré il y a cinq semaines. Nuvéa écrit : « Renouvellement en cours, simple formalité. »

**Pièce 3. Les sauvegardes.** Tableau de bord entièrement vert depuis quatorze mois. Aucun procès-verbal de restauration. Le même compte d'administration gère les serveurs et les sauvegardes.

**Pièce 4. Le registre des risques.** Un fichier de 187 lignes, modifié pour la dernière fois il y a vingt-six mois. Dix-neuf lignes « critiques ». Propriétaire de chacune : « DSI ».

**Pièce 5. L'assureur.** À la question « La double authentification protège-t-elle tous les accès à distance ? », le directeur informatique a préparé la réponse « Oui ». L'extraction de l'annuaire montre 611 comptes protégés sur 655. Parmi les 44 autres se trouvent trois comptes d'administrateurs et celui du mainteneur des automates.

**Pièce 6. Les automates.** Trente et un appareils d'analyse, dont neuf sur un système qui ne reçoit plus de correctifs. Le fabricant se connecte quand il le souhaite. Une panne de deux jours, l'an dernier, a retardé 3 400 résultats.

**Pièce 7. Un incident.** Il y a neuf jours, une secrétaire a envoyé à un laboratoire client un fichier contenant les résultats de 212 patients d'un **autre** client. Le destinataire l'a signalé le lendemain et affirme l'avoir supprimé. Le directeur informatique note : « Erreur humaine, clos. » Le délégué à la protection des données l'apprend par vous.

**Pièce 8. Un devis.** « Plateforme de conformité, certification garantie en trois mois », 118 000 euros la première année, puis 84 000 euros par an.

**Pièce 9. L'équipe.** Vous, un technicien à mi-temps volontaire, et une responsable qualité, **Maud Reynier**, qui fait vivre l'accréditation du laboratoire depuis onze ans. Personne ne lui a encore parlé de sécurité.

**Pièce 10. Le calendrier.** La déclaration à l'assureur est due dans douze jours. Le comité de direction se réunit dans trois semaines. L'hôpital attend une réponse dans un mois. Un nouveau client important doit rejoindre HéliaNet dans dix semaines.

## Le travail demandé

1. Triez les pièces : ce qui exige une action **aujourd'hui**, cette semaine, ce trimestre.
2. Dressez la **carte des obligations** : texte, rôle d'Hélianthe, première conséquence, ce qui reste à vérifier.
3. Rédigez **cinq risques** complets, avec un propriétaire qui n'est pas la DSI par défaut.
4. Choisissez la réponse à l'hôpital.
5. Répartissez les **300 000 euros**.
6. Écrivez le **plan de cent jours**, avec une preuve par action.
7. Rédigez la **note d'une page** pour Inès Carpentier : ce qu'elle doit décider et signer.
8. Préparez dix minutes d'oral et vos réponses à trois objections.

??? success "Corrigé commenté — les urgences et les obligations"

    **Aujourd'hui.**

    L'incident de la pièce 7 n'est pas clos. Des données de santé de 212 personnes ont été communiquées à un tiers non autorisé. Hélianthe agit ici pour le compte de laboratoires clients : elle est en principe **sous-traitante** et doit prévenir le laboratoire concerné dans les meilleurs délais. C'est lui, responsable de traitement, qui apprécie la notification à la CNIL et l'information des patients. Neuf jours ont passé. On prévient le jour même, avec les faits et le retard, sans l'excuser. On demande au destinataire une confirmation écrite de suppression, et l'on inscrit la violation au registre. Si Hélianthe est elle-même responsable pour une partie des patients, son propre délai de 72 heures est à examiner avec le délégué.

    On suspend aussi la réponse à l'assureur. « Oui » est faux. Une déclaration inexacte peut se retourner contre l'assuré au pire moment.

    **Cette semaine.**

    Les trois comptes d'administrateurs reçoivent la double authentification. L'accès du mainteneur s'ouvre sur demande. Un essai de restauration est lancé. Nuvéa reçoit une demande écrite : date d'expiration, organisme, état du renouvellement, activités couvertes. Héberger des données de santé pour le compte de tiers sans certificat valide n'est pas une formalité.

    **La carte des obligations.**

    | Texte | Rôle d'Hélianthe | Première conséquence | À vérifier |
    |---|---|---|---|
    | RGPD | Responsable pour ses patients, sous-traitante pour HéliaNet | Registres distincts, alerte des clients | Les contrats, service par service |
    | NIS 2 et loi Résilience | Plus de 250 salariés, secteur de la santé, activité en ligne : probablement entité **essentielle** | Direction impliquée, notification, mesures | Activité exacte, entité juridique, règlement d'exécution pour le service en ligne |
    | HDS | Cliente d'un hébergeur, et peut-être hébergeuse pour ses propres clients | Certificat de Nuvéa, chaîne des acteurs | Le rôle exact d'Hélianthe dans HéliaNet |
    | Contrat de l'hôpital | Fournisseur | 24 heures pour alerter | Définition d'un incident |
    | Contrat d'assurance | Assurée | Réponses exactes | Exclusions, délai de déclaration |
    | Accréditation du laboratoire | Titulaire | Un système de management existe déjà | Ce qui se réutilise |

    La dernière ligne vaut de l'or. Maud Reynier sait tenir des documents, des audits internes, des actions correctives et une revue de direction. La moitié du travail d'organisation existe déjà.

??? success "Corrigé commenté — les risques et la réponse à l'hôpital"

    **Cinq risques.**

    1. *Parce que les sauvegardes dépendent du même compte que les serveurs et n'ont jamais été restaurées, un rançongiciel pourrait empêcher de rendre des résultats pendant plusieurs semaines.* Propriétaire : directrice des opérations médicales. Critique.
    2. *Parce que l'envoi des résultats repose sur une sélection manuelle, une erreur pourrait de nouveau révéler des résultats à un tiers.* Propriétaire : responsable du service HéliaNet. Élevé. Il s'est déjà réalisé.
    3. *Parce que neuf automates ne sont plus corrigés et que le fabricant y accède librement, une attaque contre ce dernier pourrait arrêter la production d'analyses ou en fausser.* Propriétaire : directeur technique du laboratoire. Élevé. L'exactitude du résultat compte plus que l'arrêt.
    4. *Parce que le certificat de l'hébergeur a expiré, nous pourrions devoir déplacer le service, perdre des clients ou répondre d'un manquement.* Propriétaire : directrice générale. Élevé.
    5. *Parce qu'un client représente 6,2 millions d'euros et attend une preuve de sécurité, une réponse vague pourrait nous coûter près de 9 % de nos ventes.* Propriétaire : directrice commerciale. Élevé. 6,2 ÷ 71 = 8,7 %.

    Les 187 lignes ne sont pas jetées. On les archive, on relit les dix-neuf critiques en deux heures, et l'on repart de vingt lignes vivantes.

    **La réponse à l'hôpital.** Promettre un certificat dans l'année est dangereux. Une organisation de 620 personnes sans registre vivant, sans audit interne et sans restauration prouvée a besoin en général de douze à dix-huit mois. Le courrier laisse une porte ouverte : « un engagement daté accompagné de preuves ».

    On propose : un périmètre, **HéliaNet et son support** ; une date d'audit de certification dans quatorze mois ; trois preuves dès maintenant (double authentification, procès-verbal de restauration, procédure d'alerte en 24 heures) ; un point trimestriel. On ajoute ce que l'hôpital lira avec le plus d'attention : ce qui n'est pas encore fait.

    **Le devis.** Un organisme sérieux ne garantit pas une certification, et un outil ne prend pas les décisions à la place de la direction. Il coûterait plus du tiers du budget pour documenter des mesures qui n'existent pas. On décline poliment, et l'on y revient dans un an si le tableur ne suffit plus.

??? success "Corrigé commenté — le budget, les cent jours et la note"

    **Une répartition possible des 300 000 euros.**

    | Poste | Montant | Ce que l'on obtient |
    |---|---:|---|
    | Sauvegarde isolée, essais de restauration | 62 000 € | Le premier risque baisse |
    | Cloisonnement des automates, accès du fabricant sur demande | 58 000 € | Le troisième aussi |
    | Contrôle automatique des envois de résultats | 34 000 € | L'incident ne se reproduit pas |
    | Surveillance des postes et des serveurs, jour et nuit | 66 000 € | Détection |
    | Test d'intrusion de HéliaNet | 18 000 € | Une preuve pour les clients |
    | Accompagnement ISO 27001, audit interne | 32 000 € | Le projet avance |
    | Réserve : changement d'hébergeur, imprévu | 30 000 € | De la liberté |
    | **Total** | **300 000 €** | |

    D'autres répartitions se défendent. Trois principes, non : les mesures qui protègent les patients passent avant les documents, une réserve existe, et chaque poste est relié à un risque.

    **Cent jours.**

    | Période | Action | Preuve |
    |---|---|---|
    | Jours 1 à 10 | Clients prévenus, comptes protégés, réponse exacte à l'assureur, première restauration | Courriers, extraction, procès-verbal |
    | Jours 11 à 30 | Comité de direction : périmètre, appétence, budget, propriétaires des risques | Relevé de décisions |
    | Jours 31 à 60 | Sauvegarde isolée, automates cloisonnés, clauses de Nuvéa, contrôle des envois | Essai de suppression refusé, schéma, avenant |
    | Jours 61 à 80 | Formation de la direction, exercice sur table, procédure de 24 heures | Présences, trois actions |
    | Jours 81 à 100 | Analyse d'écart ISO, plan de quatorze mois, point avec l'hôpital | Classeur, feuille de route |

    L'arrivée du nouveau client, en semaine dix, dépend de trois conditions écrites : hébergement en règle, contrôle des envois en service, restauration réussie. Sans elles, on reporte. Cette phrase doit être dite **maintenant**, pas en semaine neuf.

    **La note, en résumé.**

    > **Objet : trois décisions et une signature avant le 20.**
    >
    > Des résultats de 212 patients ont été envoyés au mauvais laboratoire il y a neuf jours. Le client concerné est prévenu. Nous ne savons pas encore si nous saurions redémarrer après une attaque : le premier essai a lieu jeudi.
    >
    > **Je vous demande de décider :** 1. d'engager HéliaNet vers la certification en quatorze mois, et de le dire ainsi à l'hôpital ; 2. de répartir les 300 000 euros selon le tableau joint ; 3. de n'accueillir le nouveau client que si trois conditions sont remplies.
    >
    > **Je vous demande de signer** la réponse exacte à l'assureur, avec les 44 comptes restants et leur date de correction.
    >
    > **Ce que j'ignore :** si Nuvéa retrouvera son certificat, et sous quel délai. Je vous propose une solution de remplacement dans trois semaines.

    **Trois objections.**

    *« Si nous disons la vérité à l'assureur, la prime va monter. »* Peut-être. Une prime payée pour une garantie contestable coûte plus cher.

    *« Le directeur informatique dit que tout va bien. »* Il dit ce que montrent ses tableaux. Nous vérifierons ensemble jeudi, et je préfère qu'il annonce lui-même le résultat.

    *« Pourquoi pas le certificat en trois mois ? »* Parce qu'un auditeur demandera des preuves d'une année de fonctionnement plus vite que nous ne saurions les produire. Un échec se voit davantage qu'un délai annoncé.

    **Le piège général.** Commencer par ISO 27001, puisque c'est la question posée. La demande de la directrice porte sur un certificat. Son problème porte sur des patients, une preuve et une décision.

??? success "Grille d'évaluation sur 100"

    | Critère | Points |
    |---|:---:|
    | L'incident des 212 patients est rouvert et le bon acteur est prévenu | 15 |
    | La réponse fausse à l'assureur est arrêtée | 10 |
    | La carte distingue les rôles et signale ce qui est incertain | 15 |
    | Les risques sont des phrases complètes, avec de vrais propriétaires | 15 |
    | La réponse à l'hôpital est honnête et exploitable | 10 |
    | Le budget relie chaque euro à un risque et garde une réserve | 10 |
    | Chaque action du plan a une preuve | 10 |
    | La note demande des décisions, en une page | 10 |
    | L'expérience de Maud Reynier est utilisée | 5 |

    À partir de 70, vous pouvez conduire une mission accompagnée. À partir de 85, défendez-la devant quelqu'un qui n'est pas du métier. S'il comprend et pose une bonne question, vous avez réussi.
