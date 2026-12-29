---
title: Chapitre 8 — Espaces relationnels et médiatiques
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie II — Les entités de l'écosystème
  - index.md
---

## 8.1 Forums underground comme institutions sociales

Les forums underground ne sont pas de simples « marchés noirs en ligne ». Ce sont des institutions sociales complexes qui remplissent simultanément plusieurs fonctions essentielles au fonctionnement de l'écosystème.

**Fonction de marché.** Les forums abritent des sections dédiées à la vente de services (accès, malware, hébergement, carding, blanchiment), avec des annonces structurées, des prix, et des conditions de vente. Les transactions se font généralement en Bitcoin ou Monero, souvent via un système d'escrow intégré au forum (voir Ch.19).

**Fonction de réputation.** Chaque utilisateur accumule un historique visible : nombre de transactions, ratings des acheteurs et vendeurs, ancienneté du compte, contributions à la communauté (tutoriels, outils partagés). Ce capital réputationnel est le bien le plus précieux d'un acteur sur le forum — il est le garant de la confiance dans un environnement sans recours légal.

**Fonction de recrutement.** Les acteurs compétents se font remarquer par la qualité de leurs contributions et sont approchés directement (via messages privés ou via des canaux de communication off-forum comme Tox, Jabber/XMPP, ou Telegram) pour des opérations spécifiques.

**Fonction de gouvernance.** Les admins et modérateurs du forum fixent et appliquent les règles : interdiction de certaines activités (la plupart des forums russophones interdisent la vente de données de victimes russes), résolution des litiges commerciaux (l'admin ou un arbitre désigné tranche les conflits entre vendeur et acheteur), et sanctions (bannissement, exposition publique du scammer).

**Les forums qui comptent, et leur état fin 2026.** Du côté russophone, **XSS et Exploit** restent les deux institutions, accessibles par cooptation ou paiement. Tous deux interdisent officiellement le recrutement pour les rançongiciels depuis mai 2021, après l'attaque de Colonial Pipeline. **RAMP** est né la même année de cette interdiction, comme lieu où le rançongiciel restait permis. Le FBI l'a saisi le 28 janvier 2026.

Deux refuges se partagent l'après-RAMP. **T1erOne** est fermé (450 dollars ou une réputation vérifiable) et Qilin y recrute. **Rehub** est ouvert, et accueille LockBit, The Gentlemen et DragonForce.[^ramp-apres-2]

Du côté anglophone, **BreachForums** est le forum des fuites de données, successeur de RaidForums saisi en 2022. Son histoire est une suite de coups d'arrêt : son fondateur est arrêté en 2023, ses domaines saisis en 2024, puis de nouveau en octobre 2025, et plusieurs administrateurs présumés sont arrêtés en France en 2025. Le nom resservira ; DarkForums a récupéré une partie du public.[^iocta] **Cracked et Nulled**, forums grand public de comptes volés et d'outils, comptaient plus de dix millions d'utilisateurs à eux deux quand ils ont été saisis en janvier 2025 (opération Talent).[^talent]

**Les coups d'arrêt récents, en liens** : l'[arrestation à Kiev de l'administrateur présumé d'XSS](https://www.helpnetsecurity.com/2025/07/23/europol-cybercrime-operation-xss-is-admin-arrest/) et la saisie de son domaine (juillet 2025, le forum a reparu sur Tor), la [saisie des domaines de BreachForums](https://www.bitdefender.com/en-us/blog/hotforsecurity/breachforums-seized-hackers-will-leak-salesforce-data) (octobre 2025) et celle de [RAMP](https://therecord.media/notorious-russia-based-ramp-forum-seized) (janvier 2026). Le paysage évolue constamment : saisies, exit scams des administrateurs, migrations.

## 8.2 Canaux Telegram et Discord

Telegram est devenu le moyen de communication privilégié des écosystèmes cybercriminels, supplantant largement les messageries plus anciennes comme Jabber/XMPP et Tox pour les communications semi-publiques.

**Canaux publics** : ils servent de vitrine — un IAB y publie ses nouvelles offres, un opérateur RaaS y annonce ses mises à jour, un vendeur de logs y partage des échantillons gratuits pour attirer des clients. Ces canaux sont facilement observables par les analystes CTI.

**Groupes privés** : accessibles sur invitation ou après vérification, ils servent d'espace opérationnel — coordination entre affiliés, partage d'outils, discussion technique, échange d'intelligence sur les cibles. L'accès à ces groupes est beaucoup plus difficile pour l'analyste sans franchir les limites légales (pas d'interaction active ni de fausse identité).

L'étude des canaux Telegram est une technique OSINT essentielle. Les outils automatisés (comme TGStat pour les statistiques de canaux, ou l'API Telegram elle-même pour les metadata publiques) peuvent révéler des informations sur la création du canal, les patterns de publication, et parfois les liens entre différents canaux administrés par la même personne. Conserver l'**identifiant numérique** d'un compte ou d'un canal, et pas seulement son `@nom` : le nom se change en un clic et peut être repris par un tiers, l'identifiant reste.

