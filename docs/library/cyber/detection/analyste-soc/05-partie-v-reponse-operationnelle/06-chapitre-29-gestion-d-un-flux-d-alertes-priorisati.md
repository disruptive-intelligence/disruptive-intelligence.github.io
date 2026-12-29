---
title: 'Chapitre 29 — Gestion d''un flux d''alertes : priorisation et endurance'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie V — Réponse opérationnelle
  - index.md
---

Le quotidien de l'analyste SOC n'est pas une investigation unique — c'est un flux continu d'alertes de sévérités et de contextes variés. La gestion de ce flux est une compétence en soi.

## 29.1 Choisir la prochaine alerte

L'ordre d'arrivée est le pire des ordres. Il conduit à passer vingt minutes sur une alerte sans importance pendant qu'une autre, trois lignes plus bas, annonce un chiffrement. Avant d'ouvrir quoi que ce soit, on parcourt donc la file entière et l'on se pose quatre questions, dans cet ordre :

1. **la gravité possible** : que se passe-t-il si c'est vrai ?
2. **l'actif et la personne** : contrôleur, sauvegarde, administrateur, direction ;
3. **le regroupement** : trois alertes sur la même machine valent mieux qu'une critique isolée ;
4. **l'âge** : une alerte ancienne peut cacher un attaquant installé.

La troisième est la plus rentable. Une machine qui apparaît trois fois dans la file, même pour des motifs mineurs, raconte probablement une histoire. La quatrième rappelle ce qui s'est passé dans le fil rouge : l'alerte de samedi attendait encore, lundi matin, dans la liste.

Des délais de prise en charge fixent ensuite les attentes de chacun. En voici un exemple courant :

| Sévérité | Prise en charge visée (exemple) |
|---|---|
| Critique | 15 minutes |
| Haute | 1 heure |
| Moyenne | 4 heures |
| Basse | Dans la journée |

Ces délais se fixent avec l'organisation, selon ses effectifs réels. Un objectif de 15 minutes, jour et nuit, demande quelqu'un devant l'écran jour et nuit ; l'écrire sans s'en donner les moyens ne fait que garantir l'échec. La file d'attente elle-même est à surveiller : si elle grandit de jour en jour, l'équipe est en surcharge, et il vaut mieux le dire tôt.

## 29.2 La fatigue d'alerte

La **fatigue d'alerte** est le piège le plus insidieux. Un SOC qui génère 500 alertes par jour, dont 400 fausses, crée les conditions de l'échec : les analystes finissent par ne plus vraiment regarder, et le vrai positif noyé dans la masse passe inaperçu. C'est un problème d'**organisation**, pas de volonté. Demander à l'équipe d'être « plus vigilante » n'a jamais rien réglé.

Plusieurs leviers fonctionnent, surtout combinés :

- Corriger chaque semaine les **cinq règles les plus bruyantes**.
- Automatiser l'enrichissement, pas le verdict.
- Regrouper les alertes par machine et par compte.
- Alterner tri, règles, chasse et documentation.
- Dire quand la file n'est plus tenable, avec des chiffres.

Automatiser l'enrichissement libère du temps sans prendre de risque. Automatiser le verdict est une autre affaire, traitée au chapitre 33. Quant au dernier point, il compte parce que la surcharge ne se voit pas de l'extérieur : tant que les alertes sont closes, tout semble aller bien.

## 29.3 Tenir dans la durée

Le SOC est un environnement à haute pression : décisions sous contrainte de temps, alertes en continu, travail en horaires décalés. On ne tient pas des années à ce rythme par la seule force du caractère. Une **vraie pause**, loin de l'écran, n'est pas du temps perdu ; c'est ce qui permet de lire correctement la trentième alerte.

La **relecture à deux** des cas difficiles aide autant le moral que la qualité, parce qu'une décision partagée pèse moins lourd. Le **passage de consignes écrit** (chapitre 50) permet de rentrer chez soi sans continuer à y penser. Et après un incident dur, il faut un temps pour en parler, y compris de ce qui s'est mal passé.

Il faut enfin reconnaître le travail bien fait. Un incident évité ne se voit pas, et personne ne félicite spontanément l'équipe pour la catastrophe qui n'a pas eu lieu. Selon l'enquête SANS 2026, **l'intérêt du travail** retient plus les équipes que le salaire[^s29-sans] : varier les tâches, former et confier de vrais sujets n'est donc pas un luxe.

## 29.4 Régler une règle bruyante, en pratique

Se plaindre du bruit ne le réduit pas ; une heure par semaine consacrée à la règle la plus bavarde, si. La méthode tient en six étapes :

1. **Mesurer** : combien d'alertes en 30 jours, quelle part de vrais positifs ?
2. **Regrouper** les faux positifs par programme, compte et machine :

```text
index=alertes regle="PowerShell encodé" earliest=-30d
| stats count dc(host) as postes by ParentImage User verdict
| sort - count
```


3. **Traiter la première ligne** : souvent, une seule cause produit la majorité du bruit.
4. **Écrire l'exception étroite** (Ch.7), avec une date de fin.
5. **Rejouer** la règle modifiée sur les 30 jours : les vrais positifs passés sortent-ils **encore** ?
6. **Noter** qui a décidé, et pourquoi.

Prenons le cas du PowerShell encodé. Le regroupement montre souvent que l'essentiel des alertes provient d'un seul outil de déploiement, sous un seul compte de service. Une exception limitée à ce couple rend la règle utilisable, sans rendre invisible le PowerShell encodé lancé par un document Word.

L'étape 5 est la seule qui protège contre une exception trop large. On oublie facilement de la faire, parce que la règle est redevenue silencieuse et que tout le monde est satisfait. Une règle peut être silencieuse pour une très mauvaise raison.

[^s29-sans]: SANS, [2026 SOC Survey Insights](https://www.sans.org/white-papers/2026-sans-soc-survey-insights-decade-evolution-cyber-defense).

---
