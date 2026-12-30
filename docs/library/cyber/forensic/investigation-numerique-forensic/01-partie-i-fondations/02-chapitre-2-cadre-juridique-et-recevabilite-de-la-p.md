---
title: Chapitre 2 — Cadre juridique et recevabilité de la preuve
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 2.1 La preuve numérique en droit français

La preuve numérique est admissible en droit français, tant en matière pénale (Code de procédure pénale) qu'en matière civile et commerciale (Code civil, Code de commerce). Mais son admissibilité est conditionnée par trois principes fondamentaux qui guident toute la méthodologie forensic.

La **loyauté** porte sur la façon dont la preuve a été obtenue. La règle dépend de **qui** l'apporte, et c'est l'inverse de ce que l'on croit souvent :

| Qui produit la preuve | Devant quel juge | Preuve déloyale ou illicite |
|---|---|---|
| **Police, justice** | Pénal | Interdite : la procédure peut être annulée |
| **Particulier, entreprise victime** | Pénal | Pas écartée pour ce seul motif : le juge en apprécie la valeur, après débat contradictoire |
| **Employeur, partie privée** | Civil, prud'hommes | Admise seulement si elle est **indispensable** au droit à la preuve et si l'atteinte est **proportionnée** |

**Au pénal**, la preuve est libre (article 427 du Code de procédure pénale). La chambre criminelle juge de longue date qu'un juge ne peut pas écarter la pièce d'un particulier au seul motif qu'elle a été obtenue de façon déloyale. La limite est que l'autorité publique ne doit pas avoir participé, même indirectement, à son obtention.[^fo-loyaute]

**Au civil**, le revirement date du 22 décembre 2023, par un arrêt d'assemblée plénière.[^cass-2023] Une preuve déloyale n'y est plus écartée d'office, mais elle doit être indispensable et l'atteinte proportionnée. Cette ouverture ne dispense donc pas de la rigueur.

Il faut surtout retenir que **recevable ne veut pas dire licite**. L'entreprise qui s'introduit dans le serveur de l'attaquant pour récupérer ses données commet elle-même une infraction (article 323-1 du Code pénal), même si la pièce est versée au dossier.

L'**intégrité** garantit que la preuve n'a pas été altérée entre le moment de la collecte et le moment de la présentation. C'est le fondement de la chaîne de custody et du hashing : prouver qu'un fichier analysé est identique au fichier collecté, bit pour bit. Sans preuve d'intégrité, la partie adverse peut contester que la preuve a été modifiée — intentionnellement ou accidentellement.

Le **contradictoire** impose que la partie adverse puisse examiner, contester et faire contre-expertiser la preuve. C'est pourquoi la documentation méthodologique est aussi importante que l'analyse elle-même : il faut pouvoir expliquer exactement comment on a procédé, avec quels outils (nom, version, paramètres), et pourquoi, pour qu'un expert adverse puisse reproduire ou contester les résultats. Un rapport forensic techniquement brillant mais méthodologiquement opaque sera attaqué au contradictoire.

![Salle d’audience aux boiseries dorées et au plafond peint, avec des rangées de sièges vides](../../../../assets/investigation-numerique-forensic-cour-de-cassation.webp)

*La grand’chambre de la Cour de cassation, à Paris. La formation la plus solennelle, l’assemblée plénière, a fixé la règle du code de téléphone en 2022 et celle de la preuve déloyale en 2023. Image : AlphaGolf4, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Grand_chambre_de_la_Cour_de_cassation.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) (recadrée).*

## 2.2 Code de procédure pénale : perquisitions numériques

Les perquisitions numériques obéissent aux règles générales de la perquisition (autorisation judiciaire, présence de témoins, procès-verbal) adaptées au numérique. Les enquêteurs peuvent saisir les équipements informatiques ou, plus couramment dans la pratique actuelle, réaliser des copies forensic sur place (moins perturbant pour l'activité de l'entreprise). Les réquisitions (articles 60-1 et 77-1-1 du CPP) permettent d'obtenir des données auprès des fournisseurs de services (opérateurs télécom, hébergeurs, éditeurs SaaS, fournisseurs cloud) sans saisie physique.[^cpp-60-1] Les scellés numériques garantissent l'intégrité des supports saisis : le hash calculé au moment de la saisie est l'équivalent numérique du scellé physique apposé sur un sac de preuves.

