---
title: Chapitre 15 — Autres acteurs étatiques, mercenaires cyber et zones grises
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie IV — DPRK, Iran et autres acteurs
  - index.md
---

Ce chapitre couvre les acteurs étatiques non traités en Parties II-III-IV (acteurs régionaux avec capacités cyber croissantes), les mercenaires cyber commerciaux (NSO, Intellexa, Candiru), et les zones grises crime-État.

## 15.1 Acteurs régionaux documentés

**Vietnam — OceanLotus / APT32 / Canvas Cyclone** : aligné sur les intérêts de l’État vietnamien. Meta l’a relié en 2020 à une société d’Hô Chi Minh-Ville, CyberOne. Mission : espionnage régional (ASEAN, Chine, Cambodge), dissidents vietnamiens et opposants politiques à l’étranger, entreprises étrangères opérant au Vietnam. TTP : sophistication croissante, ciblage macOS et mobile (distinctif pour un acteur régional), malware custom (SOUNDBITE, PHOREAL). Campagnes contre BMW et Hyundai documentées (2019). Ciblage notable des journalistes vietnamiens à l’étranger.

**Pakistan — SideCopy, Transparent Tribe** : services pakistanais. Mission : ciblage quasi exclusif de l’Inde — gouvernement, défense, télécoms. TTP : Crimson RAT sur Windows, CapraRAT sur Android, sophistication modérée. Le conflit indo-pakistanais de mai 2025 a relancé l’activité des deux côtés. Campagne continue depuis les années 2010.

**Inde — SideWinder, Patchwork (Dropping Elephant)** : probablement services indiens. Mission : ciblage du Pakistan, de la Chine, et de l’Asie du Sud-Est dans une moindre mesure. SideWinder est particulièrement actif avec des centaines de campagnes documentées. TTP : spear-phishing, malware custom relativement simple.

**Turquie — Sea Turtle / Teal Kurma** : services turcs probablement. Mission : ciblage régional Moyen-Orient/Europe du Sud. **TTP signature : détournement DNS** — le groupe compromet des **bureaux d’enregistrement et opérateurs DNS** pour détourner les résolutions de domaines de ses cibles (Chypre, Grèce, Kurdistan). Technique inhabituelle et sophistiquée. Autre cas : Microsoft l’a vu exploiter une faille inédite d’Output Messenger contre des forces kurdes en Irak (2024-2025). Nom Microsoft : Marbled Dust.

**Amérique latine** — **Blind Eagle / APT-C-36** : acteur latino-américain (probablement colombien selon certaines analyses). Mission : ciblage régional (Colombie, Équateur, Pérou, Venezuela). Cibles : gouvernements, finance, entreprises. Sophistication modérée.

**Corée du Sud** : services sud-coréens ont des capacités cyber importantes mais très peu documentées publiquement (l’écosystème sud-coréen publie moins sur ses propres capacités offensives). Quelques mentions de ciblage de la DPRK, en contre-intelligence.

Ces acteurs régionaux se caractérisent généralement par une sophistication modérée, un ciblage géographique concentré, et une visibilité moindre que les grandes puissances cyber. Ils sont néanmoins actifs et peuvent créer des incidents significatifs dans leurs zones d’influence.

## 15.2 Mercenaires cyber / PSOA (Private Sector Offensive Actors)

Les **PSOA** (*Private Sector Offensive Actors*) sont des entreprises privées qui développent et vendent des capacités cyber offensives à des États (et parfois à d’autres clients). Le marché est dominé par quelques acteurs majeurs.

**NSO Group** (Israël, fondé 2010) — **Pegasus**. Spyware mobile exploitant des **0-day iOS et Android**, permettant une compromission complète du terminal : accès aux messages (y compris messageries chiffrées type Signal et WhatsApp — lecture en post-déchiffrement sur le terminal lui-même), géolocalisation, microphone et caméra à distance, extraction de données.

NSO vend Pegasus exclusivement à des gouvernements (officiellement), avec un discours « lutte antiterroriste et criminalité grave ». La réalité documentée est beaucoup plus large : usage contre des **journalistes** (Jamal Khashoggi et ses proches avant l’assassinat, Cecilio Pineda au Mexique, des dizaines d’autres documentés par le **Pegasus Project** en 2021 — consortium de 17 médias internationaux coordonné par Forbidden Stories), **dissidents** (membres des familles de dissidents saoudiens, marocains, azerbaïdjanais), **chefs d’État et personnalités politiques** (le numéro d’Emmanuel Macron figurait sur la liste étudiée, ce qui ne prouve pas une infection ; celle du chef du gouvernement espagnol a été confirmée par Madrid), **avocats des droits humains**, **militants**.

