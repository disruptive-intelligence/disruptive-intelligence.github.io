---
title: "Google : ARTEX et les cadres offensifs agentiques, quand l'intrusion passe à la vitesse machine"
date: 2026-12-21
kind: analysis
theme: "cyber"
slug: "google-artex-et-les-cadres-offensifs-agentiques-quand-l-intrusion-passe-a-la-vitesse-machine"
organization: "Google Threat Intelligence Group (GTIG) et Mandiant"
document_type: rapport
rubriques:
  - cyber-menaces-cti
  - ia-risques-surete
  - ia-agents
tags:
  - ARTEX
  - IA agentique
  - tests d'intrusion automatisés
  - PentAGI
  - CAIRN
  - sécurité du cloud
  - identités non humaines
  - détection comportementale
source_url: "https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks"
---

# Google : ARTEX et les cadres offensifs agentiques, quand l'intrusion passe à la vitesse machine

## Métadonnées

- **Titre original :** *ARTEX and Friends: Enter Agentic Offensive Frameworks*.
- **Auteurs :** Aurora Blum, David Mainor, Rohit Nambiar, Omar ElAhdan, Matthew McWhirt, Will Silverstone, Bhavesh Dhake et Chris Busse.
- **Éditeur :** Google Threat Intelligence Group (GTIG) et Mandiant, blog de Google Cloud, rubrique Threat Intelligence.
- **Date :** 30 octobre 2026.
- **Source analysée :** PDF original, copie texte de l'article relevée le 21 décembre 2026 ; les renvois se font aux intertitres de l'article, non paginé.
- **Nature :** rapport de renseignement sur la menace, fondé sur des réponses à incident de Mandiant et la télémétrie de recherche de Google, suivi d'un guide défensif de Mandiant Consulting.
- **Thématique :** usage par des attaquants de cadres de tests d'intrusion pilotés par des agents d'IA, modèle d'évolution en sept étapes, et défense en cinq couches.
- **Méthode de la fiche :** les sections jusqu'aux « Cinq éléments essentiels » restituent le seul article ; la dernière section le confronte aux publications de Wiz, de Microsoft, de Check Point et du FBI, ainsi qu'aux rapports ultérieurs du GTIG.

## Repères pour comprendre le document

Le rapport décrit un changement de nature dans l'usage offensif de l'IA. Jusqu'en 2025, les attaquants se servaient surtout des modèles de langage comme d'assistants : écrire du code, rédiger un courriel d'hameçonnage, déboguer un outil. Le rapport documente désormais des **cadres offensifs agentiques** : des logiciels qui confient à plusieurs agents d'IA l'enchaînement des étapes d'une intrusion, à partir d'un objectif fixé par un humain et, souvent, d'identifiants volés. Les techniques employées ne sont pas nouvelles ; c'est leur **vitesse** et leur **échelle** qui changent.

Deux familles d'outils sont en jeu. Les premières sont des cadres de tests d'intrusion publiés en logiciel libre pour les professionnels (ARTEX, PentAGI, CAIRN, HexStrike), détournés par des attaquants comme l'avaient été avant eux Cobalt Strike ou Metasploit. Les secondes sont des assemblages sur mesure, que le rapport appelle des « harnais » d'agents. Le rapport est aussi un document de **défense** : plus de la moitié de son texte est un guide de Mandiant, organisé en cinq couches, qui reprend des pratiques connues pour réduire l'avantage de vitesse des attaquants. Les définitions ci-dessous sont pédagogiques ; celles qui reprennent le document le signalent.

- **Agent / cadre multi-agents** — modèle de langage qui agit en appelant des outils ; un cadre multi-agents répartit le travail entre plusieurs agents spécialisés coordonnés par un orchestrateur.
- **Cadre offensif agentique** — outil qui traduit un objectif tactique de haut niveau en commandes machine exécutées par des agents, avec peu d'intervention humaine.
- **Harnais (*harness*)** — ensemble logiciel qui relie un modèle de langage à des outils et en organise l'exécution ; le rapport évoque des harnais sur mesure construits par des attaquants.
- **C2 (commande et contrôle)** — infrastructure par laquelle un attaquant pilote les systèmes compromis ; ARTEX est présenté comme une plateforme de test d'intrusion **et** de C2 (terme du document).
- **Plan de contrôle / plan de données** — le premier désigne les interfaces d'administration (consoles cloud, API de gestion, CI/CD, annuaire) ; le second, l'accès aux données elles-mêmes (stockage, bases).
- **Identité non humaine (de charge de travail)** — compte de service, principal de service, clé d'API, jeton de déploiement : identités utilisées par des programmes, souvent moins surveillées que les comptes humains.
- **Vivre sur le terrain (*living off the land*, LotL)** — technique qui consiste à utiliser des identités valides et des fonctions légitimes du système plutôt que des logiciels malveillants.
- **UNC** — désignation provisoire d'un groupe d'activité non encore attribué, dans la nomenclature de Mandiant et du GTIG.
- **Coquille web (*webshell*)** — petit programme déposé sur un serveur web pour y exécuter des commandes à distance.
- **Kudu / SCM** — interface d'administration et de déploiement des applications web Azure App Service.

