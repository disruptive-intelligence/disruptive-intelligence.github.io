---
title: Chapitre 0.6 — Penser comme un analyste
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - 'Partie 0 — Prérequis : comprendre l''entreprise avant de l''analyser'
  - index.md
---

**Objectifs.** Distinguer donnée, information, opinion, hypothèse et renseignement ; classer chaque élément selon trois statuts (fait vérifié, hypothèse probable, piste exploratoire) ; évaluer une source et une information avec une grille normalisée ; reconnaître les erreurs de raisonnement et les biais qui faussent une analyse ; raisonner en termes de risque ; connaître les règles légales de base avant toute recherche ; maîtriser le vocabulaire professionnel.

**Prérequis.** Chapitres 0.1 à 0.5.

> 🎯 **Livrable du chapitre.** Un **tableau de constats** sur une entreprise réelle, où chaque information porte son statut (✔, ◐, ○), sa source, sa date et sa cote de fiabilité.

## 0.6.1 Donnée, information, opinion, hypothèse, renseignement

| Notion | Définition | Exemple |
|---|---|---|
| **Donnée** | Élément brut, non interprété | « 268 » dans la case « effectif » d'un registre |
| **Information** | Donnée replacée dans son contexte | « Tejo déclarait 268 salariés au 31 décembre 2025 » |
| **Opinion** | Jugement d'une personne, qui peut être fondé ou non | « Tejo est une entreprise très bien gérée », dit un concurrent |
| **Hypothèse** | Explication provisoire, à tester | « L'écart entre deux sources sur l'effectif vient de l'intérim » |
| **Renseignement** | Information évaluée, recoupée et interprétée pour éclairer une décision | « L'effectif réel est d'environ 320 personnes en comptant l'intérim, ce qui rend la productivité par salarié cohérente avec le secteur » |

**Source primaire et source secondaire.** Une **source primaire** produit l'information elle-même : un registre officiel, un jugement, les comptes déposés, un contrat signé, une déclaration du dirigeant. Une **source secondaire** rapporte ou interprète une source primaire : un article de presse, une base commerciale qui reprend les registres, un rapport d'analyste. La règle est de **toujours remonter à la source primaire** quand c'est possible : chaque intermédiaire peut déformer, simplifier ou dater l'information.

**Source officielle et source non officielle.** Une source officielle (registre, journal officiel, décision de justice) a une valeur juridique particulière, mais elle n'est pas infaillible : elle reflète ce qui a été **déclaré**, parfois avec retard, parfois faussement. Une source non officielle (presse, réseaux sociaux, témoignage) peut contenir des informations exactes absentes des registres. Les deux se complètent.

**Ce qui rend une information vérifiable.** Une information est vérifiable si l'on peut identifier qui l'affirme, quand, sur quelle base, et si elle peut être confrontée à au moins une autre source. « Selon des rumeurs, le dirigeant aurait des ennuis judiciaires » n'est pas vérifiable en l'état ; « Le jugement n° X du tribunal de Y du Z condamne M. A pour B » l'est.

## 0.6.2 Fait vérifié, hypothèse probable, piste exploratoire

C'est la discipline centrale du métier. Chaque élément d'une analyse doit porter un statut explicite.

| Statut | Critères | Comment l'écrire |
|---|---|---|
| **✔ Fait vérifié** | Établi par une source primaire fiable, ou par au moins deux sources réellement indépendantes ; pas de contradiction sérieuse non résolue | « La société a été immatriculée le … (registre du commerce, consulté le …) » |
| **◐ Hypothèse probable** | Plusieurs éléments convergents, mais pas de preuve directe ; ou une source fiable unique sur un point non vérifiable autrement | « Il est probable que … ; cette hypothèse repose sur … ; elle pourrait être confirmée par … » |
| **○ Piste exploratoire** | Indice isolé, rumeur, rapprochement de noms, source peu fiable | « Une source non vérifiée mentionne … ; ce point n'est pas établi et nécessite … » |

**Trois règles d'usage :**

1. **Le statut se gagne, il ne se décrète pas.** Une piste devient une hypothèse quand des éléments indépendants convergent ; une hypothèse devient un fait quand une source primaire fiable la confirme.
2. **Le statut peut aussi baisser.** Un « fait » contredit par une source plus fiable redevient une hypothèse, voire est abandonné.
3. **Une piste ne doit jamais apparaître comme un fait** dans un rapport. C'est la faute professionnelle la plus grave de l'analyste, avec des conséquences juridiques possibles (diffamation) et des conséquences économiques (décision prise sur une base fausse).

