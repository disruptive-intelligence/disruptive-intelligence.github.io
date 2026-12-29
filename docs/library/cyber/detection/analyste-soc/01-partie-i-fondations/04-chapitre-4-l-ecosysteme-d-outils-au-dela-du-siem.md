---
title: Chapitre 4 — L'écosystème d'outils au-delà du SIEM
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 4.1 EDR — la visibilité endpoint

L'EDR (Endpoint Detection and Response) est l'outil le plus important pour l'analyste SOC après le SIEM. Il offre une visibilité granulaire sur chaque endpoint (processus, fichiers, réseau, registre) et des capacités de réponse (isolation, quarantaine, collecte d'artefacts).

**CrowdStrike Falcon** : l'un des produits les plus répandus, géré depuis le cloud, avec du renseignement sur la menace intégré. Le process tree est le cœur de l'investigation : chaque alerte montre la chaîne complète des processus avec les connexions réseau, les fichiers créés, et les modifications de registre. Langage de requête : CQL, *CrowdStrike Query Language*[^s4-cql], proche de SPL. Réponse : containment réseau, Real Time Response (shell distant sur l'endpoint — attention aux droits, ce n'est pas pour tout le monde).

**SentinelOne** : autonome (IA locale pour la détection et la réponse automatique), Storyline (reconstruction automatique de la chaîne d'attaque). Langage : PowerQuery. Réponse : isolement, arrêt du processus, et retour arrière des fichiers sous Windows. Ce retour arrière s'appuie sur les clichés instantanés : il est utile contre un rançongiciel, mais ne remplace pas une sauvegarde.

**Microsoft Defender for Endpoint (MDE)** : intégration native avec Sentinel, M365, et Intune. Langage : KQL via Advanced Hunting. Très performant dans les environnements Microsoft. Réponse : isolation, collecte d'investigation package, live response.

Quel que soit le produit, l'enquête commence par **l'arbre des processus** : le parent, l'enfant, la ligne de commande, le compte, les connexions. Un programme ne se juge pas seul. `powershell.exe` lancé par un outil d'administration connu n'a pas le même sens que le même `powershell.exe` lancé par un document Word.

La console distante donne des droits très élevés sur n'importe quelle machine du parc. Son accès doit être limité, et chaque usage tracé : c'est un outil de réponse remarquable, et une arme pour l'attaquant qui volerait le compte de l'analyste.

La lecture détaillée d'un EDR est dans [EDR & XDR — détection, analyse et règles](../../edr-xdr-detection-analyse-et-regles/index.md) et [DFIR avec l'EDR](../../../forensic/dfir-avec-l-edr/index.md).

## 4.2 NDR, SOAR, UEBA et outils complémentaires

Le **NDR** (Network Detection and Response — Darktrace, Vectra, Corelight/Zeek) offre une visibilité réseau qui complète l'EDR : détection de beaconing, analyse de trafic chiffré par métadonnées (JA3/JA4, taille des paquets, intervalles), et mouvement latéral réseau.

Il est aussi le seul œil sur les équipements qui n'acceptent aucun agent : imprimantes, automates, caméras, matériel médical.

Le **SOAR** (Security Orchestration, Automation and Response — Cortex XSOAR, Splunk SOAR, Tines, Shuffle) automatise les actions répétitives : enrichissement d'alerte, création de ticket, blocage d'IoC, isolation d'endpoint. Il est traité en profondeur au chapitre 33.

L'**UEBA** (User and Entity Behavior Analytics) établit des baselines d'activité normale et détecte les anomalies (connexion à une heure inhabituelle, accès à un volume de données anormal, changement de comportement). Forces : détection d'anomalies sans règle prédéfinie. Limites : beaucoup de FP si la baseline est mal calibrée, courbe d'apprentissage longue, tendance à l'excès d'alertes.

Les **dossiers d'enquête** (DFIR-IRIS, TheHive, ServiceNow) suivent les cas, les tâches et les preuves. DFIR-IRIS est un logiciel libre. TheHive l'a longtemps été, mais il est devenu un produit commercial ; sa version gratuite demande une licence, réservée à un usage non commercial[^s4-hive].

Les **TIP** (MISP, OpenCTI) gèrent les feeds CTI et injectent les IoC dans le SIEM. Les **sandbox** (ANY.RUN, Joe Sandbox, Hybrid Analysis) analysent dynamiquement les fichiers suspects. **Velociraptor** (open source) permet la collecte forensic et le hunting à distance via VQL sur l'ensemble du parc — c'est un outil de prédilection pour la recherche de menaces, si puissant que son accès doit être protégé comme celui d'un contrôleur de domaine.

Une précaution vaut pour tous les services en ligne. Avant d'envoyer un fichier suspect, on cherche d'abord son **empreinte**. Déposer le fichier lui-même peut divulguer un document interne à d'autres utilisateurs du service, ou prévenir l'attaquant, qui surveille parfois si son outil a été découvert.

## 4.3 Fil rouge — FALCONWATCH : les outils mobilisés

> **🛡️ FALCONWATCH — Épisode 3**
>
> Karim a plusieurs outils ouverts en même temps, et chacun répond à une question différente. L'EDR lui donne l'arbre des processus et lui permettra d'isoler le poste. Le SIEM lui sert à chercher les mêmes traces sur les autres machines de Norexia. Le dossier d'enquête reçoit chaque fait, avec son heure et sa source.
>
> Il cherche l'empreinte de `lib.dll` sur VirusTotal, sans envoyer le fichier : **inconnue**. Cela ne veut pas dire « sain », mais « jamais vu ». Un fichier légitime distribué à grande échelle serait connu ; celui-ci a probablement été compilé pour l'occasion.
>
> Dans un bac à sable **privé**, la DLL établit une connexion HTTPS vers `185.xx.xx.xx` et la répète toutes les 45 secondes. Le serveur de commande est confirmé. Karim n'utilise pas de service public pour ce test : l'attaquant pourrait y découvrir que son outil est repéré.

[^s4-cql]: CrowdStrike, [CrowdStrike Query Language](https://library.humio.com/logscale-terminology/terminology-cql.html).
[^s4-hive]: StrangeBee, [About licenses](https://docs.strangebee.com/thehive/installation/licenses/about-licenses/).

---
