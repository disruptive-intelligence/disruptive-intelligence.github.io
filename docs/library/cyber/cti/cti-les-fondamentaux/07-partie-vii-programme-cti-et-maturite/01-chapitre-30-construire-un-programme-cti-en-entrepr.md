---
title: Chapitre 30 — Construire un programme CTI en entreprise
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie VII — Programme CTI et maturité
  - index.md
---

## 30.1 Prérequis

Un programme CTI ne fonctionne pas dans le vide. Les prérequis : des logs exploitables (si le SOC n'a pas de SIEM avec des logs de qualité, la CTI ne peut pas alimenter des détections), un SOC opérationnel (la CTI tactique et technique n'a de sens que si un SOC les consomme), un RSSI qui comprend la valeur de la CTI (si la direction voit la CTI comme un « nice to have » et non comme un « must have », le budget sera le premier coupé), et une culture de la menace (les équipes IT et métier doivent accepter que l'organisation EST une cible, pas une éventualité).

**Et si l'on n'a presque rien ?** Une structure de cent personnes sans SOC peut tirer profit d'une demi-journée de CTI par semaine. Une personne suit les alertes du CERT-FR et le catalogue KEV, compare avec la liste des logiciels exposés, et lit les comptes rendus d'incidents de son secteur. Une fois par trimestre, elle répond par écrit à une question : « Qu'est-il arrivé à des organisations qui nous ressemblent, et cela marcherait-il chez nous ? » Ce programme n'a ni plateforme ni abonnement. Il évite pourtant beaucoup plus d'incidents qu'un flux payant que personne ne lit.

## 30.2 Modèles d'organisation

**CTI intégrée au SOC :** l'analyste CTI est membre de l'équipe SOC. Avantage : boucle courte CTI → détection, connaissance intime des capacités et des gaps du SOC. Inconvénient : risque d'absorption par l'opérationnel (l'analyste passe son temps à traiter des alertes au lieu de faire de l'analyse de fond).

**CTI dédiée :** équipe séparée du SOC, avec sa propre hiérarchie. Avantage : profondeur d'analyse, capacité de travailler sur des missions de moyen/long terme (profilage, attribution, évaluation stratégique). Inconvénient : risque de déconnexion avec l'opérationnel (la CTI produit des rapports que le SOC ne lit pas).

**Modèle hybride :** équipe CTI dédiée avec un « CTI liaison » intégré au SOC pour la boucle courte. C'est le modèle le plus efficace pour les organisations de taille suffisante (3+ analystes CTI).

## 30.3 Outillage et budget

L'outillage minimal : un TIP (MISP ou OpenCTI — gratuits si auto-hébergés, ~5-20K$/an en SaaS), 1-2 feeds commerciaux prioritaires (Recorded Future ou Mandiant pour la couverture large, Intel 471 ou Flashpoint pour le dark web — 50-150K$/an chacun), et l'intégration SIEM/EDR (connecteurs STIX/TAXII). Le budget analyste est le poste principal : un analyste CTI senior coûte 50-80K€/an en France, un junior 35-50K€. Le ROI se mesure en incidents prévenus, en temps de détection réduit, et en gaps comblés — des métriques traitées au Ch.31.

**Avant d'acheter un flux.** Demandez un essai de trente jours et rejouez vos trois derniers incidents : ce fournisseur les aurait-il signalés, et combien de temps avant ? Comparez ensuite ses indicateurs à ceux que vous recevez déjà gratuitement. Les prix ci-dessus sont des ordres de grandeur, très variables selon la taille et la négociation. Le vrai coût comprend aussi le temps passé à lire. Un abonnement à 60 000 euros que personne n'a le temps d'exploiter coûte 60 000 euros et ne produit rien.

---