> 💡 **Exemple réel de sources contradictoires.** Pendant les débats sur le budget 2026, de nombreux articles ont annoncé que la suppression de la CVAE serait avancée de 2030 à 2028, conformément au projet de loi initial. La loi finalement promulguée le 19 février 2026 n'a pas retenu cette accélération : la suppression progressive reste prévue jusqu'en 2030, comme l'indique le ministère de l'Économie. Un analyste qui se serait fié à un article publié pendant les débats aurait diffusé une information fausse. Trois leçons : vérifier la **date** de la source par rapport à l'événement, remonter à la **source primaire** (le texte publié au Journal officiel, ou la communication officielle de l'administration), et se méfier des informations sur des textes **en cours d'adoption**.

## 0.6.3 Preuve, corroboration et grille de fiabilité

**La corroboration** consiste à confirmer une information par une source **réellement indépendante** de la première. Deux articles qui reprennent la même dépêche d'agence ne sont pas deux sources : c'est une seule source, répétée. Ce piège de la « fausse corroboration » est traité en détail au chapitre 11.

**La grille d'évaluation dite « de l'Amirauté »**, utilisée dans le renseignement et largement reprise en investigation, sépare deux questions qu'on mélange souvent : *la source est-elle fiable en général ?* et *cette information précise est-elle crédible ?*

| Fiabilité de la source | | Crédibilité de l'information | |
|---|---|---|---|
| **A** | Entièrement fiable | **1** | Confirmée par d'autres sources indépendantes |
| **B** | Habituellement fiable | **2** | Probablement vraie |
| **C** | Assez fiable | **3** | Possiblement vraie |
| **D** | Habituellement peu fiable | **4** | Douteuse |
| **E** | Non fiable | **5** | Improbable |
| **F** | Fiabilité impossible à évaluer | **6** | Impossible à évaluer |

Une information reçoit une **cote combinée**, par exemple « B2 » (source habituellement fiable, information probablement vraie) ou « F3 » (source inconnue, information possible).

> 💡 **Exemple.** Un registre officiel indiquant la date d'immatriculation d'une société : **A1** si confirmé par les statuts. Un article d'un quotidien économique reconnu rapportant une enquête judiciaire, non confirmée ailleurs : **B3**. Un message anonyme sur un forum affirmant que le dirigeant « a fui le pays » : **F5** ou **F6**.

> ⚠️ **Piège.** Une source très fiable peut se tromper (A4 existe), et une source peu fiable peut dire vrai (E1 existe aussi). La grille oblige précisément à juger la source **et** l'information séparément.

## 0.6.4 Erreurs de raisonnement et biais cognitifs

Les biais cognitifs sont des raccourcis mentaux qui conduisent à des erreurs systématiques. Ils touchent tout le monde, y compris les analystes expérimentés. Le seul remède est de les connaître et d'adopter des méthodes qui les contrent.

| Biais ou erreur | Description | Exemple en due diligence | Remède |
|---|---|---|---|
| **Biais de confirmation** | Chercher et retenir ce qui confirme ce qu'on pense déjà | Convaincu qu'un dirigeant est corrompu, l'analyste ne retient que les articles à charge | Chercher **activement** ce qui contredit son hypothèse |
| **Ancrage** | Rester accroché à la première information reçue | Le premier chiffre de valorisation entendu conditionne toute l'analyse | Construire son estimation indépendamment, puis comparer |
| **Disponibilité** | Surestimer ce qui vient facilement à l'esprit | Un scandale récent dans le secteur fait voir de la fraude partout | Revenir aux données et au taux de base |
| **Effet de halo** | Une qualité visible fait présumer d'autres qualités | Une entreprise au site internet soigné et aux dirigeants brillants paraît forcément solide | Évaluer chaque dimension séparément |
| **Argument d'autorité** | Croire une information parce qu'elle vient d'une personne prestigieuse | « C'est le dirigeant qui l'a dit » | Vérifier, quelle que soit la source |
| **Biais du survivant** | Ne voir que ceux qui ont réussi | Conclure qu'une stratégie fonctionne en n'étudiant que les entreprises qui l'ont appliquée avec succès | Chercher aussi les échecs |
| **Erreur du taux de base** | Oublier la rareté de ce qu'on cherche | Croire qu'une alerte de filtrage est probablement un vrai cas (chapitre 0.4) | Raisonner avec les proportions réelles |
| **« Rien trouvé, donc rien à trouver »** | Confondre absence de preuve et preuve d'absence | « Aucun article négatif, donc le dirigeant est irréprochable » | Préciser ce qui a été cherché, où, et les limites de la couverture |
| **Corrélation prise pour causalité** | Croire que deux phénomènes simultanés sont liés causalement | Le chiffre d'affaires monte depuis l'arrivée du nouveau dirigeant, donc il en est la cause | Chercher d'autres explications (le marché, les prix) |
| **Excès de confiance** | Surestimer la précision de ses propres conclusions | Annoncer une valorisation « à 37,4 M€ » alors que les hypothèses sont fragiles | Présenter des fourchettes et des niveaux de confiance |

