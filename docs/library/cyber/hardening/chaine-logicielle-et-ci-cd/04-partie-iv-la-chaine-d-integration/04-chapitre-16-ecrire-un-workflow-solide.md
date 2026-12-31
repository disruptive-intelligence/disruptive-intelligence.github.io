---
title: Chapitre 16 — Écrire un workflow solide
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie IV — La chaîne d'intégration
  - index.md
---

## 16.1 Séparer construire et publier

La mesure qui rapporte le plus est une séparation. Une première tâche installe les dépendances, construit et teste. Elle exécute beaucoup de code inconnu et ne possède **aucun droit**. Elle remet un fichier. Une seconde tâche prend ce fichier et le publie. Elle possède le droit de publier et n'installe **rien**.

```yaml
name: Publier
on:
  push:
    tags: ['v*']

permissions: {}

jobs:
  construire:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@1111111111111111111111111111111111111111 # v6
        with:
          persist-credentials: false
      - uses: actions/setup-node@2222222222222222222222222222222222222222 # v6
        with:
          node-version: '24'
      - run: npm ci
      - run: npm test
      - run: npm pack --pack-destination sortie
      - uses: actions/upload-artifact@3333333333333333333333333333333333333333 # v5
        with:
          name: paquet
          path: sortie/*.tgz

  publier:
    needs: construire
    runs-on: ubuntu-latest
    environment: production
    permissions:
      id-token: write
    steps:
      - uses: actions/download-artifact@4444444444444444444444444444444444444444 # v6
        with:
          name: paquet
      - uses: actions/setup-node@2222222222222222222222222222222222222222 # v6
        with:
          node-version: '24'
          registry-url: 'https://registry.npmjs.org'
      - run: npm stage publish ./*.tgz --ignore-scripts
```


On lit ce fichier ligne par ligne, car chaque détail répond à une attaque.

- **`permissions: {}`** retire tous les droits par défaut ; chaque tâche redemande le strict nécessaire.
- **`on: push: tags`** limite le déclenchement aux étiquettes de version, protégées par une règle du dépôt.
- **Les empreintes de quarante caractères** désignent un contenu précis ; l'étiquette en commentaire reste lisible.
- **`persist-credentials: false`** évite de laisser le jeton du dépôt sur le disque.
- **Pas de cache** dans une chaîne de publication : quelques minutes de plus, un chemin d'attaque de moins.
- **`environment: production`** impose l'approbation d'une personne et sert de condition à l'identité fédérée.
- **`id-token: write`** n'apparaît que dans la seconde tâche, qui ne lance aucun code du projet.
- **`npm stage publish`** dépose la version dans une zone d'attente ; un mainteneur l'approuve avec son second facteur.

Les empreintes de cet exemple sont fictives. On relève les vraies sur la page du module, ou l'on utilise l'outil du paragraphe suivant.

## 16.2 Figer les modules externes

Une étiquette comme `@v6` peut être déplacée. C'est ainsi que tj-actions et Trivy ont atteint leurs utilisateurs. On désigne donc un module par l'empreinte complète de son contenu.

Reste que ce module en appelle parfois d'autres, qu'il désigne, lui, par une étiquette. GitHub répond à ce problème par un **fichier de verrouillage des workflows**, disponible pour tous depuis le 28 octobre 2026. L'extension `gh actions-lock` enregistre l'empreinte de chaque module, y compris indirect, dans `.github/workflows/actions.lock`. La plateforme exécute ces versions même si les étiquettes bougent, et un administrateur peut rendre ce fichier obligatoire.[^lock]

Figer impose de mettre à jour. Dependabot et Renovate savent proposer les nouvelles empreintes. On garde le délai du chapitre 11 : un module figé hier sur une version piégée est figé sur une version piégée.

## 16.3 Contrôler les workflows eux-mêmes

Un workflow est du code et se vérifie comme du code. L'outil libre `zizmor` connaît plusieurs dizaines de fragilités de GitHub Actions.[^zizmor] `actionlint` contrôle la syntaxe. Pour comprendre ce qu'ils cherchent, en voici une version très réduite.