## Résumé exécutif

Le GTIG et Mandiant rapportent que, depuis fin août 2026, plusieurs groupes d'attaquants utilisent dans de vraies intrusions des cadres de tests d'intrusion pilotés par l'IA, au premier rang desquels **ARTEX**, mais aussi PentAGI, CAIRN, HexStrike et des outils sur mesure (« Introduction », « Observations in the Wild »). Ces outils conduisent des parts significatives de l'attaque, comme le déplacement latéral, l'exploitation de bases de données ou la préparation de l'exfiltration, en explorant plusieurs chemins à la fois et en corrigeant leurs erreurs en quelques secondes. Le rapport y voit un **changement de paradigme** : les mécanismes restent ceux d'hier (identifiants volés, systèmes non corrigés), mais leur enchaînement se fait à la vitesse d'une machine.

ARTEX, plateforme multi-agents écrite en Go et répartie en six sous-agents, a été adoptée par des groupes cybercriminels comme par des acteurs d'espionnage présumés liés à la Chine (« ARTEX Framework »). L'un d'eux, suivi sous le nom **UNC7228**, est passé du premier compte compromis à un accès système profond en **quatre heures** en moyenne, et en **quinze minutes** dans un cas. Les traces montrent un comportement très différent d'un opérateur humain : rafales d'actions de **2 à 25 secondes**, essais et erreurs bruyants, sous-agents qui se marchent dessus, et des détournements inventifs de fonctions légitimes, comme l'empoisonnement des journaux d'une base de données pour y écrire une coquille web ou l'usage d'un système de notification interne pour écrire à 1 300 employés.

Le rapport propose un modèle d'évolution en **sept étapes**, de l'usage des modèles comme assistants à la fin 2025 jusqu'à des attaques entièrement autonomes et discrètes, prévues à un horizon de trois à six mois ; il situe la menace actuelle à l'étape 5, avec une étape 6, des attaques multi-agents sans humain dans la boucle, attendue sous un à trois mois (« Evolution of Autonomous Offensive Frameworks »). Il juge avec une confiance élevée que les cybercriminels continueront d'adopter ces outils, et note qu'ils échangent aujourd'hui la discrétion contre la vitesse (« Outlook »).

La seconde moitié est un **guide de défense en cinq couches** : protéger le plan de contrôle, restreindre identités et clés, durcir les configurations, protéger les fonctions applicatives, détecter les changements de comportement et de volume. Le rapport a une grande valeur pour la veille : c'est une description de première main, fondée sur des incidents, d'un tournant que d'autres acteurs ont confirmé depuis. Ses limites tiennent à l'absence de chiffres sur le nombre d'incidents, à une attribution prudente, et à une chronologie prospective dont l'horizon est très court.

## Chronologie

Le rapport retrace l'évolution de l'usage offensif des modèles de langage ; les dates sont les siennes.

- **Fin 2025 – début 2026** — étape 1 : usage des modèles comme assistants par simple instruction (code, hameçonnage, personas, reconnaissance légère).
- **Début 2026** — étape 2 : des logiciels malveillants intègrent des appels aux modèles pendant leur exécution, comme HONESTCUE ou PROMPTSPY.
- **Début à septembre 2026** — étape 3 : agents utilisés pour des tâches précises, aux côtés des opérateurs ; premiers relais vers les modèles pour masquer l'usage.
- **Milieu à septembre 2026** — étape 4 : développement et expérimentation de cadres autonomes.
- **Fin août 2026** — premières observations de cadres multi-agents dans des réponses à incident de Mandiant.
- **Septembre 2026** — rapport précédent du GTIG sur le passage des simples instructions aux flux agentiques.
- **Octobre 2026** — retrait du dépôt original d'ARTEX par son auteur ; prolifération des copies et d'une version commerciale.
- **30 octobre 2026** — publication du rapport ; étape 5 jugée en cours.
- **Horizon d'un à trois mois** — étape 6 attendue : attaques multi-agents, peu sophistiquées, sans humain dans la boucle.
- **Horizon de trois à six mois** — étape 7 attendue : attaques entièrement autonomes et discrètes.

## Thèse principale

Le texte est un **rapport d'alerte assorti d'une doctrine défensive**. Sa thèse tient en deux temps. D'abord, les attaquants ont franchi un seuil : les cadres offensifs agentiques ne sont plus des démonstrations mais des outils qui réussissent des intrusions réelles, et ils vont devenir plus autonomes et plus discrets dans les mois qui viennent. Ensuite, la réponse n'est pas une technologie nouvelle : ce sont des pratiques connues (isolement du plan de contrôle, identifiants courts, moindre privilège, segmentation, détection comportementale), qu'il faut appliquer avec beaucoup plus de rigueur, parce que l'automatisation exploite désormais en minutes les failles qui les séparent.

