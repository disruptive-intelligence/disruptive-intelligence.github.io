---
title: 'Chapitre 24 — Attribution : méthodes, limites et enjeux'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VII — Géopolitique, attribution et prospective
  - index.md
---

## 24.1 Les trois niveaux d’attribution

L’**attribution** d’une cyberopération signifie différentes choses selon le niveau d’analyse. La confusion entre ces niveaux est la première source d’erreur analytique.

**Niveau 1 — Attribution technique** : relier une activité observée à un **intrusion set** identifié (APT29, Sandworm, Volt Typhoon, etc.). Fondée sur les TTP, l’infrastructure, le malware, la victimologie. Seuil de preuve : cohérence du faisceau technique avec un profil documenté. C’est l’attribution la plus accessible et la plus couramment produite par les vendors CTI.

**Niveau 2 — Attribution opérationnelle** : relier l’intrusion set à un **service ou une unité spécifique** (SVR russe, MSS Tianjin chinois, Lazarus/RGB nord-coréen, MOIS iranien). Nécessite des évidences supplémentaires — renseignement sur l’organisation sponsor, patterns d’horaires, artefacts linguistiques. Seuil de preuve : lien démontré entre l’intrusion set et une organisation spécifique.

**Niveau 3 — Attribution stratégique** : relier l’opération à un **État et une intention politique**. Qui a commandité ? Dans quel but stratégique ? Quels objectifs géopolitiques servis ? Seuil de preuve : compréhension contextuelle et renseignement non-technique (HUMINT, SIGINT stratégique, contexte diplomatique).

Les trois niveaux ont des **seuils de preuve croissants** et des **implications différentes**. Une attribution technique (« c’est APT29 ») est différente d’une attribution stratégique (« opération du SVR commanditée dans le cadre de la collecte de renseignement sur les positions européennes vis-à-vis de l’Ukraine »).

Les attributions publiques gouvernementales (indictments DOJ, advisories Five Eyes) visent souvent les niveaux 2 et 3. Elles donnent rarement toutes leurs preuves. Les rapports CTI privés s’arrêtent souvent au niveau 1-2, laissant les considérations stratégiques en termes plus prudents.

**Le vocabulaire français** : l’ANSSI distingue l’**imputation**, travail technique qui relie une activité à un **mode opératoire d’attaque** (MOA), et l’**attribution**, décision politique qui désigne un responsable. Un rapport du CERT-FR peut décrire un mode opératoire sans nommer d’État. Lire « réputé lié à » comme une attribution officielle est une erreur fréquente.

## 24.2 Les évidences d’attribution

Plusieurs catégories d’évidences construisent l’attribution. Leur **convergence** renforce la confiance, leur divergence l’affaiblit.

**TTP / tradecraft** : la manière dont l’attaquant opère. Patterns de reconnaissance, choix de vecteurs, outils utilisés, techniques de persistence, de mouvement latéral, d’exfiltration. Les TTP sont plus durables que les IoC (Pyramide de la Douleur), et un tradecraft mature est une signature forte.

**Infrastructure** : domaines, IP, certificats, serveurs C2, patterns d’enregistrement. Un même attaquant réutilise souvent des patterns d’infrastructure (même registrar, même hébergeur, même structure de sous-domaines) : une erreur fréquente, même chez les acteurs sophistiqués. La valeur de l’adresse IP baisse avec les réseaux de relais partagés entre plusieurs groupes (Ch.9).

**Malware** : familles de malware, signatures techniques du code, patterns de développement (commentaires, noms de variables, structure), artefacts de compilation (paths PDB, fuseau horaire de la machine de compilation, langue du système).

**Victimologie** : qui est ciblé ? Si une campagne cible exclusivement des entreprises de semiconducteurs dans l’UE et les US, le profil des cibles est un signal — la Chine a un intérêt documenté, la Russie moins, la DPRK encore moins. La victimologie aligne sur les priorités stratégiques connues.

**Timing géopolitique** : l’attaque coïncide-t-elle avec un événement politique ? Une tentative d’ingérence électorale avant un scrutin, une campagne contre des institutions ukrainiennes lors d’une escalade militaire, un ciblage énergétique en hiver — le timing renforce certaines hypothèses.

**Renseignement HUMINT / SIGINT** : accessible seulement aux services étatiques. Les attributions publiques gouvernementales peuvent s’appuyer sur ce renseignement (sans le révéler). Les vendors privés n’y ont pas accès, d’où la différence de nature entre attribution publique gouvernementale et rapport CTI privé.