**Ce que Telegram livre à la justice.** Un message ordinaire n'est pas chiffré de bout en bout, seuls les « échanges secrets » le sont. Depuis septembre 2024, la politique de confidentialité prévoit de communiquer l'adresse IP et le numéro de téléphone d'un suspect sur demande judiciaire valide, pour toute activité criminelle, et non plus seulement le terrorisme.[^telegram-regles] L'effet a été immédiat : 900 demandes américaines satisfaites en 2024, touchant 2 253 utilisateurs, contre 14 sur la plus grande partie de l'année.[^telegram-chiffres] D'où deux conséquences : la plainte rend possible ce que l'OSINT ne permet pas, et une partie des acteurs se déplace vers d'autres messageries (SafeW pour les plateformes de garantie chinoises, Signal, Session, SimpleX, Tox).

Discord est moins utilisé que Telegram pour la cybercriminalité « sérieuse » mais il ne faut pas le négliger : c'est, avec les plateformes de jeu, un lieu de recrutement de The Com (voir Ch.7), en plus des marchés de carding de bas niveau et des discussions techniques informelles.

## 8.3 Leak sites et sites de revendication

Les leak sites sont les plateformes sur lesquelles les opérateurs de ransomware publient les données des victimes qui refusent de payer la rançon. Ces sites, généralement hébergés sur le réseau Tor, remplissent une double fonction de pression directe sur la victime actuelle et de démonstration de capacité pour les victimes futures.

![Page de rançon de REvil : prix en Monero, compte à rebours, prix doublé à l’échéance](../../../../assets/cartographie-des-ecosystemes-cybercriminels-revil-demande-rancon.webp)

*L’autre face du leak site, la page de paiement. Ici REvil en juillet 2021 : 5 millions de dollars en Monero, doublés à la fin du compte à rebours. Image : groupe REvil, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Revil-ransom-demand.png), domaine public.*

L'analyse des leak sites est une source d'intelligence précieuse. Elle révèle les cibles d'un opérateur (secteurs, pays, tailles d'entreprise), la fréquence des attaques (indicateur de l'activité et du nombre d'affiliés), le volume de données exfiltrées (indicateur de la sophistication de l'opération), les délais entre compromission et publication (indicateur du processus de négociation), et les patterns saisonniers ou géographiques.

**Un leak site est une source biaisée, écrite par l'attaquant.** Quatre défauts sont à connaître avant de s'en servir.

**Il ne montre pas tout.** Une victime qui paie vite n'y figure pas. À l'inverse, y figurer ne prouve pas qu'elle a refusé : dans le DBIR 2026, environ 9 % des victimes publiées, par groupe, avaient pourtant payé.[^dbir]

**Il ment.** On y trouve des revendications recyclées d'un autre groupe, de vieilles fuites, des entreprises confondues avec un homonyme ou un sous-traitant.[^chainalysis-rancon]

**Il se compte mal.** Trente-huit victimes portuaires publiées d'un bloc par le même groupe suggèrent un prestataire commun compromis, pas trente-huit intrusions.[^n0n]

**Il se pirate.** En septembre 2026, ShinyHunters a défiguré le site de Clop, son rival.[^sh-clop]

Compter les victimes mesure donc l'activité **revendiquée**. L'écrire ainsi dans le rapport.

Les leak sites sont aussi des espaces de communication stratégique. Les opérateurs y publient des « communiqués de presse » sur leurs nouvelles versions, des réfutations quand les forces de l'ordre annoncent des disruptions, et parfois des messages menaçants envers les chercheurs en sécurité qui les analysent.

## 8.4 Médias de façade et relais d'influence

Certains écosystèmes — notamment les écosystèmes para-étatiques — utilisent des médias de façade pour amplifier leurs opérations. Un blog « journalistique » qui publie un « article d'investigation » sur une entreprise victime de ransomware, en réalité rédigé par les attaquants eux-mêmes ou leurs relais, sert à maximiser la pression médiatique et réputationnelle.

Ces médias de façade sont identifiables par des indicateurs OSINT classiques : domaine récent, pas d'historique de publication avant l'événement, pas d'identité vérifiable des « journalistes », hébergement sur des infrastructures liées à l'écosystème criminel, et contenu aligné exclusivement avec les intérêts de l'attaquant.

La convergence entre cyber-attaque et opération d'influence est une tendance de fond. Les groupes para-étatiques (et certains groupes purement criminels qui ont compris l'intérêt de la pression médiatique) orchestrent leurs attaques en combinant l'intrusion technique, l'exfiltration de données, la publication sur le leak site, et l'amplification via des canaux Telegram et des médias de façade — dans une séquence coordonnée qui maximise l'impact.

