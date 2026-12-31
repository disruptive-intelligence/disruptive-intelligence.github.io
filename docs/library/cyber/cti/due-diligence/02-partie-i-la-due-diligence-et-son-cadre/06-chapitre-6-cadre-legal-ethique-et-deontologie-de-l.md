---
title: Chapitre 6 — Cadre légal, éthique et déontologie de l'analyste
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie I — La due diligence et son cadre
  - index.md
---

**Objectifs.** Savoir mener une recherche dans le respect du RGPD ; distinguer ce qu'on peut obtenir légalement de ce qui est inaccessible ou interdit ; connaître les méthodes pénalement réprimées ; comprendre le régime des agents de recherches privées ; maîtriser les règles relatives au secret des affaires, à la loi de blocage, aux informations privilégiées et au droit de la concurrence ; mesurer les risques juridiques liés au contenu d'un rapport ; anticiper les risques d'une enquête à l'étranger ; adopter une déontologie professionnelle.

**Prérequis.** Chapitres 0.5, 0.6 et 1.

> 🎯 **Livrable du chapitre.** Une **note de conformité de mission** : base légale du traitement des données personnelles, catégories de données collectées et exclues, méthodes autorisées et interdites, règles de conservation, points de vigilance liés aux pays couverts.

## 6.1 Le RGPD appliqué à la due diligence

Une due diligence traite presque toujours des **données personnelles** : noms de dirigeants et d'actionnaires, parcours, mandats, mentions dans la presse, décisions de justice. Le règlement général sur la protection des données (RGPD) s'applique, même lorsque les informations sont publiques.

**Les principes à respecter :**