L'accès aux données chiffrées est un enjeu croissant. L'article 434-15-2 du Code pénal punit le refus de remettre une convention de chiffrement (clé ou mot de passe) demandée par l'autorité judiciaire,[^cp-434-15-2] mais en pratique, si le suspect ne coopère pas et que la clé n'est pas récupérable par ailleurs, les données restent inaccessibles. D'où l'importance du dump mémoire à chaud (la clé de chiffrement BitLocker ou FileVault est en mémoire tant que le volume est déverrouillé).

Le cas le plus fréquent est celui du **code d'un téléphone**. L'assemblée plénière a jugé le 7 novembre 2022 que le code de déverrouillage peut être une « convention de déchiffrement » si l'appareil est équipé d'un moyen de cryptologie. Refuser de le donner après réquisition peut donc être un délit.[^fo-code] L'**accès au contenu** obéit à une autre règle. La Cour de justice de l'UE exige en principe, depuis le 4 octobre 2024, un contrôle préalable par un juge ou une autorité indépendante, sauf urgence justifiée. L'accès doit aussi être proportionné, et la personne informée dès que cela ne gêne plus l'enquête.[^fo-landeck]

La clé est parfois **détenue par un tiers**. Les clés de récupération BitLocker enregistrées dans un compte Microsoft peuvent être remises à la justice. Microsoft l'a fait pour trois ordinateurs dans une enquête du FBI révélée en janvier 2026, et dit recevoir une vingtaine de demandes par an.[^fo-bitlocker-fbi]

**Les données chez un prestataire étranger : e-evidence.** Depuis le 18 août 2026, le règlement (UE) 2023/1543 permet à un magistrat d'un État membre d'adresser une **injonction européenne de production** directement au représentant d'un fournisseur (messagerie, cloud, réseau social) situé dans un autre État.[^fo-eevid]

Le fournisseur dispose de 10 jours pour répondre, ou de 8 heures en urgence. Une **injonction de conservation** peut geler les données pendant 60 jours, le temps de préparer la demande. L'autorité compétente dépend de ce que l'on cherche : un procureur suffit pour identifier un abonné, il faut un juge pour le trafic et le contenu. La France n'avait pas terminé son adaptation à l'automne 2026.[^fo-eevid-fr]

> **Pour l'entreprise victime :** elle ne peut pas utiliser ces outils elle-même. Elle peut en revanche donner à l'enquêteur ce qui les rend efficaces : identifiants de compte exacts, adresses, horodatages en UTC, et la demande de gel la plus rapide possible.

## 2.3 L'expert judiciaire

L'expert judiciaire en informatique est un technicien inscrit sur la liste d'une cour d'appel, mandaté par un magistrat (juge d'instruction, juge civil, ou tribunal de commerce) pour réaliser une expertise technique. Son statut est régi par la loi du 29 juin 1971 et le décret du 23 décembre 2004.[^loi-1971]

