---
title: Chapitre 26 — Protéger la chaîne de fabrication
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie VI — Livrer en continu
  - index.md
---

## 26.1 Pourquoi elle est visée

Un pipeline réunit tout ce qu'un attaquant désire : du code venu de l'extérieur, des secrets, des droits de déploiement et très peu de regards. Le compromettre permet d'atteindre, d'un coup, la production d'une entreprise et parfois celle de tous ses clients.

Les attaques récentes suivent un même schéma. Un composant public très utilisé est détourné. Les pipelines du monde entier le téléchargent automatiquement. Le code malveillant s'exécute, lit les secrets présents et les envoie. En 2026, l'outil d'analyse Trivy en a fait l'expérience : des attaquants ont remplacé le contenu de la quasi-totalité des étiquettes de version de son action GitHub[^c26-trivy]. Ceux qui l'employaient pour *améliorer* leur sécurité ont exécuté le code de l'intrus.

## 26.2 Le problème des étiquettes

Pourquoi remplacer une étiquette suffit-il ? Parce qu'une version comme `v3` n'est qu'un nom, que le propriétaire peut faire pointer ailleurs. Un pipeline qui demande `v3` obtient ce que `v3` désigne *aujourd'hui*.

La parade consiste à désigner un composant par son **empreinte**, un identifiant calculé à partir de son contenu, que personne ne peut déplacer :

```yaml
# Fragile : le contenu peut changer sans prévenir
- uses: exemple/action@v3

# Préférable : contenu précis, version indiquée en commentaire
- uses: exemple/action@0123456789abcdef0123456789abcdef01234567 # v3.2.1
```


Cette protection a ses limites. Le composant ainsi figé peut lui-même en appeler d'autres, qui ne le sont pas. GitHub propose depuis octobre 2026 un fichier de verrouillage, qui enregistre aussi ces dépendances indirectes[^c26-lock]. Et figer impose de mettre à jour volontairement, sous peine de garder longtemps une version vulnérable.

## 26.3 Les mesures qui comptent

Par ordre d'efficacité, voici ce qu'une équipe devrait mettre en place :

1. Donner à chaque pipeline le *minimum* de droits, en lecture seule par défaut.
2. Remplacer les secrets durables par une identité temporaire.
3. Séparer les pipelines qui exécutent du code *non relu* de ceux qui détiennent des secrets.
4. Figer les composants externes par leur empreinte et en limiter le nombre.
5. Attendre quelques jours avant d'adopter une nouvelle version d'une bibliothèque, sauf correctif de sécurité urgent.
6. Employer des runners jetables, détruits après chaque exécution.
7. Restreindre les connexions sortantes des runners.
8. Exiger une approbation humaine avant la production.
9. Signer les artefacts et vérifier la signature *au moment du déploiement*.

Le troisième point est le moins connu. Une proposition de modification venue d'un inconnu déclenche souvent le pipeline. Si celui-ci dispose des secrets de production, l'inconnu les obtient en ajoutant une ligne à un test.

## 26.4 Savoir ce que l'on livre

Une nomenclature logicielle, ou **SBOM**, dresse la liste des composants contenus dans une application. Le jour où une faille touche une bibliothèque, elle répond en quelques minutes à la question « sommes-nous concernés ? ». Encore faut-il la conserver pour chaque version livrée, et savoir laquelle tourne où.

La **provenance** complète cette liste. Elle atteste qu'une image a bien été fabriquée par tel pipeline, à partir de tel commit. Le référentiel **SLSA** en définit plusieurs niveaux d'exigence.

Le cadre européen pousse dans ce sens. Depuis le 11 septembre 2026, le règlement sur la cyberrésilience oblige les fabricants de produits comportant des éléments numériques à signaler les vulnérabilités activement exploitées et les incidents graves. L'essentiel des autres obligations s'appliquera le 11 décembre 2027[^c26-cra].

**Scénario.** Un développeur de HELIOMED ajoute au pipeline un petit composant public qui « met en forme les rapports ». Trois mois plus tard, son auteur se fait voler son compte. Le pipeline télécharge la version piégée pendant la nuit. Elle cherche des secrets et n'en trouve aucun de durable : le seul jeton présent était en lecture seule et a expiré au bout de dix minutes. L'incident se réduit à une matinée de vérifications.

> **À retenir.** Un pipeline exécute du code que vous n'avez pas écrit, avec des droits que vous lui avez donnés. On réduit les deux.

[^c26-trivy]: Snyk, *Trivy GitHub Actions Supply Chain Compromise*, 2026. https://snyk.io/articles/trivy-github-actions-supply-chain-compromise
[^c26-lock]: GitHub Docs, *Locking action dependencies in a repository's workflows*. https://docs.github.com/en/actions/how-tos/secure-your-work/lock-workflow-dependencies
[^c26-cra]: Commission européenne, *Cyber Resilience Act: reporting obligations*. https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
