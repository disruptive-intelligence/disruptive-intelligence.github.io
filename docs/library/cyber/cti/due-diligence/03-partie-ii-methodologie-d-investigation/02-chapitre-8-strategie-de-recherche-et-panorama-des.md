---
title: Chapitre 8 — Stratégie de recherche et panorama des sources
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — Méthodologie d'investigation
  - index.md
---

**Objectifs.** Transformer des questions en besoins d'information précis ; construire une matrice questions/sources ; connaître les grandes familles de sources, ce qu'on peut y trouver, leurs conditions d'accès, leur coût et leurs limites ; hiérarchiser les sources et éviter la collecte inutile.

**Prérequis.** Chapitres 0.6, 6 et 7.

> 🎯 **Livrable du chapitre.** Une **matrice questions/sources** pour une mission : pour chaque question clé, les informations nécessaires, les sources envisagées par ordre de priorité, les sources alternatives et les limites prévisibles.

## 8.1 De la question au besoin d'information

Une question clé est trop large pour être cherchée directement. Il faut la décomposer.

![Armoire d'archives à tiroirs dans une salle de lecture](../../../../assets/due-diligence-archives.webp)

*Une armoire d'archives. L'essentiel de ce que l'on cherche a été écrit quelque part, encore faut-il ouvrir le bon tiroir. Photo : Anton-kurt, [CC BY-SA 3.0 AT](https://commons.wikimedia.org/wiki/File:Archivschrank_Leseraum_01.jpg).*

**Étape 1 — Formuler des hypothèses vérifiables.** « Le partenaire angolais de Tejo présente-t-il un risque de corruption ? » devient plusieurs hypothèses : *le partenaire est lié à un agent public* ; *sa rémunération est disproportionnée par rapport à ses prestations* ; *il a été cité dans des enquêtes ou des procédures* ; *les paiements transitent par un pays tiers*.

**Étape 2 — Définir les informations nécessaires** pour tester chaque hypothèse : identité exacte du partenaire, propriétaires et dirigeants, contrat et montants, comptes bénéficiaires, liens familiaux ou professionnels de ses dirigeants, mentions dans la presse et les décisions de justice.

**Étape 3 — Identifier les sources** susceptibles de contenir chaque information, et les **sources alternatives** si la première échoue.

**La matrice questions/sources** rassemble ce travail :

| Question | Hypothèse | Information nécessaire | Source prioritaire | Source alternative | Limite prévisible |
|---|---|---|---|---|---|
| Le partenaire est-il lié à un agent public ? | Un dirigeant est parent d'un responsable de l'entreprise publique cliente | Identité des dirigeants et actionnaires | Registre angolais ; contrat en data room | Presse locale ; bases de PEP | Registre peu accessible ; liens familiaux rarement documentés |
| Sa rémunération est-elle disproportionnée ? | Commission sans rapport avec les prestations | Contrat, factures, montants payés | Data room | Entretien avec la direction de Tejo | Dépend de la coopération du vendeur |
| Les paiements transitent-ils par un pays tiers ? | Paiements vers un compte hors d'Angola | Relevés de paiement | Data room (grand livre, relevés) | — | Aucune source publique |

> ✅ **Bonne pratique.** Remplir la colonne « limite prévisible » dès le départ. Elle prépare la section « limites » du rapport et évite de promettre au commanditaire ce qu'aucune source ne pourra fournir.

## 8.2 Les registres officiels et publications réglementées

| Source (France) | Ce qu'on y trouve | Accès | Limites |
|---|---|---|---|
| **Annuaire des Entreprises** (service public) | Identité, dirigeants, établissements, liens vers les comptes et annonces | Gratuit | Agrège d'autres sources ; à confronter aux sources primaires |
| **Registre national des entreprises (RNE)**, géré par l'INPI | Immatriculations, actes, statuts, comptes déposés | Gratuit pour la consultation des données ouvertes | Comptes confidentiels non accessibles ; actes anciens parfois incomplets |
| **Infogreffe** | Extraits Kbis, actes, comptes, inscriptions de sûretés et privilèges | Payant à l'unité ou par abonnement | Les inscriptions ne figurent pas toutes dans les données ouvertes |
| **BODACC** | Immatriculations, modifications, ventes de fonds, procédures collectives, dépôts de comptes | Gratuit | Annonces légales, sans analyse ; procédures préventives absentes |
| **Répertoire Sirene** (INSEE) | Identifiants, activité, tranche d'effectif, établissements | Gratuit | Tranches d'effectif approximatives |
| **Légifrance, Journal officiel** | Textes, nominations, décisions publiées | Gratuit | Recherche parfois difficile |
| **AMF** (base des décisions et informations) | Informations réglementées des sociétés cotées, sanctions de l'AMF | Gratuit | Limité aux sociétés cotées et aux professionnels régulés |

| Source (international) | Ce qu'on y trouve | Accès | Limites |
|---|---|---|---|
| **Companies House** (Royaume-Uni) | Administrateurs, personnes exerçant un contrôle significatif, comptes, historique | Gratuit | Données largement déclaratives, réforme de vérification d'identité en cours de déploiement |
| **SEC EDGAR** (États-Unis) | Rapports des sociétés cotées américaines et de certains émetteurs étrangers | Gratuit | Ne couvre pas les sociétés non cotées |
| **Portail européen e-Justice** (interconnexion des registres, BRIS) | Accès aux registres des États membres | Variable selon les pays | Information et coût différents selon les registres |
| **Registres nationaux étrangers** | Selon les pays : identité, dirigeants, actionnaires, comptes | Très variable : gratuit, payant, en ligne, sur place, ou inaccessible | Couverture et fiabilité hétérogènes (chapitre 19) |

**Les autres sources publiques utiles :**

- **Marchés publics** : BOAMP et profils d'acheteurs (France), TED (Union européenne), données essentielles de la commande publique publiées en données ouvertes. Elles révèlent les marchés remportés par une entreprise et ses montants.
- **Propriété intellectuelle** : INPI, EUIPO, Office européen des brevets (base Espacenet), OMPI. Elles révèlent les brevets et marques détenus, les inventeurs, les cessions.
- **Statistiques** : INSEE, Eurostat, OCDE, publications agrégées de la Banque de France. Elles servent à situer une entreprise dans son secteur.

## 8.3 Les bases commerciales

Les bases commerciales agrègent, structurent et enrichissent des données issues de sources multiples. Elles font gagner un temps considérable, mais elles ont des limites qu'il faut connaître.

| Catégorie | Usage | Exemples à date |
|---|---|---|
| Données d'entreprises et financières | Identité, structures de groupe, comptes, liens capitalistiques internationaux | Moody's Orbis, Dun & Bradstreet, Ellisphere, agrégateurs français (Pappers, Societe.com) |
| Conformité (sanctions, PEP, presse négative) | Filtrage de noms, profils de risque | LSEG World-Check, Dow Jones Risk & Compliance, et d'autres |
| Cartographie de réseaux et de risques commerciaux | Liens entre entités dans de nombreux pays, expositions indirectes aux sanctions | Sayari, Kharon, et d'autres |
| Presse | Archives de presse internationale et régionale | Factiva, Europresse, Nexis |
| Jurisprudence | Décisions de justice enrichies | Doctrine, Lexbase, éditeurs juridiques |
| Commerce et douanes | Données de connaissements et de déclarations douanières | Panjiva, ImportGenius, et d'autres |
| Maritime | Positions des navires, historique, propriétaires | Bases de suivi maritime commerciales |

**Les quatre questions à se poser sur toute base commerciale :**

1. **D'où viennent les données ?** Une base qui reprend un registre est une source **secondaire** : elle peut contenir des erreurs de reprise, des données anciennes ou des fusions erronées entre homonymes.
2. **Quand ont-elles été mises à jour ?** La date de dernière mise à jour doit figurer dans la note de source.
3. **Que couvre-t-elle, et que ne couvre-t-elle pas ?** Couverture géographique, types d'entités, profondeur historique.
4. **Combien coûte-t-elle, et à quelles conditions d'usage ?** Abonnements, crédits par recherche, interdictions de réutilisation ou de diffusion des données dans un rapport.

> ⚠️ **Piège.** Recopier un organigramme fourni par une base commerciale comme s'il s'agissait d'un fait. Les liens capitalistiques y sont souvent reconstitués automatiquement, parfois à partir de données anciennes. Chaque lien matériel doit être vérifié dans un registre ou un document primaire.

> ⚠️ **Piège.** Conclure qu'une personne « n'est pas une PEP » parce qu'une base ne la signale pas. Les bases de PEP sont incomplètes, surtout pour les pays où l'information publique est faible, pour les proches et les associés, et pour les fonctions locales (chapitre 21).

## 8.4 Médias, publications professionnelles et scientifiques

**La presse** est une source essentielle de signaux faibles et de faits que les registres ignorent : controverses, enquêtes, conflits, nominations. Il faut distinguer :

- la **presse nationale et internationale de référence**, généralement fiable, mais qui couvre peu les PME et les pays lointains ;
- la **presse locale et régionale**, souvent la seule à couvrir une entreprise moyenne ou un dirigeant local, à lire dans la langue d'origine ;
- la **presse professionnelle et sectorielle**, riche en informations sur les contrats, les nominations, les lancements de produits ;
- les **communiqués de presse** de l'entreprise, source primaire mais intéressée ;
- les **contenus sponsorisés** et les sites de faible qualité, à écarter ou à traiter comme des pistes.

**Les publications scientifiques et techniques** révèlent les compétences d'une entreprise, ses partenariats de recherche et ses brevets.

**Les archives** permettent de reconstituer l'histoire d'une entreprise ou d'un dirigeant : bases de presse historiques, archives web (chapitre 9).

## 8.5 Sources judiciaires, douanières et maritimes

**Les décisions de justice françaises en données ouvertes.** Depuis 2021, les décisions de l'ordre judiciaire sont progressivement publiées sur **Judilibre**, la plateforme de la Cour de cassation : d'abord celles de la Cour de cassation, puis des cours d'appel, des conseils de prud'hommes, des tribunaux judiciaires et des tribunaux de commerce. Les décisions administratives sont publiées par le Conseil d'État. Trois limites essentielles :

- les décisions sont **pseudonymisées** : les noms des personnes physiques sont occultés, ce qui rend difficile la recherche sur un dirigeant par son nom ;
- l'ouverture ne concerne que les décisions rendues **après la date d'ouverture** de chaque juridiction, pas les décisions anciennes ;
- les décisions **pénales** de première instance restent beaucoup moins accessibles.

> 🗓 **Vérifié le 08/10/2026** — Selon le Conseil national des barreaux, Judilibre diffuse notamment les décisions des tribunaux judiciaires depuis 2024 et celles des tribunaux de commerce et des tribunaux des activités économiques depuis 2025, pour les seules décisions rendues après l'ouverture. Un rapport de mission de l'été 2025 recensait plus de 1,3 million de décisions disponibles.

**À l'étranger**, l'accès varie énormément : très large aux États-Unis (système fédéral PACER, tribunaux d'État), important au Royaume-Uni, faible ou inexistant dans beaucoup de pays. Il faut souvent recourir à des correspondants locaux (chapitre 19).

**Les données douanières** (déclarations d'importation et d'exportation, connaissements maritimes) sont publiées dans certains pays et compilées par des bases commerciales. Elles révèlent les fournisseurs et clients réels d'une entreprise, les volumes et les pays de transit. Elles sont précieuses pour détecter un contournement de sanctions (chapitre 33).

**Les données maritimes** (positions des navires transmises par leur système d'identification automatique, historique des pavillons, propriétaires et gestionnaires) permettent de vérifier des itinéraires et d'identifier des navires de la « flotte fantôme ».

## 8.6 Fuites et bases d'investigation journalistique

Des consortiums de journalistes ont publié, après un travail éditorial, des bases de données issues de fuites de documents ou compilées à partir de sources publiques.

- **La base des entités offshore de l'ICIJ**, consultable gratuitement, recense des sociétés, fondations et trusts mentionnés dans plusieurs fuites successives (Panama Papers, Paradise Papers, Pandora Papers, notamment).
- **La plateforme Aleph de l'OCCRP** rassemble des registres, des documents et des données d'investigation de nombreux pays.

> 🗓 **Vérifié le 08/10/2026** — L'OCCRP a remplacé fin 2025 sa plateforme Aleph par **Aleph Pro**, qui n'est plus développé en code source ouvert. Les données publiques qu'elle contient restent accessibles ; un accès élargi est accordé gratuitement aux journalistes, chercheurs et militants travaillant dans l'intérêt public, sur demande. Un cabinet commercial doit vérifier les conditions qui lui sont applicables.

**Règles d'usage** (rappel du chapitre 6) : une information issue de ces bases est une **piste** à corroborer ; la présence d'un nom dans une fuite n'implique aucune illégalité (les structures offshore sont souvent légales) ; il faut respecter les conditions d'utilisation de chaque plateforme.

## 8.7 Les sources humaines

Les **sources humaines** (anciens salariés, concurrents, clients, fournisseurs, journalistes locaux, experts sectoriels) apportent ce que les documents ne disent pas : la réputation réelle d'un dirigeant, les pratiques d'une entreprise, le contexte local. Leur usage obéit à des règles strictes (chapitre 6) : identité professionnelle transparente, aucune sollicitation d'informations confidentielles, protection de la source, minimisation des données, et cotation systématique (une source humaine a souvent un intérêt ou un biais). Leur mise en œuvre pratique est détaillée au chapitre 10.

## 8.8 Hiérarchiser les sources et éviter la collecte inutile

**Une hiérarchie indicative**, à adapter selon la question :

1. **Source primaire officielle** (registre, jugement, texte publié au Journal officiel) ;
2. **Source primaire déclarative** (comptes déposés, rapport annuel, déclaration de l'entreprise) ;
3. **Source secondaire de qualité** (presse de référence, base commerciale réputée, rapport d'autorité) ;
4. **Agrégateur** (site qui reprend des données publiques) ;
5. **Source non vérifiée** (blog anonyme, forum, réseau social sans auteur identifiable).

**Éviter la collecte massive.** Chaque information collectée coûte du temps, doit être évaluée, conservée et protégée, et peut constituer une donnée personnelle. La règle est de collecter **ce qui répond à une question de la matrice**, et de documenter pourquoi on s'arrête.

## Le fil rouge

> 🧵 **Fil rouge — mercredi 4 novembre 2026.** Léa construit la matrice questions/sources pour Caspian Gate. Pour la question « Qui possède réellement Caspian Gate ? », elle liste : le registre de la zone franche de Ras Al Khaimah, une base commerciale de données d'entreprises, et le questionnaire envoyé au distributeur. La base commerciale indique comme actionnaire une société chypriote, **Meridian Holdings Ltd**, que le registre de la zone franche ne mentionne pas.
>
> Karim lui demande d'où la base tient cette information. La fiche cite un document de 2023. « Donc soit la structure a changé depuis, soit la base s'est trompée, soit le registre ne montre pas tout. Tu as trois hypothèses, pas un fait. » Léa ajoute le registre chypriote à la matrice comme source prioritaire, et note une limite prévisible : les registres de bénéficiaires effectifs de plusieurs pays ont restreint leur accès depuis 2022.
>
> Pour la question des flux, elle ajoute les données douanières kazakhes et kirghizes, en notant leur couverture partielle. Karim valide la matrice et lui fait ajouter une ligne : « Silk Meridian Ltd (Hong Kong) et Meridian Holdings Ltd (Chypre) : même nom, lien à vérifier. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Chercher sans matrice, au fil des résultats | Partir des questions et des hypothèses |
| Recopier une base commerciale comme un fait | Remonter à la source primaire pour chaque lien matériel |
| Négliger la presse locale dans la langue d'origine | Rechercher systématiquement en langue locale |
| Croire que Judilibre permet de trouver les antécédents judiciaires d'un dirigeant | Se rappeler la pseudonymisation et la couverture limitée dans le temps |
| Traiter la présence dans une fuite comme une preuve d'illégalité | La traiter comme une piste, souvent légale |
| Collecter tout ce qui est trouvable | Collecter ce qui répond aux questions |

## Bonnes pratiques

- ✅ **P0** — Construire une matrice questions/sources avant toute recherche, avec une colonne « limite prévisible ».
- ✅ **P0** — Indiquer pour chaque information la source, sa nature (primaire ou secondaire) et sa date de mise à jour.
- ✅ **P1** — Vérifier dans une source primaire tout lien capitalistique ou toute information matérielle issue d'une base commerciale.
- ✅ **P1** — Couvrir la presse locale et les registres dans la langue du pays.
- ✅ **P2** — Tenir un inventaire à jour des sources, de leurs conditions d'accès et de leurs coûts (annexe C).

## Limites

Aucune combinaison de sources ne garantit l'exhaustivité. Les registres sont déclaratifs, les bases commerciales secondaires, la presse sélective, les décisions de justice partiellement accessibles. L'analyste doit être capable de dire, pour chaque question, **quelles sources ont été consultées** et **ce qu'elles ne pouvaient pas montrer**.

## Exercice guidé

> 📝 **Exercice.** Construisez une matrice questions/sources (trois lignes) pour la question : « Ce fournisseur polonais de pièces usinées est-il solide financièrement et intègre ? »

**Corrigé (exemple).**

| Question | Information | Source prioritaire | Source alternative | Limite |
|---|---|---|---|---|
| Existe-t-il réellement et qui le possède ? | Immatriculation, dirigeants, actionnaires, bénéficiaires effectifs | Registre polonais des sociétés (KRS) et registre des bénéficiaires effectifs polonais (selon conditions d'accès) | Base commerciale de données d'entreprises ; questionnaire fournisseur | Conditions d'accès au registre des bénéficiaires effectifs à vérifier ; données déclaratives |
| Est-il solide financièrement ? | Comptes sur trois ans, procédures collectives | Comptes déposés au registre polonais | Rapport de solvabilité commercial ; comptes fournis par le fournisseur | Délai de publication ; comptes non audités pour les petites sociétés |
| Présente-t-il des risques d'intégrité ? | Sanctions, presse négative, contentieux | Listes de sanctions ; presse polonaise en polonais | Bases de conformité ; décisions de justice disponibles | Couverture inégale de la presse locale ; pseudonymisation éventuelle des décisions |

## Synthèse

- Une question se décompose en **hypothèses vérifiables**, puis en **informations nécessaires**, puis en **sources**.
- La **matrice questions/sources** organise la recherche et prépare la section « limites » du rapport.
- Les **registres officiels** sont primaires mais déclaratifs ; les **bases commerciales** sont secondaires, rapides et imparfaites.
- La **presse locale**, les sources **judiciaires**, **douanières** et **maritimes** apportent des informations décisives, avec des limites propres.
- Les bases issues de **fuites** donnent des pistes, jamais des preuves.
- On **hiérarchise** les sources et on **évite la collecte inutile**.

## Auto-évaluation

1. Quelles sont les trois étapes pour passer d'une question à une source ?
2. Quelles quatre questions se poser sur une base commerciale ?
3. Pourquoi Judilibre est-il peu adapté à la recherche d'antécédents judiciaires sur un dirigeant ?
4. Qu'apportent les données douanières en due diligence ?
5. Pourquoi faut-il remplir la colonne « limite prévisible » de la matrice dès le départ ?

*Réponses : (1) formuler des hypothèses vérifiables, définir les informations nécessaires, identifier les sources ; (2) d'où viennent les données, quand ont-elles été mises à jour, que couvrent-elles, à quel coût et à quelles conditions d'usage ; (3) parce que les décisions sont pseudonymisées, que l'ouverture ne couvre que les décisions récentes, et que le pénal de première instance est peu accessible ; (4) l'identité réelle des fournisseurs et clients, les volumes et les pays de transit ; (5) pour préparer la section « limites » du rapport et éviter de promettre ce qu'aucune source ne peut fournir.*

---
