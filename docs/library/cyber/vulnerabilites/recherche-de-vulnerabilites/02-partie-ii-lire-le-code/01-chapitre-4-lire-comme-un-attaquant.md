---
title: Chapitre 4 — Lire comme un attaquant
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - ../index.md
- - Partie II — Lire le code
  - index.md
---

## 4.1 Deux sens de lecture

On peut partir de l'**entrée** : où arrivent les données, et que deviennent-elles ? On peut aussi partir des **endroits dangereux** : où copie-t-on de la mémoire, où lance-t-on une commande, où désérialise-t-on, et qui peut influencer ce qui y parvient ?

La première méthode donne une bonne compréhension, lentement. La seconde donne des résultats rapides et fait manquer ce que l'on ne savait pas chercher. On alterne.

## 4.2 Ce que l'on cherche du regard

| Langage | À regarder d'abord |
|---|---|
| C, C++ | `memcpy`, `strcpy`, `sprintf`, tailles calculées, `free`, conversions signées |
| Python | `pickle`, `eval`, `subprocess` avec `shell=True`, `yaml.load`, gabarits |
| Java | `readObject`, expressions évaluées, journaux qui interprètent leur contenu |
| PHP | `include` variable, `unserialize`, requêtes concaténées |
| JavaScript | `innerHTML`, `child_process`, fusion d'objets |
| Go, Rust | `unsafe`, appels vers du C, courses entre tâches |
| Tous | Chemins construits, adresses fournies par l'utilisateur, contrôles de droits absents |

## 4.3 L'absence se voit mal

Le plus difficile n'est pas de repérer une ligne fautive. C'est de remarquer une ligne **manquante**. On compare donc les fonctions semblables. Si neuf routes vérifient le propriétaire et que la dixième ne le fait pas, on tient quelque chose.

## 4.4 L'histoire est un guide

Le journal des modifications raconte les fautes passées. Une correction montre une erreur de raisonnement, et cette erreur a souvent été commise **ailleurs**, par la même personne ou par copie. Chercher les variantes d'un défaut connu est l'une des méthodes les plus rentables. Le chapitre 18 montre qu'elle se prête bien à l'automatisation.

---