**Reconnaître les limites de ses connaissances.** Un analyste débutant a tendance soit à n'oser rien conclure, soit à conclure sur des sujets qu'il ne maîtrise pas. La bonne attitude consiste à dire précisément **ce que l'on sait, ce que l'on ne sait pas, et qui pourrait le savoir** (un avocat, un expert technique, un spécialiste forensique).

## 0.6.5 Penser en risque

**Le vocabulaire du risque.** Un **risque** est un événement incertain qui, s'il se produit, a un effet sur les objectifs. Il se caractérise par une **probabilité** (la chance qu'il se produise) et un **impact** (la gravité de ses conséquences). On le décrit souvent ainsi : *une cause, un événement, une conséquence*.

> 💡 **Exemple.** *Parce que* Tejo dépend d'un client public angolais pour 31 % de son chiffre d'affaires (cause), *il est possible que* ce client résilie ou suspende ses paiements (événement), *ce qui entraînerait* une chute du chiffre d'affaires et de la trésorerie (conséquence).

**Risque inhérent et risque résiduel.** Le **risque inhérent** est le niveau de risque avant toute mesure de protection. Le **risque résiduel** est ce qui reste après les mesures (contrôles, clauses, garanties). Une activité à risque inhérent élevé (vente à des administrations dans des pays à forte corruption) peut avoir un risque résiduel acceptable si les mesures sont solides.

**La proportionnalité.** On ne vérifie pas un fournisseur de fournitures de bureau comme un intermédiaire chargé d'obtenir un marché public à l'étranger. La profondeur des vérifications doit être **proportionnée** au niveau de risque. C'est le principe de l'**approche par les risques**, qui structure toute la conformité moderne (chapitre 12).

**Un signal d'alerte n'est pas une preuve.** Un *red flag* est un indice qui **augmente la probabilité** d'un problème et **justifie une vérification**. Une commission élevée, un paiement vers un pays tiers, un actionnaire caché derrière une société offshore sont des signaux d'alerte ; aucun ne prouve à lui seul une infraction. Le travail de l'analyste consiste à les **expliquer** : soit une explication légitime et documentée existe, soit le signal se renforce.

**La matérialité.** Un constat est **matériel** s'il est assez important pour influencer la décision. Une erreur de 2 000 € dans les comptes d'une entreprise de 40 M€ n'est généralement pas matérielle ; une dépendance à un client qui représente 31 % du chiffre d'affaires l'est. La matérialité dépend aussi de la **nature** du constat : un pot-de-vin de 5 000 € est matériel, car il révèle un problème d'intégrité et expose à des poursuites, quel que soit son montant.

## 0.6.6 Les règles d'or légales et éthiques avant toute recherche

Le cadre légal de l'enquête est traité en détail au chapitre 6. Ces dix règles s'appliquent dès maintenant, avant la moindre recherche.

1. **Ne jamais mentir sur son identité** pour obtenir une information (se faire passer pour un client, un journaliste, un candidat).
2. **Ne jamais accéder à un système informatique sans autorisation**, même si le mot de passe a fuité ou si l'accès semble ouvert.
3. **Ne jamais acheter ni utiliser des données volées** ou obtenues illégalement.
4. **Collecter uniquement les données personnelles nécessaires** à l'objectif de la mission (principe de minimisation du RGPD).
5. **Respecter les conditions d'utilisation** des sites et des bases de données consultés.
6. **Ne jamais contacter la cible ou ses proches** sans que la mission le prévoie et l'autorise.
7. **Conserver la trace** de chaque source : adresse, date, capture.
8. **Ne jamais présenter une piste comme un fait.**
9. **Respecter la confidentialité** de la mission et des informations du client.
10. **S'arrêter et demander** dès qu'une méthode paraît douteuse.

