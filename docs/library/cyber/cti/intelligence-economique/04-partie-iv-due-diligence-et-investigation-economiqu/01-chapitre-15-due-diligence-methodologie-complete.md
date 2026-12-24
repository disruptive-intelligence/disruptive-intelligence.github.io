---
title: 'Chapitre 15 — Due diligence : méthodologie complète'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique.md
note: Intelligence économique
up:
- - Intelligence économique
  - ../index.md
- - Partie IV — Due diligence et investigation économique
  - index.md
---

La due diligence est l'enquête structurée sur un acteur économique avant de s'engager avec lui. L'audit financier vérifie des comptes ; la due diligence **IE** répond à trois autres questions : qui est-ce vraiment, d'où vient l'argent, que veut-il ?

## 15.1 Doser l'effort

| Niveau | Quand | Contenu | Durée |
|---|---|---|---|
| **1. Filtrage** | Tout nouveau tiers | Existence légale, sanctions, presse | Une heure |
| **2. Standard** | Fournisseur critique, agent commercial, pays à risque | Structure, dirigeants, contentieux, comptes | 2 à 5 jours |
| **3. Approfondi** | Investisseur, coentreprise, acquisition | Bénéficiaires, financement, réseau, terrain | 3 à 8 semaines |

Ce n'est pas qu'une bonne pratique. Une société d'au moins **500 salariés** avec plus de **100 M€ de chiffre d'affaires** doit évaluer ses clients, fournisseurs de premier rang et intermédiaires : article 17 de la loi Sapin II.[^ie-sapin] NovaTech (850 salariés, 180 M€) est concernée.

## 15.2 Les cinq volets

1. **Identité et structure** : registre, bénéficiaires effectifs, écrans, liens avec un État.
2. **Historique et réputation** : contentieux, presse **dans la langue du pays**, références vérifiées en direct.
3. **Solidité financière** : comptes publiés, ratios, tendance. Un fonds sans investisseur identifiable est un cas à part : l'absence de réponse est la réponse.
4. **Réseau** : dirigeants, mandats, affiliations politiques ou militaires.
5. **Intentions** : ses investissements passés. Qu'est devenue l'entreprise achetée trois ans plus tôt ? Le site a-t-il fermé ? Les brevets ont-ils changé de titulaire ?

Le cinquième volet est le plus négligé et le plus instructif.

## 15.3 Les sources

- **Registres** : Infogreffe, Companies House, EDGAR, registres du pays (7.3).
- **Bases payantes** : Orbis, Diane, Dun & Bradstreet.
- **Presse** : Factiva, Nexis, presse locale.
- **Sanctions et exclusions** : OFAC, listes de l'UE, registre français des gels d'avoirs, liste noire de la Banque mondiale.
- **Justice** : décisions publiées, PACER aux États-Unis.
- **Terrain** : visiter les locaux, rencontrer les équipes. Un fonds sans bureau est un signal d'alerte.
- **Le tiers lui-même** : un questionnaire signé. Une réponse fausse devient un motif de rupture.

## 15.4 Les signaux d'alerte

- Bénéficiaire effectif « confidentiel », ou réponse retardée trois fois.
- Société récente, capital faible, promesse élevée.
- Valorisation très au-dessus du marché : que paie-t-on en réalité ?
- Urgence imposée, exclusivité demandée avant toute information.
- Intérêt pour les procédés plutôt que pour les comptes.
- Adresses électroniques qui ne correspondent pas au nom du cabinet : l'indice qui a sauvé la start-up citée par la DGSI (7.2).
- Dirigeant introuvable avant une certaine date. Avec les visages et parcours générés par IA, une présence en ligne ne prouve plus une existence : **appeler le registre, l'école, l'ancien employeur**.

## 15.5 Le rapport

- Une page de conclusion : **oui**, **oui sous conditions**, ou **non**.
- Une note par volet (vert, orange, rouge), avec son niveau de confiance.
- Ce qu'on n'a **pas** pu vérifier, écrit noir sur blanc.
- Les conditions : garanties, clause de sortie, réexamen annuel. Une due diligence est une photo ; un changement de contrôle la périme.

> **📋 SENTINELLE — Épisode 10**
>
> Le rapport sur Meridian Capital Partners :
>
> | Volet | Note | Constat | Confiance |
> |---|---|---|---|
> | Identité | 🔴 Rouge | Holding à Hong Kong, lien AVIC non déclaré | Élevée |
> | Réputation | 🟠 Orange | Aucune presse, aucune référence | Modérée |
> | Finances | 🟠 Orange | 10 M SGD de capital, ticket demandé de 25 M€ | Élevée |
> | Réseau | 🔴 Rouge | L'intermédiaire a déjà servi deux fonds liés à AVIC | Modérée |
> | Intentions | 🔴 Rouge | Demande d'un siège au comité technique, pas au comité d'audit | Élevée |
>
> **Conclusion : non.** Ni l'origine asiatique ni l'inconnu du fonds ne suffisaient. Ce qui décide, c'est le **lien caché** et l'intérêt pour la technique plutôt que pour les comptes.

[^ie-sapin]: LexisNexis, [L'article 17 de la loi Sapin II](https://www.lexisnexis.com/fr-fr/glossaire/article-17-loi-sapin-2) ; CMS Francis Lefebvre, [La loi Sapin II à l'épreuve de l'international](https://cms.law/fr/fra/a-la-une/la-loi-sapin-ii-a-l-epreuve-de-l-international).

---
