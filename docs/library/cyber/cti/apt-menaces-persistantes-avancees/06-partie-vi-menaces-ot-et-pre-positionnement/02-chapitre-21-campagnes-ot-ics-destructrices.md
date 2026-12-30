---
title: Chapitre 21 — Campagnes OT/ICS destructrices
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VI — Menaces OT et pré-positionnement
  - index.md
---

Ce chapitre documente les campagnes OT emblématiques dans un ordre globalement chronologique. Ensemble, elles constituent l’**histoire contemporaine** du cyber appliqué aux infrastructures physiques.

## 21.1 Stuxnet (2010) — la première arme cyber OT

**Acteurs** : États-Unis et Israël, selon des enquêtes concordantes, sans reconnaissance officielle. **Cible** : centrifugeuses d’enrichissement d’uranium iraniennes à Natanz.

**Traité aux Ch.14 (impact Iran) et Ch.18 (Israël).** Synthèse pour la dimension OT.

**Architecture technique** :

- Quatre **vulnérabilités 0-day Windows** utilisées pour la propagation initiale (inhabituel — un seul 0-day suffirait en général).
- Ciblage extrêmement précis : **ne s’activait que sur des systèmes Windows spécifiques** exécutant **Siemens WinCC/STEP7** (logiciel de programmation PLC Siemens) **connectés à des PLC S7-315 ou S7-417** contrôlant des **centrifugeuses tournant à certaines vitesses spécifiques**. Ces quatre conditions combinées garantissaient que Stuxnet ne s’activerait que sur les systèmes ciblés.
- **Modification de la logique PLC** : une fois sur le système de contrôle, Stuxnet modifiait la programmation du PLC pour faire osciller la vitesse des centrifugeuses entre limites extrêmes, provoquant des contraintes mécaniques qui les détruisaient progressivement.
- **Masquage** : parallèlement, Stuxnet interceptait les signaux de télémétrie et **affichait des valeurs normales aux opérateurs**. Les ingénieurs voyaient sur leurs HMI que tout fonctionnait normalement pendant que les centrifugeuses s’auto-détruisaient.

![Stuxnet se place entre le logiciel Step 7 et l’automate et renvoie un code falsifié](../../../../assets/apt-menaces-persistantes-avancees-stuxnet-interception.webp)

*Le cœur de Stuxnet : une bibliothèque remplacée entre Step 7 et l’automate. L’ingénieur qui relit le programme voit une version falsifiée. Image : Grixlkraxl, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stuxnet_modifying_plc.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

![Automate Siemens SIMATIC S7-300 monté sur rail](../../../../assets/apt-menaces-persistantes-avancees-siemens-s7-300.webp)

*Un automate Siemens S7-300, une des deux familles visées par Stuxnet. Image : Ulli1105, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:S7300.JPG), [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.fr).*

**Impact** : environ 1 000 centrifugeuses remplacées à Natanz fin 2009 ou début 2010, au-delà du taux de casse habituel.[^stuxnet-isis] L’ampleur du retard infligé au programme iranien reste débattue.

**Leçons OT** :

- **Les PLC peuvent être manipulés avec effet physique** : démonstration fondatrice.
- **Le masquage des opérateurs est possible et dangereux** : les HMI peuvent mentir.
- **Les engineering workstations sont des cibles critiques** : Stuxnet utilisait l’engineering workstation Siemens pour modifier le PLC.
- **La propagation non contrôlée** : Stuxnet s’est échappé des systèmes ciblés via USB, révélant l’opération. Le risque de « blowback » des armes cyber est réel.

## 21.2 BlackEnergy / KillDisk — Ukraine décembre 2015

**Acteur** : Sandworm (GRU Unit 74455). **Cible** : trois distributeurs d’électricité ukrainiens — Prykarpattyaoblenergo, Kyivoblenergo, Chernivtsioblenergo. **Premier blackout cyber confirmé de l’histoire**.

**Chronologie** :

- **Printemps 2015** : phase de reconnaissance et compromission initiale via spear-phishing (documents Office avec macro, envoyés à des ingénieurs des distributeurs).
- **Plusieurs mois** : mouvement latéral, compromission des systèmes de supervision, pivot vers les segments OT.
- **23 décembre 2015, 15h30** : déclenchement. Les opérateurs Sandworm prennent le contrôle à distance des systèmes SCADA.

