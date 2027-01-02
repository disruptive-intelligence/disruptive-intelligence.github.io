---
title: Chapitre 80 — Entités critiques
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

la résilience au-delà de l'informatique

## 80.1 Pourquoi un texte de plus

NIS 2 protège les réseaux et les systèmes d'information. Un hôpital peut pourtant s'arrêter à cause d'une crue, une centrale à cause d'un sabotage, un opérateur de télécommunications à cause d'un câble sectionné. La directive **REC** (résilience des entités critiques, (UE) 2022/2557) traite ces situations. Elle demande à des opérateurs désignés de tenir face à **tous les risques** : naturels, techniques, humains, terroristes.

La France disposait déjà d'un système proche, celui des opérateurs d'importance vitale. Le titre I de la loi Résilience du 23 décembre 2026 le rénove pour y intégrer la directive[^c42-loi]. Il entrera en vigueur à une date fixée par décret, au plus tard un an après la promulgation. Les opérateurs déjà désignés sont repris dans le nouveau régime.

## 80.2 Le vocabulaire

| Terme | Ce qu'il désigne |
|---|---|
| **Activité d'importance vitale** | Activité indispensable au fonctionnement de l'économie ou de la société, à la défense ou à la sécurité de la Nation |
| **Opérateur d'importance vitale (OIV)** | Entité publique ou privée que l'État désigne parce qu'elle exerce une telle activité |
| **Infrastructure critique** | Bien, installation, équipement, réseau ou système nécessaire à cette activité |
| **Point d'importance vitale** | Les infrastructures critiques les plus sensibles, que l'autorité désigne une par une |
| **Système d'information d'importance vitale (SIIV)** | Système dont l'atteinte compromettrait l'activité |

La différence avec NIS 2 tient au mode d'entrée. Une entité regarde elle-même si NIS 2 s'applique à elle. Un OIV reçoit une décision de l'État, et la liste n'est pas publique.

## 80.3 Ce que l'opérateur doit faire

Le calendrier part de la désignation.

```mermaid
flowchart TB
    D["Désignation<br/>par l'État"] --> A["Sous 9 mois<br/>analyse de tous les risques<br/>et des dépendances"]
    A --> P["Sous 10 mois<br/>plan de résilience opérateur<br/>approuvé par l'autorité"]
    P --> S["Plan particulier<br/>pour chaque point<br/>d'importance vitale"]
    S --> R["Réévaluation<br/>au moins tous les 4 ans"]
```


L'**analyse de dépendances** est la partie la plus instructive pour un RSSI. L'opérateur recense les tiers sans lesquels il ne fonctionne plus, y compris à l'étranger : énergie, télécommunications, pièces détachées, mais aussi fournisseurs de logiciels et de matériels. Elle rejoint le registre des fournisseurs du chapitre 98, avec une question supplémentaire : combien de temps tient-on sans eux ?

D'autres obligations complètent le plan :

- **Les personnes.** L'opérateur peut demander à l'autorité administrative un avis, rendu après enquête, avant d'autoriser l'accès à un lieu ou à un système sensible. La personne est informée de l'enquête. Un opérateur privé doit refuser l'accès si l'avis est défavorable.
- **Les incidents.** Tout incident susceptible de compromettre la continuité de l'activité vitale est notifié au plus tard 24 heures après en avoir pris connaissance.
- **Les stocks.** L'État peut imposer des réserves minimales à certains opérateurs, dans des limites fixées par la loi.
- **Les systèmes d'information.** L'OIV suit les règles du titre II de la loi, avec des exigences propres aux SIIV. Il n'a donc pas deux politiques de cybersécurité à tenir.

Les manquements exposent à une mise en demeure, à une astreinte de 5 000 € par jour au plus, et à une amende pouvant atteindre 10 M€ ou 2 % du chiffre d'affaires, prononcée par une commission des sanctions.

## 80.4 Ce que les autres peuvent en retenir

Très peu d'entreprises seront désignées. Beaucoup travaillent en revanche pour un OIV et recevront ses exigences par contrat : vérification du personnel, continuité, signalement rapide, transparence sur leurs propres fournisseurs.

La méthode mérite aussi d'être empruntée. Une analyse de continuité limitée à l'informatique rate une partie des causes. Le 28 avril 2025, une panne d'électricité générale a privé de courant l'Espagne et le Portugal continentaux. Certaines régions ont attendu le rétablissement jusqu'à seize heures[^c42-iberie]. Les sauvegardes et le PRA d'une entreprise n'y pouvaient rien. L'autonomie des groupes électrogènes, le carburant, les moyens de communication et l'ordre de redémarrage décidaient de tout. Une fois par an, on ajoute donc au plan de continuité un scénario sans rapport avec une attaque : plus d'électricité pendant deux jours, un bâtiment inaccessible, la moitié du personnel absente.

![Rue de Madrid pendant la panne d'électricité du 28 avril 2025](../../../../assets/grc-tome-iv-maitriser-les-reglementations-42-panne-madrid.webp)

*Madrid, le 28 avril 2025, pendant la panne générale d'électricité. Crédit : Javier Perez Montes, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Power_outages_in_Madrid_-_2025-04-28_02.jpg), CC BY-SA 4.0.*

[^c42-loi]: Sénat, [texte définitif de la loi relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité](https://www.senat.fr/leg/tas26-045.html), titre I, articles L. 1332-1 et suivants du code de la défense.
[^c42-iberie]: ENTSO-E, [28 April 2025 Iberian blackout](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/), rapport final de mars 2026 ; heise online, [présentation du rapport final](https://heise.de/-11224775).