> ⚠️ **Piège.** Penser qu'une information « publique » peut être utilisée sans limite. Une information accessible sur internet reste, si elle concerne une personne, une **donnée personnelle** protégée par le RGPD. Sa collecte et sa réutilisation doivent avoir une finalité légitime et rester proportionnées.

## 0.6.7 Lexique professionnel français-anglais

Le métier utilise beaucoup de termes anglais. Voici les plus courants, avec leur équivalent français et un exemple. Le glossaire complet figure en **annexe A**.

| Terme | Équivalent français | Définition et exemple |
|---|---|---|
| Due diligence | Diligence raisonnable, vérifications préalables | Examen d'une cible avant une décision. *« La due diligence a révélé un litige. »* |
| Audit | Audit | Examen selon des normes, souvent par un professionnel réglementé. *Le commissaire aux comptes audite les comptes.* |
| Compliance | Conformité | Respect des lois et règles internes. *La direction compliance évalue les tiers.* |
| Corporate intelligence | Intelligence économique, renseignement d'affaires | Collecte et analyse d'informations pour une décision d'affaires. |
| OSINT | Renseignement en sources ouvertes | Recherche sur des sources publiquement accessibles. |
| Red flag | Signal d'alerte | Indice justifiant une vérification. *Une commission de 15 % est un red flag.* |
| Materiality | Matérialité | Importance suffisante pour influencer la décision. |
| Risk-based approach | Approche par les risques | Vérifications proportionnées au risque. |
| Inherent / residual risk | Risque inhérent / résiduel | Avant / après mesures de protection. |
| Third party | Tiers | Fournisseur, client, distributeur, agent, partenaire. |
| TPRM (Third-Party Risk Management) | Gestion des risques liés aux tiers | Programme d'évaluation et de suivi des tiers. |
| KYC (Know Your Customer) | Connaissance du client | Identification et vérification d'un client. |
| KYB (Know Your Business) | Connaissance de l'entreprise cliente | KYC appliqué à une personne morale. |
| UBO (Ultimate Beneficial Owner) | Bénéficiaire effectif | Personne physique qui possède ou contrôle en dernier ressort. |
| PEP (Politically Exposed Person) | Personne politiquement exposée | Personne exerçant ou ayant exercé une fonction publique importante. |
| AML/CFT | LCB-FT | Lutte contre le blanchiment et le financement du terrorisme. |
| Screening | Filtrage | Comparaison de noms à des listes (sanctions, PEP). |
| Adverse media | Presse négative | Articles signalant des faits défavorables. |
| False positive | Faux positif | Alerte qui ne correspond pas à un vrai cas. |
| Shell company | Société écran | Société sans activité réelle servant à détenir ou faire transiter. |
| Nominee | Prête-nom | Personne qui détient ou dirige pour le compte d'une autre. |
| Holding company | Holding | Société qui détient des participations. |
| Subsidiary | Filiale | Société détenue à plus de 50 %. |
| Shareholders' agreement | Pacte d'associés ou d'actionnaires | Contrat entre associés organisant le pouvoir et les cessions. |
| Revenue | Chiffre d'affaires | Montant des ventes de la période. |
| Gross margin | Marge brute | Chiffre d'affaires moins coût des ventes. |
| EBITDA | Proche de l'EBE | Résultat avant intérêts, impôts, dépréciations et amortissements. |
| EBIT | Proche du résultat d'exploitation | Résultat avant intérêts et impôts. |
| Net income | Résultat net | Bénéfice ou perte final. |
| Cash flow | Flux de trésorerie | Argent entré ou sorti. |
| Free cash flow | Flux de trésorerie disponible | Trésorerie générée après investissements. |
| Working capital | Besoin en fonds de roulement (BFR) | Argent immobilisé dans le cycle d'exploitation. |
| Net debt | Dette nette | Dette financière moins trésorerie. |
| Leverage | Levier, endettement | Rapport entre dette et capitaux propres ou EBITDA. |
| Equity | Capitaux propres | Ce qui revient aux actionnaires. |
| Enterprise value | Valeur d'entreprise | Valeur de l'outil économique. |
| Equity value | Valeur des titres | Valeur d'entreprise moins dette nette. |
| CAGR | TCAM | Taux de croissance annuel moyen. |
| Quality of earnings (QoE) | Qualité des résultats | Analyse du caractère récurrent et réel des résultats. |
| Covenant | Clause financière | Engagement envers une banque (ratio à respecter). |
| Balance sheet | Bilan | Photographie du patrimoine. |
| Income statement (P&L) | Compte de résultat | Film des produits et charges. |
| Notes to the accounts | Annexe des comptes | Informations détaillées accompagnant les comptes. |
| Statutory auditor | Commissaire aux comptes | Certifie les comptes. |
| Qualified opinion | Certification avec réserve | Opinion d'audit comportant un désaccord ou une limitation. |
| Going concern | Continuité d'exploitation | Capacité à poursuivre l'activité dans un avenir prévisible. |
| M&A (Mergers & Acquisitions) | Fusions-acquisitions | Rachat et rapprochement d'entreprises. |
| Private equity | Capital-investissement | Investissement en capital dans des sociétés non cotées. |
| Venture capital | Capital-risque | Capital-investissement dans des jeunes entreprises. |
| Target | Cible | Société étudiée en vue d'une acquisition ou d'une relation. |
| Buy-side / sell-side | Côté acheteur / côté vendeur | Camp pour lequel on travaille. |
| VDD (Vendor Due Diligence) | Due diligence vendeur | Due diligence commandée par le vendeur et remise aux acheteurs. |
| NDA | Accord de confidentialité | Contrat protégeant les informations échangées. |
| LOI (Letter of Intent) | Lettre d'intention | Document fixant les grandes lignes d'une offre. |
| Data room | Salle de données | Espace où la cible met ses documents à disposition. |
| SPA (Share Purchase Agreement) | Contrat de cession de titres | Contrat d'acquisition des actions. |
| Signing / closing | Signature / réalisation | Signature du contrat / transfert effectif des titres. |
| Warranties & indemnities | Garanties, garantie d'actif et de passif | Engagements du vendeur sur la situation de la cible. |
| Change of control clause | Clause de changement de contrôle | Droit de résilier ou renégocier si l'actionnaire change. |
| Transfer pricing | Prix de transfert | Prix entre sociétés d'un même groupe dans des pays différents. |
| Business model | Modèle économique | Manière dont l'entreprise crée et capte de la valeur. |
| TAM / SAM / SOM | Marché total / adressable / accessible | Trois niveaux de taille de marché. |
| SWOT | Forces, faiblesses, opportunités, menaces | Grille de synthèse stratégique. |
| PESTEL | Analyse de l'environnement | Politique, économique, social, technologique, écologique, légal. |

