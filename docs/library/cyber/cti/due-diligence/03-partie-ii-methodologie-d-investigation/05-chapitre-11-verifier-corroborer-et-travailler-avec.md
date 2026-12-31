---
title: Chapitre 11 — Vérifier, corroborer et travailler avec des informations incomplètes
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — Méthodologie d'investigation
  - index.md
---

**Objectifs.** Évaluer la qualité d'une information selon sa source, sa date et son contexte ; obtenir une corroboration réellement indépendante ; distinguer les homonymes ; gérer les translittérations ; vérifier les chiffres ; traiter les contradictions ; classer chaque élément et lui attribuer un niveau de confiance ; tester des hypothèses de façon structurée ; mesurer la couverture informationnelle ; constituer un dossier de preuves fiable et reproductible.

**Prérequis.** Chapitres 0.6, 8, 9 et 10.

> 🎯 **Livrable du chapitre.** Un **registre des preuves** pour une mission, où chaque constat porte sa source, sa date de publication et de consultation, sa capture archivée, son empreinte numérique, sa cote et son statut.

## 11.1 Évaluer la qualité d'une information

Trois questions s'appliquent à toute information :

**Qui l'affirme ?** Une source a-t-elle un accès direct au fait (un registre, un témoin, la partie elle-même) ou le rapporte-t-elle de seconde main ? A-t-elle un intérêt ? A-t-elle été fiable par le passé ?

**Quand ?** La date de l'information n'est pas celle de la publication, ni celle de la consultation. Un article de 2026 peut reprendre un fait de 2019. Un registre consulté aujourd'hui peut refléter une situation déclarée il y a trois ans et jamais mise à jour.

**Dans quel contexte ?** Une citation sortie de son contexte, un chiffre dont on ignore le périmètre (groupe ou société, hors taxes ou toutes taxes), une photo d'illustration réutilisée changent le sens d'une information.

**Remonter à la source primaire.** Pour toute information matérielle, l'analyste remonte la chaîne : l'article cite une décision, on cherche la décision ; la base cite un registre, on consulte le registre ; le communiqué cite un contrat, on demande le contrat.

## 11.2 La corroboration réellement indépendante

Deux sources ne se corroborent que si elles ont eu **accès au fait par des voies indépendantes**.

**Le piège de la boucle d'information** (*circular reporting*) : un fait inexact est publié par une source, repris par un deuxième média, puis par une base commerciale, puis par un troisième média qui cite la base. Quatre sources concordantes, mais une seule origine.

**Comment le détecter :**

- comparer les **formulations** : des phrases identiques ou très proches trahissent une origine commune ;
- comparer les **dates** : la première publication est-elle l'origine de toutes les autres ?
- vérifier les **citations de sources** à l'intérieur de chaque document ;
- chercher les **détails** que seule une source indépendante pourrait connaître.

> 💡 **Exemple de vraie corroboration.** Un changement d'actionnaire figure au registre chypriote (source officielle), est mentionné dans les comptes annuels de la société (source déclarative distincte) et est confirmé par un acte notarié en data room (document primaire). Trois voies d'accès indépendantes : statut ✔.

## 11.3 Homonymes, translittération et vérification des chiffres

**Les homonymes** sont la première cause d'erreur grave en due diligence sur les personnes. Un nom ne suffit **jamais** à identifier une personne. Il faut des **identifiants forts** :

| Identifiant | Force | Commentaire |
|---|---|---|
| Date de naissance complète | Forte | Souvent disponible dans les registres de sociétés et les listes de sanctions |
| Numéro d'identification national ou de passeport | Très forte | Rarement accessible publiquement |
| Lieu de naissance, nationalité | Moyenne | Utile en combinaison |
| Adresse | Moyenne | Change dans le temps |
| Mandats sociaux (sociétés dirigées) | Moyenne à forte | Permet de relier une personne à un parcours |
| Photo | Variable | À utiliser avec prudence (ressemblances, images anciennes) |
| Nom seul | **Faible** | Jamais suffisant |

**La règle** : une information défavorable n'est attribuée à une personne qu'en présence d'**au moins deux identifiants concordants** et d'**aucun identifiant discordant**. À défaut, le statut reste ◐ ou ○.

