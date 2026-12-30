---
title: 'Ch.17 — L’IA au service de la cybersécurité : potentiel et limites'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie IV — IA offensive et défensive
  - index.md
---

## 17.1 L’IA dans le SOC

L’IA est de plus en plus intégrée dans les opérations de cybersécurité, principalement dans le SOC. Les cas d’usage matures incluent le tri d’alertes (classification automatique des alertes par criticité et par type — réduit le volume d’alertes à traiter manuellement), la corrélation (identification de liens entre des événements apparemment indépendants), la contextualisation (enrichissement automatique des alertes avec du contexte — CTI, informations sur l’asset, historique), et la détection de phishing par analyse du contenu des emails.

L’IA de type PredAI (ML classique prédictif) est solidement installée dans les SOC pour quatre cas d’usage principaux : le UEBA (User and Entity Behavior Analytics), la détection d’anomalies réseau, la priorisation d’incidents, et la détection de malware. La GenAI (IA générative) s’ajoute comme couche de qualification et de contextualisation des alertes, avec l’émergence de l’Agentic AI (agents IA qui tentent d’automatiser la qualification et, à terme, la remédiation).

L’ANSSI a publié en février 2026 une étude de marché sur l’IA au service de la détection, réalisée avec Wavestone auprès de 48 entreprises.[^anssi-marche] La maturité varie beaucoup d’une solution à l’autre. Des éditeurs français (Sekoia, HarfangLab, Gatewatcher, Custocy, Sesame IT) combinent apprentissage classique et LLM.

**Trois niveaux à distinguer** devant un produit « avec IA ». Au premier, **il aide** : résumé d’alerte, traduction de requête, brouillon de rapport. Le risque est faible. Au deuxième, **il qualifie** : il classe ou ferme des alertes. On mesure alors les faux négatifs, pas seulement le temps gagné.

Au troisième, **il agit** : il isole un poste, bloque un compte. On exige périmètre, réversibilité, journal et arrêt, comme pour tout agent (ch. 9).

## 17.2 UEBA et détection d’anomalies

Le UEBA modélise le comportement normal des utilisateurs et des entités (serveurs, endpoints, applications) et alerte quand un comportement dévie significativement. Les forces : capacité à détecter des menaces inconnues (pas besoin de signature), adaptation au contexte spécifique de l’organisation. Les faiblesses : faux positifs fréquents (un comportement inhabituel n’est pas nécessairement malveillant — un collaborateur en déplacement, un changement de poste, une charge de travail exceptionnelle), concept drift (le comportement « normal » évolue), besoin de données d’entraînement propres (un modèle entraîné sur des données déjà compromises est aveugle à la compromission), et temps de calibration initial.

## 17.3 IA pour l’analyse de malware

L’IA facilite la classification automatique des malwares (famille, variante, capacités), l’extraction automatique d’IOC (indicateurs de compromission), et l’analyse statique augmentée (identification de patterns suspects dans le code sans exécution). Les limites : les techniques d’évasion adversariale (modification du malware pour contourner le classifieur IA) sont efficaces, et la classification automatique ne remplace pas l’analyse manuelle pour les menaces nouvelles ou sophistiquées.

**La découverte de failles côté défense.** Les mêmes modèles servent aux deux camps. NemesIIS a été trouvée par un chercheur, avec l’aide de modèles d’OpenAI, et signalée à Microsoft. L’INESIA (ANSSI, Inria, PEReN) a confirmé plus de cent vulnérabilités dans des projets open source comme le noyau Linux.[^inesia-2] La limite se déplace : il faut des humains pour vérifier, corriger et déployer au même rythme.

## 17.4 Automation bias et overreliance

L’intégration de l’IA dans la cybersécurité introduit un risque humain majeur : l’automation bias (biais d’automatisation) et l’overreliance (surconfiance). L’analyste SOC qui reçoit une qualification automatique d’une alerte par l’IA a tendance à la valider sans vérification approfondie — « l’IA l’a dit, donc c’est vrai ». Ce biais est amplifié par la fatigue d’alerte et la pression de volume.

