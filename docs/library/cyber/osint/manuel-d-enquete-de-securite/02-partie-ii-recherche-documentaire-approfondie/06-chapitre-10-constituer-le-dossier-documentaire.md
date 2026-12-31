---
title: Chapitre 10 — Constituer le dossier documentaire
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie II — Recherche documentaire approfondie
  - index.md
---

Un dossier n'est pas une pile de résultats. C'est une construction qui permet à un lecteur de remonter de chaque phrase à la pièce qui la soutient. Ce chapitre réunit les outils : fiche source, journal, matrice de traçabilité, chronologie consolidée et liste des incertitudes.

## 10.1 La fiche source

Chaque pièce importante reçoit une fiche courte.

> **Fiche DOC-009**
>
> **Nature.** Procès-verbal d'assemblée de Cobaltine Conseil.
>
> **Date du document.** 15 décembre 2023. **Date d'obtention.** 27 janvier 2026, à 10 h 40.
>
> **Provenance.** Actes déposés au registre national, téléchargés depuis le site officiel.
>
> **Auteur et intérêt.** La société elle-même. Document juridique, rédigé pour organiser la succession.
>
> **Ce qu'il établit.** Démission à effet du 31 décembre 2023 ; trente actions conservées à cette date.
>
> **Ce qu'il n'établit pas.** Le sort des actions après cette date.
>
> **Empreinte du fichier.** Conservée dans l'inventaire.
>
> **Suite.** Question adressée au candidat le 28 janvier.

La rubrique « ce qu'il n'établit pas » demande un effort. Elle contient pourtant l'essentiel de l'analyse. C'est elle qui a conduit à l'acte de cession.

## 10.2 Le journal de recherche

Le journal raconte ce que l'on a fait, dans l'ordre, y compris les impasses.

| Date et heure | Source | Requête | Résultat | Décision |
|---|---|---|---|---|
| 26 janv., 9 h 05 | Annuaire des entreprises | Cobaltine Conseil | Une société, numéro relevé | Consulter les actes |
| 27 janv., 10 h 30 | Registre national | Numéro de Cobaltine | Fiche et neuf actes | DOC-008 et DOC-009 |
| 27 janv., 11 h 15 | BODACC | « Alexandre Martin », rénovation | Homonyme né en 1978 | Écarté, détail non conservé |
| 27 janv., 14 h 00 | BOAMP | Cobaltine, Orvane | Un avis de mai 2025 | DOC-012 |
| 27 janv., 15 h 20 | HAL | Nom et Arcadine | Aucun résultat | Chercher des actes de colloque |
| 28 janv., 9 h 10 | Moteur de recherche | Arcadine et « responsable des essais » | Colloque de juin 2022 | DOC-007 |
| 28 janv., 10 h 10 | Archives du Web | Page « équipe » d'Arcadine, 2021 | Fonction occupée par un tiers en septembre | Attendre l'attestation |

Quatre colonnes sur cinq se remplissent en quelques secondes. La dernière oblige à réfléchir. Un journal sans décisions est une promenade.

La troisième ligne montre une bonne pratique. L'information écartée est mentionnée, avec le motif, mais le détail concernant une autre personne **n'est pas conservé**. On garde la preuve d'avoir vérifié, sans archiver la vie d'un inconnu.

## 10.3 La matrice de traçabilité

La matrice relie chaque information à son origine, à son statut et à la confiance qu'on lui accorde.

| Référence | Information | Origine | Statut | Confiance |
|---|---|---|---|---|
| DOC-001 | Direction des essais depuis 2021 | Candidat | Déclaré | Partiellement exact |
| DOC-003 | Diplôme délivré le 25 septembre 2015 | École | Vérifié | Élevée |
| DOC-005 | Emploi chez Bastelle, septembre 2016 à août 2020 | Employeur | Vérifié | Élevée |
| DOC-006 | Intérim le 2 novembre 2021, nomination le 1er mars 2022 | Employeur | Vérifié | Élevée |
| DOC-008 | Changement de président déposé le 18 mars 2024 | Registre | Vérifié à la date de consultation | Élevée |
| DOC-011 | Complément de prix jusqu'au 30 juin 2028 | Acte remis | Vérifié | Élevée |
| DOC-012 | Cobaltine, cotraitant d'Orvane | Avis public | Vérifié, confirmé par les achats | Élevée |
| ANA-01 | Risque de conflit d'intérêts | DOC-011 et DOC-012 | Hypothèse | Forte, à soumettre |