**La translittération** est la transcription d'un nom d'une écriture dans une autre. Un même nom russe ou kazakh peut s'écrire de plusieurs façons en caractères latins selon le système de translittération, la langue de destination (français, anglais, allemand) ou l'époque du document. Un nom chinois peut apparaître en caractères chinois, en transcription pinyin, ou dans d'anciennes transcriptions. Un nom arabe connaît de nombreuses variantes. Un nom portugais ou espagnol composé peut être abrégé de plusieurs façons.

> ✅ **Bonne pratique.** Pour chaque personne étudiée, établir en début de recherche une **fiche de variantes** : toutes les graphies plausibles, l'écriture d'origine, les diminutifs et les formes abrégées. Cette fiche alimente les recherches et le filtrage (chapitre 21).

**Vérifier les chiffres.** Avant d'utiliser un chiffre, quatre contrôles : l'**ordre de grandeur** (chapitre 0.4) ; l'**unité** et la **devise** (milliers ou millions, euros ou dollars) ; le **périmètre** (société ou groupe, activité totale ou segment) ; la **date** (exercice, situation à une date donnée).

## 11.4 Traiter les contradictions

Deux sources qui se contredisent ne sont pas un échec : c'est souvent une information. Avant de choisir, il faut chercher l'**explication** de l'écart :

| Cause fréquente | Exemple |
|---|---|
| Dates différentes | Effectif au 31 décembre contre effectif moyen de l'année |
| Périmètres différents | Société contre groupe ; France contre monde |
| Définitions différentes | Effectif salarié contre effectif incluant l'intérim |
| Erreur de reprise | Base commerciale qui confond deux homonymes |
| Information intéressée | Communiqué qui embellit, concurrent qui dénigre |
| Changement réel non encore enregistré | Cession d'actions signée mais non déclarée |

**La règle** : documenter la contradiction, son explication probable, et le choix retenu. Si aucune explication ne s'impose, ne pas trancher arbitrairement : présenter les deux versions, avec leurs cotes, et indiquer comment lever l'incertitude.

## 11.5 Classer chaque élément et lui attribuer un niveau de confiance

Chaque élément du dossier reçoit une **nature** et un **statut** :

| Nature | Définition |
|---|---|
| **Fait** | Élément établi par une ou plusieurs sources (statut ✔ si corroboré) |
| **Estimation** | Valeur calculée ou extrapolée à partir de faits et d'hypothèses explicites |
| **Hypothèse** | Explication plausible, non établie (statut ◐ ou ○) |
| **Inconnue** | Question à laquelle les sources disponibles ne permettent pas de répondre |

Les **inconnues** doivent figurer dans le dossier au même titre que les faits. Une inconnue matérielle (« l'identité des bénéficiaires effectifs de l'actionnaire chypriote reste inconnue ») est un constat à part entière.

Le **niveau de confiance** d'une conclusion s'exprime avec un vocabulaire normalisé, présenté en détail au chapitre 36 : par exemple « quasi certain », « très probable », « probable », « possible », « peu probable ». L'important est de l'utiliser de façon **constante** dans tout le rapport.

## 11.6 Tester ses hypothèses de façon structurée

**Chercher activement ce qui contredit son hypothèse.** C'est le remède principal au biais de confirmation (chapitre 0.6). Pour chaque hypothèse importante, l'analyste se demande : *si mon hypothèse était fausse, que devrais-je observer ?*, puis il cherche ces éléments.

**L'analyse des hypothèses concurrentes.** Cette méthode consiste à lister **toutes** les hypothèses plausibles, puis à confronter chaque élément du dossier à chacune d'elles. On s'intéresse surtout aux éléments **incompatibles** avec une hypothèse, plutôt qu'à ceux qui la confirment (un élément peut être compatible avec plusieurs hypothèses à la fois).