Implications : NSO a été ajouté à l’**Entity List** du Commerce US en novembre 2021.[^entity-list] **WhatsApp** a gagné : NSO a été jugé responsable fin 2024, condamné en mai 2025 à 167 millions de dollars, somme ramenée à environ 4 millions en octobre 2025, avec une interdiction permanente de viser le service ; appel en cours.[^nso-wa] **Apple** a retiré sa propre plainte en septembre 2024, de crainte d’exposer ses méthodes de détection. L’usage de Pegasus par le gouvernement polonais contre l’opposition (confirmé par Citizen Lab) a fait scandale. NSO a confirmé en octobre 2025 son rachat par des investisseurs américains.

**Intellexa** (consortium européen basé à Chypre/Grèce/Irlande/Macédoine du Nord) — **Predator**. Spyware concurrent de Pegasus, capacités similaires. Documenté par Citizen Lab comme ayant des victimes dans plusieurs pays, notamment des politiciens et journalistes (scandale retentissant en Grèce en 2022-2023, avec ciblage d’un député opposant et de journalistes — affaire **Predatorgate**). Placé sur l’Entity List en juillet 2023, puis sanctionné par le Trésor en mars et septembre 2024. Trois personnes ont été retirées de la liste fin 2025. En février 2026, un tribunal d’Athènes a condamné quatre responsables, dont le fondateur Tal Dilian, à de longues peines, suspendues par l’appel.[^dilian][^intellexa]

**Candiru** (Israël, fondée 2014) — spyware d’abord connu sur Windows, par des failles de navigateur. Documenté par Citizen Lab et Microsoft (qui a identifié la vulnérabilité CVE-2021-33771 exploitée par Candiru). Entity List en novembre 2021. En octobre 2026, Citizen Lab et Confiant décrivent une infection **sans clic par publicité ciblée** contre des équipes d’Al Jazeera : première confirmation technique publique de ce vecteur. Un bloqueur de publicité devient alors une mesure de sécurité.

**Paragon** (Israël) — **Graphite** : infection sans clic par WhatsApp puis iMessage, contre des journalistes et militants, surtout en Italie (2025). Racheté par un fonds américain fin 2024, sous contrat avec la police américaine de l’immigration (ICE).

**Autres noms** : Variston et RCS Lab (Italie/Espagne), QuaDream (fermé en 2023), Memento Labs, héritier de Hacking Team, relié en 2025 à l’espionnage de cibles russes.

**Pourquoi la CTI documente les mercenaires** : leurs outils apparaissent dans les campagnes d’espionnage étatique. Un analyste qui identifie un spyware Pegasus chez une victime sait que le commanditaire est probablement un **client étatique de NSO**, pas un cybercriminel autonome. La liste des clients NSO/Intellexa/Candiru est partiellement publique (via les révélations Citizen Lab, les enquêtes journalistiques, les sanctions) et inclut de nombreux régimes autoritaires ou illibéraux.

**France** : en 2025 et 2026, Apple a notifié plusieurs responsables français. L’ancienne ministre Agnès Pannier-Runacher a déposé plainte fin septembre 2026 ; le logiciel n’est pas identifié publiquement.

**Repères pratiques pour une personne exposée** :

- **Prendre au sérieux une notification** d’Apple, Google ou WhatsApp : elle est rare et rarement fausse. Vérifier en se connectant soi-même au compte, jamais par le lien d’un message.
- **Ne pas réinitialiser** l’appareil avant collecte : sauvegarde chiffrée et *sysdiagnose* permettent l’analyse (MVT d’Amnesty, Citizen Lab, CERT-FR).
- **Mode Isolement** (iOS) ou **Protection avancée** (Android 16) : réduit fortement la surface d’attaque.
- **Redémarrer** régulièrement : beaucoup d’implants ne survivent pas, mais une nouvelle infection sans clic reste possible. Un appareil propre aujourd’hui ne prouve rien pour hier.

## 15.3 Régulations émergentes sur les PSOA

Ce marché fait l’objet d’efforts réglementaires croissants.

**Pall Mall Process** : initiative conjointe franco-britannique lancée en février 2024 à Londres. Objectif : établir un cadre international pour la régulation du marché des capacités cyber commerciales. Trois étapes : déclaration de février 2024, **code de bonnes pratiques pour les États** (Paris, avril 2025), puis **lignes directrices pour l’industrie** (Paris, novembre 2026).[^pallmall] Ces textes sont **volontaires**. Israël, l’Inde ou plusieurs clients importants ne les ont pas rejoints.

**Restrictions d’exportation** : plusieurs pays ont durci les règles d’exportation des technologies de surveillance cyber. L’**Arrangement de Wassenaar** (export control multilatéral) inclut les « intrusion software » depuis 2013. L’UE a un règlement dual-use qui encadre les exportations. Les États-Unis utilisent l’Entity List comme levier.

