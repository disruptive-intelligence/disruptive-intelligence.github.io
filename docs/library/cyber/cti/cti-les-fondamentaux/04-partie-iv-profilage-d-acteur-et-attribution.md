---
title: Partie IV — Profilage d'acteur et attribution
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - index.md
---

*Comment construire un profil d'acteur, analyser son tradecraft, et naviguer dans la discipline la plus sensible de la CTI : l'attribution.*

---


## Chapitre 15 — Construire un Threat Actor Profile

### 15.1 Les composantes du profil

Un profil d'acteur complet comprend : **identité et alias** (pseudos, clusters, noms selon les vendors — avec les mappings croisés), **sponsor présumé** (avec niveau de confiance explicite — « attribution GRU avec confiance modérée basée sur... »), **objectifs** (espionnage, sabotage, gain financier, pré-positionnement — déduits de la victimologie et des actions on objectives), **victimologie** (secteurs, géographies, profils d'organisations ciblées — l'outil d'attribution le plus sous-estimé : un acteur qui cible systématiquement les opérateurs d'énergie européens a un profil très différent d'un acteur qui cible des entreprises de toutes tailles dans tous les secteurs), **TTP** (mapping ATT&CK avec les procédures spécifiques — pas juste les techniques génériques), **outils** (malware custom, frameworks C2, outils légitimes détournés — attention, l'usage d'outils banals n'indique pas un acteur médiocre : beaucoup de groupes très capables les choisissent pour se fondre dans la masse), **infrastructure** (patterns d'enregistrement de domaines, hébergement préféré, ASN récurrents, certificats — le « fingerprint infrastructurel »), **campagnes** (historique des opérations connues avec timeline), et **évolution** (comment le tradecraft change dans le temps — un acteur qui change ses TTP est un acteur qui apprend de ses détections).

**Un profil n'est pas un portrait.** Le débutant remplit chaque case, y compris celles pour lesquelles il ne sait rien, et le document paraît complet. L'analyste expérimenté laisse des cases vides et les date. « Méthode d'exfiltration : non observée à ce jour » est une ligne précieuse. Elle évite qu'un collègue interprète le silence comme une absence, et elle indique au prochain enquêteur ce qu'il doit chercher.

### 15.2 La victimologie comme outil d'attribution

La victimologie est l'outil d'attribution le plus sous-estimé et le plus résistant aux faux drapeaux. Un attaquant peut imiter les TTP d'un autre acteur, utiliser la même infrastructure, et déployer un outil similaire — mais il ne peut pas facilement falsifier sa victimologie. Un acteur qui cible systématiquement les opérateurs d'énergie, les sous-traitants de défense, et les agences gouvernementales en Europe a un profil de victimologie qui pointe vers un nombre limité de sponsors possibles. La corrélation victimologique est donc un complément essentiel à la corrélation technique.

**Une réserve importante.** La victimologie résiste mieux aux déguisements, sans être infaillible. Nous ne connaissons que les victimes qui ont détecté l'attaque et accepté d'en parler. Si seuls les énergéticiens d'un pays échangent entre eux, l'attaquant paraîtra spécialisé dans l'énergie de ce pays. Demandez-vous toujours si la carte des victimes dessine les intentions de l'attaquant ou la portée de vos propres lunettes.

---


## Chapitre 16 — Analyse des TTP et du tradecraft

### 16.1 Au-delà du mapping ATT&CK

