---
title: Chapitre 1 — Qu'est-ce que la Cyber Threat Intelligence
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie I — Fondations : comprendre la CTI'
  - index.md
---

## 1.1 Définition opérationnelle

La Cyber Threat Intelligence est la discipline qui transforme des informations brutes sur les menaces cyber en renseignement exploitable pour la prise de décision. Le mot clé est « discipline » : la CTI n'est pas un flux d'IoC injecté dans un SIEM, ni une revue de presse des dernières attaques, ni un dashboard de vulnérabilités. C'est un processus analytique structuré — collecte, traitement, analyse, production, dissémination — qui répond à des questions de renseignement définies, avec des niveaux de confiance explicites et des recommandations actionnables.

La distinction fondamentale est entre **information** et **renseignement**. Une information est un fait brut (« le hash X a été observé sur VirusTotal »). Un renseignement est une information analysée, contextualisée, et rendue exploitable (« le hash X est associé au loader BumbleBee, utilisé par le cluster UNC-VOLT qui cible les opérateurs d'énergie européens via exploitation de vulnérabilités Ivanti — notre infrastructure utilise Ivanti, nous recommandons une vérification immédiate et le déploiement des IoC joints dans le SIEM »). La différence est l'analyse : sans analyse, un IoC est un artefact mort. Avec analyse, il devient un renseignement qui oriente une décision.

**Un exemple sans informatique.** « Il pleut à Lyon » est une information. « La pluie durera jusqu'à 16 heures, votre chantier est à découvert, coulez la dalle demain matin » est un renseignement. Le second répond à la question d'une personne précise, il assume une prévision et il propose une action. La météo générale, elle, laisse chacun se débrouiller. Une grande partie de ce qui circule sous le nom de CTI reste au niveau de la pluie à Lyon.

**Trois questions pour faire le tri.** Devant n'importe quel document, demandez-vous à quelle question il répond, qui l'a posée et ce que cette personne fera différemment après l'avoir lu. S'il manque l'une des trois réponses, vous avez sans doute entre les mains une information utile, qu'il reste à analyser.

![Entonnoir : de l’environnement aux données, puis à l’information et au renseignement](../../../../assets/cti-les-fondamentaux-donnees-information-renseignement.webp)

*Du terrain au renseignement : à chaque étape (collecte, traitement, analyse), le volume diminue et l’interprétation augmente. Image : état-major interarmées américain, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Relationship_of_data,_information_and_intelligence.png), domaine public.*

## 1.2 CTI et disciplines voisines — interfaces et frontières

La CTI s'inscrit dans un écosystème de disciplines interconnectées, et les confusions entre elles sont fréquentes.

L'**OSINT** (Open Source Intelligence) est une méthode de collecte — la CTI l'utilise comme l'une de ses sources parmi d'autres (sources internes, communautaires, commerciales, techniques, dark web). Dire « je fais de l'OSINT » et « je fais de la CTI » ne désigne pas la même activité : l'OSINT collecte, la CTI analyse et produit. Un analyste CTI utilise l'OSINT, mais il utilise aussi les logs internes du SOC, les rapports d'IR post-incident, les feeds commerciaux, et les échanges en cercles de confiance.