## 8.5 Fil rouge — NEXUS : la dimension informationnelle

> **🔍 NEXUS — Épisode 8**
>
> Le leak site de PhantomCrypt publie une revendication 72 heures après la détection du sample. Le site liste Énergis comme victime avec un compte à rebours de 10 jours et un extrait de données volées (des schémas d'architecture réseau et des documents internes marqués « Confidentiel Entreprise »). Cela signifie que le chiffrement a été bloqué par l'EDR, mais l'exfiltration a peut-être partiellement réussi avant la détection.
>
> Simultanément, le canal Telegram de PhantomCrypt relaie la publication avec un commentaire : « French energy giant — critical infrastructure — premium data. » Le message est repris par 3 autres canaux d'agrégation de leaks en 24 heures.
>
> Plus troublant : le blog `phantom-news[.]press` (identifié sur la même IP que le C2) publie un article en anglais, présenté comme du « journalisme d'investigation », titré « Major French Energy Provider Fails to Protect Critical Infrastructure ». L'article cite des « sources anonymes » et mentionne des détails techniques que seuls les attaquants peuvent connaître. L'article est partagé sur X/Twitter par des comptes qui semblent automatisés.
>
> Samira note : l'écosystème a une dimension informationnelle coordonnée. Le leak site, le canal Telegram, et le blog de façade fonctionnent en séquence pour maximiser la pression. C'est inhabituel pour un affilié RaaS purement opportuniste — les affiliés classiques se contentent du leak site et de la négociation directe. La coordination médiatique suggère soit un affilié sophistiqué, soit une dimension para-étatique.

[^ramp-apres-2]: Rapid7, [l'après-RAMP](https://www.rapid7.com/blog/post/tr-post-ramp-allegations-fragmentation-ransomware-underground-rebuild/), 25 février 2026.
[^iocta]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^talent]: Europol, [deux des plus grands forums cybercriminels fermés](https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-takes-down-two-largest-cybercrime-forums-in-world), janvier 2025.
[^telegram-regles]: Telegram, [politique de confidentialité](https://telegram.org/privacy/en), § 8.3.
[^telegram-chiffres]: TechCrunch, [forte hausse des données transmises par Telegram](https://techcrunch.com/2025/01/07/telegram-reports-spike-in-sharing-user-data-with-law-enforcement/), 7 janvier 2025.
[^dbir]: Verizon, [DBIR 2026](https://www.verizon.com/business/resources/T343/reports/2026-dbir-data-breach-investigations-report.pdf).
[^chainalysis-rancon]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), février 2026, d'après Arete.
[^n0n]: SOCRadar, [n0n et les ports](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/), octobre 2026. Revendications non confirmées par les victimes.
[^sh-clop]: Malwarebytes, [ShinyHunters pirate un groupe rival](https://www.malwarebytes.com/blog/news/2026/09/shinyhunters-hacks-rival-extortion-gang-and-takes-over-its-dark-web-site), septembre 2026.

---