La dernière ligne porte une autre référence. **ANA** signale une analyse, **DOC** une pièce. Cette simple différence de préfixe empêche une interprétation de prendre, au fil des copies, l'apparence d'un document. L'annexe K contient la matrice vierge, prête à être recopiée.

## 10.4 La chronologie consolidée

La chronologie réunit ce qui est établi, en indiquant la pièce. Elle remplace le parcours déclaré comme base du rapport.

| Date | Événement | Pièce |
|---|---|---|
| 25 septembre 2015 | Diplôme d'ingénieur | DOC-003 |
| 5 octobre 2015 – 30 juin 2016 | Dorsale Études, ingénieur d'essais | DOC-004 |
| 5 septembre 2016 – 28 août 2020 | Bastelle Ingénierie, ingénieur d'études puis ingénieur systèmes (2018) | DOC-005 |
| Octobre 2017 – 31 décembre 2023 | Présidence de Cobaltine Conseil | DOC-008, DOC-009 |
| Depuis le 14 septembre 2020 | Arcadine Systèmes | DOC-006 |
| 2 novembre 2021 | Intérim de responsable des essais | DOC-006 |
| 1er mars 2022 | Nomination comme responsable des essais | DOC-006, DOC-007 |
| 14 février 2025 | Cession des actions, avec complément de prix | DOC-011 |
| Mai 2025 | Marché attribué au groupement Orvane et Cobaltine | DOC-012 |
| 30 juin 2028 | Dernière échéance du complément | DOC-011 |

En la relisant, on remarque un fait nouveau. De 2017 à 2023, le candidat présidait une société tout en étant salarié ailleurs. Ses employeurs le savaient-ils ? La question est raisonnable, puisqu'un contrat peut l'exiger. Elle reste limitée : on lui demande s'il avait une autorisation, sans en faire une affaire. Il présentera un avenant signé par Bastelle et un accord d'Arcadine.

Une chronologie sert à cela. Elle fait apparaître des **simultanéités** que des documents lus séparément ne montrent pas.

## 10.5 Tenir la liste des incertitudes

On ouvre, dès le premier jour, un tableau de ce que l'on ignore.

| Incertitude | Importance pour la décision | Comment la réduire | État |
|---|---|---|---|
| Sort des trente actions | Forte | Demander l'acte | Résolue |
| Début réel de la fonction de direction | Moyenne | Attestation | Résolue |
| Deux mois de 2016 | Faible | Question en entretien | Résolue |
| Chiffre d'affaires futur de Cobaltine | Moyenne | Impossible à connaître | Assumée |
| Intentions du contact étranger | Moyenne | Hors de nos moyens, à signaler | Transmise |

Les deux dernières lignes resteront ouvertes. Un dossier où tout est résolu doit éveiller un doute : soit l'affaire était très simple, soit quelqu'un a cessé de se poser des questions.

## 10.6 Nommer et ranger

Un dossier se retrouve grâce à des règles ennuyeuses. Un nom de fichier contient la référence, la date du document et sa nature : `DOC-009_2023-12-15_proces-verbal.pdf`. On évite « PV Martin def2 bis ». On ne met pas d'information sensible dans le nom, car il apparaît dans des sauvegardes, des journaux et des aperçus.

L'arborescence tient en cinq dossiers : `01_mandat`, `02_pieces`, `03_travail`, `04_rapport`, `05_cloture`. Le troisième est destiné à disparaître. Le cinquième contient la preuve que le troisième a disparu.

On ne modifie jamais une pièce d'origine. On travaille sur une copie. Si l'on doit masquer une information avant de transmettre, on crée une nouvelle version, on **vérifie** que le texte a réellement été supprimé et n'est pas simplement couvert d'un rectangle noir, puis on note l'opération.

