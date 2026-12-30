---
title: Chapitre 20 — Politique de gestion des vulnérabilités
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie IV — Sécurité opérationnelle vue GRC
  - index.md
---

du score brut au score contextualisé

La gestion des vulnérabilités est un processus de gouvernance avant d'être un processus technique. Le scanner de vulnérabilités (Qualys, Nessus, Rapid7) produit des centaines de constats par semaine, chacun accompagné d'un score CVSS Base, en version 3.1 ou 4.0. Sans politique de contextualisation, le résultat est prévisible : tout est « critique », les équipes sont saturées et les vraies urgences se noient dans le bruit. La politique définit les règles du jeu : quel système de notation est utilisé, comment le score est contextualisé, qui a l'autorité de requalifier et quels délais s'appliquent à chaque niveau.

## 20.1 Le problème du score Base brut

Le score CVSS Base est **générique**. Il décrit la vulnérabilité dans l'absolu, indépendamment de l'organisation. Il ne tient compte ni de l'exposition réelle de l'actif, qui peut être sur Internet, sur le réseau interne ou dans un segment isolé, ni des protections en place, ni de la criticité métier : un serveur de test et un serveur de production financière ne méritent pas le même délai. Il ignore aussi l'état d'exploitation. Une attaque théorique et une attaque utilisée tous les jours ne représentent pas le même risque.

Le rôle de la gouvernance est de transformer ce score brut en une priorité qui reflète la réalité de l'organisation. La GRC définit la politique, le SOC et les équipes techniques l'appliquent.

## 20.2 CVSS v4.0 : la structure qui supporte la politique

CVSS v4.0, publié par le FIRST fin 2023, organise la notation en quatre groupes de métriques conçus pour la contextualisation[^c20-cvss].

Le groupe **Base** mesure la sévérité intrinsèque : vecteur d'attaque, complexité, conditions requises, privilèges nécessaires, interaction de l'utilisateur, impacts sur le système vulnérable et sur les systèmes en aval. Le groupe **Threat**, qui remplace le groupe « Temporal » de la version 3.1, tient compte de l'état d'exploitation à travers la maturité de l'exploit : aucune exploitation signalée, preuve de concept publique, attaques constatées. Le groupe **Environmental** adapte le score au contexte : le service est-il réellement exposé, des protections modifient-elles les conditions de l'attaque, quelle est l'importance de l'actif pour la confidentialité, l'intégrité et la disponibilité ? Le groupe **Supplemental**, nouveau, ajoute des informations sur la sûreté des personnes, le caractère automatisable de l'attaque ou la capacité de récupération, sans modifier la note.

La nomenclature indique ce qui a été pris en compte : **CVSS-B** pour la base seule, **CVSS-BT** avec la menace, **CVSS-BE** avec l'environnement, **CVSS-BTE** avec les deux. Elle oblige à la transparence, puisque le rapport doit dire quel niveau de contextualisation a été appliqué.

Un effet surprend au début : quand la maturité de l'exploit n'est pas renseignée, la version 4.0 suppose le pire, c'est-à-dire que l'attaque est constatée. Renseigner cette métrique ne peut donc que maintenir ou réduire le score. L'exploitation avérée ne fait pas « monter » la note au-dessus de la base ; c'est son absence qui la fait descendre.

## 20.3 Ce que la politique de gestion des vulnérabilités doit définir

La politique répond à sept questions.

**1. Quel système de notation ?** La version 3.1 reste très présente dans les bases et les scanners, et la transition vers la version 4.0 est progressive. La politique peut imposer une réévaluation avec les métriques de menace et d'environnement au-dessus d'un seuil, par exemple pour tout score de base d'au moins 7,0. Requalifier l'ensemble des constats n'est ni utile ni possible.

**2. Qui a l'autorité de requalifier ?** Faire passer un 9,8 à 5,5 n'est pas anodin. La politique désigne les personnes habilitées, comme le responsable des vulnérabilités ou le RSSI, et exige une justification pour toute baisse importante, par exemple de plus de deux points. Celui qui doit corriger ne requalifie pas seul : la tentation serait trop forte.

**3. Quelles métriques d'environnement ?** Les règles sont écrites, afin que deux personnes arrivent au même résultat. L'exposition se déduit de l'inventaire, qui doit indiquer si l'actif est accessible depuis Internet. Les protections compensatoires suivent une table de correspondance validée. L'importance de l'actif découle de sa classification (Ch.5) : un actif critique porte des exigences élevées.

**4. Comment intégrer la menace ?** Une présence au KEV, une alerte du CERT-FR ou une exploitation observée par la veille interne fixe la maturité à « attaques constatées ». La politique dit qui surveille ces sources et sous quel délai la file est réordonnée.