**Erreurs opérationnelles** : artefacts qui trahissent l’origine. Langue maternelle dans les commentaires de code, fuseau horaire de la machine de compilation, réutilisation d’infrastructure déjà attribuée, horaires de travail compatibles avec un fuseau horaire donné.

**Lien avec des indictments antérieurs** : si des opérateurs nommément identifiés par un indictment antérieur réapparaissent (mêmes emails, mêmes identités), l’attribution devient extrêmement solide.

**Ce que vaut chaque indice** :

| Indice | Coût de falsification | Force |
|---|---|---|
| Langue, fuseau, nom de fichier | Très faible | Faible |
| Adresse IP, hébergeur | Faible | Faible, vieillit vite |
| Outil public (Cobalt Strike, ARTEX) | Nul | Nulle |
| Outil propre et code partagé | Moyen | Moyenne : le code se vole et se prête |
| Clé privée, serveur ou compte de gestion commun | Élevé | Forte |
| Erreur humaine (compte personnel, connexion directe) | Très élevé | Très forte |
| Fuite interne (i-Soon) ou source judiciaire | Très élevé | Très forte, à authentifier |

## 24.3 Les pièges classiques de l’attribution

Plusieurs pièges classiques doivent être systématiquement écartés.

**False flags** : un attaquant plante délibérément des indices qui pointent vers un autre acteur. **Olympic Destroyer (2018)** est le cas d’école : un en-tête technique (*Rich header*) copié d’un outil de Lazarus faisait croire à la Corée du Nord. Kaspersky a démontré le faux, sans désigner l’auteur.[^olympic] L’attribution au GRU est venue de responsables américains en 2018, puis de l’inculpation d’octobre 2020. Leçon : un indice trop net se vérifie d’abord. Démonter un faux drapeau ne dit pas encore qui l’a posé.

**Piggybacking sur une autre APT** : **Turla** a utilisé l’infrastructure d’APT34 (OilRig, Iran) pour ses propres opérations. Une victime qui voit une intrusion en provenance d’infrastructure connue comme iranienne peut être trompée sur l’origine réelle. La coopération existe aussi : ESET a vu en 2025 des outils de Gamaredon relancer une porte dérobée de Turla (Ch.7).

**Outils partagés** : **Cobalt Strike** est utilisé par presque tous les acteurs offensifs (APT étatiques, red teams légitimes, groupes ransomware). La seule présence de Cobalt Strike ne discrimine rien. Les infrastructures Let’s Encrypt, les VPS génériques, les services cloud légitimes sont utilisés par tous.

**Infrastructure louée / partagée** : les VPS sont loués, les domaines enregistrés via des registrars communs. Une IP qui a hébergé une opération APT29 il y a deux ans peut héberger aujourd’hui un site e-commerce légitime ou une opération totalement distincte.

**Biais géopolitiques** : attribuer à la Russie « par défaut » parce que le contexte le rend plausible est une erreur méthodologique. La discipline ACH exige de tester **plusieurs hypothèses** contre les mêmes évidences.

**Biais de confirmation** : une fois une hypothèse formulée tôt, l’investigateur tend à chercher des preuves qui la confirment et à ignorer celles qui la contredisent. Parade : formuler explicitement l’hypothèse, puis **chercher activement** les évidences qui l’invalideraient.

**Effet de signature reconnue** : reconnaître un pattern connu produit une sensation de certitude (« c’est Volt Typhoon, je le sens »). Cette intuition est utile mais doit être formalisée et testée contre les alternatives.

**Cas réel de désaccord : la Pologne, décembre 2025.** Le CERT Polska relie l’**infrastructure** à Static Tundra (FSB). ESET rapproche l’**effaceur** de Sandworm (GRU), avec une confiance moyenne. Le CERT Polska juge ces ressemblances trop générales pour conclure.[^certpl-2] Les deux analyses sont sérieuses et ne regardent pas les mêmes traces. Le bon compte rendu garde les deux : « service russe, très probable ; unité, débattue ».

**L’IA brouille un indice de plus** : le CERT Polska estime que LazyWiper a été largement écrit par un modèle de langage et refuse de s’en servir pour attribuer. Le style du code compte moins qu’avant.

## 24.4 Les niveaux de confiance et le vocabulaire calibré

L’attribution ne produit jamais de certitudes absolues. La communication analytique utilise un **vocabulaire calibré** — les **Words of Estimative Probability** (WEP), hérités de la tradition analytique CIA et repris par de nombreux services et vendors CTI, avec des bornes qui varient. L’échelle ci-dessous suit la directive américaine ICD 203.