| Principe | Application en due diligence |
|---|---|
| **Base légale** | Le plus souvent l'**intérêt légitime** du commanditaire (prévenir un risque de corruption, éclairer une acquisition), ou une **obligation légale** (vigilance anti-blanchiment, évaluation des tiers au titre de Sapin II). L'intérêt légitime suppose une mise en balance avec les droits des personnes concernées |
| **Finalité** | Les données sont collectées pour une finalité déterminée (évaluer ce partenaire) et ne sont pas réutilisées à d'autres fins |
| **Minimisation** | Seules les données **nécessaires** à la finalité sont collectées : la vie familiale ou les loisirs d'un dirigeant ne sont pertinents que s'ils révèlent un conflit d'intérêts ou un lien avec une personne à risque |
| **Exactitude** | Les données inexactes doivent être corrigées ; d'où l'importance des statuts (✔, ◐, ○) |
| **Durée de conservation limitée** | Fixée à l'avance, proportionnée à la finalité et aux obligations légales |
| **Information des personnes** | En principe, la personne dont les données sont collectées indirectement doit être informée, sauf exception (notamment si l'information compromettrait gravement les objectifs du traitement) ; les exceptions doivent être justifiées et documentées |
| **Sécurité** | Accès restreint, stockage protégé, transmission sécurisée |

**Les données relatives aux infractions et condamnations** (article 10 du RGPD) font l'objet d'un régime très restrictif : leur traitement n'est permis que dans des cas prévus par le droit. En France, la loi Informatique et Libertés énumère les personnes qui peuvent les traiter. Pour l'analyste, la conséquence est double : ces informations doivent être traitées avec une **extrême prudence**, limitées à ce qui est strictement nécessaire, et leur base légale doit être vérifiée avec un juriste.

**L'analyse d'impact (AIPD).** Un traitement qui évalue systématiquement des personnes, à grande échelle ou avec des données sensibles, peut exiger une analyse d'impact préalable. C'est le cas, par exemple, d'un programme de filtrage de milliers de tiers.

**La collecte de données publiées en ligne.** La CNIL rappelle que des données accessibles sur internet ne sont pas pour autant libres de toute réutilisation : leur collecte, notamment automatisée (moissonnage), doit respecter les principes ci-dessus et les conditions d'utilisation des sites.

> ⚠️ **Piège.** Constituer un dossier exhaustif sur un dirigeant « au cas où ». C'est contraire au principe de minimisation, inutile pour la décision, et dangereux en cas de fuite ou de demande d'accès de la personne concernée.

## 6.2 Ce qu'on peut obtenir, et ce qu'on ne peut pas obtenir

| Information | Accessible légalement ? | Commentaire |
|---|---|---|
| Registres des sociétés, comptes déposés, annonces légales | Oui | Sources de base |
| Décisions de justice publiées | Oui, sous réserve des règles d'anonymisation et de réutilisation | L'open data des décisions de justice progresse, avec occultation de certaines données |
| Registre des bénéficiaires effectifs | Sous conditions (intérêt légitime) | Chapitre 3 |
| Presse et publications | Oui | Attention à la fiabilité et au droit d'auteur |
| Réseaux sociaux publics | Oui, avec proportionnalité | Ne jamais créer de faux profil ni demander l'accès à un compte privé sous une fausse identité |
| **Casier judiciaire d'un tiers** | **Non** | Le bulletin n° 3 n'est délivré qu'à la personne elle-même ; il peut lui être demandé directement dans certains contextes, avec son accord |
| **Données bancaires d'un tiers** | **Non** | Protégées par le secret bancaire |
| **Données de santé, opinions, religion, vie sexuelle** | **Non**, sauf cas très particuliers | Données sensibles au sens du RGPD |
| **Communications privées** (courriels, messageries) | **Non** | Secret des correspondances |
| Données issues de fuites publiées par des médias | Zone sensible | Voir 6.3 |

## 6.3 Les méthodes interdites

Certaines méthodes sont non seulement contraires à la déontologie, mais **pénalement réprimées**. Les utiliser expose l'analyste, son cabinet et le commanditaire, et rend les informations obtenues inutilisables ou toxiques.

| Méthode | Qualification pénale possible |
|---|---|
| Se faire passer pour quelqu'un d'autre (client, journaliste, recruteur, agent public) pour obtenir des informations | Usurpation d'identité, escroquerie, ou collecte déloyale de données personnelles selon les cas |
| Accéder à un système informatique sans autorisation, même avec un mot de passe trouvé ou un accès laissé ouvert | Accès ou maintien frauduleux dans un système de traitement automatisé de données (article 323-1 du Code pénal) |
| Acheter ou utiliser des données volées (bases piratées, documents dérobés) | Recel |
| Intercepter des communications, enregistrer une personne à son insu dans un lieu privé | Atteinte au secret des correspondances ou à la vie privée |
| Collecter des données par un moyen frauduleux, déloyal ou illicite | Collecte déloyale de données à caractère personnel (article 226-18 du Code pénal) |
| Rémunérer un salarié de la cible pour obtenir des informations internes | Corruption privée, violation du secret des affaires |
| Filature ou surveillance hors du cadre légal | Atteinte à la vie privée ; et activité réservée aux agents de recherches privées agréés |

**Le cas des fuites.** Des bases issues de fuites massives ont été publiées par des consortiums de journalistes après un travail éditorial (par exemple les bases d'entités offshore de l'ICIJ). Leur consultation à des fins de vérification est une pratique répandue, mais elle soulève des questions juridiques et éthiques : une information issue d'une fuite doit être traitée comme une **piste** à corroborer par d'autres sources, et jamais comme une preuve unique. À l'inverse, des données brutes volées et revendues sur des forums criminels ne doivent **jamais** être achetées ni utilisées.

> ⚠️ **Piège.** Penser qu'une méthode est acceptable parce qu'elle est « courante dans le métier ». Les juridictions ont condamné des cabinets d'enquête et leurs clients pour des pratiques de ce type. La légalité se vérifie méthode par méthode.

## 6.4 Le régime des agents de recherches privées

**Le principe.** En France, l'activité qui consiste, pour le compte d'un tiers, à **recueillir des informations ou renseignements destinés à des tiers en vue de la défense de leurs intérêts** relève du régime des **agents de recherches privées**, défini au livre VI du Code de la sécurité intérieure et contrôlé par le **Conseil national des activités privées de sécurité** (CNAPS). Elle exige un agrément pour le dirigeant, une autorisation d'exercice pour l'entreprise et une carte professionnelle pour les salariés concernés.

**La frontière avec l'intelligence économique.** L'intelligence économique n'est pas, en tant que telle, une profession réglementée : une tentative de réglementation adoptée en 2011 a été censurée par le Conseil constitutionnel. Mais un cabinet qui recueille, pour des clients, des informations sur des personnes ou des entreprises peut entrer dans le champ des recherches privées selon la nature de ses activités. La qualification doit être vérifiée avec un juriste.

**En pratique pour l'analyste :**

- vérifier le statut de son propre employeur et de tout prestataire auquel une partie de la mission est sous-traitée (notamment les enquêteurs locaux à l'étranger, soumis à leurs propres législations) ;
- s'assurer contractuellement que les sous-traitants respectent les mêmes règles de méthode ;
- refuser toute sous-traitance « sans questions » de recherches sensibles.

## 6.5 Secret des affaires, loi de blocage, informations privilégiées et concurrence

**Le secret des affaires**, protégé depuis la loi du 30 juillet 2018, couvre les informations qui ne sont pas généralement connues, qui ont une valeur commerciale du fait de leur caractère secret, et qui font l'objet de mesures de protection raisonnables. Obtenir une telle information de façon illicite engage la responsabilité de celui qui l'obtient et de celui qui l'utilise. Dans une mission collaborative, les informations reçues sont généralement couvertes par un **accord de confidentialité** qui en limite l'usage.

**La loi de blocage** (loi du 26 juillet 1968, dont la procédure a été précisée en 2022) interdit de communiquer à des autorités étrangères, ou en vue de procédures étrangères, certaines informations économiques, commerciales ou techniques sensibles en dehors des voies prévues (conventions d'entraide). Le **Service de l'information stratégique et de la sécurité économiques** (SISSE) en est le point d'entrée. Elle concerne l'analyste lorsqu'une mission a pour finalité, directe ou indirecte, une procédure ou une enquête étrangère.

**Les informations privilégiées.** Si la cible ou l'acquéreur est une société cotée, un projet d'acquisition constitue souvent une **information privilégiée** au sens du règlement européen sur les abus de marché. Les personnes qui en ont connaissance sont inscrites sur une liste d'initiés, ne doivent pas négocier les titres concernés ni communiquer l'information hors du cadre normal de leurs fonctions.

**Le droit de la concurrence.** Deux règles s'imposent dans une due diligence d'acquisition entre concurrents :

- **Pas d'échange d'informations commercialement sensibles** (prix, marges, clients, stratégie) en dehors d'un dispositif protégé : on recourt à une **clean team**, équipe restreinte (souvent des conseils externes) qui seule accède à ces informations et n'en restitue que des synthèses agrégées.
- **Pas de mise en œuvre anticipée** de l'opération (*gun-jumping*) avant les autorisations requises : l'acquéreur ne doit pas prendre le contrôle de fait de la cible pendant la due diligence.

## 6.6 Diffamation, loyauté de la preuve et sécurité juridique du rapport

**La diffamation** est l'allégation d'un fait précis qui porte atteinte à l'honneur ou à la considération d'une personne. Un rapport de due diligence est en principe confidentiel, mais il peut circuler, être produit en justice ou fuiter. Présenter comme établie une rumeur sur un dirigeant peut engager la responsabilité de l'analyste et de son cabinet. D'où la règle : **une piste n'est jamais écrite comme un fait**, et toute mention d'une procédure judiciaire précise son état (enquête, mise en examen, jugement, appel, condamnation définitive, relaxe).

**La dénonciation calomnieuse** sanctionne le fait de dénoncer à une autorité un fait que l'on sait totalement ou partiellement inexact.

**La loyauté de la preuve.** En matière civile, la Cour de cassation (assemblée plénière, 22 décembre 2023) admet désormais qu'une preuve obtenue de manière déloyale ou illicite puisse être produite, si elle est indispensable à l'exercice du droit à la preuve et si l'atteinte aux droits de l'autre partie est proportionnée. **Cette évolution ne rend pas licites les méthodes interdites** : leur auteur reste exposé à des poursuites pénales. Elle ne doit jamais servir de justification à une collecte illicite.

> ✅ **Bonne pratique.** Faire relire par un juriste tout passage d'un rapport qui met en cause nommément une personne physique, et formuler les constats sur le modèle : « Selon [source], datée de [date], [fait]. Nous n'avons pas pu confirmer ce point de manière indépendante. »

## 6.7 Enquêter à l'étranger

Chaque pays a ses propres règles sur la protection des données, les activités d'enquête et la sécurité nationale. Certaines juridictions présentent des risques particuliers :

- **La Chine** a adopté en 2021 une loi sur la protection des informations personnelles (PIPL) et a renforcé en 2023 sa législation contre l'espionnage. Plusieurs cabinets de due diligence étrangers y ont fait l'objet de perquisitions en 2023. Toute recherche sur des entités chinoises doit être conçue avec ces risques à l'esprit, notamment pour les collaborateurs et correspondants locaux.
- **La Russie** et d'autres pays assimilent facilement la collecte d'informations économiques à des atteintes à la sécurité de l'État.
- **De nombreux pays** exigent une licence pour exercer une activité d'enquête.

**La protection des sources humaines** est une responsabilité morale autant que juridique : une personne qui a parlé à un enquêteur ne doit jamais pouvoir être identifiée à partir du rapport.

## 6.8 La déontologie de l'analyste

| Principe | Application concrète |
|---|---|
| **Indépendance** | Refuser une mission si un lien avec la cible ou un concurrent compromet l'objectivité ; signaler tout conflit d'intérêts |
| **Objectivité** | Chercher autant les éléments favorables que défavorables ; ne pas « charger » ou « blanchir » une cible pour satisfaire le client |
| **Confidentialité** | Protéger les informations du client et de la cible ; ne jamais les réutiliser pour une autre mission |
| **Prudence face aux accusations** | Distinguer allégation, procédure et condamnation ; rappeler la présomption d'innocence |
| **Proportionnalité** | Limiter les recherches à ce qu'exige la décision |
| **Limites de compétence** | Dire ce qu'on ne sait pas faire, et recommander un expert |
| **Refus de mission** | Refuser une mission dont la finalité réelle est illégitime : surveiller un journaliste, un lanceur d'alerte, un syndicaliste, ou une personne dans un litige privé |

## Le fil rouge

> 🧵 **Fil rouge — jeudi 29 octobre 2026.** Léa, pressée d'avancer sur Tejo, propose deux idées. La première : appeler le standard de Tejo en se présentant comme une cliente potentielle, pour obtenir le nom du « partenaire angolais ». La seconde : collecter automatiquement les profils publics de tous les salariés de Tejo sur un réseau professionnel, pour repérer des départs récents.
>
> Karim refuse la première sans discussion : « Mentir sur ton identité pour obtenir une information, c'est exactement ce qu'on ne fait jamais. Ça peut être pénal, ça exposerait Vercors, et ça rendrait l'information inutilisable. Le nom du partenaire, on le demandera en data room : c'est une due diligence collaborative. »
>
> Sur la seconde, il nuance : « L'idée est bonne, la méthode non. Collecter 268 profils, c'est disproportionné. Ce dont on a besoin, c'est de savoir si des personnes clés sont parties : le directeur financier, le directeur commercial export, le responsable de la conformité s'il existe. On regarde ces quelques profils manuellement, on note les sources, et on ne garde que ce qui sert la question. » Léa rédige la note de conformité de la mission, que Claire Vasseur signe avant le lancement des recherches.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Croire qu'une donnée publique est libre de toute contrainte | Appliquer le RGPD : finalité, minimisation, conservation |
| Utiliser une méthode « courante » sans en vérifier la légalité | Vérifier chaque méthode ; refuser le mensonge sur l'identité, l'intrusion, le recel |
| Traiter une information issue d'une fuite comme une preuve | La considérer comme une piste à corroborer |
| Écrire une rumeur comme un fait dans un rapport | Respecter les statuts et préciser l'état des procédures |
| Sous-traiter des recherches à l'étranger sans contrôle | Vérifier le statut et les méthodes des sous-traitants |
| Échanger des informations sensibles entre concurrents pendant une due diligence | Recourir à une clean team |

## Bonnes pratiques

- ✅ **P0** — Rédiger une note de conformité avant toute mission sensible : base légale, données collectées et exclues, méthodes, conservation.
- ✅ **P0** — Ne jamais mentir sur son identité, ne jamais accéder à un système sans autorisation, ne jamais acheter de données volées.
- ✅ **P0** — Préciser systématiquement l'état d'une procédure judiciaire mentionnée.
- ✅ **P1** — Faire relire par un juriste les passages mettant en cause des personnes physiques.
- ✅ **P1** — Vérifier contractuellement les méthodes des sous-traitants, en France et à l'étranger.
- ✅ **P2** — Former régulièrement les équipes aux évolutions du droit (RGPD, CNIL, jurisprudence).

## Limites

Le droit encadre la recherche de façon stricte : certaines informations resteront inaccessibles à l'analyste, même si elles seraient décisives. Il faut l'accepter et le **dire** dans le rapport : « Ce point ne peut être vérifié par des moyens légaux à notre disposition ; il pourrait l'être par [entretien avec la direction, déclaration du tiers, audit contractuel]. »

## Exercice guidé

> 📝 **Exercice.** Pour chaque proposition, indiquez si elle est acceptable, acceptable sous conditions, ou interdite.
>
> 1. Consulter les comptes déposés d'une société cible.
> 2. Demander à un ancien salarié de la cible, contacté sur un réseau professionnel, de transmettre des documents internes contre rémunération.
> 3. Interroger un ancien salarié sur son expérience générale de l'entreprise, en se présentant clairement comme enquêteur mandaté par un client non nommé.
> 4. Utiliser un identifiant de la cible trouvé dans une base de mots de passe piratés pour consulter son extranet fournisseurs.
> 5. Rechercher, dans la base offshore publiée par un consortium de journalistes, le nom d'une société écran actionnaire de la cible.
> 6. Conserver indéfiniment le dossier sur les dirigeants d'une cible après l'abandon du projet.

**Corrigé.**

1. **Acceptable** : source publique, dans le cadre de la finalité.
2. **Interdit** : risque de violation du secret des affaires, de corruption privée et de recel ; obligations de confidentialité de l'ancien salarié.
3. **Acceptable sous conditions** : identité professionnelle transparente, pas de sollicitation d'informations confidentielles, protection de la source, minimisation des données.
4. **Interdit** : accès frauduleux à un système informatique et usage de données volées.
5. **Acceptable sous conditions** : la base a été publiée par des médias ; l'information obtenue est une **piste** à corroborer par des sources indépendantes.
6. **Interdit** : contraire au principe de durée de conservation limitée ; le dossier doit être supprimé ou anonymisé selon la politique de conservation, sauf obligation légale contraire.

## Synthèse

- Le **RGPD** s'applique aux données publiques : base légale, finalité, minimisation, exactitude, conservation limitée, sécurité.
- Les données relatives aux **condamnations** sont soumises à un régime très restrictif.
- Certaines méthodes sont **pénalement réprimées** : usurpation d'identité, intrusion informatique, recel de données, collecte déloyale.
- Les activités de **recherches privées** sont réglementées ; le statut de chaque intervenant doit être vérifié.
- **Secret des affaires**, **loi de blocage**, **informations privilégiées** et **droit de la concurrence** encadrent les missions sensibles.
- Un rapport peut engager la responsabilité de son auteur : **une piste n'est jamais un fait**.
- L'enquête à l'étranger obéit aux lois locales et peut exposer les personnes.

## Auto-évaluation

1. Quelle base légale fonde le plus souvent une due diligence d'intégrité au regard du RGPD ?
2. Pourquoi ne peut-on pas obtenir le casier judiciaire d'un dirigeant tiers ?
3. Qu'est-ce qu'une clean team et quand y recourir ?
4. La jurisprudence de décembre 2023 sur la preuve déloyale autorise-t-elle les méthodes d'enquête illicites ?
5. Dans quels cas faut-il refuser une mission ?

*Réponses : (1) l'intérêt légitime, ou une obligation légale pour certains dispositifs ; (2) parce que le bulletin n° 3 n'est délivré qu'à la personne elle-même ; (3) une équipe restreinte qui seule accède aux informations sensibles lors d'une opération entre concurrents ; (4) non : elle concerne la recevabilité de la preuve en matière civile, et l'auteur de la collecte illicite reste exposé pénalement ; (5) lorsque la finalité réelle est illégitime (surveiller un journaliste, un lanceur d'alerte, un syndicaliste) ou lorsqu'un conflit d'intérêts compromet l'objectivité.*

---

## Point d'étape de la Partie I — Qualifier juridiquement les dossiers Vercors

**Objectif.** Vérifier que vous savez situer une situation réelle dans les cadres juridiques étudiés et en tirer les conséquences méthodologiques. Durée indicative : trois heures.

### Les éléments du dossier

Reprenez les informations sur Vercors et les dossiers 1 à 4 présentées dans l'en-tête du cours et dans les épisodes du fil rouge des chapitres 0.1 à 6. Pour rappel :

- **Vercors** : ETI française, 3 200 salariés dont 1 900 en France, 740 M€ de chiffre d'affaires, filiales notamment aux États-Unis et au Maroc.
- **Tejo Fluidos** : société portugaise, 41 M€ de chiffre d'affaires, un contrat public en Angola payé en dollars avec un « partenaire local », 31 % du chiffre d'affaires réalisé avec ce client.
- **Caspian Gate Trading FZE** : distributeur en zone franche aux Émirats, actionnaire au nom proche d'une personne inscrite sur la liste européenne, avance de 180 000 dollars payée par une société de Hong Kong, commandes de composants potentiellement sensibles.
- **Seri Maju** : fonderie malaisienne, audit social de 2024 insuffisant, travailleurs migrants ; Vercors importe aussi des joints en caoutchouc naturel.
- **M. El Amrani** : consultant marocain, 8 % de commission sur un marché public, paiement à Dubaï.

### Les questions

1. Vercors est-elle assujettie à Sapin II ? À la loi de 2017 sur le devoir de vigilance ? À la CSRD ? Justifiez.
2. Pour chacun des quatre dossiers, indiquez les régimes juridiques en jeu (anticorruption, anti-blanchiment, sanctions, vigilance, règlements visant les produits) et les points de rattachement étrangers.
3. Pour chaque dossier, proposez un mode d'accès et un niveau de profondeur, en justifiant.
4. Identifiez, dans les épisodes du fil rouge, deux situations où une méthode envisagée aurait été illégale ou disproportionnée, et la méthode correcte.
5. Quelles échéances réglementaires des douze prochains mois Vercors doit-elle surveiller ?

### Corrigé

**1. Assujettissements.**

- **Sapin II : oui.** Plus de 500 salariés et plus de 100 M€ de chiffre d'affaires, au niveau de la société tête de groupe et du groupe.
- **Loi de 2017 : non.** Moins de 5 000 salariés en France et moins de 10 000 dans le monde.
- **CSRD : dans le champ**, sous réserve de la transposition de la directive Omnibus I : plus de 1 000 salariés et plus de 450 M€ de chiffre d'affaires.
- **CSDDD révisée : non** (moins de 5 000 salariés et moins de 1,5 Md€).
- **Effet de cascade** : oui, via les constructeurs automobiles.

**2. Régimes par dossier.**

| Dossier | Régimes | Rattachements étrangers |
|---|---|---|
| Tejo | Anticorruption (contrat public angolais, partenaire local) ; responsabilité du successeur ; due diligence d'acquisition | Portugal (droit de la cible), États-Unis (paiement en dollars), Angola |
| Caspian Gate | Sanctions (actionnaire proche d'une personne listée, risque de détournement, CHPL) ; anti-blanchiment (paiement par un tiers de Hong Kong) ; anticorruption (évaluation du tiers au titre de Sapin II) | Émirats, Hong Kong, régime américain (règle des affiliés au 10 novembre 2026, dollars), Asie centrale |
| Seri Maju et joints | Vigilance par effet de cascade ; règlement travail forcé (décembre 2027) ; EUDR pour les joints en caoutchouc (30 décembre 2026) si les codes douaniers sont visés | Malaisie |
| M. El Amrani | Anticorruption (intermédiaire, marché public, commission élevée, paiement dans un pays tiers) ; anti-blanchiment (compte à Dubaï) ; éventuel paiement en stablecoins d'un client (chapitre 34) | Maroc, Émirats ; régime américain si paiements en dollars |

**3. Mode d'accès et niveau.**

- **Tejo** : collaboratif (data room) pour l'ensemble ; volet discret pour l'intégrité des fondateurs et du partenaire angolais ; niveau complet.
- **Caspian Gate** : documentaire et collaboratif (questionnaire, passeport de l'actionnaire, utilisateurs finaux) ; niveau **renforcé** au minimum.
- **Seri Maju** : collaboratif (audit, documents) complété par des sources indépendantes ; niveau renforcé sur les indicateurs de travail forcé.
- **M. El Amrani** : collaboratif (contrat, justification économique) et discret (liens avec des agents publics) ; niveau **renforcé**, voire investigation.

**4. Méthodes.**

- Se présenter comme cliente auprès de Tejo (chapitre 6) : **interdit** ; méthode correcte : demande en data room.
- Collecter les profils de tous les salariés (chapitre 6) : **disproportionné** ; méthode correcte : examen ciblé des personnes clés.
- (Accepté aussi) Conclure à une correspondance de sanctions sur un nom proche (chapitre 4) : **erreur d'analyse** ; méthode correcte : comparer les données d'identification.

**5. Échéances, telles que Léa les connaît en octobre 2026.** Réapplication prévue de la règle américaine des affiliés (10 novembre 2026) ; application de l'EUDR (30 décembre 2026) ; transposition de la CSRD révisée (au plus tard le 19 mars 2027) ; adoption éventuelle d'un 22e paquet de sanctions et de suivants ; application de l'AMLR (10 juillet 2027), qui modifiera les exigences de ses banques ; règlement travail forcé (14 décembre 2027).

### Grille d'évaluation

| Critère | Points |
|---|---|
| Assujettissements exacts et justifiés | 4 |
| Régimes et rattachements identifiés pour chaque dossier | 6 |
| Modes d'accès et niveaux cohérents avec le risque | 4 |
| Méthodes illégales ou disproportionnées repérées et corrigées | 3 |
| Échéances datées et pertinentes | 3 |
| **Total** | **20** |

**Seuil de validation : 14/20.** Les erreurs les plus fréquentes sur cet exercice sont : croire Vercors soumise à la loi de 2017, oublier l'EUDR pour les joints, et ne pas identifier le rattachement américain par le dollar.

---