> 💡 **Exemple.** Pourquoi le contrat d'Okavango Consultores ne comporte-t-il pas d'annexe de prestations ?
>
> | Élément | H1 : simple négligence administrative | H2 : prestations réelles mais mal documentées | H3 : rémunération sans contrepartie réelle, servant à rémunérer un tiers |
> |---|---|---|---|
> | Commission de 9 % proportionnelle au marché | Compatible | Compatible | Compatible |
> | Paiement « sur tout compte désigné » | Peu compatible | Peu compatible | **Compatible** |
> | Contrat consultable seulement en salle physique | Peu compatible | Compatible | Compatible |
> | Aucune facture détaillée fournie | Compatible | **Incompatible** si les prestations étaient réelles et importantes | Compatible |
>
> H3 n'est pas démontrée, mais c'est l'hypothèse la moins contredite par les éléments disponibles. Les vérifications à mener (identité des propriétaires d'Okavango, comptes bénéficiaires, réalité des prestations) visent précisément à départager H2 et H3.

**L'analyse chronologique** (chapitre 9) aide aussi à tester les hypothèses : une cause doit précéder son effet.

## 11.7 Travailler avec des informations incomplètes

Une grande partie des due diligences porte sur des entreprises non cotées, dans des pays où l'information publique est rare. Il faut savoir travailler avec ce qui manque.

**Évaluer la couverture informationnelle.** Pour chaque question, l'analyste indique les sources consultées, les sources inaccessibles, et la part de la question couverte. Une grille simple suffit : couverture **bonne** (sources primaires disponibles et concordantes), **partielle** (sources secondaires ou incomplètes), **faible** (indices isolés), **nulle**.

**Utiliser des indicateurs indirects.** Lorsqu'une donnée manque, on peut l'approcher par des indicateurs indirects, en le disant clairement :

| Donnée manquante | Indicateur indirect possible | Limite |
|---|---|---|
| Chiffre d'affaires d'une société sans comptes publiés | Effectif × chiffre d'affaires moyen par salarié du secteur | Très approximatif |
| Volume d'activité d'un exportateur | Données douanières des pays importateurs | Couverture partielle |
| Taille d'un site | Imagerie, nombre de places de parking, nombre d'offres d'emploi | Indices, pas mesures |
| Santé financière | Délais de paiement, inscriptions de privilèges, rotation des fournisseurs | Signaux, pas preuves |

**Savoir ne pas conclure.** Une absence de données n'autorise pas à inventer une conclusion. Lorsque les sources ne permettent pas de répondre, la bonne formulation est : « Les sources accessibles ne permettent pas de conclure sur ce point. Pour lever cette incertitude, il faudrait [document, déclaration, entretien, vérification sur place]. » Cette phrase est un **résultat**, pas un échec.

## 11.8 Le registre des preuves

Le **registre des preuves** est le tableau qui relie chaque constat du rapport à ses sources. Il rend la mission **reproductible** et **défendable**.

| Champ | Contenu |
|---|---|
| Identifiant | Numéro unique de la preuve |
| Constat lié | Référence du constat dans le rapport |
| Source | Nom, type (registre, presse, data room, entretien) |
| Adresse ou référence | URL, cote du document en data room, référence du compte rendu |
| Date de publication | Date à laquelle l'information a été publiée ou le document établi |
| Date de consultation | Date et heure de la consultation |
| Capture | Nom du fichier d'archive (capture d'écran, PDF, page archivée) |
| Empreinte numérique | Empreinte du fichier archivé (par exemple SHA-256) |
| Cote | Fiabilité de la source et crédibilité de l'information (A1 à F6) |
| Statut | ✔, ◐, ○ |
| Analyste | Qui a collecté et qui a vérifié |
| Commentaire | Contradictions, limites, éléments en attente |

## 11.9 Archiver et dater les éléments

**Date de publication et date de consultation** doivent toujours être distinguées. Une page web peut changer après sa consultation ; un registre peut être mis à jour ; un article peut être corrigé ou supprimé.

**L'archivage** se fait au moment même de la consultation :

- **capture** de la page entière (et pas seulement de la partie visible), avec l'adresse et la date affichées ;
- **enregistrement** au format PDF ou dans un service d'archivage public, qui fournit une adresse permanente ;
- **téléchargement** des documents originaux (PDF, tableurs) plutôt que de simples captures ;
- **calcul d'une empreinte numérique** (une suite de caractères calculée à partir du contenu du fichier) au moment de l'archivage : si le fichier est modifié ensuite, l'empreinte change, ce qui permet de prouver son intégrité.