|Expression                                   |Probabilité|
|---------------------------------------------|-----------|
|Almost certain / Quasi-certain               |>95 %      |
|Very likely / Très probable                  |80-95 %    |
|Likely / Probable                            |55-80 %    |
|Roughly even chance / Indéterminé            |45-55 %    |
|Unlikely / Improbable                        |20-45 %    |
|Very unlikely / Très improbable              |5-20 %     |
|Almost certainly not / Quasi-certainement non|<5 %       |

**Usage** : une attribution publique doit situer son niveau de confiance. **Deux échelles à ne pas mélanger** : la **probabilité** dit à quel point une hypothèse est vraisemblable ; la **confiance** dit à quel point les sources sont solides et nombreuses. On peut écrire « probable, avec une confiance faible » si une seule source fragile soutient l’hypothèse.

**Évolution de la confiance** : la confiance peut évoluer avec de nouvelles évidences. Une attribution à confiance modérée au jour J peut devenir attribution à haute confiance au jour J+30, ou rester à confiance modérée indéfiniment.

**Règles de communication** :

- Jamais « certain » sans qualification.
- Ne pas mettre probabilité et confiance dans la même phrase sans les définir.
- Préciser le **niveau** d’attribution (technique, opérationnelle, stratégique).
- Documenter les **évidences majeures**.
- Mentionner les **hypothèses alternatives considérées et écartées**.
- Identifier les **indicateurs de révision** — ce qui, si trouvé, remettrait en question l’attribution.

## 24.5 L’attribution publique par les gouvernements

Les attributions publiques gouvernementales ont un statut particulier. Elles conjuguent renseignement technique, SIGINT/HUMINT classifié, et considérations diplomatiques.

**Formats** :

- **Advisories conjoints** (NSA/CISA/FBI + Five Eyes + alliés) : ton technique, IoC partagés, TTP détaillées.
- **Indictments DOJ** : mise en accusation formelle avec détails opérationnels publiés. Effet de naming and shaming.
- **Sanctions (OFAC, UE, UK)** : désignation de personnes et entités, interdiction de transactions. Effet financier et symbolique.
- **Déclarations officielles** : communiqués diplomatiques, déclarations aux parlements, auditions publiques.
- **Rapports gouvernementaux** : rapports annuels des agences (ANSSI Panorama de la cybermenace, NCSC Annual Review, CISA reports).
- **Déclaration française** : le ministère des Affaires étrangères attribue, le **C4** (ANSSI, COMCYBER, DGA, DGSE, DGSI) publie la note technique. Trois exemples : APT28 (avril 2025), Centre 16 du FSB (juillet 2026), unité iranienne Shahid Kaveh (novembre 2026).

**Pourquoi publier** : naming and shaming, coordination internationale, dissuasion, armement des défenseurs, appui aux sanctions.

**Pourquoi ne pas publier** : protection des sources et méthodes, considérations diplomatiques, niveau de preuve insuffisant, valeur continue de la surveillance (révéler un pré-positionnement détecté peut compromettre la capacité de le surveiller).

L’attribution publique est un **acte politique** autant que technique.

## 24.6 Les attributions privées : vendors CTI

Les vendors CTI privés produisent massivement des attributions — avec forces et limites distinctes des attributions publiques gouvernementales.

**Forces** :

- **Visibilité privée massive** : Microsoft voit les signaux sur des milliards d’endpoints et tenants O365, CrowdStrike sur des millions d’endpoints EDR, Mandiant sur des milliers d’incidents IR par an.
- **Agilité de publication** : rapports techniques en quelques semaines, vs plusieurs mois pour les attributions gouvernementales.
- **Détail technique** : IoC, TTP, samples de malware, timeline. Les attributions gouvernementales sont souvent plus synthétiques.

**Limites** :

- **Pas d’accès au renseignement classifié** : HUMINT, SIGINT non-cyber. L’attribution stratégique (niveau 3) est plus difficile.
- **Risques commerciaux** : un vendor qui attribue à un État peut subir des conséquences (perte de clients, contentieux). Incite à la prudence.
- **Qualité variable** : Mandiant, CrowdStrike, Microsoft, Kaspersky, ESET, Unit 42 (Palo Alto), Recorded Future, Sekoia ont une réputation établie. D’autres vendors produisent des rapports moins fiables.

**Règle pratique** : croiser les attributions privées de plusieurs vendors sérieux. Mais vérifier que ces sources sont **indépendantes** : trois rapports qui citent la même adresse IP du même premier rapport ne font qu’une seule preuve.

**Lire aussi le biais national** : un éditeur voit surtout les victimes de ses clients. Les éditeurs occidentaux documentent peu les opérations occidentales ; les éditeurs chinois (Qihoo 360, QiAnXin) et russes (Kaspersky) les documentent davantage, avec leurs propres contraintes.