```python
"""flux.py : repérer les fragilités classiques d'un workflow GitHub Actions."""
import re
import sys
from pathlib import Path

EMPREINTE = re.compile(r"@[0-9a-f]{40}\b")
CHAMPS_LIBRES = re.compile(
    r"\$\{\{[^}]*(?:\.title|\.body|\.head_ref|head\.ref|head\.label|\.message|\.name|\.email)[^}]*\}\}")


def examiner(texte):
    lignes = texte.splitlines()
    sensible = re.search(r"\b(pull_request_target|workflow_run|issue_comment)\b", texte)
    if not re.search(r"^permissions:", texte, re.M):
        yield 1, "aucun bloc « permissions » au niveau du fichier"
    bloc_run = None
    for n, ligne in enumerate(lignes, 1):
        nu = ligne.strip()
        retrait = len(ligne) - len(ligne.lstrip())
        if bloc_run is not None and nu and retrait <= bloc_run:
            bloc_run = None
        if re.match(r"(- )?run:", nu):
            bloc_run = retrait
        if (m := re.match(r"(?:- )?uses:\s*(\S+)", nu)) and not m[1].startswith("./"):
            if not EMPREINTE.search(m[1]):
                yield n, f"action non figée : {m[1]}"
        if sensible and re.search(r"ref:.*(head|refs/pull)", nu):
            yield n, f"code extérieur récupéré sous « {sensible[1]} »"
        if bloc_run is not None and CHAMPS_LIBRES.search(ligne):
            yield n, "texte d'un inconnu injecté dans une commande"
        if "secrets: inherit" in nu:
            yield n, "tous les secrets transmis au flux appelé"


if __name__ == "__main__":
    for fichier in sys.argv[1:]:
        print(fichier)
        for n, alerte in examiner(Path(fichier).read_text(encoding="utf-8")):
            print(f"  ligne {n:<3} {alerte}")
```


Appliqué à un workflow qui réunit les erreurs des chapitres précédents :

```text
mauvais.yml
  ligne 1   aucun bloc « permissions » au niveau du fichier
  ligne 9   action non figée : actions/checkout@v6
  ligne 11  code extérieur récupéré sous « pull_request_target »
  ligne 12  action non figée : actions/cache@v5
  ligne 18  texte d'un inconnu injecté dans une commande
```


Ce programme lit le texte sans comprendre la structure du fichier. Il produira des oublis et de fausses alertes. En production, on utilise zizmor.

## 16.4 La machine

La machine d'intégration doit être **jetable** : créée pour une tâche, détruite ensuite. Les machines hébergées par la plateforme le sont. Celles que l'on héberge soi-même le sont rarement, et accumulent les restes des exécutions passées. On ne les associe jamais à un dépôt public, puisqu'une proposition d'un inconnu pourrait s'y exécuter, à l'intérieur du réseau de l'entreprise.

On limite aussi ses **sorties**. Une machine de construction a besoin de joindre le miroir interne, le dépôt et le registre. Elle n'a aucune raison de parler à une messagerie chiffrée ou à un tunnel anonyme, qui ont servi à exfiltrer les secrets dans les affaires de mars et de mai. Une liste blanche d'adresses est l'une des rares mesures capables d'arrêter un vol en cours.

> **Fil rouge, épisode 4**
>
> Nour passe zizmor sur les dépôts de Cadence : 312 alertes. Elle en trie trois. Un dépôt public, une petite bibliothèque de calcul de tournées, utilise `pull_request_target`, récupère le code proposé et tourne sur une machine hébergée dans les locaux.
>
> « Donc, demande le directeur technique, n'importe qui sur Internet pouvait exécuter un programme sur notre réseau ? »
>
> « Oui. Depuis dix-neuf mois. »

[^lock]: GitHub, [*GitHub Actions workflow lockfiles are generally available*](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available), 28 octobre 2026.
[^zizmor]: zizmor, [liste des contrôles](https://docs.zizmor.sh/audits/).

---