## 10.7 Un rapport documentaire intermédiaire

Avant l'entretien, Salomé remet à Bruno Tessier une page d'étape. Elle ne contient aucune conclusion sur la personne. Elle fixe ce que l'on sait et prépare les questions.

> **ESI-2026-001 — Point documentaire au 30 janvier 2026**
>
> **Confirmé.** Diplôme (DOC-003). Emplois chez Dorsale, Bastelle et Arcadine (DOC-004 à DOC-006). Mandat dans Cobaltine d'octobre 2017 au 31 décembre 2023 (DOC-008, DOC-009).
>
> **Précisé.** Fin de l'emploi chez Dorsale en juin 2016 et non en août. Fonction de responsable des essais exercée par intérim en novembre 2021, puis à titre définitif en mars 2022.
>
> **À expliquer.** Trente actions de Cobaltine détenues au 31 décembre 2023, alors que la déclaration indique « aucun lien ». Autorisation d'activité secondaire entre 2017 et 2023.
>
> **Relations d'Orvane.** Cobaltine est cotraitante jusqu'en mai 2028 (DOC-012). Fennel répond à une consultation. Estuaire n'a aucune relation avec nous.
>
> **Écarté.** Un homonyme, sans incidence. Aucun détail conservé.
>
> **Suite.** Entretien le 4 février. Aucune recherche complémentaire d'ici là.

Bruno y répond par une seule question : « Pourquoi parles-tu de l'homonyme ? » Bonne remarque. Le lecteur n'en a pas besoin, et la mention pourrait éveiller une curiosité inutile. La ligne quittera le rapport et restera dans le journal.

## 10.8 Conserver, puis détruire

On distingue trois ensembles. Les **pièces utiles** au rapport suivent sa durée de conservation. Les **notes de travail** disparaissent un mois après la décision. Les **résultats écartés** ne laissent qu'une ligne au journal.

On vérifie l'intégrité des fichiers importants par leur empreinte, selon la méthode décrite au tome III. On limite les droits d'accès. On prévoit la date de destruction **le jour de l'ouverture** et l'on en confie la responsabilité à quelqu'un. Un dossier que personne n'est chargé de détruire est encore là dix ans plus tard.

## 10.9 Relire à deux

La relecture croisée obéit à un protocole de vingt minutes. Le relecteur ne connaît pas la conclusion. Il reçoit la matrice et les pièces. Il choisit cinq lignes, dont **la plus importante** et **la plus ennuyeuse**. Pour chacune, il ouvre la pièce, lit le passage et compare. Il cherche ensuite une information du dossier qui ne figure pas dans la matrice. Il termine par une question : « Qu'est-ce qui m'aurait gêné, si j'étais la personne ? »

Les erreurs découvertes se trouvent presque toujours dans les lignes ennuyeuses. On vérifie dix fois le montant qui fait débat. On ne vérifie jamais la date du premier emploi.

## 10.10 Exercice

**Mission.** Voici un extrait de rapport rédigé trop vite : « Mme Vidal a quitté Solvène en mars 2023 après un différend. Elle possède encore des intérêts dans une société concurrente. Son expérience de direction est surestimée. » Réécrivez-le pour qu'il soit traçable. Inventez les références nécessaires.

**Corrigé possible.** « Le certificat de travail indique une fin de contrat le 31 mars 2023 (DOC-004). Nous n'avons pas recherché la raison du départ, sans rapport avec le mandat. Le registre mentionne Mme Vidal comme associée de la société Orsena au 12 janvier 2026 (DOC-007). Le service des achats indique que cette société répond aux mêmes consultations que la nôtre (DOC-009). La fiche de poste remise par l'intéressée décrit l'encadrement de trois personnes (DOC-005) ; son curriculum vitæ mentionne "une équipe de dix" (DOC-001). Interrogée le 20 janvier, elle précise avoir inclus sept prestataires (ENT-01). »

**Ce que la réécriture change.** Le « différend » a disparu, parce qu'il était sans source et sans utilité. Les « intérêts » sont devenus une participation datée. Le reproche est devenu une différence expliquée. Le lecteur peut maintenant se faire sa propre opinion.