Le mapping ATT&CK (« l'acteur utilise T1059.001 PowerShell ») est nécessaire mais insuffisant pour le profilage. Ce qui distingue les acteurs entre eux, c'est la **procédure** — le « comment exactement ». Deux acteurs peuvent utiliser PowerShell (même technique) avec des méthodes radicalement différentes : l'un utilise `-EncodedCommand` avec un payload en base64, l'autre utilise `Invoke-Expression` avec un téléchargement depuis un serveur compromis. Ces différences procédurales sont le « fingerprint comportemental » de l'acteur — plus durable que les IoC et plus distinctif que les techniques ATT&CK génériques.

**Deux attaquants, une technique, deux signatures.** Tous deux créent une tâche planifiée. Le premier la nomme `OneDrive Reporting Task`, la programme à 10 h 07 chaque jour ouvré, puis efface sa trace dans l'historique. Le second la nomme `aaa`, la lance chaque minute et l'oublie. ATT&CK leur donne le même numéro. Le nom choisi, l'heure, le nettoyage, la patience racontent pourtant deux personnes différentes. Notez ces détails même lorsqu'ils semblent dérisoires : ils feront le lien dans dix-huit mois, quand tous les domaines auront changé.

### 16.2 Le tradecraft comme signature

Le tradecraft est l'ensemble des choix opérationnels de l'attaquant : quel vecteur d'accès initial, quel outil pour le mouvement latéral, quel mécanisme de persistence, quel pattern de beaconing C2, quelle méthode d'exfiltration, et quel niveau d'OPSEC. Ces choix forment un « style » qui est relativement stable dans le temps (changer de tradecraft coûte cher en entraînement et en risque opérationnel). L'analyste CTI qui documente le tradecraft d'un acteur au niveau procédural — pas juste au niveau technique ATT&CK — construit un profil qui permet la détection et l'attribution même quand les IoC changent.

---


## Chapitre 17 — Attribution : méthode, rigueur et limites

### 17.1 Les niveaux d'attribution

L'attribution opère à trois niveaux de profondeur croissante. L'**attribution technique** (quel outil a été utilisé, quelle infrastructure) est la plus facile — c'est le domaine du forensic et de l'analyse de malware. L'**attribution opérationnelle** (quel groupe a conduit l'opération) est plus difficile — elle repose sur la corrélation de TTP, d'infrastructure, et de victimologie. L'**attribution stratégique** (quel État ou organisation a commandité l'opération) est la plus difficile — elle intègre le contexte géopolitique, les capacités connues, les intérêts stratégiques, et parfois du renseignement humain ou technique non public. Chaque niveau a son propre seuil de preuve et son propre niveau de confiance.

### 17.2 Les pièges de l'attribution

Les **false flags** sont la menace la plus sérieuse : un acteur imite délibérément les TTP, les outils, ou l'infrastructure d'un autre acteur pour brouiller l'attribution. Olympic Destroyer (2018) est le cas d'école. Le programme portait une empreinte de compilation identique à celle d'un outil du groupe nord-coréen Lazarus. En y regardant de près, des chercheurs ont montré que cette empreinte ne correspondait pas au reste du fichier : elle avait été copiée pour tromper.[^od] L'attaque a ensuite été attribuée au GRU russe. Les **outils partagés** compliquent l'attribution : Cobalt Strike est utilisé par des dizaines d'acteurs étatiques et criminels — sa présence ne discrimine aucun acteur. Les **biais géopolitiques** peuvent déformer l'analyse : attribuer à la Russie ou à la Chine « par défaut » parce que le contexte géopolitique le rend plausible, sans évidences techniques suffisantes.

**La question qui précède toutes les autres : en avez-vous besoin ?** Une PME victime d'un rançongiciel n'a pas à savoir quel service secret tolère le groupe. Elle a besoin de connaître ses méthodes, sa fiabilité quand il promet de déchiffrer et ses délais de publication. L'attribution technique et le profil du groupe suffisent. L'attribution à un État devient utile lorsqu'elle change une décision : dépôt de plainte, information des autorités, choix d'un fournisseur, niveau de protection à maintenir pendant des années. Lorsque ce n'est pas le cas, le temps passé à chercher le drapeau est pris sur la défense.

### 17.3 Le devoir de prudence

Une attribution erronée a des conséquences réelles : décisions de sécurité mal orientées (si on croit que c'est un cybercriminel alors que c'est un État, les contre-mesures sont inadaptées), tensions diplomatiques (si un gouvernement attribue publiquement une attaque à un État sur la base d'une analyse CTI insuffisante), et poursuites judiciaires erronées. L'analyste qui attribue porte une responsabilité — d'où la discipline du niveau de confiance et du « what if I'm wrong ».

[^od]: Kaspersky, [OlympicDestroyer is here to trick the industry](https://securelist.com/olympicdestroyer-is-here-to-trick-the-industry/84295/), mars 2018.

---


## Chapitre 18 — Le naming problem et la gestion des clusters

Chaque éditeur CTI nomme les acteurs selon sa propre convention : CrowdStrike utilise des animaux (Bear = Russie, Panda = Chine), Microsoft utilise des phénomènes météo (Blizzard = Russie, Typhoon = Chine), Mandiant utilise APT/UNC/FIN, ESET privilégie des noms inventés à partir d'indices du code. Résultat : APT28 = Fancy Bear = Forest Blizzard = Sofacy = Sednit = Pawn Storm — le même acteur avec 6+ noms.

Le problème du **split/merge** aggrave le chaos : deux vendors peuvent traquer le même acteur sous deux clusters différents (split), ou regrouper deux acteurs distincts sous un même nom (merge). Les fusions sont rétrospectives : quand un vendor détermine que UNC-2452 et NOBELIUM sont le même acteur, il les fusionne — mais pendant des mois, les deux noms ont coexisté dans les rapports.

La discipline du cluster : quand l'analyste observe une activité nouvelle qui ne matche aucun acteur connu, il crée un cluster temporaire avec un nom interne (UNC-VOLT dans MERIDIAN). Le cluster est documenté comme « non attribué » jusqu'à ce que suffisamment de données s'accumulent pour soit l'attribuer à un acteur connu (merge), soit le confirmer comme un nouvel acteur (promotion en APT/FIN/etc.), soit le déclasser (l'activité s'arrête sans suite).

**Quand réunir deux clusters ?** Deux dossiers partagent un hébergeur. Est-ce suffisant ? Non : des milliers de clients le partagent aussi. Ils partagent un certificat fabriqué par l'attaquant et retrouvé nulle part ailleurs ? L'argument est sérieux. Ils partagent en plus une même faute d'orthographe dans une commande et des victimes du même secteur ? On peut les réunir, en gardant la trace de la décision. Conservez toujours les deux anciens dossiers. Séparer des œufs battus est difficile, et une fusion hâtive contamine tous les rapports suivants.

---


## Chapitre 19 — Cas de profilage et d'attribution documentés

### 19.1 SolarWinds / SUNBURST (2020) — attribution à APT29

L'une des campagnes contre la chaîne d'approvisionnement les plus marquantes. L'attaquant a compromis le processus de fabrication du logiciel SolarWinds Orion et inséré une porte dérobée, SUNBURST, dans des mises à jour légitimes. Il faut ici distinguer deux nombres. Moins de 18 000 clients ont installé une version piégée, selon l'entreprise.[^sw18] Seule une petite partie d'entre eux, une centaine d'entreprises et quelques administrations américaines, a réellement fait l'objet d'une intrusion poursuivie à la main. Confondre les *exposés* et les *ciblés* est l'une des erreurs les plus courantes de la profession.

L'attribution à APT29, rattaché au SVR, repose sur un faisceau : une furtivité extrême, l'abus de services cloud, le choix des cibles et des éléments non publics détenus par les États. Le centre britannique NCSC l'a jugée « hautement probable » en avril 2021, en même temps que l'annonce américaine.[^sw] Remarquez la formule. Même avec les moyens d'un service de renseignement, on énonce une probabilité.

### 19.2 NotPetya (2017) — false flag ransomware

Le wiper le plus destructeur de l'histoire ($10 Mrd de dégâts mondiaux). Distribué via une mise à jour piégée du logiciel de comptabilité ukrainien MeDoc, il se propageait via EternalBlue + Mimikatz. Il ressemblait à un ransomware (demande de rançon affichée) mais était en réalité un wiper (la clé de déchiffrement n'existait pas). L'attribution à Sandworm/GRU repose sur le vecteur (supply chain via un logiciel spécifiquement ukrainien — cohérent avec les campagnes Sandworm contre l'Ukraine), les liens de code et d'infrastructure avec des opérations antérieures du même groupe en Ukraine (l'emploi d'EternalBlue, lui, ne prouvait rien : l'outil était public depuis avril 2017), et le contexte géopolitique (escalade du conflit russo-ukrainien). Le déguisement en ransomware est un false flag classique : faire croire à du cybercrime pour masquer du sabotage étatique.