## 24.7 Fil rouge — BLACKOUT Épisode 6

> **⚡ BLACKOUT — Épisode 6 : la matrice ACH complète**
>
> Le CERT met à plat l’attribution avec une matrice ACH. Les hypothèses testées :
>
> - **H1a** : Sandworm (GRU, unité 74455).
> - **H1b** : Berserk Bear / Static Tundra (Centre 16 du FSB).
> - **H2** : cluster chinois (Volt Typhoon ou similaire) — pré-positionnement stratégique.
> - **H3** : nouveau cluster étatique non attribué — acteur émergent, intention indéterminée.
> - **H4** : acteur non-étatique sophistiqué — cybercriminel de haut niveau.
> - **H5** : faux drapeau, un acteur imitant un service russe ou chinois.
>
> **Matrice ACH (extrait)** :
>
> |Évidence                                         |H1a GRU|H1b FSB|H2 Chine|H4 Crime|Valeur|
> |-------------------------------------------------|:-----:|:-----:|:------:|:------:|------|
> |Exploitation Ivanti CVE-2024-21887               |C      |C      |C       |C       |Nulle |
> |Outils standards, LotL, pas de code propre       |I      |C      |C       |C       |Moyenne|
> |DLL sideloading dans une application de supervision|C    |C      |C       |C       |Faible|
> |Balise HTTPS régulière de 27 min                 |C      |C      |I       |C       |Faible|
> |Cible : poste d’ingénierie d’un réseau électrique|C      |C      |C       |I       |Moyenne|
> |42 jours sans action                             |C      |C      |C       |I       |Moyenne|
> |Vol limité à des schémas et à l’annuaire         |C      |C      |C       |I       |Moyenne|
> |Pays visés : soutiens de l’Ukraine               |C      |C      |N       |N       |Faible|
> |Aucune demande d’argent                          |C      |C      |C       |I       |Forte |
>
> **Lecture** : C = cohérent ; I = incohérent ; N = ne discrimine pas. La colonne **Valeur** dit si l’indice aide à départager. H3 (acteur inconnu) n’a pas de colonne : rien ne peut le contredire, donc le tableau ne peut pas le tester. H5 se traite à part, en cherchant des indices trop voyants.
>
> **Ce que montre le tableau** :
>
> - **H1a** : une incohérence, l’absence de code propre à Sandworm.
> - **H1b** : aucune incohérence, ce qui n’est pas une preuve.
> - **H2** : une incohérence faible, car une balise régulière se configure en une minute.
> - **H4** : quatre incohérences, mais liées entre elles. Elle devient **très improbable**, pas impossible : un courtier d’accès peut attendre avant de revendre.
> - **H5** : aucun indice trop voyant relevé.
>
> **Piège évité** : « LotL dominant » et « pas de malware propre » décrivent le **même fait**. Les compter deux fois aurait gonflé H2.
>
> **Conclusion d’attribution** :
>
> - **Acteur étatique** : très probable (80-95 %).
> - **Service russe (H1a ou H1b)** : hypothèse en tête, confiance **faible à modérée**. Elle repose surtout sur la cible et le contexte, pas sur une preuve technique.
> - **Choix entre GRU et FSB** : impossible en l’état. Le précédent polonais montre que même des équipes expérimentées divergent.
> - **Chine (H2)** : possible, non écartée.
>
> **Formulation transmise** : « Pré-positionnement dans un réseau industriel par un acteur étatique, très probable. Origine russe plus vraisemblable que les autres hypothèses, confiance faible à modérée. Unité non déterminée. »
>
> **Indicateurs de révision identifiés** :
>
> - Outil propre à Sandworm, ou infrastructure recoupant celle décrite pour Static Tundra → H1a ou H1b renforcée.
> - Si un pattern d’infrastructure chinois documenté (routeurs SOHO compromis, C2 via IP résidentielles) est trouvé → H2 renforcée.
> - Si 2+ opérateurs européens confirment des TTP identiques via ISAC → la campagne est confirmée, mais **pas son auteur** : l’étendue des victimes n’identifie personne à elle seule.
>
> Le CERT transmet le dossier à l’ANSSI pour coordination nationale et aux partenaires européens.

[^olympic]: Kaspersky, [*OlympicDestroyer is here to trick the industry*](https://securelist.com/olympicdestroyer-is-here-to-trick-the-industry/84295/), mars 2018.
[^certpl-2]: CERT Polska, [rapport du 30 janvier 2026](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/), section « Attribution ».

-----
