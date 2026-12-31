---
title: Chapitre 14 — Le texte des inconnus
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie IV — La chaîne d'intégration
  - index.md
---

## 14.1 L'injection dans une commande

Un workflow peut utiliser des informations fournies par l'extérieur : titre d'une proposition, nom d'une branche, message d'une modification. Si elles sont insérées directement dans une commande, elles deviennent du code.

```yaml
# Dangereux : le titre est collé dans la commande avant son exécution
- run: echo "Titre ${{ github.event.pull_request.title }}"

# Correct : le titre est une donnée, transmise par une variable
- env:
    TITRE: ${{ github.event.pull_request.title }}
  run: echo "Titre $TITRE"
```


La première forme remplace le texte **avant** que l'interpréteur le lise. Un titre qui contient des guillemets et une commande sera exécuté. La seconde passe par une variable, que l'interpréteur traite comme une donnée. C'est la même idée que les requêtes préparées contre l'injection SQL.

## 14.2 L'injection dans un agent

En février 2026, l'outil de programmation Cline utilisait un agent d'IA pour trier les signalements. Le titre de chaque ticket était inséré dans ses instructions, et l'agent pouvait lancer des commandes. Le chercheur Adnan Khan a montré qu'un titre bien rédigé suffisait pour lui faire exécuter du code, puis pour empoisonner le cache et atteindre le jeton de publication. Un tiers a ensuite publié une version non autorisée du paquet.[^cline]

L'enchaînement ressemble beaucoup à celui de mai. Seule l'entrée change : une phrase en langage naturel remplace un programme.

On en tire une règle simple. Un agent qui lit du texte venu de l'extérieur est traité comme s'il **était** cet extérieur. Il n'a donc ni secret, ni commande libre, ni écriture dans un cache partagé, ni droit de publier. Il propose, dans un format limité, et un humain ou une étape séparée décide. Le cours [IA et sécurité](../../../ia/ia-et-securite/index.md) développe ce raisonnement.

## 14.3 Les paquets imaginaires

Un modèle de langage qui écrit du code propose parfois une bibliothèque qui n'existe pas, avec un nom vraisemblable. Il arrive qu'il répète la même invention d'une conversation à l'autre. Un attaquant n'a plus qu'à publier un paquet à ce nom. On appelle cela le *slopsquatting*.

La parade ne dépend pas de l'IA : toute nouvelle dépendance passe par le miroir interne, avec un âge minimal et une approbation. Un paquet créé avant-hier et téléchargé quarante fois ne passe pas, quel que soit celui qui l'a suggéré.

[^cline]: Snyk, [*How "Clinejection" turned an AI bot into a supply chain attack*](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions), 2026.

---