Le **SOC** (Security Operations Center) est le principal consommateur de la CTI technique et tactique. Le SOC reçoit les IoC (pour le SIEM/EDR), les TTP (pour orienter les détections et le hunting), et le contexte (pour qualifier les alertes — « cette alerte correspond-elle à un comportement d'acteur connu ? »). En retour, le SOC alimente la CTI : les alertes, les faux positifs, et les incidents détectés sont des données de première main sur ce que les attaquants tentent contre l'organisation. La boucle SOC → CTI → SOC est le mécanisme le plus productif de la sécurité opérationnelle.

Le **DFIR** (Digital Forensics and Incident Response) fournit des données de terrain à la CTI : les artefacts collectés pendant un incident (malware samples, IoC, TTP observés) sont la matière première que la CTI contextualise et attribue. En retour, la CTI fournit au DFIR le contexte de menace pendant l'incident : « les TTP observées correspondent au cluster X, qui utilise typiquement les mécanismes de persistance Y — cherchez-les ».

Le **Threat Hunting** utilise les hypothèses CTI comme point de départ : « le cluster UNC-VOLT utilise le DLL sideloading sur les postes d'ingénieurs OT — nos postes d'ingénieurs OT sont-ils compromis ? ». Le hunter traduit l'hypothèse CTI en requête technique. Sans CTI, le hunting est aveugle. Sans hunting, la CTI reste théorique.

**Ce que chacun demande à l'autre, dans la même matinée.** Le SOC voit une connexion étrange vers un domaine inconnu et demande : « Est-ce que ce domaine vous dit quelque chose ? » La CTI répond : « Il a servi à une campagne contre des transporteurs en septembre, et l'attaquant installait ensuite une tâche planifiée portant le nom d'une mise à jour. » Le hunter cherche cette tâche sur tous les postes et en trouve une seconde, que personne n'avait vue. L'équipe de réponse à incident isole les deux machines et transmet un nouveau domaine à la CTI, qui prévient les autres clients. Quatre métiers sont intervenus. Aucun n'aurait trouvé seul la seconde machine.

## 1.3 Les quatre niveaux de CTI

La CTI produit du renseignement à quatre niveaux distincts, chacun avec son audience, son format, sa temporalité, et son usage.

La **CTI stratégique** s'adresse à la direction, au RSSI, et au board. Elle traite des tendances de menace (quels acteurs ciblent notre secteur, quelle est l'évolution du paysage), de la géopolitique (quelles tensions internationales créent des risques cyber pour notre organisation), et des risques sectoriels (le secteur énergie est-il plus ciblé cette année ? par qui ?). Format : rapports semestriels ou annuels, briefings exécutifs, évaluations de risque. Temporalité : mois. La CTI stratégique informe les décisions de budget, de posture, et de stratégie.

La **CTI opérationnelle** s'adresse aux SOC managers, aux IR leads, et aux responsables sécurité. Elle traite des campagnes en cours (qui attaque, avec quoi, contre qui, depuis quand), des acteurs actifs (profils, TTP à haut niveau), et des alertes sur les menaces imminentes. Format : bulletins hebdomadaires, alertes flash, briefings opérationnels. Temporalité : semaines. La CTI opérationnelle oriente la préparation et la réponse.

La **CTI tactique** s'adresse aux analystes SOC, aux hunters, et aux ingénieurs de détection. Elle traite des TTP détaillés (techniques ATT&CK avec procédures spécifiques, patterns de comportement), des règles de détection associées, et des méthodologies de hunting. Format : mappings ATT&CK, règles Sigma, guides de hunting. Temporalité : jours. La CTI tactique transforme le renseignement en capacité de détection.

La **CTI technique** s'adresse directement aux outils (SIEM, EDR, pare-feu, proxy). Ce sont les IoC bruts : hash de malware, domaines C2, adresses IP, URLs, règles YARA. Format : feeds STIX/TAXII, listes d'IoC, règles de blocage. Temporalité : heures. La CTI technique est consommée automatiquement par les systèmes de détection.

**Le même fait, écrit pour quatre lecteurs.** Prenons une campagne qui vole les comptes de messagerie des cabinets comptables.

Pour l'outil de filtrage, elle se résume à une liste de douze domaines à bloquer. Pour l'analyste du SOC, elle devient : « Après la connexion, l'attaquant crée une règle qui déplace vers un dossier caché tous les messages contenant le mot *facture*. Cherchez les règles créées dans l'heure qui suit une connexion inhabituelle. » Pour la responsable du SOC : « La campagne s'intensifie depuis trois semaines, avant la clôture des comptes. Renforcez la surveillance jusqu'à la fin du mois. » Pour la direction : « Des fraudeurs détournent des virements en se faisant passer pour nos fournisseurs. Un rappel téléphonique avant tout changement de coordonnées bancaires supprime l'essentiel du risque. »

Il s'agit bien d'un seul travail d'analyse. Envoyer les douze domaines à la direction ou la recommandation de rappel au pare-feu serait également inutile. Savoir à qui l'on parle fait partie du métier, au même titre que savoir lire un journal.

## 1.4 IoC, TTP, IoA et la Pyramid of Pain

