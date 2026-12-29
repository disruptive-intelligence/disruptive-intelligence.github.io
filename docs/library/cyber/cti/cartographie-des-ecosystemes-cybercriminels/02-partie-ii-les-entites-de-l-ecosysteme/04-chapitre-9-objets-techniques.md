---
title: Chapitre 9 — Objets techniques
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie II — Les entités de l'écosystème
  - index.md
---

## 9.1 Infrastructures réseau

Les objets techniques constituent l'ossature matérielle d'un écosystème cybercriminel. Chaque objet technique — domaine, IP, serveur, certificat, malware — est un nœud potentiel dans le graphe et un point de pivot pour l'investigation.

Les **domaines** sont les identifiants les plus visibles de l'infrastructure. Un domaine C2 est utilisé pour la communication entre le malware et l'opérateur. Un domaine de phishing imite un site légitime pour capturer des credentials. Un domaine de leak site héberge les données des victimes.

Quatre de leurs caractéristiques parlent à l'analyste. Le **registrar** d'abord, certains étant plus complaisants que d'autres. L'**extension** ensuite : .xyz, .top ou .click sont surreprésentées dans l'infrastructure malveillante, mais aussi très utilisées légitimement, attention donc aux biais. Le **nommage**, généré automatiquement ou choisi pour paraître plausible. L'**âge** enfin : un domaine enregistré quelques jours avant l'attaque intrigue, tout comme un vieux domaine racheté pour sa réputation.

Les **adresses IP et ASN** (Autonomous System Number) permettent d'identifier l'hébergeur et le réseau. Le reverse IP (quels autres domaines partagent cette IP) est l'une des techniques de pivot les plus productives. Attention aux adresses partagées : derrière un CDN comme Cloudflare ou un hébergement mutualisé, des milliers de sites sans lien ont la même IP. L'ASN révèle le fournisseur d'hébergement et sa réputation. Certains ASN concentrent une proportion anormalement élevée de contenu malveillant, ce qui en fait des marqueurs d'hébergement bulletproof.

Les **certificats SSL/TLS**, enregistrés publiquement via Certificate Transparency, peuvent révéler des relations entre domaines (certificats multi-domaines), des sous-domaines cachés, et des patterns d'infrastructure. Deux distinctions évitent les erreurs.

Un certificat **wildcard** (`*.exemple.fr`) ne couvre que les sous-domaines d'un même domaine : il ne relie jamais deux domaines différents. Un certificat **multi-domaines** (champ SAN), lui, liste plusieurs noms. S'il a été demandé par l'exploitant, le lien est fort. S'il a été généré par un CDN ou un hébergeur pour regrouper ses clients, il ne vaut rien.

## 9.2 Hébergement bulletproof

L'hébergement bulletproof désigne des fournisseurs d'hébergement qui ignorent délibérément les plaintes d'abus (abuse reports), les requêtes des forces de l'ordre, et les demandes de retrait de contenu malveillant. Ces hébergeurs sont un facilitateur critique de l'écosystème cybercriminel.

Le mécanisme économique est simple : l'hébergeur facture nettement plus cher qu'un hébergeur classique, en échange de la garantie d'impunité. Les clients paient pour l'assurance que leur infrastructure ne sera pas coupée suite à une plainte.

L'identification d'un hébergeur bulletproof repose sur la concentration de contenu malveillant sur ses IP et ASN (les bases de données de réputation comme AbuseIPDB, Spamhaus, et les rapports CTI le signalent), l'absence de réponse aux abuse reports (les signalements laissés sans suite se documentent), la localisation dans des juridictions à faible coopération judiciaire internationale, et les témoignages et discussions sur les forums underground (les acteurs recommandent et notent les hébergeurs bulletproof).

Ne prévenez pas vous-même l'hébergeur d'un acteur que vous observez : il transmet parfois la plainte à son client.

**À quoi ressemble ce marché aujourd'hui.** L'image du serveur au fond d'un bunker est dépassée. L'hébergement complaisant est devenu une affaire de montages, plus que de lieux.

**La cascade de revendeurs.** Un hébergeur complaisant loue des plages d'adresses à un opérateur légitime, les sous-loue, et répond aux plaintes en changeant le client de sous-traitant. Europol décrit des chaînes de sous-location et des prestataires qui possèdent désormais leur propre réseau.[^iocta-2]