Les conséquences sont doubles : les faux négatifs de l’IA ne sont pas rattrapés par l’humain (la menace réelle est ignorée parce que l’IA l’a classée comme bénigne), et les faux positifs de l’IA sont confirmés par l’humain (des ressources sont gaspillées à investiguer des non-incidents). Le phénomène d’effondrement de la vigilance humaine quand un système automatisé est en place est bien documenté en ergonomie des systèmes critiques (aviation, médecine).

Les défenses contre l’overreliance incluent la formation explicite des analystes à la faillibilité de l’IA (l’IA est une aide, pas un oracle — ses sorties sont des suggestions à vérifier, pas des verdicts), la rotation des tâches (ne pas laisser un analyste uniquement en mode « validation de l’IA »), les checks croisés (certaines alertes sont volontairement présentées sans la qualification IA pour maintenir la capacité de jugement indépendant), et les métriques de performance individuelle qui mesurent la capacité de détection indépendante, pas seulement le volume traité.

## 17.5 Limites fondamentales de l’IA défensive

L’IA ne comprend pas le contexte métier — elle détecte des patterns statistiques. Une alerte « anomalie de comportement sur le compte du CFO » peut être une compromission ou le CFO qui prépare une acquisition confidentielle. Seul l’humain avec le contexte métier peut discriminer. L’IA est vulnérable aux données adversariales — un attaquant qui connaît (ou devine) les features du modèle de détection peut ajuster son comportement pour rester sous le seuil. Un modèle de détection n’est jamais meilleur que ses données d’entraînement — si les données historiques ne contiennent pas de cas de l’attaque en question, le modèle ne la détectera pas. Et l’explicabilité et la reproductibilité des résultats restent des enjeux majeurs pour l’Agentic AI dans le SOC.

**L’assistant du SOC est lui-même une cible.** Il lit des données écrites par l’attaquant : nom de fichier, ligne de commande, sujet de courriel, en-tête web. Une instruction cachée dans un journal peut lui faire classer une intrusion comme bénigne.

On traite donc tout contenu de journal comme non fiable (ch. 5). L’assistant travaille en lecture seule par défaut, sans aucun accès aux secrets, et ne peut ni fermer seul une alerte critique, ni modifier une règle de détection. On rejoue enfin régulièrement des attaques connues, pour vérifier qu’il ne les écarte pas.

## 17.6 Répondre à la vitesse des attaques automatisées

Face à un EAO, l’humain seul arrive trop tard (ch. 16). Le FBI et le C4 recommandent d’automatiser une partie de la réponse. Ce qui se délègue dépend de ce qu’on peut défaire :

|Action|Mode conseillé|Pourquoi|
|------|--------------|--------|
|Enrichir, corréler, résumer|Automatique|Sans effet sur la production|
|Isoler un poste, suspendre une session, limiter un débit|Automatique sur signal fort, avec notification|Réversible en quelques minutes|
|Suspendre un compte à privilèges, couper un prestataire|Par l’analyste, sans comité|Impact limité, urgence élevée|
|Couper une zone d’Internet|Personne habilitée, procédure préapprouvée|Impact métier fort|
|Supprimer, réinstaller, restaurer|Humain, après collecte des preuves|Irréversible|

Cette automatisation a son revers, car un attaquant peut provoquer des blocages pour paralyser l’entreprise. Il faut **prévoir ce détournement**, en plafonnant le nombre d’actions automatiques et en protégeant une liste de comptes de secours. L’indicateur à suivre est le délai entre le premier signal et le premier confinement, **la nuit comme le jour**.

[^anssi-marche]: ANSSI, [étude de marché sur l’IA au service de la détection](https://cyber.gouv.fr/nous-connaitre/publications/etude-de-marche/etude-de-marche-ia/), février 2026.
[^inesia-2]: Rapport de l’INESIA présenté par [Clubic](https://www.clubic.com/actualite-643321-l-anssi-a-confie-un-tunnel-routier-et-le-noyau-linux-a-des-ia-qui-s-attribuent-encore-des-reussites-imaginaires.html), décembre 2026.

-----