![Écran d’un poste touché par NotPetya, avec un message de rançon en anglais](../../../assets/cti-les-fondamentaux-notpetya-ecran.webp)

*L’écran d’un poste touché en juin 2017. Le message promet un déchiffrement qui n’était pas possible. Image : Jbuket, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:PetyaA.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) (recadrée).*

### 19.3 Cloud Hopper (2016-2018) — attribution par victimologie

APT10 (MSS/Chine) a compromis des MSP (Managed Service Providers) pour accéder aux réseaux de leurs clients — des centaines d'entreprises dans des dizaines de pays. L'attribution repose fortement sur la victimologie : les données volées correspondaient aux priorités stratégiques de la Chine (propriété intellectuelle dans les secteurs technologique, industriel, et défense), et le ciblage systématique des MSP (qui donnent un accès à de multiples organisations) est cohérent avec les objectifs d'espionnage à grande échelle du MSS.

### 19.4 Un cas de révision d'attribution

L'attribution n'est pas définitive — elle peut être révisée quand de nouvelles données apparaissent. L'analyste mature accepte la révision comme un signe de rigueur, pas d'échec. Le cas Olympic Destroyer (2018) illustre ce point. En quelques jours, des équipes sérieuses ont relevé des ressemblances avec la Corée du Nord, d'autres avec la Chine ou la Russie, et certaines ont eu la sagesse de n'attribuer à personne. Des analyses approfondies ont ensuite montré que l'indice nord-coréen le plus convaincant était un faux.[^od-2] L'attribution a été révisée — un processus douloureux mais nécessaire qui a renforcé la crédibilité de la communauté CTI.

**Comment annoncer que l'on s'est trompé.** « Le 12 mars, nous estimions probable un lien avec le groupe A. Un élément reçu le 4 mai le contredit. Nous jugeons désormais plus probable un lien avec le groupe B. Nos recommandations 1 à 3 ne changent pas ; la quatrième est retirée. » Quatre phrases, une date, un motif et la conséquence pratique. Les lecteurs pardonnent volontiers une révision présentée ainsi. Ils pardonnent beaucoup moins une page modifiée en silence.

[^sw18]: Wikipédia, [SolarWinds](https://en.wikipedia.org/wiki/SolarWinds), qui cite la déclaration de l'entreprise à l'autorité boursière américaine, décembre 2020.
[^sw]: NCSC britannique, [le Royaume-Uni et les États-Unis désignent la Russie](https://www.ncsc.gov.uk/news/uk-and-us-call-out-russia-for-solarwinds-compromise), 15 avril 2021.
[^od-2]: Kaspersky, [OlympicDestroyer is here to trick the industry](https://securelist.com/olympicdestroyer-is-here-to-trick-the-industry/84295/), mars 2018.

---