> 💡 **Exemple.** Sous Linux ou macOS, la commande `sha256sum capture_registre_2026-11-20.pdf` affiche l'empreinte SHA-256 du fichier ; sous Windows, la commande PowerShell `Get-FileHash capture_registre_2026-11-20.pdf` donne le même résultat. L'empreinte est reportée dans le registre des preuves.

Des outils spécialisés de capture automatique des sessions de recherche existent ; ils facilitent ce travail, mais ne dispensent pas de vérifier que les éléments matériels sont bien archivés.

## 11.10 Documenter les éléments contestables et non vérifiés

Certains éléments resteront contestables ou non vérifiés : une allégation de presse que personne n'a confirmée, une déclaration d'une source humaine, une information issue d'une fuite. Ils ont leur place dans le dossier, à trois conditions :

1. leur **statut** est clairement indiqué (◐ ou ○) ;
2. leur **source** et ses limites sont décrites ;
3. les **démarches tentées** pour les vérifier, et leur résultat, sont documentées.

**La reproductibilité** est le test final : un autre analyste, partant du registre des preuves, doit pouvoir retrouver chaque élément et comprendre comment chaque conclusion a été atteinte.

## 11.11 Nos propres biais

L'enquêteur est lui-même un risque. Quand toute l'entreprise veut l'affaire, chaque signal trouve une excuse. C'est le biais de confirmation, aggravé par les sommes déjà dépensées. Trois habitudes le contiennent. On écrit les points rédhibitoires au départ. On confie à une personne sans intérêt dans le dossier le rôle de contradicteur. On évite enfin que celui dont la prime dépend de la signature soit celui qui valide, conflit d'intérêts que l'AFA cite expressément.[^afa-guide-5]

Un autre biais joue en sens inverse. On soupçonne plus volontiers une société parce que son pays, le nom de son dirigeant ou son accent nous sont étrangers. Le pays est un critère de vigilance, l'origine d'une personne n'en est pas un. Écarter quelqu'un sur ce motif est une discrimination, et c'est aussi une faute de méthode.

## Le fil rouge

> 🧵 **Fil rouge — vendredi 20 novembre 2026.** En recherchant le fondateur de Tejo, **António Marques Ribeiro**, Léa trouve un article de 2015 d'un quotidien de Porto : « António Marques Ribeiro condenado por fraude fiscal ». Elle est sur le point de l'inscrire comme signal d'alerte majeur.
>
> Karim lui demande d'appliquer la règle des identifiants. Le registre portugais des sociétés indique que le fondateur de Tejo est né en 1958 à Setúbal. L'article de 2015 précise que le condamné, « empresário de 41 anos », dirige une entreprise de construction à Braga. 41 ans en 2015 signifie une naissance vers 1974. Deux identifiants discordants (âge, ville, secteur) et aucun concordant au-delà du nom.
>
> Léa inscrit dans le registre des preuves : « Article [référence], publié le … 2015, consulté le 20/11/2026, archivé, empreinte … Cote B2 pour le fait de la condamnation. Attribution au fondateur de Tejo : **écartée**, identifiants discordants (âge, ville, secteur). » Elle ajoute la variante « Ribeiro, António M. » à la fiche de variantes et poursuit ses recherches.
>
> Karim conclut : « Tu viens d'éviter d'écrire dans un rapport qu'un homme est un fraudeur fiscal. C'est la compétence la plus importante du métier. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Attribuer une information à une personne sur la base du nom | Exiger au moins deux identifiants concordants et aucun discordant |
| Compter des reprises comme des sources indépendantes | Remonter à l'origine de chaque information |
| Trancher arbitrairement une contradiction | Chercher l'explication et documenter le choix |
| Combler un vide par une supposition | Écrire l'inconnue et ce qu'il faudrait pour la lever |
| Confondre date de publication et date de consultation | Les relever toutes les deux |
| Archiver après coup | Archiver au moment de la consultation, avec empreinte numérique |

## Bonnes pratiques