**5. Quels délais par niveau ?** Les délais portent sur le niveau contextualisé et non sur le score brut :

| Niveau contextualisé | Priorité | Délai indicatif |
|---|:---:|---|
| 9,0 et plus, ou exploitation avérée sur un actif exposé | P0 | 24 à 72 heures |
| 7,0 à 8,9 | P1 | 7 à 14 jours |
| 4,0 à 6,9 | P2 | 30 jours |
| Moins de 4,0 | P3 | 90 jours, ou risque accepté |

La première ligne contient une règle d'exception volontaire. Une vulnérabilité exploitée sur un actif exposé passe en P0 même si son score est moyen, parce qu'aucune formule ne vaut un fait. Ces délais se calent sur la capacité réelle des équipes : mieux vaut annoncer dix jours et les tenir que promettre 48 heures et afficher 40 % de conformité.

**6. Comment documenter la réévaluation ?** On conserve la CVE, le score d'origine et sa source, le score interne, la justification de chaque métrique modifiée, la date et l'auteur. Cette trace sert à l'audit, au titre de la mesure A.8.8 d'ISO 27001:2022 ou de NIS 2. Elle sert aussi au retour d'expérience : si un incident exploite une vulnérabilité qui avait été baissée, on doit pouvoir relire le raisonnement.

**7. Quelle articulation avec la gravité des incidents ?** Le score contextualisé évalue une vulnérabilité dans son environnement. La gravité d'incident (P1 à P4, Ch.22) évalue les conséquences d'un événement sur l'organisation. Les deux se nourrissent, mais ne sont pas interchangeables. La politique le précise, d'autant que les deux échelles emploient la même lettre : « une P1 » ne doit pas désigner deux choses dans la même réunion.

## 20.4 Un exemple de décision, de bout en bout

Le scan de Néoforma signale une vulnérabilité notée 9,8 sur un serveur de rapports interne. Le responsable des vulnérabilités ouvre la fiche. L'actif n'est joignable que depuis le réseau d'administration, il ne contient que des statistiques agrégées, et aucune exploitation n'est signalée ; l'EPSS est inférieur à 1 %. La réévaluation donne un niveau moyen, donc trente jours. Il rédige trois lignes de justification, et Marine valide puisque la baisse dépasse deux points.

Le même jour, une vulnérabilité notée 7,2 touche la passerelle VPN. Elle vient d'entrer au KEV et la passerelle est exposée par nature. Elle passe en P0 : correctif dans la nuit, puis recherche de traces d'intrusion sur les trois semaines précédentes. Le tri par score brut aurait fait exactement l'inverse.

Dix jours plus tard, le serveur de rapports est relié à un outil partenaire. L'hypothèse d'isolement ne tient plus. Parce que la justification est écrite et rattachée à l'actif, la demande de changement la fait ressortir, et la vulnérabilité est réévaluée. Voilà à quoi sert la trace.

## 20.5 Articulation avec les référentiels

**ISO 27001:2022** (mesure A.8.8, gestion des vulnérabilités techniques) demande d'obtenir des informations sur les vulnérabilités, d'évaluer l'exposition de l'organisation et de prendre les mesures appropriées. La réévaluation contextualisée documente cette appréciation propre à l'environnement.

**EBIOS RM** intègre les vulnérabilités dans les scénarios opérationnels. La maturité de l'exploit éclaire la capacité de l'attaquant, l'exposition éclaire la faisabilité du chemin, et les deux aident à estimer la vraisemblance.

**NIS 2** impose des mesures proportionnées, et la réévaluation permet de démontrer cette proportion. Un auditeur qui voit un 9,8 non corrigé après sept jours posera la question. Répondre « le service est isolé, ne traite pas de données sensibles, voici la fiche datée et validée » est une réponse de gouvernance. Répondre « nous n'avons pas eu le temps » n'en est pas une.

## 20.6 En résumé

| Composante | Responsable | Ce qu'elle produit |
|---|---|---|
| Score CVSS-B | Externe : éditeur, base publique | Sévérité générique de référence |
| Score contextualisé (CVSS-BTE) | Responsable des vulnérabilités, dans le cadre de la politique | Sévérité adaptée à l'environnement réel |
| Délais de traitement | GRC, par la politique | Échéance pour chaque niveau |
| Gravité d'incident (P1 à P4) | SOC et réponse à incident | Niveau de mobilisation et d'escalade |

La politique de gestion des vulnérabilités relie la gouvernance à l'opérationnel. Le score contextualisé rend ce lien concret et vérifiable.

[^c20-cvss]: FIRST, [Common Vulnerability Scoring System v4.0](https://www.first.org/cvss/v4-0/).

---