L'expert reçoit une mission précise définie par le magistrat (par exemple : « déterminer si des données ont été exfiltrées du SI de la société X entre le 1er janvier et le 31 mars 2026, identifier les moyens utilisés, et chiffrer le préjudice »). Il est tenu par cette mission et ne peut pas la dépasser sans autorisation. Il doit respecter le contradictoire : les parties sont informées des opérations d'expertise, peuvent y assister (ou s'y faire assister par leur propre conseil technique), et peuvent soumettre des « dires » (observations écrites auxquelles l'expert doit répondre dans son rapport). Si une question sort de sa spécialité, l'expert peut recueillir l'avis d'un autre technicien, appelé « sapiteur ». Le rapport d'expertise est soumis au juge, qui reste libre de le suivre ou non (l'expertise est un avis technique, pas un jugement).

L'inscription sur la liste des experts exige une compétence technique reconnue et une formation à la procédure judiciaire. L'expert prête serment. Sa responsabilité professionnelle est engagée en cas de faute. Dans le contexte forensic, l'expert doit maîtriser à la fois la technique (acquisition, analyse, outils) et la procédure (chaîne de custody, documentation, rédaction pour le contradictoire).

**Trois situations à ne pas confondre :**

| | Désigné par | Contradictoire | Poids |
|---|---|---|---|
| **Expertise judiciaire** | Un juge | Obligatoire au civil ; aménagé au pénal | Le plus fort, sans lier le juge |
| **Expertise privée** | Une partie | Non | Une pièce parmi d'autres, à corroborer |
| **Constat** | Une partie, par un commissaire de justice | Non | Fait foi des constatations matérielles, pas de l'analyse |

Un expert inscrit que l'entreprise paie reste donc un **expert de partie**. Son inscription atteste sa compétence, pas sa neutralité dans ce dossier, et il ne sera en principe plus désigné par le juge dans la même affaire.

Le **commissaire de justice** (ex-huissier) est souvent le meilleur allié d'une acquisition privée. Il constate l'état du matériel, le numéro de série, l'empreinte calculée devant lui et la mise sous enveloppe scellée. L'analyse peut être discutée ensuite, mais l'état de départ ne l'est plus.

## 2.4 Chaîne de custody

La chaîne de custody (chain of custody) retrace le parcours complet d'une pièce à conviction numérique, de sa collecte à sa présentation. Elle répond à une question simple : qui a eu accès à cette preuve, quand, et qu'en a-t-il fait ?

Chaque manipulation est documentée : qui a acquis le support (nom, qualité, organisme), à quelle date et heure (horodatage précis, fuseau horaire explicite), avec quel outil (nom, version, paramètres), quel est le hash d'intégrité (MD5 + SHA-256 calculés immédiatement après l'acquisition), où le support est-il stocké (lieu physique, conditions de sécurité), qui l'a transporté (nom, date, moyen de transport), et qui l'a analysé (nom, dates, outils utilisés).

Une rupture dans la chaîne de custody — un moment où la preuve n'était pas sous contrôle documenté — permet à la partie adverse de contester son intégrité. C'est la différence entre une preuve et un simple fichier. Le formulaire de chaîne de custody est en Annexe E.

> **Bonne pratique :** Même en investigation interne (sans perspective judiciaire immédiate), respecter les principes de la chaîne de custody dès le départ. La raison est pragmatique : de nombreuses investigations internes basculent en judiciaire quand l'ampleur des faits est révélée. Si les preuves ont été collectées sans rigueur au début, elles sont inexploitables devant un tribunal — et l'entreprise a perdu sa chance de judiciariser.

## 2.5 Recevabilité de la preuve numérique

Pour qu'une preuve numérique soit acceptée par un tribunal, plusieurs conditions cumulatives doivent être remplies : **authenticité** (la preuve est bien ce qu'elle prétend être — hash d'intégrité vérifié), **fiabilité** (la méthode de collecte et d'analyse est reconnue et reproductible — outils documentés, méthodologie explicite), **pertinence** (la preuve est en rapport avec les faits litigieux — hors sujet = irrecevable), **proportionnalité** (la collecte n'a pas été disproportionnée par rapport à l'enjeu — imager le disque du DG pour un conflit sur l'utilisation de la photocopieuse serait disproportionné), et **loyauté** (critère strict pour les enquêteurs, souple pour une partie privée, voir 2.1). En droit français, ces critères ne sont pas une liste de contrôle légale : le juge apprécie librement la valeur de la preuve. Ils disent surtout **sur quoi elle sera attaquée**.

Un rapport forensic parfaitement rédigé mais fondé sur une acquisition non documentée sera contesté. Un rapport fondé sur une acquisition impeccable mais dont les conclusions dépassent les constatations sera également contesté. La rigueur doit être de bout en bout.

## 2.6 Forensic judiciaire vs investigation interne : deux régimes

L'investigation interne (menée par l'entreprise elle-même ou un prestataire mandaté) et l'investigation judiciaire (menée sous mandat d'un magistrat) obéissent à des règles différentes. L'investigation interne n'a pas de pouvoir de réquisition (elle ne peut pas forcer un hébergeur AWS à communiquer les logs CloudTrail), elle est contrainte par le RGPD et le droit du travail (voir 2.7 et 2.8), mais elle bénéficie d'une flexibilité méthodologique plus grande (pas de scellés formels, pas de contradictoire obligatoire). L'investigation judiciaire dispose de pouvoirs étendus (perquisition, réquisition, scellés, mandat international) mais est soumise à un cadre procédural strict dont la violation entraîne la nullité des actes.