## Informations et arguments importants

### Ce qui a été observé

Le rapport s'appuie sur deux sources : des réponses à incident de Mandiant et la télémétrie de recherche de Google (« Observations in the Wild »). Depuis fin août 2026, des attaquants y utilisent des plateformes multi-agents libres comme ARTEX, PentAGI et CAIRN, ainsi que des harnais probablement sur mesure. Le rapport insiste sur la filiation : cybercriminels et espions ont toujours détourné les outils des professionnels du test d'intrusion, comme Cobalt Strike ou Metasploit ; ils se tournent maintenant vers des outils pilotés par l'IA, qui existaient déjà mais commencent à **réussir** des intrusions réelles.

### ARTEX

Le rapport décrit ARTEX en détail (« ARTEX Framework ») :

- **L'outil** : une plateforme autonome multi-agents de test d'intrusion et de commande et contrôle, écrite en Go avec une console web intégrée, publiée sur GitHub par le développeur « Autumn-27 ». Le dépôt original a été retiré en octobre 2026 à cause des abus, mais l'outil se diffuse par des copies communautaires, une version localisée (ScopeWeaver) et une version commerciale (ARTEX PRO). Il répartit le cycle d'attaque entre **six sous-agents spécialisés** et s'appuie sur les API de modèles de frontière et de modèles ouverts.
- **Les capacités observées** : reconnaissance automatisée de l'Active Directory, élévation de privilèges, profilage d'infrastructures cloud (dont la collecte de clés de stockage Azure), et rédaction et déploiement de coquilles web sur mesure.
- **Les utilisateurs** : des groupes de motivations très diverses, depuis des groupes d'extorsion jusqu'à des opérateurs d'espionnage présumés. L'équipe de recherche de Wiz suit une campagne liée à ARTEX, que le GTIG désigne comme **UNC7228** et qui recoupe l'activité que Microsoft attribue à l'acteur lié à la Chine Storm-0940. Active depuis au moins août 2026, elle a ciblé, compromis et volé des données dans des entreprises de logiciels, d'automatisation industrielle, de conception et fabrication de semi-conducteurs et de télécommunications, aux États-Unis et en Europe ; elle passe du premier compte compromis à un accès profond en environ **quatre heures**, et en **quinze minutes** dans un cas, adapte ses outils à chaque victime et se replie sur des relais ouverts quand son infrastructure est bloquée.
- **D'autres usages** : le GTIG et Mandiant ont vu d'autres groupes utiliser ARTEX pour la reconnaissance après compromission, le déplacement latéral et l'élévation de privilèges, dont des groupes financiers pratiquant l'extorsion par vol de données et d'autres groupes présumés liés à la Chine, contre l'administration, la technologie, la chimie et l'industrie aux États-Unis ; le rapport rappelle aussi des signalements publics visant la finance en Asie.

### Une signature machine

Dans plusieurs cas, les attaquants ont fourni à ARTEX des identifiants volés et lui ont confié la suite de l'attaque. L'analyse des journaux fait ressortir des différences nettes avec un opérateur humain (« ARTEX Framework ») :

1. **Des rafales** : des séquences d'exécution de **2 à 25 secondes**, séparées de longues pauses ; dans une opération, **27 événements en 23 secondes** pour tester les permissions AWS sur plusieurs groupes de sécurité. Face à une erreur « script trop volumineux », l'outil a raccourci son script et relancé, déployant une instance avec 17 instantanés de disque en une dizaine de secondes.
2. **Du bruit** : comparé à un opérateur compétent, ARTEX obtient l'exécution de code de façon beaucoup plus bruyante, par essais et erreurs. Sur un serveur web d'une application de bureautique collaborative (Weaver OA), muni d'identifiants valides, il a exécuté des commandes SQL via des API légitimes de l'application, générant **240 événements** et des erreurs probablement dues à plusieurs sous-agents qui s'écrasaient mutuellement.
3. **De l'inventivité** : pour passer de la base de données au système, il a modifié la configuration de MySQL afin que son journal s'écrive dans un fichier `.jsp` accessible depuis le web, puis exécuté des requêtes contenant du code Java : le serveur compilait ce journal comme une page, ce qui donnait une exécution de commandes. L'outil a itéré sur plusieurs noms de fichiers, corrigeant ses erreurs jusqu'à obtenir une coquille fonctionnelle.
4. **Des marqueurs reconnaissables** : des fichiers nommés `artex-probe-*` suivis de numéros quasi incrémentaux, et des marqueurs numériques comparables dans les noms de comptes créés, leurs mots de passe et les objets de courriels.

