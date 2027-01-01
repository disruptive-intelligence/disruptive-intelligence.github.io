---
title: Chapitre 7 — Méthodologies d'analyse de risques
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie II — Gestion des risques
  - index.md
---

## 7.1 EBIOS RM — la méthode française

EBIOS RM (Expression des Besoins et Identification des Objectifs de Sécurité, *Risk Manager*) est la méthode de l'ANSSI, entretenue avec le Club EBIOS. Le guide en vigueur est la version 1.5, alignée sur ISO 27005:2022[^c7-ebios]. Sa force tient à deux idées. La première est de partir d'un **socle** : les mesures d'hygiène connues traitent les menaces courantes par simple conformité, sans perdre de temps à les démontrer. La seconde est de réserver l'analyse par scénarios aux **attaques ciblées**, en raisonnant à partir d'attaquants concrets, avec leurs motivations et leurs moyens, et non de catégories abstraites. Les scénarios produits sont directement exploitables par le SOC et les équipes techniques.

La méthode s'organise en cinq ateliers.

```mermaid
flowchart TB
    A1["Atelier 1<br/>Cadrage et socle<br/>de sécurité"] --> A2["Atelier 2<br/>Sources de risque"]
    A2 --> A3["Atelier 3<br/>Scénarios<br/>stratégiques"]
    A3 --> A4["Atelier 4<br/>Scénarios<br/>opérationnels"]
    A4 --> A5["Atelier 5<br/>Traitement<br/>du risque"]
    A1 --> A5
    A5 -. "révision" .-> A1
```


**Atelier 1 — Cadrage et socle de sécurité.** On définit le périmètre, puis les **valeurs métier**, c'est-à-dire ce qui a de la valeur pour l'organisation : la disponibilité du service, la confidentialité des données, l'intégrité des prescriptions. On identifie les **biens supports** sur lesquels elles reposent (serveurs, applications, personnes, locaux). On décrit ensuite les **événements redoutés** et leur gravité. Enfin, on évalue l'écart entre l'existant et le socle de sécurité retenu : guide d'hygiène, ReCyF, PSSIE ou ISO 27002 selon le contexte. À la fin de cet atelier, on dispose déjà d'un plan d'action pour tout ce qui relève de l'hygiène.

**Atelier 2 — Sources de risque.** On identifie qui pourrait s'en prendre à l'organisation et dans quel but. Chaque couple formé d'une **source de risque** et d'un **objectif visé** est évalué selon sa motivation, ses ressources et son activité. On ne garde que les plus pertinents, en général trois à six. Le renseignement sur la menace alimente directement cet atelier (cours CTI de la bibliothèque).

**Atelier 3 — Scénarios stratégiques.** On cartographie l'**écosystème** : clients, partenaires, prestataires. On évalue la dangerosité de chaque partie prenante en croisant son exposition (de quel accès dispose-t-elle, à quel point dépend-on d'elle) et sa fiabilité cyber. Puis on construit les chemins d'attaque à haut niveau : l'attaquant vise telle valeur métier en passant par tel prestataire. Cet atelier est celui qui surprend le plus les directions, parce qu'il montre que le chemin le plus facile ne passe pas toujours par l'organisation elle-même.

**Atelier 4 — Scénarios opérationnels.** On décline chaque chemin en étapes techniques : connaître, entrer, trouver, exploiter. On s'appuie sur les techniques d'attaque connues, et l'on évalue la **vraisemblance** de chaque scénario. C'est l'atelier des ingénieurs, et MITRE ATT&CK y fournit un vocabulaire partagé.

**Atelier 5 — Traitement du risque.** On synthétise les scénarios, on décide d'une stratégie pour chacun, on définit les mesures avec un responsable, une échéance et un coût, puis on évalue les risques résiduels et le dispositif de suivi. Le résultat est un plan d'amélioration continue de la sécurité.