**Sanctions ciblées** : elles sont **américaines** (Entity List pour NSO, Candiru et Intellexa ; Trésor pour Intellexa et ses dirigeants). L’UE n’a sanctionné aucun de ces fournisseurs. L’effet est réel sur le financement et le recrutement, mais les radiations de fin 2025 et les rachats américains montrent qu’il dépend de la politique du moment.

**Droit européen** : l’article 4 du règlement européen sur la liberté des médias, applicable depuis le 8 août 2025, encadre l’usage de logiciels espions contre les journalistes. Il maintient des exceptions pour les crimes graves, sous contrôle judiciaire. Il n’existe pas d’interdiction générale.

**Limitations** : malgré ces efforts, le marché reste actif. De nouveaux acteurs émergent pour remplacer ceux qui sont sanctionnés. La demande étatique (États autoritaires, certaines démocraties aussi) reste forte. L’efficacité des régulations dépendra de leur universalité — les États qui refusent de coopérer peuvent continuer à s’approvisionner.

## 15.4 Zones grises crime-État

Les **zones grises crime-État** sont l’un des phénomènes les plus importants à comprendre dans le paysage cyber contemporain. Elles recouvrent plusieurs configurations.

**APT41 — la double casquette assumée** : déjà traité au Ch.9. Le cas illustre la tolérance étatique (probablement MSS) pour les activités cybercriminelles personnelles des opérateurs, tant que les priorités étatiques sont respectées.

**Ransomware russophone — la tolérance tacite** : déjà traité au Ch.5. Conti, LockBit ou BlackBasta ont prospéré sous une tolérance tacite. Certains ont des liens documentés avec les services (Conti Leaks 2022 ont révélé des échanges évoquant le FSB). La frontière entre tolérance et connivence est variable selon les groupes.

**DPRK — la méthode criminelle, la finalité étatique** : déjà traité aux Ch.11-12. Lazarus vole des crypto-actifs par des méthodes cybercriminelles, mais la finalité et le commanditaire sont étatiques.

**Hacktivisme instrumentalisé** : déjà traité au Ch.5 (KillNet, NoName057(16), IT Army of Ukraine). Le degré de contrôle varie : projet monté par un organisme d’État (NoName057(16)), façade pilotée par un service (CARR, Handala), ou volontaires appelés publiquement par un gouvernement (IT Army).

**Initial Access Brokers (IAB) — la chaîne fragmentée** : les IAB sont des acteurs cybercriminels qui compromettent des organisations et **vendent l’accès** sur des forums dark web à d’autres acteurs (typiquement des opérateurs ransomware). L’écosystème IAB est massivement russophone. Un accès vendu peut être acheté par un opérateur ransomware classique (finalité criminelle) ou par un acteur étatique qui l’utilise pour un ciblage plus stratégique. La chaîne « IAB → acheteur → usage » brouille l’attribution de l’origine (la compromission initiale) par rapport à l’usage (l’action finale contre la victime).

**Implications pour l’analyse** : face à un incident :

- Ne pas assumer que l’opérateur visible (ransomware, hacktiviste) est l’acteur stratégique réel.
- Identifier si l’accès initial vient d’un IAB — ce qui ajoute une couche analytique.
- Évaluer si le ciblage est cohérent avec une motivation purement financière ou si des signaux étatiques sont présents (choix de cible stratégique, timing politique, absence de monétisation rigoureuse).
- Documenter les incertitudes — dans les zones grises, l’attribution définitive (étatique ou criminel) est souvent impossible sans accès au renseignement non-public.

Le Ch.25 approfondit l’écosystème cyber offensif mondial et ses évolutions.

[^entity-list]: Département du Commerce, [ajout de NSO et Candiru à l'Entity List](https://www.commerce.gov/news/press-releases/2021/11/commerce-adds-nso-group-and-other-foreign-companies-entity-list), 3 novembre 2021.
[^intellexa]: Trésor américain, [sanctions contre le consortium Intellexa](https://home.treasury.gov/news/press-releases/jy2155), 5 mars 2024.
[^nso-wa]: CyberScoop, [WhatsApp obtient une injonction contre NSO](https://cyberscoop.com/whatsapp-wins-injunction-against-nso-group-spyware-damages-reduced/), octobre 2025.
[^dilian]: Amnesty International, [condamnations dans l'affaire grecque](https://www.amnesty.org/en/latest/news/2026/02/greece-spyware-scandal/), février 2026.
[^pallmall]: Ministère de l'Europe et des Affaires étrangères, [lignes directrices à l'intention de l'industrie](https://www.diplomatie.gouv.fr/en/presse-et-ressources/decouvrir-et-informer/actualites/les-lignes-directrices-a-l-intention-de-l-industrie-de-l-intrusion-cyber), novembre 2026.

-----