## Le fil rouge

> 🧵 **Fil rouge — lundi 12 octobre 2026.** Léa compile ce qu'elle sait de Tejo dans un tableau de constats. Sur l'effectif, elle a trois chiffres : 268 salariés selon le registre portugais (au 31 décembre 2025), « plus de 300 collaborateurs » selon le site internet de Tejo, et 410 selon un article de presse locale de 2024 qui évoque « l'un des premiers employeurs de la péninsule de Setúbal ».
>
> Karim lui demande de coter chaque source. Léa propose : registre **A2** (source officielle, mais déclarative) ; site de l'entreprise **C3** (source intéressée, formulation vague) ; article **B4** (journal sérieux, mais chiffre isolé et probablement repris d'un communiqué municipal). Karim corrige un point : « L'article ne cite pas sa source, et il compte peut-être les sous-traitants sur site. Mets B4, oui, mais note que la contradiction n'est pas résolue. »
>
> Léa rédige : « ✔ 268 salariés déclarés au 31/12/2025 (registre, consulté le 12/10/2026). ◐ L'effectif réellement mobilisé est probablement supérieur en comptant l'intérim. ○ Le chiffre de 410 n'est pas étayé. » Karim valide : « C'est exactement ce qu'on veut. On sait ce qu'on sait, on sait ce qu'on ne sait pas, et on sait ce qu'il faut demander à la direction. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Présenter une piste comme un fait | Attribuer un statut explicite à chaque élément |
| Considérer deux articles reprenant la même dépêche comme deux sources | Remonter à l'origine de l'information |
| Faire confiance à une source parce qu'elle est officielle | Rappeler qu'un registre reflète ce qui a été déclaré |
| Conclure « rien de négatif » sans préciser l'étendue des recherches | Documenter ce qui a été cherché, où et avec quelles limites |
| Confondre signal d'alerte et preuve | Chercher l'explication de chaque signal |
| Annoncer des chiffres trop précis | Présenter des fourchettes et des niveaux de confiance |

## Bonnes pratiques