**Les sociétés sœurs.** Media Land, basé à Saint-Pétersbourg et sanctionné en novembre 2025, a servi LockBit, BlackSuit et Play. Aeza, sanctionné quelques mois plus tôt, avait déjà basculé vers une société écran, Hypercore.[^media-land]

**Le blanchiment d'infrastructure.** Des adresses louées en masse chez de grands fournisseurs cloud sont revendues à des sites frauduleux : l'IP paraît respectable, et la bloquer gêne des clients légitimes. C'est le modèle de Funnull.[^funnull-2]

**Les proxys résidentiels.** Le trafic sort par la connexion d'un particulier, souvent un appareil infecté. L'adresse IP d'un attaquant située en France ne dit plus rien de lui.

**La reconstruction rapide.** L'infrastructure du voleur StealC, démantelée en juin 2026, avait été rebâtie chez l'hébergeur Virtualine avant une seconde saisie en novembre.[^stealc-retour]

**Conséquence défensive.** Le guide publié par la CISA et ses partenaires en novembre 2025 met en garde contre le blocage d'un ASN entier, qui coupe aussi du trafic légitime et que l'hébergeur contourne en changeant d'ASN. Il recommande une liste de ressources malveillantes à haute confiance, tenue à jour, et une analyse de risque avant de choisir ce que l'on filtre : l'ASN, une plage ou une adresse.[^cisa-bph]

## 9.3 Malware, builders, crypters et infrastructures C2

L'écosystème technique d'une attaque implique généralement plusieurs couches de logiciels malveillants et d'outils.

Le **malware principal** (ransomware, RAT, infostealer) est le payload final. Son analyse (reverse engineering) révèle la famille, le variant, le builder utilisé, les fonctionnalités, et parfois des artefacts de développement (chemins de fichiers, variables de débogage, commentaires en langue originale) qui peuvent fournir des indices d'attribution.

Le **builder** est l'outil qui permet de générer des variants personnalisées du malware. Dans un modèle RaaS, l'opérateur fournit le builder aux affiliés, qui génèrent leurs propres variants avec des paramètres spécifiques (adresse C2, extension des fichiers chiffrés, contenu de la note de rançon). L'identification du builder confirme le lien avec la plateforme RaaS.

Le **crypter** est un service d'obfuscation qui rend le malware indétectable par les antivirus et les EDR. Les crypters sont vendus comme des services spécialisés (Fully UnDetectable, ou FUD) à l'unité ou par abonnement mensuel. Une variante monte en gamme : la signature de code en tant que service, qui donne au malware un certificat valide. Un même crypter peut être utilisé par des acteurs sans aucun lien entre eux — c'est un piège analytique majeur (voir section suivante).

Le **loader** est un malware de première étape, souvent distribué par email (pièce jointe ou lien), qui télécharge et exécute le payload principal une fois la machine compromise. Les loaders sont souvent des services indépendants du payload final. C'est la couche que vise l'opération européenne Endgame depuis 2024 : IcedID, SmokeLoader et Bumblebee d'abord, puis DanaBot, Amadey, et en novembre 2026 Gootloader, CastleRAT et StealC (235 serveurs, 257 domaines).[^endgame-nov]

L'**infrastructure C2** (Command and Control) est le réseau de serveurs que le malware utilise pour recevoir des instructions et exfiltrer des données. Les panels C2 — interfaces web accessibles aux opérateurs pour contrôler les machines compromises — sont parfois détectables via des scans réseau (Shodan, Censys) quand ils sont mal sécurisés.

**EDR killers et outils légitimes.** Deux couches manquent souvent dans les graphes. La première est l'outil qui **désactive l'EDR**, généralement grâce à un pilote signé mais vulnérable (*BYOVD*), vendu ou prêté aux affiliés. Le retrouver chez deux groupes signale un fournisseur commun, pas une fusion. La seconde est celle des **outils d'administration à distance** du commerce (RMM), qui remplacent le C2. Leur identifiant de compte ou de locataire est un pivot précieux, à relever dans les journaux.

## 9.4 Mutualisation de services techniques — le piège des faux liens

C'est un point critique pour la rigueur analytique : de nombreux services techniques sont mutualisés entre des acteurs qui n'ont aucun lien opérationnel entre eux.

Un même hébergeur bulletproof sert des dizaines de groupes différents. Un même crypter est utilisé par des opérations sans aucune connexion. Un même loader distribue des payloads de familles distinctes : l'infrastructure de distribution décrite par Unit 42 en septembre 2026 livrait plusieurs malwares, sans que rien ne prouve un opérateur commun.[^offerloader] Un même registrar est utilisé pour enregistrer des milliers de domaines malveillants sans lien entre eux.

