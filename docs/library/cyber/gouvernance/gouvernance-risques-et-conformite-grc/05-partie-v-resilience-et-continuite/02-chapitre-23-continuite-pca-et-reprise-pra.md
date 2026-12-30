---
title: Chapitre 23 — Continuité (PCA) et reprise (PRA)
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie V — Résilience et continuité
  - index.md
---

## 23.1 Les concepts

Le **plan de continuité d'activité** (PCA) dit comment continuer à fonctionner pendant la perturbation, y compris avec des moyens réduits. Le **plan de reprise d'activité** (PRA) dit comment revenir à la normale. Le premier est d'abord une affaire de métiers : comment accueillir les patients, livrer, payer les salaires sans informatique ? Le second est surtout une affaire de systèmes.

Deux grandeurs dimensionnent tout le dispositif. Le **RPO** (*Recovery Point Objective*) répond à la question « combien de données peut-on perdre ? » et détermine la fréquence des sauvegardes. Le **RTO** (*Recovery Time Objective*) répond à « en combien de temps doit-on redémarrer ? » et détermine l'infrastructure de secours. Ces deux valeurs coûtent cher quand elles sont basses. Un directeur métier qui demande « zéro perte, zéro interruption » change souvent d'avis lorsqu'il voit le devis, et cette conversation est justement l'objectif.

## 23.2 Le BIA en pratique

L'**analyse d'impact sur l'activité** (BIA, *Business Impact Analysis*) se mène avec les métiers, car eux seuls savent ce qui est vital. Elle se déroule en quatre temps : lister les processus, évaluer l'impact d'un arrêt à une heure, quatre heures, une journée, deux jours et une semaine, identifier les dépendances, puis fixer les objectifs.

| Processus de Néoforma | Arrêt de 4 h | Arrêt de 24 h | Arrêt d'une semaine | RTO | RPO |
|---|---|---|---|:---:|:---:|
| Consultation des dossiers par les hôpitaux | Grave | Critique | Critique | 4 h | 15 min |
| Support client | Gênant | Grave | Critique | 8 h | 4 h |
| Facturation | Négligeable | Gênant | Grave | 3 jours | 24 h |
| Développement | Négligeable | Gênant | Grave | 5 jours | 24 h |

Les dépendances réservent les vraies surprises. La plateforme redémarre en quatre heures, à condition que l'annuaire, le DNS, la gestion des certificats et la messagerie fonctionnent, ce que personne n'avait écrit. Un processus ne peut pas avoir un RTO plus court que celui des services dont il dépend. Les dépendances humaines comptent autant : si une seule personne sait restaurer la base, le vrai délai de reprise est la date de son retour de vacances.

## 23.3 Les stratégies de continuité

| Stratégie | RPO | RTO | Coût | Limite |
|---|---|---|---|---|
| Sauvegardes 3-2-1 avec copie immuable ou hors ligne | Heures à 24 h | Heures à jours | Faible à moyen | Temps de restauration souvent sous-estimé |
| Haute disponibilité (redondance, bascule) | Quasi nul | Minutes | Élevé | Réplique aussi le chiffrement et les erreurs |
| Site de repli froid, tiède ou chaud | Variable | Jours à minutes | Croissant | À maintenir et à tester |
| Reprise dans le cloud (DRaaS) | Minutes à heures | Heures | Moyen | Dépendance au fournisseur et au réseau |

La règle **3-2-1** signifie trois copies, sur deux supports différents, dont une hors site. Face aux rançongiciels, on y ajoute une copie que personne ne peut modifier, ni l'administrateur ni celui qui lui aurait volé son compte. La haute disponibilité ne remplace pas une sauvegarde : elle recopie fidèlement et instantanément un fichier chiffré par l'attaquant.

Un plan d'origine cyber diffère d'un plan prévu pour un incendie. Après un incendie, on restaure la dernière sauvegarde sur un site sain. Après une intrusion, la dernière sauvegarde contient peut-être déjà l'attaquant, et l'annuaire qui authentifie tout le monde n'est plus digne de confiance. Il faut donc un environnement isolé pour vérifier, un ordre de reconstruction qui commence par l'annuaire, et des délais plus longs. L'ANSSI consacre un guide aux fondamentaux de la sauvegarde et plusieurs à la remédiation[^c23-sauv].

## 23.4 Tester, car un plan non testé est une hypothèse

- **Le test de restauration**, au moins semestriel, porte sur un service complet et pas sur un fichier. On chronomètre et l'on compare au RTO. ReCyF demande au minimum un test par an.
- **L'exercice sur table**, annuel, réunit les responsables autour d'un scénario et révèle les trous d'organisation.
- **L'exercice technique**, annuel pour les processus critiques, fait réellement basculer un service.
- **La journée sans informatique**, dans un service métier, montre si les procédures dégradées existent ailleurs que dans un classeur.

La question n'est pas de savoir si les sauvegardes marchent, mais quand on découvrira qu'elles ne marchent pas. Chez Néoforma, le premier test échoue : la base se restaure en trois heures, mais la clé qui permet de la déchiffrer était stockée sur le serveur à restaurer. La correction coûte une demi-journée. La même découverte en pleine crise aurait coûté l'entreprise.

Le plan se conserve aussi **hors du système d'information**, sur papier et sur un support déconnecté, avec les contacts, l'ordre de redémarrage et les secrets de secours sous enveloppe scellée. Un plan de reprise stocké sur le serveur de fichiers chiffré par l'attaquant n'aide plus personne.

[^c23-sauv]: ANSSI, [Fondamentaux de la sauvegarde des systèmes d'information](https://messervices.cyber.gouv.fr/guides/fondamentaux-sauvegarde-systemes-dinformation) et [Cyberattaques et remédiation : les clés de décision](https://messervices.cyber.gouv.fr/guides/cyberattaques-et-remediation-les-cles-de-decision).

---