**Mécanisme de l’attaque** :

- **Prise de contrôle manuelle** des HMI via des outils d’administration à distance. Les opérateurs ukrainiens ont vu, sur leurs propres écrans, leurs souris bouger et leur clavier taper sans leur action.
- **Ouverture des disjoncteurs** d’environ 30 postes de transformation.
- **Convertisseurs série-Ethernet rendus inutilisables** par un faux micrologiciel : la conduite à distance est restée perdue des mois après le retour du courant.
- **Onduleurs reprogrammés** et **centre d’appels saturé** par de faux appels, pour aveugler les équipes et les clients.
- **Environ 225 000 clients** privés d’électricité pendant jusqu’à 6 heures.[^ukraine-2015-3]
- **KillDisk** déployé en parallèle : wiper effaçant des postes et des serveurs de supervision pour compliquer la récupération et prolonger l’indisponibilité.

**Particularité** : l’attaque a été **largement manuelle** — des opérateurs humains cliquant sur des HMI à distance. Pas de malware automatisé qui commande les équipements. Cette approche indique une compréhension fine du système mais aussi une prise de risque (l’opération prenait du temps, les défenseurs pouvaient réagir).

**Rétablissement** : les opérateurs ukrainiens, entraînés à basculer en mode manuel, ont rétabli l’alimentation en parcourant physiquement les postes et en refermant les disjoncteurs manuellement.

**Attribution** : CERT-UA, SBU, puis Mandiant et d’autres — attribution à Sandworm publiée en 2016-2017.

**Leçons** :

- **Un blackout cyber est possible** : démonstration empirique.
- **Les opérateurs entraînés peuvent récupérer rapidement** : la capacité de basculer en manuel est un élément de résilience majeur.
- **KillDisk en complément** : pattern Sandworm de combiner attaque et wiper pour maximiser l’indisponibilité.

## 21.3 Industroyer / CrashOverride — Ukraine décembre 2016

**Acteur** : Sandworm. **Cible** : poste de transformation électrique de la banlieue de Kiev.

**Rupture par rapport à 2015** : Industroyer est le **premier malware conçu spécifiquement pour attaquer les systèmes de contrôle électriques via les protocoles industriels natifs**. Contrairement à 2015 où l’attaque était manuelle, Industroyer **automatise** la manipulation des équipements.

**Architecture Industroyer** :

- **Module IEC 60870-5-101** : protocole série électrique.
- **Module IEC 60870-5-104** : version TCP/IP du précédent, protocole dominant en Europe. Le module peut énumérer les équipements et **commander l’ouverture/fermeture des disjoncteurs**.
- **Module IEC 61850** : protocole des sous-stations modernes. Il découvre les équipements et modifie l’état des disjoncteurs par MMS.
- **Module OPC DA** : intégration SCADA/DCS.
- **Module de wiping** : destruction des configurations et des systèmes de supervision.
- **Backdoor** pour la persistence et l’accès ultérieur.

**Déclenchement** : 17 décembre 2016, peu avant minuit. Le module IEC 104 ouvre les disjoncteurs. Blackout dans une partie de Kiev pendant ~1 heure.

**Sophistication** : Industroyer démontre que Sandworm a investi dans des capacités OT sur mesure. Chaque module représente une compréhension approfondie du protocole correspondant et des systèmes qui l’implémentent.

**Ce qui n’a pas marché** : un module visait aussi des relais de protection Siemens SIPROTEC, avec une faille connue. L’analyse de Dragos (2019) y voit un scénario plus grave : faire rétablir le courant à la main **sans protections**, au risque de détruire du matériel. Une erreur de l’attaquant l’aurait fait échouer.

**Attribution** : attribution à Sandworm confirmée par ESET (qui a analysé le malware en profondeur — rapport fondateur de juin 2017)[^industroyer-2] et par les agences Five Eyes.

**Leçons** :

- **Le cyber OT est industrialisable** : pas seulement des attaques ponctuelles manuelles, mais des outils sophistiqués réutilisables.
- **Les protocoles sans authentification sont des leviers d’attaque directs** : IEC 104, IEC 61850 — pas d’authentification, commandes exécutées sans challenge.
- **L’investissement OT des acteurs étatiques est sérieux** : écrire quatre modules de protocole suppose du temps, du matériel de test et des spécialistes.