La conséquence analytique est que la **co-localisation technique n'est pas un lien opérationnel**. Deux domaines sur la même IP ne sont pas nécessairement gérés par le même acteur — ils peuvent simplement être hébergés chez le même prestataire. Deux malwares utilisant le même crypter ne sont pas nécessairement développés par le même groupe — ils utilisent le même service commercial.

Pour qu'un lien technique soit significatif, il faut des indicateurs supplémentaires de co-gestion : même certificat multi-domaines demandé par l'exploitant (il faut prouver le contrôle de chaque nom), même compte de mesure d'audience ou pixel de suivi, même code personnalisé dans les pages web, même clé d'hôte SSH, ou des configurations identiques au-delà de ce que le prestataire fournit par défaut. Le détail de la qualification des liens est traité au Ch.11.

**Le cas de l'identifiant Google Analytics.** C'est un pivot classique, à manier avec soin. Les identifiants `UA-` ne sont plus actifs depuis juillet 2023, remplacés par les `G-` de GA4. Ils restent exploitables dans les pages archivées, et l'outil libre *wayback-google-analytics* de Bellingcat automatise cette recherche.[^bellingcat-ga]

Deux situations produisent de faux liens. Un site copié ou cloné embarque l'identifiant de l'original : un identifiant commun peut alors signaler un kit d'hameçonnage, pas un propriétaire commun. Et une agence web utilise parfois le même compte pour tous ses clients.

## 9.5 Fil rouge — NEXUS : l'infrastructure révèle ses liens

> **🔍 NEXUS — Épisode 9**
>
> L'analyse du malware par le CERT révèle que le sample est un variant de PhantomCrypt généré par le builder v3.2 de la plateforme. L'ID d'affilié est intégré dans le binaire (pratique courante pour le suivi des commissions) : `AFF-0x7A3`. Cet ID confirme le lien avec le programme RaaS PhantomCrypt.
>
> L'infrastructure C2 est explorée plus en profondeur. Le panel de contrôle `phcrypt-panel[.]xyz` est accessible via le port 8443 avec une interface de login. Shodan révèle que ce panel utilise un framework personnalisé avec un header HTTP distinctif (`X-Panel-Version: PC-3.2-aff`). Ce même header est trouvé sur deux autres IP dans des rapports CTI — il s'agit de l'infrastructure centralisée de PhantomCrypt, pas d'un déploiement spécifique à kr0n0s_ops.
>
> Le blog `phantom-news[.]press`, en revanche, partage avec le domaine C2 non seulement la même IP mais aussi le même identifiant de mesure d'audience (`G-XXXXXXXXXX`) et le même certificat multi-domaines, qui liste les deux noms. Ces indicateurs de co-gestion vont au-delà de la simple co-localisation. Samira qualifie le lien C2-blog comme « fort — co-gestion probable, pas simple mutualisation d'hébergement ».

[^iocta-2]: Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf).
[^media-land]: Trésor américain, [sanctions contre Media Land et Hypercore](https://home.treasury.gov/news/press-releases/sb0319), 19 novembre 2025.
[^funnull-2]: Trésor américain, [sanctions contre Funnull](https://home.treasury.gov/news/press-releases/sb0149), 29 mai 2025.
[^stealc-retour]: The Record, [StealC démantelé une seconde fois](https://therecord.media/european-authorities-take-down-stealic-malware-second-time), novembre 2026.
[^cisa-bph]: CISA, [atténuer les risques de l'hébergement bulletproof](https://www.cisa.gov/resources-tools/resources/bulletproof-defense-mitigating-risks-bulletproof-hosting-providers), 19 novembre 2025.
[^endgame-nov]: Help Net Security, [Endgame, novembre 2026](https://www.helpnetsecurity.com/2026/11/12/europol-operation-endgame-malware-takedown/), 12 novembre 2026.
[^offerloader]: Unit 42, [les menaces derrière l'infrastructure banalisée](https://unit42.paloaltonetworks.com/ppi-network-malware-campaign-analysis/), septembre 2026.
[^bellingcat-ga]: Bellingcat, [Wayback Machine et Google Analytics](https://www.bellingcat.com/resources/2024/01/09/using-the-wayback-machine-and-google-analytics-to-uncover-disinformation-networks/), janvier 2024.

---