La hiérarchie de valeur du renseignement est structurée par la **Pyramid of Pain** (David Bianco, 2013). En bas de la pyramide, les indicateurs que l'attaquant peut changer facilement : les **hash values** (recompiler le malware = nouveau hash — trivial), les **adresses IP** (changer de VPS — facile), les **noms de domaine** (enregistrer un nouveau domaine — simple). Au milieu, les indicateurs plus coûteux à changer : les **artefacts réseau et host** (user-agents, JA3/JA4, certificats, artefacts de registre — ennuyeux à modifier), les **outils** (changer d'outil de C2, de framework d'exploitation — challenging). Au sommet, les **TTP** (Tactics, Techniques, and Procedures) — le savoir-faire opérationnel de l'attaquant, qui représente des mois ou des années d'investissement et qui est le plus douloureux à modifier.

Le message pour l'analyste CTI : visez le plus haut possible dans la pyramide. Un IoC (hash, IP, domaine) a une durée de vie de quelques heures à quelques jours — l'attaquant le change dès qu'il est détecté. Un TTP a une durée de vie de mois à années — c'est le comportement profond de l'attaquant, et le changer coûte cher en temps, en compétences, et en risque opérationnel. Les détections basées sur les TTP sont les plus résilientes et les plus douloureuses pour l'adversaire.

Les **IoA** (Indicators of Attack) sont un concept intermédiaire : des signaux comportementaux qui indiquent une attaque en cours (un process tree anormal, un beaconing régulier, une rafale de commandes de discovery) — avant même la compromission complète. Les IoA détectent l'action, pas l'artefact — ils survivent au changement d'outillage.

**Le cambrioleur.** Un hash ressemble à la photo de ses chaussures : il en change et vous le perdez. Une adresse IP ressemble à la plaque de sa voiture de location. Un outil est son pied-de-biche, qu'il devra racheter. Une TTP est sa manière de faire : il sonne, attend, contourne la maison, passe par la fenêtre de la salle de bains et repart avant midi. Pour vous échapper, il lui faudrait réapprendre son métier. C'est la gêne imposée à l'adversaire que mesure la pyramide, d'où son nom.[^pain]

**N'en tirez pas la conclusion que les IoC sont inutiles.** Ils coûtent peu, se partagent en quelques secondes et permettent de répondre immédiatement à la question « avons-nous été touchés ? ». Un hash trouvé dans les journaux d'il y a trois mois peut révéler une intrusion oubliée. Il faut simplement leur donner une date de péremption. Une adresse IP malveillante en janvier appartient peut-être en juin à une boulangerie qui vient de louer son hébergement, et la bloquer pour toujours finit par gêner des innocents.

## 1.5 Ce que la CTI n'est PAS

La CTI n'est PAS un flux automatisé d'IoC injecté dans un SIEM sans contexte (c'est de la CTI technique brute — utile mais insuffisante). Elle n'est PAS une revue de presse des dernières attaques (c'est de la veille, pas du renseignement). Elle n'est PAS un dashboard de vulnérabilités (c'est du vulnerability management). Elle n'est PAS de l'attribution sensationnaliste (« c'est la Russie ! » sans niveau de confiance ni évidences). Et elle n'est PAS un service ponctuel activé uniquement pendant les incidents — c'est un processus continu qui alimente la posture de sécurité en permanence.

**Un test rapide.** Regardez les cinq dernières productions de votre équipe et demandez ce qui a changé après chacune. Une règle créée, une mise à jour avancée, une dépense refusée, un prestataire rappelé : c'est du renseignement. « Merci, très intéressant » : c'est de la lecture. Il n'y a pas de honte à produire de la veille, à condition de ne pas la facturer au prix de l'analyse.

## 1.6 Fil rouge — MERIDIAN : la mission

> **🔎 MERIDIAN — Épisode 1**
>
> Élise reçoit le brief d'EDE. Le RSSI d'EDE, Thomas Kessler, pose les questions en termes business : « Qui nous a attaqués ? Vont-ils revenir ? Que devons-nous faire différemment ? » Élise traduit ces questions en objectifs CTI structurés (les 5 objectifs du fil rouge). Elle note que la première étape n'est pas de chercher des réponses — c'est de formuler les bonnes questions. Le chapitre 5 détaillera cette formulation.

[^pain]: David Bianco, [The Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html), 2013, mis à jour en 2014.

---
