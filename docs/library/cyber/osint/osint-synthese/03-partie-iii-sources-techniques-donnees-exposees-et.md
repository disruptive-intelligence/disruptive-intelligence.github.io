---
title: Partie III — Sources techniques, données exposées et dark web
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

*Au-delà des réseaux sociaux, l'investigateur interroge les registres d'entreprises, l'infrastructure technique, les données fuitées et le dark web — des sources qui partagent un point commun : elles sont techniques, souvent structurées, et révèlent ce que la surface du web ne montre pas.*

---


## Chapitre 9 — Investigation corporate et structures juridiques

### 9.1 Les registres d'entreprises par juridiction

- **France** : Annuaire des entreprises et INPI (gratuits), Pappers, Infogreffe (actes payants), BODACC. Le registre des bénéficiaires effectifs est **fermé au public** depuis juillet 2024 : il faut un intérêt légitime.[^rbefr]
- **Royaume-Uni** : Companies House, gratuit, bénéficiaires effectifs compris. L'identité des dirigeants y est vérifiée depuis novembre 2025.[^chouse]
- **États-Unis** : SEC EDGAR pour les sociétés cotées, registres de chaque État.
- **Luxembourg** : LBR. **Suisse** : Zefix. **Malte** : Malta Business Registry.
- **Plusieurs pays** : OpenCorporates, Orbis (payant).
- **Juridictions opaques** : base Offshore Leaks de l'ICIJ, Aleph Pro (gratuit sur demande pour le journalisme non lucratif),[^aleph] et registres des pays de transit.

### 9.2 Le workflow d'investigation corporate

1. Registre, dirigeants, actionnaires, bénéficiaire effectif.
2. Sanctions et personnes politiquement exposées.
3. Liens entre sociétés : dirigeants, actes, adresse.
4. Comptes déposés.
5. Domaines et infrastructure.
6. Graphe.

**Signaux d'alerte.** Société récente à gros chiffre d'affaires, simple domiciliation, ni site ni salarié visible, dirigeant aux mandats sans rapport, cascade de juridictions.

### 9.3 Les montages opaques

Sociétés écrans, trusts, nominees, layering, round-tripping. Pour chaque : principe, red flags, sources d'investigation. L'articulation : ce cours identifie les structures et les red flags ; le cours FININT analyse les flux financiers en profondeur.