- ✅ **P0** — Ne jamais attribuer une information défavorable à une personne sans identifiants concordants.
- ✅ **P0** — Archiver et dater chaque élément matériel au moment de sa consultation.
- ✅ **P0** — Écrire les inconnues matérielles comme des constats.
- ✅ **P1** — Établir une fiche de variantes de noms pour chaque personne et entité.
- ✅ **P1** — Appliquer l'analyse des hypothèses concurrentes aux questions décisives.
- ✅ **P1** — Tenir un registre des preuves complet et reproductible.
- ✅ **P2** — Évaluer et indiquer la couverture informationnelle de chaque question.

## Limites

La vérification a un coût : toutes les informations ne peuvent pas être corroborées au même niveau. La règle de proportionnalité s'applique ici aussi : **plus un constat est matériel ou défavorable à une personne, plus le niveau de vérification exigé est élevé**.

## Exercice guidé

> 📝 **Exercice.** Vous trouvez trois articles publiés en 2024 dans trois médias différents, qui affirment tous que la société X « a été condamnée à une amende de 2 M€ pour pratiques anticoncurrentielles ». Les trois articles contiennent la même phrase : « selon nos informations, l'amende a été prononcée en mars ». Aucun ne cite la décision.
>
> 1. Ces articles corroborent-ils le fait ?
> 2. Quelles vérifications mener ?
> 3. Quel statut attribuer en attendant ?

**Corrigé.**

1. **Non** : la phrase identique révèle une origine commune (probablement une dépêche ou un premier article). Il s'agit d'une seule source.
2. Rechercher la décision elle-même sur le site de l'autorité de concurrence concernée (les décisions de sanction sont généralement publiées) ; vérifier l'identité exacte de la société sanctionnée (homonymie, filiale ou société mère) ; vérifier si la décision a fait l'objet d'un recours ; consulter les comptes de X (une provision ou une charge de 2 M€ devrait apparaître).
3. **◐**, cote B3 au mieux, en indiquant : « Information rapportée par plusieurs médias reprenant vraisemblablement une même source ; la décision n'a pas encore été consultée. »

## Synthèse

- Toute information s'évalue selon **qui**, **quand** et **dans quel contexte** ; on remonte à la **source primaire**.
- La corroboration exige des sources **indépendantes** ; les boucles d'information sont fréquentes.
- Un nom n'identifie personne : il faut des **identifiants concordants**. La **translittération** multiplie les variantes.
- Les **contradictions** s'expliquent avant de se trancher.
- Chaque élément est un **fait**, une **estimation**, une **hypothèse** ou une **inconnue** ; les inconnues sont des constats.
- L'**analyse des hypothèses concurrentes** contre le biais de confirmation.
- Le **registre des preuves**, l'**archivage** et l'**empreinte numérique** rendent la mission reproductible et défendable.

## Auto-évaluation

1. Qu'est-ce qu'une boucle d'information et comment la détecter ?
2. Quelle règle s'applique avant d'attribuer une information défavorable à une personne ?
3. Citez quatre causes fréquentes de contradiction entre deux sources.
4. Dans l'analyse des hypothèses concurrentes, quels éléments sont les plus utiles ?
5. À quoi sert l'empreinte numérique d'un fichier archivé ?
6. Comment formuler une conclusion lorsque les sources ne permettent pas de répondre ?

*Réponses : (1) une information reprise de source en source qui paraît corroborée alors qu'elle a une seule origine ; on la détecte par les formulations identiques, les dates et les citations ; (2) au moins deux identifiants concordants et aucun discordant ; (3) dates, périmètres, définitions différentes, erreur de reprise, information intéressée, changement non encore enregistré ; (4) les éléments incompatibles avec une hypothèse ; (5) à prouver que le fichier n'a pas été modifié depuis son archivage ; (6) « les sources accessibles ne permettent pas de conclure ; pour lever l'incertitude, il faudrait … ».*

[^afa-guide-5]: Agence française anticorruption, [*Évaluation des tiers au regard du risque de corruption en entreprise*](https://www.agence-francaise-anticorruption.gouv.fr/toutes-les-ressources/guide-evaluation-des-tiers-au-regard-du-risque-de-corruption-en-entreprise), fiches pratiques, 8 septembre 2026.

---
