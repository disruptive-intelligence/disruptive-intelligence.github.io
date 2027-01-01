---
title: Chapitre 29 — Ce qu'une mesure peut dire
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VII — Mesurer sans se tromper
  - index.md
---

## 29.1 Mesure, indicateur, objectif

Une **mesure** est un fait chiffré : 212 postes n'ont pas reçu le correctif de novembre. Un **indicateur** rapporte une mesure à une question : sommes-nous capables de corriger vite ? Un **objectif** fixe ce que l'on veut obtenir : 95 % des postes corrigés en quatorze jours.

On part toujours de la question. Un tableau de bord construit à partir de ce que les outils savent compter produit des dizaines de graphiques exacts auxquels aucune décision ne correspond. Le test est simple : si ce chiffre doublait demain, que ferions-nous de différent ? Sans réponse, on le retire.

## 29.2 Quatre familles

Le guide du NIST sur la mesure de la sécurité, révisé en décembre 2024, distingue quatre types de mesures[^c29-nist]. Les voici avec un même exemple, la sauvegarde.

| Type | Question | Exemple |
|---|---|---|
| **Mise en œuvre** | La mesure est-elle en place ? | 96 % des serveurs sont sauvegardés |
| **Efficacité** | Fait-elle ce qu'elle doit ? | 19 restaurations réussies sur 20 essais |
| **Rapidité** (*efficiency*) | En combien de temps ? | Gestion commerciale restaurée en 9 heures |
| **Impact** | Qu'est-ce que cela change pour l'organisation ? | Arrêt estimé d'un site : 3 jours au lieu de 12 |

La plupart des organisations s'arrêtent à la première ligne, parce qu'elle est facile à remplir. On peut pourtant avoir 100 % de serveurs sauvegardés et aucune restauration possible. Un tableau de bord de direction contient surtout des mesures des trois dernières familles.

## 29.3 Ce que l'on ne peut pas mesurer

La sécurité comporte un trou que nul indicateur ne comble : on ne voit pas ce que l'on ne détecte pas. « Zéro incident grave cette année » peut vouloir dire que tout va bien, ou que personne n'a rien vu. On associe donc toujours un nombre d'incidents à une mesure de la capacité à voir : part des systèmes surveillés, et part des attaques simulées effectivement détectées.

Le rapport M-Trends 2026 de Mandiant donne un ordre de grandeur. Dans les enquêtes menées en 2025, les intrus étaient restés 14 jours en valeur médiane avant d'être découverts, et l'organisation s'en était aperçue elle-même dans 52 % des cas[^c29-mt]. Près d'une fois sur deux, c'est quelqu'un d'autre qui l'a prévenue.

## 29.4 Partir d'un point connu

Un progrès se mesure entre deux dates, avec la même règle. Cela suppose d'avoir mesuré **avant** de commencer. Beaucoup de programmes découvrent au bout d'un an qu'ils ne peuvent rien démontrer, faute de point de départ. Ardelane a donc passé trois semaines de la première année à relever six valeurs, même grossières, avant de lancer le moindre chantier.

Lorsque la façon de compter change en route, on recalcule l'ancienne valeur avec la nouvelle règle, ou l'on affiche une rupture sur le graphique. Le passage de 84 % à 91 % de machines surveillées n'a de sens que si les deux chiffres ont le même dénominateur.

## 29.5 Dire l'incertitude

Une valeur exacte peut être peu sûre. « 31 heures de reprise » vient d'un seul essai, mené un mardi, avec l'équipe au complet. Un deuxième essai donnera un autre chiffre. On l'écrit à côté : « un essai, conditions favorables ». Après trois essais, on présente la plus mauvaise des trois durées, car c'est sur elle que l'entreprise comptera un dimanche d'août.

Cette franchise a un effet inattendu : elle fait financer les essais suivants. Un chiffre présenté comme définitif n'appelle aucune suite. Un chiffre présenté comme provisoire donne envie d'en avoir un meilleur.

[^c29-nist]: NIST, [SP 800-55v1, Measurement Guide for Information Security](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf), décembre 2024, section 3.3.
[^c29-mt]: Google Cloud, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), mars 2026. L'échantillon se compose d'organisations qui ont fait appel à Mandiant.

---