**Faux positifs fréquents :** une société dans une juridiction offshore n'est pas intrinsèquement suspecte (de nombreuses structures légitimes utilisent des holdings luxembourgeoises ou irlandaises pour des raisons fiscales légales). Un nominee director n'est pas nécessairement un prête-nom criminel (c'est une pratique courante dans certaines juridictions). **Ce qui constitue un signal vs un élément corroboré :** une société au Panama = signal (à investiguer davantage). Une société au Panama + même adresse que 45 autres sociétés + prête-nom cité dans une fuite publiée par l'ICIJ + flux incohérents avec l'activité déclarée = faisceau sérieux. L'adresse partagée, seule, ne relie pas les clients d'un domiciliataire.

> **🎯 MIRAGE — Épisode 5 :** Delta Consulting Ltd (Malte, mars 2020) : Delaunay administrateur et actionnaire unique déclaré, siège chez un domiciliataire (47 autres entités). Verde Holdings (Chypre, janvier 2022) : actionnaire déclaré, Delta. Une fuite publiée par l'ICIJ mentionne un flux de Delta vers Verde (B2). Le lien TechnoVert → Delta reste **supposé** (C3).

[^rbefr]: Lefebvre Dalloz, [Registre des bénéficiaires effectifs : nouvelles règles d'accès depuis le 26 avril 2026](https://formation.lefebvre-dalloz.fr/actualite/registre-des-beneficiaires-effectifs-nouvelles-regles-dacces-et-procedure-renforcee-depuis-le-26-avril-2026) (décret n° 2026-310 du 24 avril 2026) ; Transparency International, [Countdown to New EU Beneficial Ownership Rules](https://www.transparency.org/en/news/countdown-to-new-eu-beneficial-ownership-rules).
[^chouse]: GOV.UK, [Identity verification is making the UK's company register more trustworthy](https://www.gov.uk/government/news/identity-verification-is-making-the-uks-company-register-more-trustworthy), 2026.
[^aleph]: GIJN, [Aleph Pro : tutoriel](https://gijn.org/stories/aleph-pro-tutorial-occrp-updated-investigative-data-platform/) ; OCCRP, [annonce d'Aleph Pro](https://occrp.org/en/announcement/occrp-announces-a-new-chapter-for-its-investigative-data-platform-aleph-pro).

---


## Chapitre 10 — Investigation sur les domaines, DNS et infrastructure

- **RDAP**, successeur du WHOIS : dates, bureau d'enregistrement. Le titulaire est presque toujours masqué.[^rdap]
- **WHOIS historique** (DomainTools, WhoisXML) : utile surtout avant 2018.
- **DNS** : A (IP), MX (messagerie), TXT (SPF, services utilisés), NS, CNAME, CAA. SecurityTrails garde l'historique.
- **Certificats** : crt.sh liste les certificats publics. Plusieurs domaines dans un même certificat (SAN) sont un indice, sauf si c'est un hébergeur qui les regroupe.
- **Traceurs partagés** (Google Analytics, AdSense) : souvent le lien le plus parlant entre deux sites.

- **Sous-domaines** : subfinder, Amass, crt.sh.
- **Technologies** : Wappalyzer, BuiltWith.
- **Adresse IP** : pays, ASN, propriétaire du bloc (RIPE, ARIN, APNIC).
- **Services exposés** : Shodan, Censys (nouvelle plateforme, langage CenQL). Consulter leur base est passif, scanner soi-même ne l'est pas.
- **Reverse IP** : sites sur le même serveur.

**Limites :** les Whois anonymisés (RGPD) réduisent considérablement la valeur du Whois actuel — les Whois historiques (avant anonymisation) sont la source la plus riche. Les résultats Shodan/Censys ne sont pas en temps réel (scans périodiques) — un service exposé hier peut être fermé aujourd'hui. Le reverse IP sur un hébergeur mutualisé (OVH, AWS) peut montrer des milliers de domaines co-hébergés sans lien entre eux — le co-hébergement n'est un signal que sur un serveur dédié ou un petit hébergeur.

[^rdap]: ICANN, [Launching RDAP, sunsetting WHOIS](https://icann.org/en/announcements/details/icann-update-launching-rdap-sunsetting-whois-27-01-2025-en), 27 janvier 2025.

---


## Chapitre 11 — Breaches, leaks et exploitation de données fuitées

*Les données fuitées sont très parlantes, et ce sont celles qui exposent le plus l'enquêteur.*

- **Have I Been Pwned** : dit dans quelles fuites une adresse figure, sans montrer les données. Couvre aussi des journaux d'infostealers.[^hibpstealer]
- **Hudson Rock** : outils gratuits sur les infostealers, mots de passe masqués.
- **DeHashed, Snusbase, Intelligence X** : affichent des données volées, mots de passe parfois compris.

**Ce que la présence dans une fuite apprend.** L'adresse existait à cette date et servait sur ce service. Rien de plus.

**Cadre légal.** Ce n'est pas une simple zone grise : télécharger ou détenir des données volées relève du **recel** (5 ans, 375 000 €). Des parquets se montrent tolérants, et une proposition de loi voulait créer un « motif légitime » ; aucune des deux ne protège l'enquêteur.[^leaksfr]

**Règle pratique.**

- S'arrêter à « cette adresse figure dans telle fuite ».
- Ne jamais télécharger un fichier, ni essayer un mot de passe (accès frauduleux).
- Ne jamais recopier un mot de passe dans un rapport.
- Laisser le reste à l'autorité judiciaire.

**Piste ou élément corroboré.** Une adresse dans une fuite est une piste. Si elle apparaît aussi, publiquement, dans un registre et dans un code signé, son rattachement à la personne devient solide. Pas la conclusion que l'on aimerait en tirer.

> **🎯 MIRAGE — Épisode 6 :** HIBP : l'adresse personnelle de Delaunay figure dans six anciennes fuites, donc elle est utilisée depuis longtemps. Hudson Rock : poste infecté par StealC en septembre 2025, avec un compte Binance parmi 47 identifiants masqués (C3). Avoir un compte crypto n'est pas un indice de blanchiment. Et depuis l'infection, un tiers a pu agir à sa place.

[^hibpstealer]: Have I Been Pwned, [June 2026 Stealer Logs](https://haveibeenpwned.com/Breach/June2026StealerLogs) ; Troy Hunt, [Experimenting with Stealer Logs in Have I Been Pwned](https://www.troyhunt.com/experimenting-with-stealer-logs-in-have-i-been-pwned/).
[^leaksfr]: Journal du Net, [Intelligence économique : quand les pouvoirs publics ferment les yeux](https://www.journaldunet.com/cybersecurite/1548233-intelligence-economique-quand-les-pouvoirs-publics-ferment-les-yeux-sur-les-pratiques-illegales-des-agences-cyber/) et [OSINT : autoriser la récupération de leaks](https://www.journaldunet.com/cybersecurite/1541623-osint-des-professionnels-et-deputes-veulent-autoriser-la-recuperation-de-leaks/), 2025.

---


## Chapitre 12 — Dark Web et DARKINT

*Le dark web est à la fois une source d'investigation et un terrain d'enquête. Ce chapitre couvre les deux dimensions de manière opérationnelle.*

### 12.1 Accès et navigation

- **Tor** (`.onion`) est le plus courant, **I2P** plus confidentiel.
- **Accès** : machine dédiée, Tails ou Whonix, Tor Browser à jour en mode *Safest*.
- **Erreurs** : ouvrir un fichier téléchargé, suivre un lien non vérifié (les copies pièges sont nombreuses), écrire à un vendeur.

### 12.2 Les sources principales

- **Forums cybercriminels** : vente d'accès (RDP, VPN, *Initial Access Brokers*), de données, d'outils et de services.
- **Places de marché** : drogues, fraude, faux documents.
- **Sites de rançongiciels** : listes de victimes, suivies sans Tor par ransomware.live ou RansomLook.
- **Sites de collage** : fuites, revendications.
- **Telegram** : a pris une grande part de la vente de données et de la fraude, puis en a perdu avec les suppressions de canaux depuis 2025 (Ch.8).

### 12.3 L'OSINT sur le dark web

Les erreurs des criminels sont la principale source :

- pseudonyme repris ailleurs ;
- clé PGP réutilisée ou contenant une adresse (l'empreinte est un pivot) ;
- adresse Bitcoin partagée avec un service identifié (Ch.16) ;
- métadonnées de fichiers ;
- style d'écriture, indice faible seul.

Le **monitoring dark web** : outils commerciaux (Flare, Recorded Future, DarkOwl — alertes quand des données de l'organisation apparaissent), outils open source (Ahmia — moteur de recherche .onion, Torch). Les moteurs indexent une fraction du contenu — la majorité des forums nécessite un compte et une « réputation ».

**Limites pour l'investigateur privé :** lire un forum n'est pas un délit en soi. Font exception les contenus pédocriminels, dont la seule consultation est punie, et tout fichier volé que l'on téléchargerait. L'interaction (acheter, vendre, participer) est très risquée juridiquement et opérationnellement. L'investigateur privé **observe et documente** — il ne participe PAS. Les LEA ont un cadre différent (opérations sous couverture, achat contrôlé). Voir [Dark Web](../../cti/dark-web/index.md).

**Faux positifs :** les vendeurs dark web utilisent des noms et des marques pour attirer (un forum « FrenchHackers » n'est pas nécessairement français). Les données vendues sont souvent recyclées ou fausses (un vendeur qui prétend vendre 10 millions de comptes peut vendre un vieux dump déjà public). La vérification est indispensable avant de traiter une information dark web comme fiable.

---