- ✅ **P0** — Attribuer à chaque élément d'analyse un statut (✔, ◐, ○), une source, une date de consultation.
- ✅ **P0** — Chercher activement, pour chaque hypothèse importante, ce qui pourrait la contredire.
- ✅ **P0** — Appliquer les dix règles d'or légales et éthiques avant toute recherche.
- ✅ **P1** — Coter les sources importantes selon la grille A1 à F6.
- ✅ **P1** — Pour chaque recherche négative (« rien trouvé »), préciser le périmètre et les limites.
- ✅ **P2** — Faire relire ses conclusions par un collègue chargé de chercher les failles (principe de la relecture contradictoire, chapitre 36).

## Limites

Aucune méthode ne supprime l'incertitude. Les grilles et les statuts ne transforment pas une information fragile en certitude : ils servent à **rendre visible** le degré de confiance, pour que le décideur sache sur quoi il s'appuie. Une analyse honnête qui conclut « nous ne savons pas » sur un point clé est plus utile qu'une analyse qui comble les vides par des suppositions.

## Exercice guidé

> 📝 **Exercice.** Attribuez un statut (✔, ◐, ○) et une cote (A à F, 1 à 6) à chacune des affirmations suivantes, puis indiquez comment progresser.
>
> 1. « La société X a été mise en liquidation judiciaire le 3 mars 2025 » (annonce BODACC).
> 2. « Le dirigeant de X serait proche d'un ministre », selon un blog anonyme.
> 3. « X a perdu son principal client », selon deux articles de presse publiés le même jour avec des formulations identiques.
> 4. « Le chiffre d'affaires de X a baissé de 20 % », selon le dirigeant lors d'un entretien, confirmé par les comptes déposés.

**Corrigé.**

1. **✔ A1** : source officielle primaire. Vérifier tout de même qu'il s'agit bien de la même société (SIREN).
2. **○ F5 ou F6** : source inconnue, information non étayée. Ne pas l'écrire comme un fait ; chercher des sources fiables (presse reconnue, registres de déclarations d'intérêts, nominations officielles).
3. **◐ B3** au mieux : les formulations identiques suggèrent une **source commune** (dépêche, communiqué). Ce n'est pas une corroboration. Remonter à la source d'origine, puis chercher une confirmation indépendante (le client lui-même, les comptes suivants).
4. **✔ A1** : la déclaration du dirigeant est corroborée par une source primaire indépendante.

## Synthèse

- Une **donnée** devient **information** dans son contexte, et **renseignement** une fois évaluée et interprétée.
- Toujours remonter à la **source primaire**.
- Trois statuts : **fait vérifié, hypothèse probable, piste exploratoire**. Une piste ne doit jamais apparaître comme un fait.
- La grille **A1-F6** sépare la fiabilité de la source et la crédibilité de l'information.
- Les **biais cognitifs** touchent tout le monde ; la méthode sert à les contrer.
- Un **signal d'alerte** justifie une vérification, il ne prouve rien.
- La **matérialité** dépend du montant mais aussi de la nature du constat.

## Auto-évaluation

1. Quelle est la différence entre une information et un renseignement ?
2. Pourquoi deux articles identiques ne constituent-ils pas une corroboration ?
3. Que signifie une cote « B3 » ?
4. Qu'est-ce que le biais de confirmation, et comment s'en protéger ?
5. Un pot-de-vin de 5 000 € dans une entreprise de 40 M€ est-il matériel ? Pourquoi ?
6. Citez cinq des dix règles d'or légales et éthiques.

*Réponses : (1) le renseignement est une information évaluée, recoupée et interprétée pour une décision ; (2) parce qu'ils reprennent probablement une même source d'origine ; (3) source habituellement fiable, information possiblement vraie ; (4) chercher ce qui confirme ses idées ; s'en protéger en cherchant activement les éléments contraires ; (5) oui, car sa nature révèle un problème d'intégrité et expose à des poursuites, quel que soit le montant ; (6) ne pas mentir sur son identité, ne pas accéder à un système sans autorisation, ne pas utiliser de données volées, minimiser les données personnelles, conserver la trace des sources, ne pas présenter une piste comme un fait, etc.*

---

## Point d'étape de la Partie 0 — Lecture guidée d'une entreprise fictive

**Objectif.** Vérifier que vous savez décrire une entreprise, en lire les chiffres essentiels, distinguer les statuts de l'information et poser une première carte des risques. Durée indicative : deux à trois heures.

### Le dossier : Brenaz Emballages SAS

*Entreprise entièrement fictive.*

