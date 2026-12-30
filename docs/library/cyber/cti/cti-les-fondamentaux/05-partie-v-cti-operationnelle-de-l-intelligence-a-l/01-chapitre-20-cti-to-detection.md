---
title: Chapitre 20 — CTI-to-Detection
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie V — CTI opérationnelle : de l''intelligence à l''action'
  - index.md
---

transformer le renseignement en règles

## 20.1 Le workflow complet

Le processus CTI-to-Detection est le mécanisme qui transforme le renseignement en capacité de détection opérationnelle. Il suit une séquence structurée.

**Étape 1 — Identification du TTP pertinent :** la CTI identifie un TTP utilisé par un acteur qui représente une menace pour l'organisation. Dans MERIDIAN : UNC-VOLT utilise T1574.001 (détournement de DLL) avec une procédure spécifique — placement d'une DLL malveillante dans le répertoire d'installation de l'application de supervision SCADA.

**Étape 2 — Vérification de la couverture actuelle :** l'analyste CTI vérifie avec le SOC si une règle de détection existe déjà pour ce TTP et cette procédure spécifique. Si la réponse est « oui, nous avons une règle Sigma pour T1574.001 », la question suivante est : la règle couvre-t-elle la procédure spécifique de UNC-VOLT (DLL dans le répertoire de l'application SCADA, pas juste le DLL hijacking générique) ?

**Étape 3 — Rédaction de la règle :** si la couverture est insuffisante, l'analyste CTI rédige une règle de détection en **Sigma** (format pivot universel) qui cible la procédure spécifique. Sigma est ensuite converti en SPL (Splunk), KQL (Microsoft Sentinel), EQL (Elastic), ou le langage de requête du SIEM utilisé par l'organisation.

**Étape 4 — Test et tuning :** la règle est testée sur les logs historiques (rétro-hunt) pour vérifier les faux positifs et la couverture. Si le volume de FP est trop élevé, la règle est affinée (ajout de conditions d'exclusion, restriction à un périmètre de machines).

**Étape 5 — Déploiement et monitoring :** la règle est déployée en production, les alertes sont monitorées, et les FP résiduels sont documentés.

**Étape 6 — Feedback :** le SOC reporte à la CTI les résultats (vrais positifs détectés, FP, gaps de logs identifiés). Ce feedback alimente le cycle suivant.

**La règle complète, lue ligne par ligne.** Voici ce que donne l'étape 3 pour notre fil rouge.

```yaml
title: DLL non signée chargée par l'application de supervision
status: experimental
description: Une bibliothèque non signée est chargée depuis le dossier de l'application SCADA
logsource:
  product: windows
  category: image_load
detection:
  application:
    Image|endswith: '\supervision.exe'
  dossier:
    ImageLoaded|startswith: 'C:\Program Files\Supervision\'
  signee:
    Signed: 'true'
  condition: application and dossier and not signee
falsepositives:
  - Module fourni par l'intégrateur sans signature
level: high
tags:
  - attack.t1574.001
```


La règle surveille le chargement d'une bibliothèque, événement que Sysmon enregistre si on le lui demande. Elle ne retient que l'application de supervision, uniquement dans son dossier d'installation, et uniquement lorsque la bibliothèque n'est pas signée. Trois conditions simples, dont chacune retire des milliers d'événements inutiles.

Le champ `falsepositives` n'est pas décoratif. Il prévient l'analyste de nuit : si l'intégrateur est venu cet après-midi, appelez-le avant de réveiller tout le monde. Une règle sans cette ligne déplace le travail de l'auteur vers la personne qui recevra l'alerte à 3 heures.

**La question que l'on oublie : l'événement est-il collecté ?** Beaucoup de belles règles ne se déclenchent jamais, parce que le journal dont elles dépendent n'est activé nulle part. Avant d'écrire, cherchez un seul événement de ce type dans votre SIEM. S'il n'y en a aucun, la première action consiste à configurer la collecte. Et avant de déclarer la règle opérationnelle, provoquez vous-même le comportement sur une machine de test. Une règle qui n'a jamais sonné est une promesse.

## 20.2 Le gap analysis

Le gap analysis est l'exercice le plus productif de la CTI-to-Detection. L'analyste CTI liste les TTP des acteurs pertinents pour l'organisation (à partir des profils d'acteurs et des PIR), les croise avec la couverture de détection actuelle (quelles techniques sont couvertes par des règles SIEM, EDR, ou des hunts réguliers), et identifie les gaps (techniques utilisées par les acteurs pertinents mais non détectées). Les gaps sont priorisés par risque (probabilité que l'acteur utilise cette technique contre l'organisation × impact si non détecté) et le SOC les comble progressivement. ATT&CK Navigator est l'outil qui visualise cette analyse : la matrice colorée en vert (couvert), orange (partiellement couvert), et rouge (non couvert) est un livrable immédiatement actionnable.

**Se méfier du vert.** Une case verte signifie souvent « il existe une règle », rarement « nous verrions l'attaque ». Une même technique peut s'exécuter de dix façons, et votre règle en connaît peut-être deux. Utilisez quatre niveaux plus honnêtes : aucune donnée, donnée collectée, règle écrite, règle testée. Vous découvrirez que la première urgence n'est pas toujours d'écrire des règles. Elle est parfois de recevoir enfin les journaux des serveurs que personne n'avait raccordés.

**Choisir les dix premières.** Vous avez soixante trous et du temps pour dix. Retenez les techniques utilisées par plusieurs acteurs de votre profil, qui interviennent tôt dans l'attaque et pour lesquelles la donnée existe déjà. Une détection moyenne au troisième geste de l'attaquant vaut mieux qu'une détection parfaite du dernier.

```mermaid
flowchart TB
  A["<b>CTI</b><br/>un comportement utile à surveiller"] --> B["<b>SOC</b><br/>avons-nous les journaux nécessaires ?"]
  B -->|non| C["Activer la collecte d'abord"]
  C --> D["Écrire la règle, puis provoquer le comportement en test"]
  B -->|oui| D
  D --> E["Mettre en service et compter les faux positifs"]
  E -.->|ce que l'on a appris| A
```


---