Le moment de la bascule est critique : quand les premiers résultats de l'investigation interne révèlent une infraction pénale (accès frauduleux — art. 323-1 CP, vol de données, abus de confiance, extorsion), l'entreprise doit décider si elle judiciarise (dépôt de plainte). À ce moment, les preuves collectées en interne doivent être exploitables judiciairement — d'où l'importance de la rigueur dès le début.

**Les délais qui courent dès la découverte :**

| Délai | Obligation | Texte |
|---|---|---|
| **24 h / 72 h / 1 mois** | Alerte, notification puis rapport à l'autorité (entités NIS 2) | Directive NIS 2 ; loi Résilience adoptée le 15 décembre 2026, décrets attendus |
| **72 h** | Notification à la CNIL si des données personnelles sont touchées | RGPD, article 33 |
| **72 h** | Plainte, condition pour être indemnisé par l'assurance cyber | Code des assurances, article L. 12-10-1 |

Le forensic alimente ces trois démarches alors qu'il n'a pas fini. On déclare ce que l'on sait, en marquant ce qui est provisoire, puis on complète.

## 2.7 RGPD et forensic

Le RGPD s'applique dès que l'investigation traite des données à caractère personnel — ce qui est presque toujours le cas (un dump de disque contient les fichiers personnels de l'utilisateur, un log contient des identifiants, un dump mémoire peut contenir des mots de passe en clair). La base légale la plus courante pour l'investigation forensic est l'intérêt légitime de l'entreprise à assurer la sécurité de son SI (article 6.1.f du RGPD).[^rgpd-6] La proportionnalité est essentielle : ne collecter que ce qui est nécessaire à l'investigation, ne conserver les données que le temps de l'investigation et de l'éventuelle procédure, et documenter la justification. Le DPO doit être impliqué dès le début de l'investigation.

## 2.8 Droit du travail et forensic interne

L'investigation forensic sur le poste d'un salarié est encadrée par le droit du travail et la jurisprudence de la chambre sociale de la Cour de cassation. Les grands principes : l'employeur peut accéder aux fichiers professionnels du salarié (présomption de caractère professionnel des fichiers sur le poste de travail de l'entreprise), mais les fichiers explicitement marqués « personnel » ou « privé » ne peuvent être ouverts qu'en présence du salarié ou après information (sauf si un événement particulier le justifie — menace sur la sécurité du SI).[^cnil-perso] La charte informatique de l'entreprise (si elle existe, a été communiquée, et est à jour) encadre l'utilisation des outils et les modalités de contrôle. En pratique, impliquer le juridique et le DPO avant toute investigation sur un poste de salarié est indispensable — une preuve obtenue de manière déloyale risque d'être écartée dans un contentieux disciplinaire : depuis 2023, elle n'est admise que si elle est indispensable à l'exercice du droit à la preuve et si l'atteinte portée aux droits du salarié est proportionnée (voir 2.1).

**La jurisprudence récente** a déplacé deux repères pour l'analyste. Le premier est que **les journaux sont des données personnelles**. Le 9 avril 2025, la chambre sociale a jugé qu'une adresse IP **interne**, tirée d'un fichier de journalisation, permet d'identifier indirectement un salarié. La réutiliser pour le sanctionner est un autre usage que celui prévu à la collecte : la preuve était illicite.[^fo-ip2025] Elle peut encore être admise si elle est indispensable et proportionnée.