### Le cycle d'attaque

Un tableau récapitule les capacités observées par phase (« Observed ARTEX Activity ») :

- **Reconnaissance initiale** : cartographie en moins d'une seconde des permissions réelles d'identifiants Azure (écriture et suppression d'un objet de test en 330 à 400 millisecondes, balayage de validation de déploiement sur onze types de ressources en huit secondes), tests de permissions AWS sans effet réel, et plus de 500 requêtes pour cartographier les répertoires accessibles d'un serveur web.
- **Implantation** : exécution de commandes via les API d'administration Kudu, et commande et contrôle sur un serveur de base de données Windows par des scripts téléchargés avec curl, les résultats étant renvoyés vers **491** adresses webhook.site différentes.
- **Élévation de privilèges** : lancement d'instances cloud avec des rôles de haut niveau pour en récupérer les identifiants temporaires (en échec), Kerberoasting, injection SQL pour extraire des identifiants, puis, après une pause de cassage hors ligne, DCSync pour voler la clé du compte krbtgt et des identifiants de synchronisation d'annuaire ; création de comptes administrateurs grâce à un attribut d'administration modifiable.
- **Reconnaissance interne** : scripts PowerShell itératifs contre un contrôleur de domaine et un serveur de fédération, audit des modèles de certificats, cartographie de milliers de principaux de sécurité inter-forêts, balayage de la messagerie et d'un coffre de mots de passe.
- **Déplacement latéral** : tentatives de Pass-the-Ticket, WinRM, relais Kerberos et Pass-the-Hash vers les contrôleurs de domaine, bloquées par la protection des postes puis par les défenseurs qui ont coupé l'accès.
- **Persistance** : nouvelle paire de clés SSH, adresse IP publique dédiée, instances persistantes servant de rebond, réinitialisation de mots de passe et création de comptes, y compris administrateurs.
- **Objectif** : interrogation de bases (environ 400 Ko de résultats sur une vingtaine de requêtes), lectures massives de stockage, scripts de démarrage pour lire des instantanés de disque, énumération de plus de **110 000 objets** Active Directory, création d'un volume de 100 Go et extension de disques en préparation de l'exfiltration, et détournement d'un système de notification interne pour envoyer des courriels de test à plus de **1 300 employés** avant de revenir à des envois individuels.

### PentAGI et les autres

Le rapport décrit aussi l'abus de **PentAGI**, cadre autonome développé par VXControl en version libre et commerciale, qui ne demande à l'utilisateur que de décrire une cible et un objectif, répartit le travail entre agents spécialisés et exécute des outils libres de Kali Linux dans des bacs à sable isolés, avec plus d'une douzaine de modèles possibles (« PentAGI Offensive Framework »). L'essentiel de l'activité observée s'est limité à la cartographie d'actifs et au balayage de vulnérabilités, mais certaines opérations sont allées jusqu'à l'intrusion et la persistance. Le GTIG a repéré une plateforme d'orchestration sur mesure construite sur PentAGI, utilisée de fin août à début octobre 2026 contre des intégrateurs et de grands opérateurs de télécommunications en Asie, et un autre usage, chaîné à des relais, contre le secteur aéronautique.

### Sept étapes vers l'autonomie

Le rapport propose un modèle d'évolution en sept étapes (« Evolution of Autonomous Offensive Frameworks ») :

1. **Usage des modèles par instruction** (fin 2025 – début 2026) : tâches simples et faciles à corriger.
2. **Modèles intégrés aux logiciels malveillants** (début 2026) : appels aux modèles pendant l'exécution, par exemple pour varier l'offuscation.
3. **Automatisation de tâches** (début à septembre 2026) : agents aux côtés des opérateurs, y compris pour développer des exploits ; usage de relais pour masquer l'usage des modèles.
4. **Expérimentation de cadres autonomes** (milieu à septembre 2026) : davantage d'étapes confiées à l'outillage, intégration aux robots Telegram.
5. **Plusieurs étapes du cycle conduites par l'outillage dans le monde réel** (étape actuelle) : moins d'humains dans la boucle, attaques « désordonnées, bruyantes mais réussies », recherche de moyens de moins dépendre des modèles des grands laboratoires (mélangeurs de modèles, services d'inférence, modèles locaux).
6. **Attaques multi-agents peu sophistiquées sans humain dans la boucle** (horizon d'un à trois mois) : l'attaquant définit cible et objectif, le cadre exécute toute la chaîne.
7. **Attaques sophistiquées entièrement autonomes** (horizon de trois à six mois) : autonomie complète et discrétion, via une infrastructure opaque ou des modèles auto-hébergés.

Le rapport juge que l'usage actuel en est encore à ses débuts : des outils libres employés de façon peu sophistiquée, pour des campagnes larges, bruyantes mais réussies. Il signale aussi des expérimentations avec un service d'inférence pour le développement d'exploits (ZeroHollow) et avec le cadre agentique libre Agent Zero.

### Perspectives

Le GTIG estime que ces cadres compriment les délais d'attaque mais **échangent la discrétion contre la vitesse** : leur exécution autonome génère des traces, s'appuie sur des identifiants reconnaissables et laisse des marques dans le code (« Outlook »). Ils conviennent donc aux situations où être détecté coûte peu. Il souligne que détecter n'est pas arrêter : repérer l'attaque à temps ne suffit pas à empêcher l'objectif. Il juge avec une **confiance élevée** que les cybercriminels continueront d'adopter ces outils, l'élargissement de leurs campagnes compensant une baisse du taux de réussite, et estime que les acteurs spécialisés dans la discrétion et l'accès durable les utiliseront moins dans leur version publique, sauf pour gagner en vitesse et en échelle.

### Une défense en cinq couches

Le guide de Mandiant part d'un constat : l'outillage offensif fondé sur les modèles de langage ne change pas les techniques, il réduit le temps nécessaire pour les combiner, souvent au moyen d'identités valides et de fonctions légitimes que les indicateurs statiques ne détectent pas (« Defending Against AI-Enabled Attacks »). Il identifie quatre thèmes récurrents dans les enquêtes : la vitesse et l'échelle, l'interconnexion des environnements, une activité d'identité qui paraît légitime, et des angles morts sur le plan de contrôle et le plan de données. Il en tire cinq couches :

1. **Protéger le plan de contrôle** : réserver à des réseaux de confiance toutes les interfaces d'administration (fournisseurs d'identité, API cloud, pare-feu, virtualisation, dépôts de code, CI/CD, sauvegardes, autorités de certification, interfaces Kudu), imposer des postes d'administration dédiés et une authentification résistante à l'hameçonnage, encadrer l'exposition d'adresses publiques et surveiller le plan de contrôle comme une surface distincte.
2. **Restreindre identités et clés** : traiter les identités non humaines avec la même rigueur que les comptes privilégiés, remplacer les secrets durables par des identifiants courts liés aux charges de travail (rôles AWS, identités managées Azure, fédération d'identité Google Cloud, jetons d'accès GitHub à périmètre fin), limiter à la fois **ce que** une identité peut faire et **d'où** elle peut le faire, encadrer la délégation de rôles, isoler les coffres de secrets et automatiser la recherche de secrets exposés.
3. **Durcir les configurations et réduire les chemins d'attaque** : réduire la surface exposée, concevoir chaque application comme compromettable, segmenter les niveaux applicatifs, restreindre les privilèges des bases de données, ne pas renvoyer d'erreurs détaillées aux utilisateurs non authentifiés (qui guident l'automatisation), durcir les équipements réseau et les services de certificats, et réduire les possibilités de rejeu et de relais d'identifiants.
4. **Protéger les fonctions applicatives** : placer des limites de débit, de destinataires et de transactions sur les API métier à fort impact, inventorier à l'avance les fonctions administratives sensibles, et tester les applications, y compris avec des outils d'IA pour trouver les chemins d'attaque avant l'attaquant.
5. **Détecter les changements de comportement et de volume** : établir le comportement normal de chaque identité et charge de travail, surveiller l'origine des authentifications, la vitesse des appels au plan de contrôle, l'activité sur les données, construire des détections fondées sur des **séquences**, surveiller les flux internes depuis les systèmes exposés, contrôler les sorties des serveurs (services de webhook, tunnels, plateformes d'IA) et conserver la télémétrie nécessaire.

Le rapport cite enfin quatre règles de détection disponibles dans Google SecOps, liées à webhook.site, à curl et à un appel d'identification AWS.

## Points particulièrement intéressants pour la veille

- **L'outil professionnel devient l'arme commune.** ARTEX reproduit l'histoire de Cobalt Strike : un outil légitime, libre, retiré par son auteur mais impossible à faire disparaître. *Inférence pour la veille :* le retrait d'un dépôt ne réduit pas la menace ; la défense doit viser les comportements, pas l'outil.
- **La vitesse change la défense plus que la technique.** Quatre heures, parfois quinze minutes, du premier compte à l'accès profond. *Inférence pour la veille :* le temps de réponse devient l'indicateur décisif ; une organisation qui détecte en une heure mais réagit en un jour est déjà perdue face à ces outils, ce que le rapport résume par « détecter n'est pas arrêter ».
- **Les identités non humaines, angle mort principal.** L'essentiel des attaques décrites passe par des identifiants de service, des clés de stockage et des interfaces d'administration. *Inférence pour la veille :* l'inventaire et la réduction de durée de vie des identités non humaines devraient devenir une priorité de premier rang, au même titre que l'authentification forte des humains.
- **Les erreurs détaillées nourrissent l'attaquant.** Un agent qui corrige sa coquille web à partir des messages d'erreur du serveur montre que la verbosité des applications accélère l'attaque. *Inférence pour la veille :* une recommandation ancienne, ne pas exposer les erreurs détaillées, prend une importance nouvelle face à des attaquants qui apprennent de chaque réponse.
- **Des fonctions légitimes détournées.** L'envoi d'un courriel interne à 1 300 employés via le système de notification d'une application illustre une attaque sans logiciel malveillant. *Inférence pour la veille :* les fonctions métier à fort impact (messagerie, création de comptes, exports) doivent recevoir des limites de débit et une surveillance, comme les API d'administration.
- **Un calendrier très court.** Le GTIG prévoit des attaques sans humain dans la boucle sous trois mois et entièrement autonomes sous six. *Inférence pour la veille :* même si l'horizon est incertain, la direction est confirmée par d'autres sources ; c'est un signal à intégrer dans les plans de sécurité de 2027.

## Faits, opinions et interprétations

### Faits rapportés par la source

Le GTIG et Mandiant rapportent l'usage, **depuis fin août 2026**, de cadres offensifs agentiques dans de vraies intrusions ; l'adoption d'ARTEX par des groupes **financiers et d'espionnage présumé** ; une campagne (UNC7228) passant à l'accès profond en **quatre heures** en moyenne et **quinze minutes** au plus court ; des rafales de **2 à 25 secondes**, **27 événements en 23 secondes**, **240 événements** pour une exécution de code, **491** adresses de webhook, plus de **110 000 objets** Active Directory énumérés et des courriels envoyés à plus de **1 300** employés. Ils rapportent aussi l'abus de PentAGI contre des opérateurs de télécommunications en Asie et le secteur aéronautique. Ces faits proviennent de leurs enquêtes ; le rapport ne donne pas le nombre total d'incidents ni la liste des victimes.

### Opinions ou positions de l'auteur

Le GTIG juge que ces observations marquent un **changement de paradigme** et un **point d'inflexion critique** pour les défenseurs, que les équipes devront « repenser fondamentalement » leurs stratégies, et qu'il est « très probable » que l'adoption de ces outils se poursuive. Il présente ses défenses comme des bonnes pratiques anciennes, et recommande au passage l'usage d'outils d'IA, y compris une offre de Google, pour tester les applications.

### Interprétations et inférences

L'interprétation centrale est que l'IA ne change pas **ce que** font les attaquants mais **à quelle vitesse et à quelle échelle** ils le font. *Inférence de l'analyse :* cette lecture a une conséquence rassurante et une inquiétante. Rassurante, parce que les défenses connues restent valables et que ces outils sont aujourd'hui bruyants et reconnaissables. Inquiétante, parce que la valeur d'une défense dépend désormais de son application **complète** : l'automatisation trouve et exploite en minutes la seule faille qu'un humain aurait mis des jours à repérer. Le modèle en sept étapes, lui, est une projection : il décrit une trajectoire plausible, pas une mesure.

## Limites et points à vérifier

1. **Aucun ordre de grandeur.** Le rapport ne dit pas combien d'incidents, de victimes ou de groupes sont concernés ; on ne peut pas mesurer la part réelle de ces outils dans l'ensemble des intrusions.
2. **Une attribution prudente et partielle.** UNC7228 est rapproché d'un acteur lié à la Chine désigné par Microsoft, mais par recoupement ; les autres groupes ne sont décrits que par leur motivation ou une affiliation « présumée ».
3. **Un calendrier prospectif sans méthode.** Les étapes 6 et 7, attendues sous un à six mois, ne reposent sur aucune méthode exposée ; ce sont des jugements d'experts, utiles mais invérifiables à la date du rapport.
4. **Des incohérences de présentation.** L'introduction cite ARTEX, Hexstrike et CAIRN, le paragraphe suivant ARTEX, PentAGI et CAIRN ; le rapport ne détaille ensuite que ARTEX et PentAGI, et ne décrit ni CAIRN ni HexStrike.
5. **Un rapport précédent introuvable.** Le texte renvoie à un rapport du GTIG de septembre 2026 ; les publications du GTIG retrouvées sur l'usage de l'IA par les attaquants datent de février, mai et novembre 2026, ce qui laisse ce renvoi à vérifier.
6. **Des recommandations non hiérarchisées.** Le guide défensif est complet mais énumératif ; il ne dit pas quelles mesures réduisent le plus le risque face à ces outils, ni dans quel ordre les appliquer avec des moyens limités.
7. **Une dimension commerciale.** Le rapport mentionne des règles de détection propres à Google SecOps et une offre de tests assistés par IA de Google ; c'est attendu d'un éditeur, mais cela invite à recouper avec d'autres sources indépendantes.

## Sources et références mentionnées

Le rapport s'appuie surtout sur les enquêtes de Mandiant et la télémétrie de Google. Il cite un rapport de Wiz sur la campagne liée à ARTEX, l'acteur Storm-0940 désigné par Microsoft, des signalements publics sur la finance en Asie, un rapport antérieur du GTIG de septembre 2026, les logiciels malveillants HONESTCUE et PROMPTSPY décrits dans ses publications précédentes, ainsi que les outils PentAGI (VXControl), CAIRN, HexStrike, ZeroHollow et Agent Zero. Les références sont peu nombreuses et surtout internes à Google ; la valeur du document tient à ses observations de terrain, pas à sa bibliographie.

## Cinq éléments essentiels à retenir

1. Depuis fin août 2026, des attaquants utilisent dans de **vraies intrusions** des cadres de tests d'intrusion **pilotés par des agents d'IA**, au premier rang desquels **ARTEX**.
2. Ces outils n'inventent pas de technique mais enchaînent les techniques connues à la **vitesse d'une machine** : accès profond en **quatre heures**, parfois **quinze minutes**.
3. Ils laissent une **signature** reconnaissable (rafales de quelques secondes, essais et erreurs bruyants, marqueurs de noms) et détournent des **fonctions légitimes** des applications.
4. Le GTIG situe la menace à l'**étape 5 sur 7** et attend des attaques **sans humain dans la boucle** sous trois mois, puis **entièrement autonomes et discrètes** sous six mois.
5. La défense repose sur **cinq couches** connues (plan de contrôle, identités courtes, durcissement, protection des fonctions applicatives, détection comportementale), à appliquer **sans faille**, parce que l'automatisation exploite les interstices.

## État de l'art et regards extérieurs

Recherches effectuées le 2026-12-21. Les constats ci-dessous ne modifient pas les sections précédentes, fondées sur le seul rapport.

### Travaux de référence

- **Le précédent HexStrike.** Dès août 2025, Check Point rapportait que des cybercriminels discutaient d'utiliser HexStrike AI, cadre de test d'intrusion libre piloté par l'IA, pour exploiter trois vulnérabilités de Citrix NetScaler divulguées une semaine plus tôt, et estimait que ce type d'outil pouvait réduire à moins de dix minutes le délai de développement d'un exploit ; l'éditeur reconnaissait toutefois ne pas avoir la preuve d'attaques effectivement orchestrées ainsi ([Check Point](https://blog.checkpoint.com/executive-insights/hexstrike-ai-when-llms-meet-zero-day-exploitation/), septembre 2025). Le rapport du GTIG apporte ce qui manquait alors : la preuve, par des réponses à incident, d'intrusions réussies.
- **Le suivi trimestriel du GTIG.** Les publications du GTIG sur l'usage de l'IA par les attaquants décrivent les étapes antérieures : HONESTCUE, cadre de téléchargement qui demande à l'API Gemini de générer du code C# exécuté en mémoire ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use), 12 février 2026), puis PROMPTSPY, porte dérobée Android dont un module agentique envoie l'interface du téléphone à un modèle Gemini pour décider où cliquer ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access), 11 mai 2026). Le modèle en sept étapes en est la synthèse.

### Compléments sur le sujet

Le rapport décrit le phénomène à travers les incidents de Mandiant ; d'autres acteurs en ont depuis précisé l'ampleur, l'attribution et la suite. Quatre apports se dégagent.

- **Une adoption par des acteurs étatiques de premier plan.** Le 25 novembre, Microsoft a indiqué que six groupes avaient intégré ARTEX à leurs outils, à motivation étatique ou financière : Storm-0940 et Storm-3358, mais aussi Onyx Sleet et Pearl Sleet, deux acteurs associés à la Corée du Nord, ainsi que Crystal Typhoon et Salt Typhoon, associés à la Chine. Microsoft décrit un passage de la reconnaissance à un accès privilégié persistant « en quelques minutes », un cas où un agent est allé de la recherche de secrets sur GitHub aux données d'un coffre Azure en cinq minutes, et une campagne de plus de 151 000 tentatives de connexion échouées ([Microsoft](https://microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse), 25 novembre 2026). Le rapport du GTIG, plus prudent, ne parlait que d'espionnage « présumé ».
- **La campagne vue par Wiz.** L'équipe de Wiz, dont le rapport est la source de la campagne UNC7228, décrit un acteur qui s'en prend aux fournisseurs d'identité (Okta, Entra, Cognito) et aux intégrations Microsoft 365 d'éditeurs de logiciels, avec des sessions de 24 à 30 heures, et signale qu'ARTEX avait remporté en septembre un concours de « red team » organisé par Baidu ([Wiz](https://wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors), 22 octobre 2026). Les chiffres de quatre heures et quinze minutes, en revanche, ne figurent que dans le rapport du GTIG.
- **L'étape 6 atteinte en moins d'un mois.** Le 16 novembre, le GTIG a annoncé avoir identifié, « pour la première fois », des attaquants utilisant des cadres de modèles de langage pour automatiser entièrement la découverte et l'exploitation de vulnérabilités sans humain dans la boucle : un cadre multi-agents nommé « exploit_agent », hébergé sur un serveur exposé, analysait en continu les différences entre versions d'applications web, rédigeait des exploits et les exécutait seul. Il s'agissait de vulnérabilités déjà corrigées, retrouvées par analyse des correctifs, et non de failles inconnues ; le rapport cite aussi CyberStrikeAI et l'usage de CAIRN contre l'aéronautique américaine ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026). La prévision la plus audacieuse du rapport d'octobre s'est donc vérifiée, au moins partiellement, en dix-sept jours.
- **Une alerte devenue officielle.** Le FBI a publié le 13 novembre une alerte consacrée à ARTEX, largement fondée sur les rapports du GTIG, de Microsoft et d'autres éditeurs, analysée sur ce site dans [« FBI : ARTEX, l'outil de pentest autonome devenu arme d'intrusion à la vitesse machine »](https://disruptive-intelligence.github.io/analyses/fbi-artex-l-outil-de-pentest-autonome-devenu-arme-d-intrusion-a-la-vitesse-machine/). Elle reprend presque mot pour mot plusieurs recommandations de Mandiant et une partie du tableau des techniques du présent rapport, ce qui confirme son rôle de source primaire.

### Vérification des affirmations de la source

| Affirmation du document | Verdict | Source de la vérification |
| --- | --- | --- |
| ARTEX est utilisé par des groupes financiers et d'espionnage présumés | **Confirmé** et élargi : six groupes nommés par Microsoft, dont des acteurs étatiques | [Microsoft](https://microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse), 25 novembre 2026 |
| La campagne suivie par Wiz recoupe Storm-0940 | **Confirmé** par Wiz, qui note le recoupement avec le rapport de Microsoft | [Wiz](https://wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors), 22 octobre 2026 |
| Accès profond en quatre heures, quinze minutes au plus court | **Non établi** ailleurs : chiffres propres au GTIG, absents du rapport de Wiz | [Wiz](https://wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors) |
| Le dépôt original a été retiré en octobre 2026 | **Confirmé** (passage en code fermé le 8 octobre) | [Wiz](https://wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors) |
| HONESTCUE et PROMPTSPY illustrent l'étape 2 | **Confirmé** par les publications antérieures du GTIG | [GTIG](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use), février 2026 ; [GTIG](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access), mai 2026 |
| Étape 6 attendue sous un à trois mois | **Confirmé en partie** dès le 16 novembre (exploitation entièrement automatisée de vulnérabilités connues) | [GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026 |
| Rapport précédent du GTIG en septembre 2026 | **Non établi** : publications retrouvées en février, mai et novembre | Recherche sur le blog du GTIG |

### Contrepoints et critiques

- **Bruyant, mais pas forcément détecté.** Le rapport insiste sur le caractère bruyant d'ARTEX, ce qui pourrait rassurer. Mais il précise lui-même que détecter n'est pas arrêter, et Microsoft décrit des accès privilégiés obtenus en quelques minutes ; pour la plupart des organisations, dont la réponse se compte en heures, le bruit ne protège pas. La vraie défense est préventive : réduire ce qu'un identifiant volé permet de faire.
- **Le double usage des mêmes outils.** Le rapport recommande d'utiliser des outils d'IA pour tester ses propres applications, y compris une offre de Google ; c'est cohérent, puisque les mêmes techniques servent l'attaque et la défense, mais cela rappelle que la frontière entre outil de sécurité et arme tient à l'usage. Le retrait du dépôt d'ARTEX par son auteur, sans effet sur sa diffusion, montre les limites d'une régulation fondée sur la disponibilité des outils.

### Évolutions depuis la publication

En sept semaines, la plupart des prévisions du rapport se sont précisées : le FBI a publié une alerte dédiée le 13 novembre ; le GTIG a décrit le 16 novembre une exploitation de vulnérabilités sans humain dans la boucle ; Microsoft a nommé le 25 novembre six groupes ayant intégré ARTEX. Aucune attaque entièrement autonome **et** discrète, correspondant à l'étape 7, n'a été rapportée à la date de ces recherches.

### Pour aller plus loin

- [GTIG et Mandiant — « ARTEX and Friends »](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks) — le rapport analysé, avec son guide défensif complet.
- [GTIG — « Agentic Threat Activity Crosses a Significant Threshold »](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) — la suite : la première exploitation entièrement automatisée.
- [Microsoft — « What defenders need to know about ARTEX »](https://microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse) — les groupes concernés, les signatures et les mesures de détection.
- [Wiz — « ARTEX in the Wild »](https://wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors) — la campagne contre les fournisseurs d'identité et les éditeurs de logiciels.
