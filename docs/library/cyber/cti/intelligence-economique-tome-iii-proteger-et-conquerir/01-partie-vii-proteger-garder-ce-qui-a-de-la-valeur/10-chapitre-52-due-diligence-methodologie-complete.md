---
title: 'Chapitre 52 — Due diligence : méthodologie complète'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome III, Protéger et conquérir.md
note: Intelligence économique — Tome III, Protéger et conquérir
up:
- - Intelligence économique — Tome III, Protéger et conquérir
  - ../index.md
- - 'Partie VII — Protéger : garder ce qui a de la valeur'
  - index.md
---

La due diligence IE est l'investigation structurée d'un acteur économique avant de s'engager avec lui, pour évaluer sa fiabilité, ses intentions et ses risques. Elle ne remplace pas l'audit financier, elle le complète. L'audit vérifie des comptes ; la due diligence **IE** répond à trois autres questions : qui est-ce vraiment, d'où vient l'argent, que veut-il ?

## 52.1 Doser l'effort

On n'enquête pas trois semaines sur un fournisseur de papier. L'effort se dose selon l'enjeu, et trois niveaux suffisent à la plupart des entreprises :

| Niveau | Quand | Contenu | Durée |
|---|---|---|---|
| **1. Filtrage** | Tout nouveau tiers | Existence légale, sanctions, presse | Une heure |
| **2. Standard** | Fournisseur critique, agent commercial, pays à risque | Structure, dirigeants, contentieux, comptes | 2 à 5 jours |
| **3. Approfondi** | Investisseur, coentreprise, acquisition | Bénéficiaires, financement, réseau, terrain | 3 à 8 semaines |

Le premier niveau est le plus important, parce qu'il s'applique à tout le monde. Une heure de vérification suffit à écarter une société qui n'existe pas, ou qui figure sur une liste de sanctions. Le passage au niveau supérieur doit être déclenché par un critère écrit (montant, pays, accès à nos données), et non par l'intuition de l'acheteur.

Ce n'est pas seulement une bonne pratique, c'est parfois une obligation. Une société d'au moins **500 salariés** avec plus de **100 M€ de chiffre d'affaires** doit évaluer ses clients, fournisseurs de premier rang et intermédiaires : article 17 de la loi Sapin II.[^ie-sapin] NovaTech (850 salariés, 180 M€) est concernée.

## 52.2 Les cinq volets

Une due diligence complète explore cinq volets.

Le premier est l'**identité et la structure** : existence au registre, bénéficiaires effectifs, sociétés écrans, liens avec un État. C'est le socle, et la méthode est celle du chapitre 28.

Le deuxième est l'**historique et la réputation**. On regarde les contentieux, la presse **dans la langue du pays** et les références, vérifiées en direct. Une recherche menée seulement en anglais ou en français passe à côté de l'essentiel : c'est la presse régionale qui raconte la faillite précédente.

Le troisième est la **solidité financière** : comptes publiés, ratios, tendance sur plusieurs années. Un fonds sans investisseur identifiable est un cas à part. Quand la question reste sans réponse, l'absence de réponse est la réponse.

Le quatrième est le **réseau** : dirigeants, mandats, affiliations politiques ou militaires, intérêts croisés.

Le cinquième, les **intentions**, est le plus négligé et le plus instructif. On les lit dans les investissements passés. Qu'est devenue l'entreprise achetée trois ans plus tôt ? Le site a-t-il fermé ? Les brevets ont-ils changé de titulaire ? Un investisseur annonce rarement ses intentions, mais il les a souvent déjà mises en œuvre ailleurs.

## 52.3 Les sources

Les sources se superposent, de la plus formelle à la plus concrète.

Les **registres légaux** (Infogreffe, Companies House, EDGAR, registres du pays) donnent la base, décrite au point 28.3. Les **bases payantes** (Orbis, Diane, Dun & Bradstreet) font gagner du temps sur les groupes complexes. La **presse** se consulte par Factiva et Nexis, sans oublier la presse locale. Les **décisions de justice** publiées, et PACER aux États-Unis, révèlent les litiges que l'intéressé ne mentionne pas.

Les **listes de sanctions et d'exclusion** se vérifient toujours : OFAC, listes de l'UE, registre français des gels d'avoirs, liste noire de la Banque mondiale.

Le **terrain** complète ce que les bases ne montrent pas. On visite les locaux, on rencontre les équipes, on vérifie l'existence physique. Un fonds d'investissement sans bureau est un signal d'alerte, et une adresse partagée avec deux cents sociétés en est un autre.

Reste **le tiers lui-même**, à qui l'on adresse un questionnaire signé. La démarche paraît naïve, elle ne l'est pas : une réponse fausse devient un motif de rupture.

## 52.4 Les signaux d'alerte

Aucun de ces signaux n'est une preuve. Deux ou trois réunis justifient de passer au niveau supérieur :

- Bénéficiaire effectif « confidentiel », ou réponse retardée trois fois.
- Société récente, capital faible, promesse élevée.
- Valorisation très au-dessus du marché : que paie-t-on en réalité ?
- Urgence imposée, exclusivité demandée avant toute information.
- Intérêt pour les procédés plutôt que pour les comptes.
- Adresses électroniques qui ne correspondent pas au nom du cabinet : l'indice qui a sauvé la start-up citée par la DGSI (28.2).
- Dirigeant introuvable avant une certaine date. Avec les visages et parcours générés par IA, une présence en ligne ne prouve plus une existence : **appeler le registre, l'école, l'ancien employeur**.

## 52.5 Le rapport

Le rapport s'ouvre sur une page de conclusion, qui dit **oui**, **oui sous conditions** ou **non**. Le corps du document donne une note par volet (vert, orange, rouge), avec son niveau de confiance.

Il doit aussi écrire noir sur blanc ce qu'on n'a **pas** pu vérifier. C'est la partie que les rapports omettent le plus volontiers, alors qu'elle dit au dirigeant où il prend un risque. Un « rien trouvé » n'a pas le même sens selon que l'on a cherché partout ou qu'une porte est restée fermée.

Il fixe enfin les conditions : garanties, clause de sortie, réexamen annuel. Une due diligence est une photo, et un changement de contrôle la périme.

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