## 21.4 Triton / TRISIS — Arabie Saoudite 2017

**Acteur** : attribué à la Russie, plus précisément au **Central Scientific Research Institute of Chemistry and Mechanics (TsNIIKhM)** — institut de recherche militaire russe, sanctionné par OFAC en 2020. **Cible** : usine pétrochimique saoudienne (non nommée publiquement, mais largement identifiée comme Petro Rabigh).

**Rupture** : Triton est le premier malware à avoir ciblé explicitement des **SIS** (Safety Instrumented Systems) — les systèmes de sécurité ultimes.

**Cible spécifique** : **Schneider Triconex** — marque emblématique de SIS, largement déployée dans l’industrie pétrochimique et nucléaire. Triton implantait dans la mémoire de l’automate un code permettant de le lire et de le modifier à distance, donc de neutraliser ses fonctions de sécurité.

**Scénario envisagé** : si Triton avait réussi pleinement, l’attaquant aurait pu, à un moment choisi, **désactiver les SIS puis provoquer une condition dangereuse** dans le processus industriel. Sans SIS pour déclencher le shutdown, l’installation atteint potentiellement des conditions d’**explosion ou de fuite toxique**. Les dommages envisageables incluaient des pertes humaines significatives.

**Comment Triton a été découvert** : par **accident**. Lors d’une intervention Triton sur un Triconex, le malware a provoqué un **arrêt de sécurité non anticipé** — le Triconex a détecté une anomalie dans sa propre programmation et s’est mis en mode sûr (shutdown). Les ingénieurs saoudiens, cherchant à comprendre pourquoi leur SIS s’était arrêté, ont découvert la compromission.

**Attribution** : Dragos a attribué Triton à un acteur qu’il a nommé **XENOTIME**. L’attribution plus précise au TsNIIKhM russe a été établie par le FBI et publiée via sanctions OFAC en 2020.[^triton] En mars 2022, la justice américaine a inculpé un employé de l’institut, Evgueni Gladkikh, qui aurait ensuite cherché des cibles comparables aux États-Unis.

**Implication stratégique** : Triton est **le wake-up call** sur les risques OT. Un État avait investi dans une capacité visant à pouvoir, à un moment politique choisi, causer des morts via cyber. Aucune mort n’a été causée ; c’est la première fois que ce risque est devenu concret.

**Leçons OT** :

- **Les SIS sont des cibles APT** : ne plus considérer les SIS comme « naturellement protégés » parce que « critiques ».
- **L’air gap SIS est indispensable** : isolation totale.
- **La capacité s’étend** : en avril 2022, **PIPEDREAM / INCONTROLLER**, trouvé avant usage, savait parler à des automates Schneider et Omron et à des serveurs OPC UA. Dragos l’attribue à un acteur étatique (CHERNOVITE) sans nommer de pays.

## 21.5 Industroyer2 — Ukraine avril 2022

**Acteur** : Sandworm. **Cible** : un opérateur électrique ukrainien (non nommé publiquement).

**Contexte** : dans les semaines suivant l’invasion russe de l’Ukraine (24 février 2022), Sandworm tente de reproduire son succès de 2016 en développant **Industroyer2** — évolution du malware de 2016.

**Améliorations Industroyer2** :

- **Un seul protocole**, IEC 104, contre quatre en 2016 : un outil plus simple, compilé pour une cible précise.
- Ciblage plus précis (adresses des équipements inscrites en dur).
- Pattern de déclenchement synchronisé avec d’autres opérations (wiper CaddyWiper prévu en parallèle pour complexifier la réponse).

**Échec grâce à la défense** : **Industroyer2 a été déjoué**. L’équipe CERT-UA, en collaboration avec **ESET**, a détecté le déploiement avant le déclenchement prévu. Kiev a annoncé que l’attaque avait été bloquée avant toute coupure.

**Signification** : succès défensif majeur. Démonstration que la coopération CERT-UA/vendor CTI peut neutraliser une attaque OT étatique avant impact. C’est un modèle opérationnel étudié par toutes les agences cyber occidentales.

**Publication** : rapport conjoint CERT-UA et ESET (avril 2022) documente le malware et la réponse défensive.[^industroyer2] Lecture importante pour comprendre l’état de l’art OT défensif.

## 21.6 Colonial Pipeline (mai 2021) — ransomware IT avec impact OT