**Informations d'identification (extrait de registre, consulté le 12/10/2026).** Brenaz Emballages SAS, siège à Annecy (Haute-Savoie), fabrication d'emballages en carton ondulé, immatriculée en 1998. Présidente : Brenaz Holding SAS, représentée par M. Marc Brenaz. Directrice générale : Mme Julie Navarro. Commissaire aux comptes : cabinet changé en 2025.

**Actionnariat (rapport de gestion 2024).** Brenaz Holding SAS : 62 % (elle-même détenue à 100 % par M. Marc Brenaz). Fonds Alpinvest II, géré par une société de gestion lyonnaise : 30 %. Mme Julie Navarro : 8 %. Le rapport mentionne un pacte d'associés « conférant au fonds des droits de veto sur les acquisitions et sur tout endettement supérieur à 2 M€ ».

**Effectif.** 85 salariés.

**Chiffres clés, en milliers d'euros.** 2023 et 2024 : comptes déposés et certifiés. 2025 : plaquette remise par la société, comptes non encore déposés.

| Poste | 2023 | 2024 | 2025 |
|---|---|---|---|
| Chiffre d'affaires | 18 400 | 20 100 | 22 900 |
| EBE | 1 900 | 2 050 | 2 150 |
| Résultat net | 610 | 650 | 520 |
| Capitaux propres | 5 200 | 5 850 | 6 370 |
| Dettes financières | 4 100 | 4 800 | 6 200 |
| Trésorerie | 1 300 | 900 | 400 |
| Créances clients | 3 600 | 4 300 | 5 300 |
| Stocks | 2 200 | 2 700 | 3 300 |

**Autres éléments collectés.**

- Annonce BODACC de 2025 : nomination d'un nouveau commissaire aux comptes.
- Article du quotidien régional, mars 2026 : « Un grand distributeur, client historique de Brenaz, réorganise ses achats d'emballages au niveau national. »
- Offre d'emploi publiée par Brenaz en septembre 2026 : « Credit manager H/F — renforcement du recouvrement clients ».
- Message sur un forum de salariés, non daté : « Ça sent la fin, les fournisseurs ne sont plus payés à temps. »

### Les questions

1. Dans quelles catégories (économique et comptable) se situe Brenaz Emballages ? Quelles conséquences pour l'information disponible ?
2. Qui possède, qui dirige, qui contrôle Brenaz Emballages ? Quels sont ses bénéficiaires effectifs probables ?
3. Calculez le taux de croissance annuel moyen du chiffre d'affaires entre 2023 et 2025.
4. Calculez la marge d'EBE pour chaque année. Comment évolue-t-elle, en points ?
5. Calculez le délai moyen de paiement des clients (créances / chiffre d'affaires × 365) pour chaque année. Que constatez-vous ?
6. Calculez la dette nette et le ratio dette nette / EBE pour chaque année. Comment l'entreprise a-t-elle financé sa croissance ?
7. Attribuez un statut et une cote à chacun des quatre « autres éléments collectés ».
8. Dressez une carte des trois principaux risques et formulez cinq questions à poser à la direction.

### Corrigé

**1. Catégories.** Économiquement, c'est une **PME** (moins de 250 salariés, chiffre d'affaires inférieur à 50 M€). Sur le plan comptable, elle dépasse deux seuils de la petite entreprise (85 salariés > 50 ; 22,9 M€ de chiffre d'affaires > 15 M€) : c'est une **moyenne entreprise**. Elle peut demander à ne publier qu'une présentation simplifiée de son bilan et de son annexe, mais pas garder son compte de résultat confidentiel. Elle doit avoir un commissaire aux comptes.

**2. Propriété, direction, contrôle.**

- *Possèdent* : Brenaz Holding (62 %), le fonds Alpinvest II (30 %), Mme Navarro (8 %).
- *Dirigent* : la présidente est une personne morale, Brenaz Holding, représentée par M. Brenaz ; Mme Navarro est directrice générale.
- *Contrôlent* : M. Brenaz, via sa holding, contrôle la majorité ; mais le fonds dispose d'un **droit de veto** sur les acquisitions et l'endettement au-delà de 2 M€ : le contrôle de ces décisions est donc **partagé** ◐ (à confirmer par la lecture du pacte).
- *Bénéficiaires effectifs* : M. Marc Brenaz ✔ (62 % indirects). Le fonds détient 30 % : un fonds n'est pas une personne physique, il faut identifier les personnes qui le contrôlent, en général à travers sa société de gestion ○ (à rechercher). Mme Navarro, avec 8 %, n'est pas bénéficiaire effective au titre du capital.

**3. TCAM.** 22 900 / 18 400 = 1,2446 ; sur 2 ans : 1,2446^(1/2) = 1,1156 ; **TCAM ≈ 11,6 %** par an.

**4. Marge d'EBE.** 2023 : 1 900 / 18 400 = **10,3 %** ; 2024 : 2 050 / 20 100 = **10,2 %** ; 2025 : 2 150 / 22 900 = **9,4 %**. La marge recule de **0,9 point** entre 2023 et 2025 : la croissance se fait avec une rentabilité légèrement dégradée.

**5. Délai clients.** 2023 : 3 600 / 18 400 × 365 = **71 jours** ; 2024 : **78 jours** ; 2025 : **85 jours**. Les clients paient de plus en plus tard, et les stocks augmentent plus vite que le chiffre d'affaires (+ 50 % contre + 24 %). La croissance **absorbe de la trésorerie** : c'est un problème de besoin en fonds de roulement.

**6. Dette nette.** 2023 : 4 100 − 1 300 = **2 800** ; 2024 : 4 800 − 900 = **3 900** ; 2025 : 6 200 − 400 = **5 800**. Ratio dette nette / EBE : **1,5** ; **1,9** ; **2,7**. La dette nette a plus que doublé : la croissance a été financée par l'endettement. Point d'attention : la dette financière a augmenté de 1,4 M€ en 2025, et de 2,1 M€ en deux ans ; il faut vérifier que le veto du fonds sur l'endettement supérieur à 2 M€ a été respecté (si le seuil s'apprécie par opération ou en cumul).

