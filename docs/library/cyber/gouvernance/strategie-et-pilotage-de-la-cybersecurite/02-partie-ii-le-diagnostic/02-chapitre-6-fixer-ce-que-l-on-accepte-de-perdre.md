---
title: Chapitre 6 — Fixer ce que l'on accepte de perdre
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie II — Le diagnostic
  - index.md
---

## 6.1 L'appétit au risque, en clair

L'**appétit au risque** est le niveau de risque qu'une organisation accepte de prendre pour atteindre ses objectifs. Le code de gouvernance cyber publié par le gouvernement britannique en avril 2025 en fait une action attendue de tout conseil d'administration : le définir, le communiquer clairement, et s'assurer qu'un plan permet de s'y tenir[^c6-code].

Dans la pratique, beaucoup d'organisations écrivent : « notre appétit au risque cyber est faible ». La phrase n'aide personne à décider. Faut-il refuser un fournisseur ? Arrêter une machine ? Dépenser 100 K€ de plus ?

## 6.2 Le traduire en limites utilisables

Un énoncé utile contient un nombre, une durée ou une interdiction. Voici celui qu'Ardelane a adopté après trois réunions.

| Domaine | Limite acceptée | Ce que cela déclenche |
|---|---|---|
| Arrêt de la production | 3 jours sur un site, 1 jour sur tous les sites | Au-delà, l'investissement dans la reprise passe avant tout autre |
| Pièces détachées | 2 jours d'indisponibilité | Restauration testée deux fois par an |
| Perte financière sur un événement | 2 M€ | Au-delà, on réduit ou on transfère à l'assurance |
| Données des salariés et des clients | Aucune fuite évitable par une mesure courante | Authentification forte sur tout accès extérieur, sans exception |
| Sécurité des personnes | Aucun compromis | Un système qui peut blesser ne dépend jamais du réseau de bureau |
| Perte de données de travail | 24 heures | Sauvegarde quotidienne, copie isolée |

Ces limites ont fait apparaître un désaccord. Le directeur de production pensait que trois jours d'arrêt étaient impossibles, la directrice informatique savait que la reprise en demandait douze. Ils travaillaient dans le même bâtiment depuis huit ans. La réunion a plus servi que le document.

## 6.3 Tolérance et capacité

Deux mots voisins complètent le premier. La **tolérance** est l'écart que l'on admet autour de la limite, pendant un temps donné : quatre jours d'arrêt pendant la période de travaux, par exemple. La **capacité** est ce que l'organisation peut encaisser avant de disparaître. Elle ne se choisit pas. On la calcule avec la finance, à partir de la trésorerie et des lignes de crédit.

Ardelane pourrait financer environ 9 M€ de pertes et de dépenses imprévues avant de manquer d'argent. Un arrêt complet de trente jours coûterait 9 M€, plus la reconstruction. La limite de trois jours se comprend alors autrement : au bout de l'échelle se trouve la fin de l'entreprise.

## 6.4 Le risque qui s'accumule par petits morceaux

Une limite s'applique à un événement. Il faut aussi regarder la somme. Après l'attaque de 2023, la British Library a reconnu que son processus faisait bien remonter les risques hors limite, mais qu'il évaluait mal la quantité de petits risques portés ensemble. Elle recommande désormais de signaler aux dirigeants tous les risques informatiques acceptés au niveau opérationnel[^c6-bl].

On tient donc une liste unique des dérogations et l'on présente leur nombre, leur âge et leur concentration. Vingt dérogations mineures sur un même serveur font un risque majeur que personne n'a accepté.

[^c6-code]: Gouvernement britannique, [Cyber Governance Code of Practice](https://www.gov.uk/government/publications/cyber-governance-code-of-practice/cyber-governance-code-of-practice), avril 2025, action A3.
[^c6-bl]: British Library, [Learning lessons from the cyber-attack](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf), mars 2024, leçon 7.

---