Le second est que **la présomption de caractère professionnel se renverse**. En septembre 2026, la cour d'appel de Rouen a annulé une sanction fondée sur des SMS lus sur un smartphone professionnel : l'appareil séparait un espace personnel et un espace professionnel, la salariée pouvait croire le premier privé.[^fo-rouen]

En pratique, il faut écrire dans la charte et dans le registre des traitements que les journaux servent aussi aux enquêtes internes, et en informer les salariés. La collecte reste ciblée, et l'on n'ouvre pas les espaces personnels d'un appareil mobile sans avis juridique.

## 2.9 Normes internationales

Plusieurs normes encadrent les pratiques forensic. Les quatre normes ISO/IEC de la série 270xx suivent le déroulement d'une enquête, de la collecte au processus global ; d'autres, plus récentes ou plus générales, les complètent.

| Norme | Ce qu'elle couvre |
|---|---|
| **ISO/IEC 27037** (2012) | Identifier, collecter, acquérir, préserver. La référence de l'acquisition |
| **ISO/IEC 27041** (2015) | S'assurer que la méthode d'enquête est adaptée, donc la valider |
| **ISO/IEC 27042** (2015) | Analyser et interpréter |
| **ISO/IEC 27043** (2015) | Le processus d'enquête de bout en bout |
| **ISO 21043-3, -4 et -5** (2025) | Analyse, interprétation et rapport, pour toutes les sciences forensiques |
| **ISO/IEC 17025** | Compétence d'un laboratoire (accréditation) |

**ISO 27037** reste la plus utile au quotidien : elle dit comment manipuler un support, quand utiliser un write blocker, comment documenter. La série **ISO 21043** est la nouveauté. Elle donne un vocabulaire commun à la police scientifique et au numérique, et sa partie 3 renvoie à la 27037 pour la récupération des données.[^fo-21043]

Côté américain, le NIST a examiné en 2022 les bases scientifiques de la discipline (NISTIR 8354). Il conclut que les méthodes reposent sur l'informatique et sont fiables **quand elles sont bien appliquées**, mais qu'elles ne marchent pas dans tous les cas, et que la technique change vite. Exemple courant : une application mise à jour change son format, et l'outil n'affiche plus rien sans prévenir.[^fo-8354]

Ces normes ne sont pas obligatoires.[^iso-forensic] S'y référer dans un rapport aide pourtant à répondre à la question « pourquoi avez-vous procédé ainsi ? », et renforce la crédibilité de l'investigation, en France comme à l'international.

## 2.10 Fil rouge — MUSIC BOX : le cadrage juridique

> **🔬 MUSIC BOX — Épisode 2**
>
> Vendredi soir, 18h30. Claire appelle le directeur juridique de NovaPharma, Antoine Renard, et le DPO, Sandrine Leclerc.
>
> Questions immédiates : peut-on investiguer le poste de Julien Mallet ? Réponse : oui, c'est une investigation de sécurité sur un poste professionnel, pas une surveillance du salarié. La charte informatique autorise les contrôles de sécurité. Le DPO valide la base légale (intérêt légitime). Faut-il déposer plainte maintenant ? Pas encore — il faut d'abord comprendre l'étendue. Mais on préserve les preuves comme si on allait judiciariser.
>
> Le directeur juridique recommande d'engager une experte inscrite pour sécuriser la chaîne de custody dès le début. Élise Fournier (experte en informatique près la cour d'appel de Paris) sera sur site samedi 9h, avec un commissaire de justice qui dressera constat des acquisitions. Son rôle : superviser, garantir la chaîne de custody, et pouvoir expliquer la méthode si une plainte est déposée. Elle prévient d'emblée : ayant travaillé pour NovaPharma, elle ne pourra pas être l'experte du juge.
>
> Le compte à rebours est noté au tableau : 72 heures pour la plainte et pour la CNIL, à partir du moment où l'atteinte est établie.