**7. Statut des éléments.**

| Élément | Statut et cote | Commentaire |
|---|---|---|
| Changement de commissaire aux comptes (BODACC) | ✔ A1 | Fait établi ; la **raison** du changement est inconnue (fin de mandat normale ou désaccord ?) : à demander |
| Réorganisation des achats du grand distributeur | ◐ B3 | Information d'un journal sérieux ; l'**impact** sur Brenaz n'est pas établi |
| Offre d'emploi de credit manager | ✔ A1 sur l'existence de l'offre ; ◐ sur sa signification | Cohérente avec l'allongement des délais clients |
| Message de forum | ○ F4 | Source anonyme, non datée ; à ne pas reprendre comme fait, mais cohérente avec la baisse de trésorerie : vérifier les délais de paiement fournisseurs |

**8. Carte des risques et questions.**

| Risque | Cause | Conséquence possible |
|---|---|---|
| Tension de trésorerie | Allongement des délais clients, hausse des stocks, trésorerie divisée par plus de trois | Difficulté à payer fournisseurs et échéances bancaires |
| Dépendance commerciale | Poids possible du grand distributeur qui réorganise ses achats | Perte de volume, pression sur les prix |
| Endettement et gouvernance | Dette nette multipliée par plus de deux ; veto du fonds au-delà de 2 M€ | Risque de non-respect des clauses bancaires, désaccord entre actionnaires |

Questions à poser à la direction :

1. Quelle part du chiffre d'affaires représente le grand distributeur, et quel est l'impact de sa réorganisation ?
2. Pourquoi le délai de paiement des clients s'allonge-t-il ? Existe-t-il des créances douteuses ou en litige ?
3. Pourquoi le commissaire aux comptes a-t-il changé en 2025 ?
4. Quelles sont les clauses financières des emprunts, et sont-elles respectées ?
5. Le fonds a-t-il approuvé l'augmentation de l'endettement, conformément au pacte ?

### Grille d'évaluation

| Critère | Points |
|---|---|
| Catégories correctement identifiées, avec leurs conséquences | 2 |
| Distinction propriété, direction, contrôle ; bénéficiaires effectifs justifiés, y compris la question du fonds | 4 |
| Calculs exacts (TCAM, marges, délais, dette nette) | 4 |
| Interprétation : lien entre croissance, BFR, trésorerie et dette | 3 |
| Statuts et cotes des éléments, sans présenter de piste comme un fait | 3 |
| Carte des risques et questions pertinentes | 4 |
| **Total** | **20** |

**Seuil de validation : 14/20.** En dessous, reprendre les chapitres correspondants avant d'aborder la Partie I. Les erreurs les plus fréquentes sur cet exercice sont : oublier le veto du fonds dans l'analyse du contrôle, présenter le message de forum comme un fait, et diviser la croissance totale par deux pour obtenir le taux annuel.

---
