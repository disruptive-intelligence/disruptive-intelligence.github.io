---
title: Chapitre 21 — Le cadre réglementaire européen de cybersécurité
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE V — Cadres de réponse
  - index.md
---

## 21.1 — NIS2 : la directive socle

La directive NIS2 (Network and Information Security 2) constitue le socle réglementaire européen de cybersécurité. Son périmètre est considérablement élargi par rapport à NIS1 : elle couvre 18 secteurs classés en haute criticité (énergie, transport, banque, santé, eau potable, infrastructure numérique, espace, administration publique, etc.) et autres critiques (services postaux, gestion des déchets, industrie chimique, agroalimentaire, fabrication, recherche, etc.).

La distinction entre **entités essentielles** (soumises à un régime de supervision complet) et **entités importantes** (régime allégé) détermine le niveau d'obligations. L'article 21 impose des mesures de gestion des risques proportionnées et appropriées, couvrant : l'analyse des risques, la gestion des incidents, la continuité d'activité, la sécurité de la chaîne d'approvisionnement, la gestion des vulnérabilités, les pratiques de base en cyber-hygiène, l'utilisation de la cryptographie, la sécurité des ressources humaines, et les politiques de contrôle d'accès.

La transposition varie sensiblement d'un État membre à l'autre. En France, la [loi Résilience](https://www.senat.fr/dossier-legislatif/pjl24-033.html) a été promulguée le 23 décembre 2026 ; ses décrets restent à venir. L'ANSSI note que les réglementations françaises et européennes — NIS2 et le CRA — « permettent de définir et imposer des socles de mesures de sécurité et d'élever le niveau de maturité global de la Nation ».

Pour le praticien, NIS2 rend très utile un panorama de la menace : la gestion des risques « tenant compte de l'état de l'art » suppose une connaissance actualisée du paysage de menace. Un RSSI qui n'a rien écrit sur les menaces aura du mal à démontrer que ses mesures y sont proportionnées. La forme reste libre : la directive n'impose aucun document de ce nom.

**Le calendrier d'un incident important.** La directive prévoit une alerte précoce sous 24 heures, une notification sous 72 heures et un rapport final un mois plus tard au plus.[^nis2] À la première échéance, on ne sait presque rien, et c'est prévu : il s'agit de prévenir, pas d'expliquer. Beaucoup d'organisations manquent ce délai parce qu'elles attendent d'être certaines. En France, les modalités pratiques dépendent encore des décrets de la loi du 23 décembre 2026. L'ANSSI tient une page qui permet de vérifier si l'on est concerné et de se préenregistrer.[^edpb]

## 21.2 — Cyber Resilience Act (CRA) : sécurité des produits numériques

Le CRA, publié au Journal officiel en novembre 2024, est la première législation européenne imposant des exigences de cybersécurité pour les produits avec des éléments numériques tout au long de leur cycle de vie. L'ENISA note que le CRA « devrait avoir un impact significatif sur le développement, les opérations et le décommissionnement des systèmes spatiaux ». Le CRA est décrit par Microsoft comme potentiellement le « gold standard » mondial de la cybersécurité des produits, à l'instar de ce que le RGPD a été pour la protection des données.

Les obligations incluent la sécurité par conception et par défaut, la gestion des vulnérabilités tout au long du cycle de vie, la notification des vulnérabilités activement exploitées, et la génération de SBOM (Software Bills of Materials). Le [signalement des vulnérabilités activement exploitées et des incidents graves](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) est obligatoire depuis le 11 septembre 2026 (alerte sous 24 h, notification sous 72 h) ; le reste s'applique au 11 décembre 2027. Pour les fabricants, cela implique une transformation des processus de développement et de maintenance.

**Fabricant sans le savoir.** Une entreprise de portails automatiques vend un boîtier relié à une application. Elle se pense mécanicienne. Pour le CRA, elle met sur le marché un produit comportant des éléments numériques. Depuis le 11 septembre 2026, elle doit signaler une faille activement exploitée sous 24 heures,[^cra] ce qui suppose que quelqu'un puisse la prévenir. La première mesure ne demande aucun budget : une adresse de contact publique, lue tous les jours ouvrés.

## 21.3 — DORA : résilience du secteur financier

Le règlement DORA (Digital Operational Resilience Act) impose au secteur financier des exigences spécifiques de résilience opérationnelle numérique : gestion des risques ICT, notification d'incidents, tests de résilience (y compris des tests de pénétration fondés sur des scénarios de menace — Threat-Led Penetration Testing), gestion des risques liés aux prestataires ICT tiers, et partage d'informations sur les cybermenaces.

## 21.4 — Articulation réglementaire

L'écosystème réglementaire européen est dense : NIS2 (obligations sectorielles), CRA (produits), DORA (finance), EU Cybersecurity Act (certification), RGPD (données personnelles), Cyber Solidarity Act (coordination de crise via EU-CyCLONe). L'articulation entre ces textes est un enjeu opérationnel : un incident de ransomware impliquant une fuite de données personnelles dans une entité essentielle du secteur financier active simultanément NIS2 (notification d'incident), DORA (gestion ICT), et RGPD (violation de données). Les délais, formats et destinataires de notification diffèrent, créant une charge de conformité significative.

Microsoft note le risque de la **fragmentation réglementaire** : « des cadres réglementaires fragmentés peuvent ralentir la réponse à incident et finalement affaiblir les défenses ».

**Un seul incident, trois horloges.** Une banque découvre à 9 heures qu'un rançongiciel a chiffré un serveur contenant des dossiers de clients. L'autorité financière attend une première notification rapide au titre de DORA. La CNIL doit être informée sous 72 heures si la violation présente un risque pour les personnes. Le contrat d'assurance impose souvent son propre délai. Préparez une feuille unique, avec les destinataires, les heures limites et les informations demandées par chacun. La première version tient sur une page, et elle s'écrit un jour calme.

**Ce qui se prépare.** La Commission a proposé en janvier 2026 une révision du règlement sur la cybersécurité, qui renforcerait l'ENISA et traiterait des fournisseurs jugés à risque.[^csa2] Le texte est en discussion. Ne modifiez pas vos contrats sur la foi d'une proposition ; gardez simplement la liste de vos fournisseurs critiques à jour, elle servira dans tous les cas.

## 21.5 — 🔴 Fil rouge : audit NIS2

> **📌 FIL ROUGE — Épisode 21**
>
> En octobre 2025, l'audit NIS2 d'EuroDefense approche. Sophie doit démontrer que le CTL du groupe alimente effectivement la gestion des risques. Elle produit un document de traçabilité montrant comment les menaces identifiées dans le CTL sont mappées sur les mesures de sécurité de l'article 21 NIS2 : chaque menace est associée à une mesure de mitigation, un niveau de maturité actuel, et un plan d'action avec échéance. Le CRA impose un audit supplémentaire sur la branche spatial (composants avec éléments numériques destinés à des satellites). DORA ne s'applique pas directement à EuroDefense (secteur industriel, pas financier) mais plusieurs de ses clients bancaires exigent une conformité de facto via leurs clauses contractuelles.

[^nis2]: Union européenne, [directive (UE) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), articles 23 et 34.
[^edpb]: ANSSI, [MesServicesCyber, page NIS 2](https://messervices.cyber.gouv.fr/nis2).
[^cra]: Commission européenne, [obligations de signalement du CRA](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting).
[^csa2]: Parlement européen, [Cybersecurity Act 2](https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1884092), proposition du 20 janvier 2026.

---