[^cass-2023]: Cour de cassation, assemblée plénière, 22 décembre 2023, n° 20-20.648 : [texte de l'arrêt](https://www.dalloz-actualite.fr/document/cass-ass-plen-22-dec-2023-br-n-20-20648) et [commentaire du Club des juristes](https://www.leclubdesjuristes.com/societe/droit-et-justice/recevabilite-des-preuves-deloyales-une-petite-revolution-4422/).
[^cpp-60-1]: Code de procédure pénale, [article 60-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052970), Légifrance.
[^cp-434-15-2]: Code pénal, [article 434-15-2](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000032654251), Légifrance : trois ans d'emprisonnement et 270 000 € d'amende.
[^loi-1971]: [Loi n° 71-498 du 29 juin 1971](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000874942) relative aux experts judiciaires, Légifrance.
[^rgpd-6]: RGPD, [article 6](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2), texte publié par la CNIL.
[^cnil-perso]: CNIL, [les documents identifiés comme personnels sur un ordinateur professionnel](https://www.cnil.fr/fr/cnil-direct/question/ordinateur-professionnel-mon-employeur-peut-il-lire-les-documents-identifies).
[^iso-forensic]: ISO, fiches des normes [ISO/IEC 27037:2012](https://www.iso.org/standard/44381.html), [ISO/IEC 27042:2015](https://www.iso.org/standard/44406.html) et [ISO/IEC 27043:2015](https://www.iso.org/standard/44407.html).
[^fo-loyaute]: Dalloz actualité, [Loyauté de la preuve pénale, un concept de Protée](https://www.dalloz-actualite.fr/flash/loyaute-de-preuve-penale-un-concept-de-protee) ; Actu-Juridique, [l'extension des limites du droit à la preuve en droit pénal](https://www.actu-juridique.fr/droit-penal/lextension-des-limites-du-droit-a-la-preuve-au-detriment-du-principe-de-loyaute-de-la-preuve-en-droit-penal/).
[^fo-code]: Cour de cassation, assemblée plénière, 7 novembre 2022, n° 21-83.146 : [arrêt](https://www.dalloz-actualite.fr/document/cass-ass-plen-7-nov-2022-br-n-21-83146), [commentaire de la DAJ de Bercy](https://www.economie.gouv.fr/daj/le-refus-de-communiquer-le-code-de-deverrouillage-dun-telephone-portable-peut-constituer-un).
[^fo-landeck]: Cour de justice de l'UE, 4 octobre 2024, C-548/21, [communiqué de presse](https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-10/cp240171fr.pdf).
[^fo-bitlocker-fbi]: TechRepublic, [Microsoft Shared BitLocker Keys With FBI](https://www.techrepublic.com/article/news-microsoft-bitlocker-keys-fbi-privacy/), janvier 2026.
[^fo-eevid]: Parlement européen, [fiche du règlement (UE) 2023/1543](https://oeil.europarl.europa.eu/oeil/fr/document-summary?id=1754183).
[^fo-eevid-fr]: Club des juristes, [E-evidence : où en est la France ?](https://www.leclubdesjuristes.com/societe/numerique/e-evidence-ou-en-est-la-france-dans-lacces-aux-preuves-electroniques-17804/), octobre 2026.
[^fo-ip2025]: Cour de cassation, chambre sociale, 9 avril 2025, n° 23-13.159, [commentaire de CMS Francis Lefebvre](https://cms.law/fr/fra/legal-updates/exploitation-du-fichier-de-journalisation-informatique-a-des-fins-probatoires-les-conditions-posees-par-le-juge).
[^fo-rouen]: Cour d'appel de Rouen, [communiqué sur la décision du 24 septembre 2026](https://www.cours-appel.justice.fr/rouen/communique-de-la-cour-dappel-de-rouen-sur-une-decision-de-la-chambre-sociale-rendue-le-24).
[^fo-21043]: ISO, [ISO 21043-3:2025](https://www.iso.org/standard/72040.html), [ISO 21043-4:2025](https://www.iso.org/standard/72039.html) et [ISO 21043-5:2025](https://www.iso.org/standard/73896.html).
[^fo-8354]: NIST, [IR 8354, Digital Investigation Techniques: A NIST Scientific Foundation Review](https://doi.org/10.6028/NIST.IR.8354), 2022.

---