**Acteur** : **DarkSide** (groupe RaaS russophone). **Cible** : **Colonial Pipeline**, opérateur d’un oléoduc majeur transportant ~45% de l’essence consommée sur la côte est américaine.

**Particularité** : Colonial Pipeline illustre un pattern où **le cyber IT produit un impact OT indirect**, sans que l’OT soit directement compromis.

**Chronologie** :

- Compromission initiale via un **compte VPN sans MFA** (credentials probablement issus d’un breach ou d’un infostealer).
- Déploiement de DarkSide sur le réseau IT.
- **7 mai 2021** : Colonial Pipeline **coupe volontairement l’OT** — par mesure de précaution, l’entreprise arrête l’oléoduc parce qu’elle ne peut pas garantir que l’OT est sain. La presse a aussi évoqué l’indisponibilité de la facturation ; l’entreprise a surtout mis en avant la précaution.
- **Impact** : pénuries d’essence sur la côte est US pendant plusieurs jours, urgence déclarée par plusieurs gouverneurs et par l’administration fédérale des transports.
- Colonial Pipeline paie une rançon d’environ 4,4 millions de dollars en Bitcoin (dont environ 2,3 millions seront **récupérés ultérieurement par le FBI** — première récupération notable de rançon crypto).[^colonial]

**Leçons** :

- **La convergence IT/OT crée des dépendances opérationnelles** : même sans compromission OT directe, un incident IT peut paralyser l’OT (par précaution légitime ou par dépendance business — facturation, logistique).
- **Les credentials VPN sont un vecteur majeur** : MFA sur les accès distants n’est pas optionnel.
- **Le paiement de rançon peut être partiellement récupéré** : coopération FBI/exchanges/blockchain intelligence.
- **Conséquences macroéconomiques** : une cyberattaque sur une infrastructure critique peut produire des effets au niveau sociétal (pénuries, urgence).

## 21.7 CosmicEnergy — malware OT découvert en 2023

**Acteur** : non établi. Mandiant n’a pas assez d’éléments pour l’attribuer et avance l’hypothèse d’un outil d’exercice lié à Rostelecom-Solar, une société russe de cybersécurité ([analyse de Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/cosmicenergy-ot-malware-russian-response)). **Découverte** : Mandiant a publié en mai 2023 l’analyse d’un nouveau malware OT nommé **CosmicEnergy**, trouvé sur **VirusTotal** (uploadé par quelqu’un — probablement l’auteur, un chercheur, ou une victime).

**Capacités** : CosmicEnergy cible les **systèmes de protection IEC 60870-5-104** — similaire à Industroyer mais avec des différences techniques qui en font un outil distinct. Peut envoyer des commandes IEC 104 pour ouvrir/fermer des équipements.

**Incertitude** : l’utilisation opérationnelle de CosmicEnergy n’est pas confirmée publiquement — il peut s’agir d’un malware en développement, d’un outil de red team russe, ou d’un malware qui n’a pas encore été déployé.

**Signification** : démonstration que le **développement d’outils OT offensifs continue**. Même un outil conçu pour l’exercice peut être détourné contre de vraies installations. La menace reste active et évolutive.

## 21.8 Attaques récentes 2023-2026

**Deux familles** sont à distinguer. L’**attaque préparée** suppose une longue intrusion et une connaissance du procédé, comme en Pologne. L’**attaque de masse opportuniste** se contente d’un équipement exposé, d’un mot de passe faible et d’un réglage modifié : elle a touché l’eau, les barrages, les supermarchés. Il y faut peu de technique, et l’effet est bien réel.

**FrostyGoop — chauffage de Lviv (22-23 janvier 2024)**. Environ 600 immeubles sans chauffage pendant près de 48 heures, par temps négatif. L’outil envoie des commandes **Modbus TCP** (port 502) à des contrôleurs ENCO, dont le micrologiciel avait été rétrogradé pour masquer les mesures.[^frosty] L’accès datait d’avril 2023, par un routeur MikroTik. **Aucune attribution publique.**

**Eau et barrages.** Fin 2023, **CyberAv3ngers** s’en est pris à des automates Unitronics de l’eau américaine, exposés et gardant leur mot de passe d’usine.[^unitronics-2] Entre 2024 et 2026, **CARR et Z-Pentest** ont pris la main sur des interfaces d’exploitation par VNC, sans mot de passe solide. Ils poussaient les réglages au hasard et publiaient les vidéos. À Muleshoe, au Texas, un réservoir a débordé en janvier 2024.

