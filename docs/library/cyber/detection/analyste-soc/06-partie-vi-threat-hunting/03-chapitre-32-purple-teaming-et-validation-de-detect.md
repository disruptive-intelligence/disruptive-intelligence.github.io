---
title: Chapitre 32 — Purple teaming et validation de détection
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VI — Threat hunting
  - index.md
---

Le purple team est la collaboration structurée entre l'offensive (red team) et la défensive (SOC) pour valider l'efficacité des détections. Le processus : le red team exécute une technique ATT&CK spécifique (par exemple T1059.001 PowerShell -EncodedCommand) → le SOC vérifie si l'alerte s'est déclenchée → si oui : la détection fonctionne, documenter → si non : gap identifié, la règle est créée ou corrigée → le test est rejoué pour valider.

**Atomic Red Team** (Red Canary, open source) est une bibliothèque de petits tests classés par technique ATT&CK : chacun reproduit un geste précis d'attaquant, et laisse les mêmes traces. L'analyste SOC peut exécuter un test Atomic RT et vérifier dans son SIEM si l'alerte se déclenche — sans avoir besoin d'un red teamer.

« Simple » ne veut pas dire « sans danger ». L'avertissement du projet lui-même est clair : il faut comprendre chaque test avant de le lancer, avoir l'autorisation, et utiliser une machine dédiée, car un test peut laisser le système dans un état non voulu[^s32-art]. Une séance se déroule ainsi :

1. Choisir une technique, par exemple `T1053.005`, tâche planifiée.
2. Annoncer le test : date, machine, durée.
3. L'exécuter sur une **machine de test**.
4. Chercher dans l'ordre : le journal existe-t-il ? est-il arrivé ? la règle s'est-elle déclenchée ? l'analyste a-t-il compris l'alerte ?
5. Corriger **le premier maillon qui casse**.
6. Rejouer.

La quatrième étape est la plus instructive, parce qu'elle ne s'arrête pas à « l'alerte s'est-elle déclenchée ? ». Une détection est une chaîne, et chaque maillon peut casser à sa façon :

| Résultat | Sens | Suite |
|---|---|---|
| Journal absent | On est aveugle | Activer la source |
| Journal présent, pas de règle | On pourrait voir | Écrire la règle |
| Règle présente, pas d'alerte | Logique ou champ faux | Corriger |
| Alerte incompréhensible | L'analyste perdra du temps | Réécrire le titre et la fiche |
| Alerte claire | Détecté | Noter la date, rejouer dans six mois |

Le cycle purple team comme processus d'amélioration continue : 2 techniques testées par semaine, documentées, avec le résultat (détecté / non détecté / partiellement détecté), les actions correctives (règle créée, règle modifiée, log source ajouté), et la re-validation. Deux techniques par semaine font une centaine de tests en un an, et la couverture affichée devient enfin une couverture **vérifiée**.

[^s32-art]: Red Canary, [Invoke-AtomicRedTeam](https://github.com/redcanaryco/invoke-atomicredteam).

---