La méthode est modulaire. Un système simple peut se contenter des ateliers 1 et 5, comme le prévoit le guide d'homologation pour les niveaux simplifié et intermédiaire (Ch.15). L'exercice complet se réserve aux systèmes critiques. Deux cycles rythment l'ensemble : un cycle stratégique, où l'on reprend toute l'étude, en particulier les sources de risque, et un cycle opérationnel plus court, où l'on révise les scénarios à la lumière des incidents et des nouvelles vulnérabilités.

## 7.2 ISO 27005 et FAIR

**ISO 27005** est le cadre générique de gestion des risques aligné sur ISO 27001. Il décrit un processus : établir le contexte, identifier, analyser, évaluer, traiter, accepter, communiquer, surveiller. Il est plus souple qu'EBIOS RM et moins prescriptif : il dit qu'il faut apprécier les risques et avec quelles étapes, sans imposer la manière de construire les scénarios. Une organisation internationale le préfère souvent, parce que tous ses partenaires le connaissent.

**FAIR** (Factor Analysis of Information Risk) est une méthode quantitative. Elle décompose le risque en deux facteurs, la fréquence des événements dommageables et l'ampleur des pertes, chacun estimé par une fourchette. Une simulation produit ensuite une distribution de pertes en euros. Le résultat se lit ainsi : « ce scénario coûte entre 500 K€ et 2 M€ dans neuf cas sur dix, et la mesure proposée coûte 80 K€ ». C'est idéal pour justifier un budget. C'est aussi plus lourd, et la précision affichée peut tromper : si les fourchettes d'entrée sont inventées, le résultat l'est également. On indique donc toujours les hypothèses à côté du chiffre. Le chapitre 36 déroule un calcul complet.

## 7.3 Choisir et combiner

| Besoin | Méthode adaptée | Pourquoi |
|---|---|---|
| Homologuer un système d'une administration | EBIOS RM | Méthode de référence de l'ANSSI, scénarios réalistes |
| Bâtir le processus de risque d'un SMSI | ISO 27005 | Vocabulaire et cycle alignés sur ISO 27001 |
| Arbitrer un budget devant un COMEX | FAIR, sur deux ou trois risques | Résultat en euros |
| Démarrer dans une petite structure | Socle d'hygiène puis liste courte de scénarios | L'effort va d'abord à l'action |
| Évaluer l'effet d'un traitement sur les personnes | AIPD | Le point de vue est celui des personnes, pas de l'entreprise |

En pratique, beaucoup combinent : ISO 27005 pour le cadre global, EBIOS RM pour les scénarios concrets, FAIR pour chiffrer les deux ou trois risques qui vont devant la direction. L'essentiel est de garder les mêmes échelles d'un bout à l'autre, faute de quoi les résultats ne se comparent plus.

L'analyse d'impact relative à la protection des données (AIPD) mérite un mot à part. Elle ressemble à une analyse de risques, mais elle se place du côté des personnes concernées. Une fuite peut coûter peu à l'entreprise et ruiner la vie d'un patient dont la pathologie est révélée. On peut réutiliser les biens supports et les scénarios d'EBIOS RM ; la gravité, elle, est à réévaluer.

## 7.4 Les erreurs qui rendent une analyse inutile

Certaines analyses occupent six mois et ne changent rien. Les causes sont presque toujours les mêmes.

- **Le périmètre est trop large.** « Tout le SI » ne s'analyse pas. On commence par le service le plus critique.
- **Les métiers sont absents.** Les informaticiens évaluent seuls la gravité, et se trompent dans les deux sens.
- **Les scénarios sont trop nombreux.** Au-delà de dix, personne ne les lit. On regroupe ceux qui appellent les mêmes mesures.
- **La vraisemblance est négociée.** On la baisse pour obtenir du vert. La parade est d'écrire les raisons de chaque note.
- **Le résultat est un rapport et non un plan.** Sans responsable, sans date et sans budget, une mesure reste un vœu.
- **L'analyse n'est jamais relue.** Elle décrit un système qui n'existe plus.

[^c7-ebios]: ANSSI et Club EBIOS, [La méthode EBIOS Risk Manager, le guide](https://messervices.cyber.gouv.fr/guides/la-methode-ebios-risk-manager-le-guide), version 1.5, et ses fiches méthodes par atelier.

---