L’Europe a connu les mêmes scénarios. Au **Danemark**, fin 2024, la pression a été modifiée à Køge : trois conduites rompues, environ 500 foyers brièvement privés d’eau. L’attaque a été attribuée en décembre 2025 à Z-Pentest, relié à l’État russe.[^dk-eau-2] En **Norvège**, le 7 avril 2025, une vanne du barrage de Risevatnet est restée ouverte quatre heures, avec près de 500 litres par seconde en trop, à cause d’un mot de passe faible. Il n’y a eu aucun dégât. Le renseignement intérieur l’attribue à des pirates prorusses.[^bremanger]

**Pologne (29 décembre 2025) : le cas à étudier en premier**

Trois attaques coordonnées, décrites en détail par le CERT Polska.[^certpl]

1. **Plus de 30 parcs éoliens et solaires.** Accès par FortiGate exposés, sans MFA. Puis **mots de passe d’usine** partout : micrologiciel corrompu sur des RTU Hitachi, fichiers effacés sur des relais de protection et des RTU Mikronika, convertisseurs Moxa remis à zéro et verrouillés, écrans d’exploitation effacés par **DynoWiper**.
2. **Une centrale de cogénération** alimentant près de 500 000 clients en chaleur. Des intrusions remontaient à mars 2025. Vol de `NTDS.dit`, configurations FortiGate copiées, règle de pare-feu ajoutée **sans journalisation** et portant le nom d’un organisme connu. Le jour J, l’effaceur est diffusé par une stratégie de groupe. L’**EDR** l’arrête sur plus de 100 machines grâce à des fichiers leurres, alors que l’antivirus ne l’avait pas reconnu.
3. **Une entreprise industrielle**, visée par un autre effaceur, **LazyWiper**.

**Effet réel** : la production et la chaleur n’ont pas été interrompues. Les parcs ont perdu leur **conduite à distance**. L’attaque n’a pas exigé de logiciel industriel spécialisé.

**Les enseignements** dépassent la Pologne. **Le réseau décentralisé est une surface nouvelle** : chaque petit site a la même configuration, le même intégrateur et souvent les mêmes identifiants. **Un relais ou une RTU corrompus se remplacent sur place**, ce qui oblige à prévoir du stock, les micrologiciels d’origine et leurs empreintes. La signature du micrologiciel existait d’ailleurs sur certains modèles, sans être activée.

L’attaquant a aussi **démarré un Linux minimal par la console KVM** pour écraser des disques : l’interface d’administration du serveur est à isoler comme un contrôleur de domaine. Quant à l’attribution, elle reste **disputée** entre FSB et GRU (voir Ch.24).

**Automates américains (2026)**. L’avis de sept agences américaines, mis à jour en juillet, décrit des acteurs liés à l’Iran qui déposent des **projets malveillants** sur des automates Rockwell, puis visent Schneider et Siemens.[^plc] Une version neutralisait des consignes de sécurité. Mesures : clé physique sur RUN, plus aucun automate joignable (ports 44818, 2222, 102, 502), comparaison du projet en service avec une copie hors ligne.

**Froid commercial, France (11-12 octobre 2026)**. Contrôleurs d’environ 700 magasins déréglés, dégivrage poussé à haute température, au moins 15 départs de feu, boucheries et abattoirs aussi touchés. Le même acteur a visé de petites centrales hydroélectriques.[^cti009-2] C’est la première attaque de sabotage industriel de cette ampleur attribuée officiellement par la France. **Personne ne considérait un congélateur comme un système industriel critique.** Le FBI et la CISA ont diffusé une alerte mondiale sur la chaîne du froid en novembre.

**D’autres affaires** complètent le tableau. En mai 2023, au **Danemark**, 22 entreprises de l’énergie ont été compromises en quelques jours par des pare-feu Zyxel non corrigés (rapport SektorCERT). Certaines ont dû s’isoler du réseau. Un lien avec Sandworm a été envisagé, sans être établi. En décembre 2026, la raffinerie polonaise **Orlen** a été isolée après une cyberattaque, sans attribution officielle au 23 décembre.

Côté outils, **IOCONTROL** (2024) est un implant iranien générique pour caméras, automates, routeurs et systèmes de carburant. **Fuxnet** (avril 2024) a été revendiqué par le groupe pro-ukrainien Blackjack contre un réseau de capteurs à Moscou.

**Le biais de visibilité** : les petites installations n’ont ni journaux ni équipe pour constater une intrusion. Les chiffres publics mesurent surtout ce que les attaquants **revendiquent**.

**Le contexte général 2024-2026** : le sabotage industriel est sorti des zones de guerre. En moins de deux ans, il a touché l’eau, l’électricité, la chaleur et le froid en Europe, sans blackout ni mort.

## 21.9 Leçons générales des campagnes OT

La synthèse des campagnes OT documentées dessine un **corpus de leçons transversales**.

**Le cyber OT est réel et testé** : Stuxnet, Industroyer, Triton, Industroyer2, CosmicEnergy montrent que plusieurs États (États-Unis, Israël, Russie, Iran, Chine pour l’accès) disposent de capacités OT. Ce n’est pas une menace théorique.

**L’impact potentiel est physique** : blackouts, explosions potentielles (Triton), paralysies opérationnelles (Colonial). Le cyber peut produire des dommages comparables à des frappes militaires conventionnelles dans certains scénarios.

**La sophistication requise a baissé** : un outil comme Industroyer demande des années. Dérégler un équipement exposé demande un moteur de recherche et le manuel du fabricant. Les deux coexistent, et la seconde voie est à la portée de groupes peu qualifiés.

**Les défenses sont possibles** : Industroyer2 déjoué et la cogénération polonaise montrent qu’une défense préparée peut arrêter une attaque étatique au dernier moment. La visibilité, la collaboration, et la rapidité de réponse sont les facteurs clés.

**Le pré-positionnement et le sabotage se rejoignent** : l’accès dormant était considéré comme une menace à terme. En Pologne, il a été activé. C’est l’objet du chapitre suivant.

[^stuxnet-isis]: Institute for Science and International Security, [les centrifugeuses de Natanz](https://isis-online.org/isis-reports/did-stuxnet-take-out-1000-centrifuges-at-the-natanz-enrichment-plant/), 22 décembre 2010.
[^ukraine-2015-3]: CISA, [attaque contre le réseau électrique ukrainien](https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01) : environ 225 000 clients touchés.
[^industroyer-2]: ESET, [analyse d'Industroyer](https://www.eset.com/blog/en/research/industroyer-biggest-threat-industrial-control-systems-since-stuxnet/), juin 2017.
[^triton]: Trésor américain, [sanctions contre le TsNIIKhM](https://home.treasury.gov/news/press-releases/sm1162), 23 octobre 2020.
[^industroyer2]: ESET, [Industroyer2](https://www.eset.com/blog/en/business-topics/threat-landscape/industroyer2-industroyer-reloaded/), avril 2022.
[^colonial]: Département de la Justice, [saisie de 2,3 millions de dollars](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside), 7 juin 2021.
[^unitronics-2]: CISA et partenaires, [automates Unitronics exploités par l'IRGC](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a), décembre 2023.
[^frosty]: SecurityWeek, [FrostyGoop prive de chauffage une ville ukrainienne](https://www.securityweek.com/frostygoop-ics-malware-left-ukrainian-citys-residents-without-heating/), juillet 2024, d'après Dragos.
[^dk-eau-2]: Euronews, [le Danemark accuse la Russie](https://www.euronews.com/2025/12/19/denmark-blames-russia-for-cyberattacks-on-water-utility-and-election-websites), 19 décembre 2025.
[^bremanger]: Security Affairs, [la Norvège confirme l'intrusion dans un barrage](https://securityaffairs.com/181143/hacktivism/norway-confirms-dam-intrusion-by-pro-russian-hackers.html), août 2025.
[^certpl]: CERT Polska, [rapport sur l'incident du secteur de l'énergie](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/), 30 janvier 2026.
[^plc]: FBI, CISA et partenaires, [automates visés par des acteurs liés à l'Iran](https://www.ic3.gov/CSA/2026/260722.pdf), AA26-097A, mis à jour le 22 juillet 2026.
[^cti009-2]: C4 / CERT-FR, [CERTFR-2026-CTI-009](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-009/), 9 novembre 2026.

-----
