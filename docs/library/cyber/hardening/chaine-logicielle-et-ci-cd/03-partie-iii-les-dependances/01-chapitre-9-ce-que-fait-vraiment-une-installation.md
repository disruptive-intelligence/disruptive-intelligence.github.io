---
title: Chapitre 9 — Ce que fait vraiment une installation
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie III — Les dépendances
  - index.md
---

## 9.1 De l'intervalle au fichier

Un projet JavaScript déclare rarement une version exacte. Il écrit `^1.14.0`, qui signifie « la 1.14.0 ou toute version compatible plus récente ». À l'installation, l'outil interroge le registre, choisit la plus récente admissible, puis recommence pour les dépendances de celle-ci. Python, Ruby, PHP et Java procèdent de façon comparable.

Ce mécanisme livre automatiquement les corrections. Il livre de la même façon une version piégée. Le 31 mars 2026, deux versions d'Axios, une bibliothèque téléchargée plus de 70 millions de fois par semaine, ont été publiées avec une dépendance malveillante. Microsoft attribue l'opération à Sapphire Sleet, un groupe nord-coréen. Tous les projets dont l'intervalle les acceptait les ont reçues à la première installation.[^axios]

## 9.2 Le fichier de verrouillage

Le **fichier de verrouillage** (`package-lock.json`, `poetry.lock`, `Cargo.lock`, `go.sum`…) enregistre le résultat de ce calcul : version exacte, adresse et **empreinte** de chaque paquet. Tant qu'il n'est pas modifié, chaque installation donne le même contenu.

Encore faut-il l'utiliser. Certaines commandes le respectent, d'autres le recalculent.

| Outil | Commande stricte, pour la chaîne | Ce qu'elle fait |
|---|---|---|
| npm | `npm ci` | Échoue si le verrou et la déclaration divergent |
| pnpm | `pnpm install --frozen-lockfile` | Idem ; par défaut en intégration continue |
| Python, pip | `pip install --require-hashes -r requirements.txt` | Refuse tout paquet sans empreinte connue |
| Python, uv | `uv sync --locked` | Échoue si le verrou n'est plus à jour |
| Rust | `cargo build --locked` | Échoue si le verrou doit changer |
| Go | `go build` avec `go.sum` | Vérifie les empreintes, y compris auprès d'un journal public |

## 9.3 Le code qui s'exécute à l'installation

Beaucoup de gestionnaires de paquets autorisent une bibliothèque à lancer un script pendant son installation, pour compiler un composant ou télécharger un binaire. C'est là que presque tous les vers récents se sont exécutés, avant même que l'application soit lancée.

Les réglages par défaut ont changé en 2026. Depuis npm 12, paru en juillet, les scripts des dépendances ne s'exécutent plus sans autorisation explicite, et les dépendances venant d'un dépôt Git ou d'une adresse quelconque sont refusées.[^npm12] Le gestionnaire pnpm l'avait fait avant lui, et impose en plus par défaut un **délai** : une version publiée depuis moins de vingt-quatre heures n'est pas installée.[^pnpm9]

```bash
# Voir quels paquets demandent à exécuter un script
npm approve-scripts --allow-scripts-pending

# Autoriser ceux que l'on a examinés, puis enregistrer package.json
npm approve-scripts image-rapide

# Dans la chaîne : installation stricte, et erreur plutôt qu'avertissement
npm ci --strict-allow-scripts
```


Avec npm 12, un script non autorisé est sauté avec un simple avertissement. Le composant concerné peut alors manquer au moment de l'exécution. Le réglage `strict-allow-scripts` transforme l'avertissement en erreur, ce que l'on souhaite dans une chaîne automatique.

Il ne faut pas en conclure que le problème est résolu. Les paquets AsyncAPI piégés en juillet 2026 n'utilisaient pas de script d'installation. Le code malveillant s'exécutait quand l'application **importait** la bibliothèque.[^async9]

## 9.4 Relire un verrou

Le programme suivant examine un fichier de verrouillage npm et signale ce qui mérite un regard.

```python
"""verrou.py : relire un package-lock.json avant de lui faire confiance."""
import json
import sys

REGISTRE = "https://registry.npmjs.org/"


def examiner(verrou):
    for chemin, p in verrou.get("packages", {}).items():
        if not chemin or p.get("link"):
            continue                                    # le projet lui-même
        nom = chemin.split("node_modules/")[-1]
        origine = p.get("resolved", "")
        if origine and not origine.startswith(REGISTRE):
            yield nom, "origine inhabituelle", origine
        if origine.startswith(REGISTRE) and f"/{nom}/-/" not in origine:
            yield nom, "le nom et l'adresse diffèrent", origine
        if not p.get("integrity"):
            yield nom, "aucune empreinte", ""
        if p.get("hasInstallScript"):
            yield nom, "exécute un script à l'installation", ""


if __name__ == "__main__":
    verrou = json.load(open(sys.argv[1], encoding="utf-8"))
    print(len(verrou["packages"]) - 1, "dépendances")
    for nom, alerte, detail in examiner(verrou):
        print(f"- {nom} : {alerte} {detail}".rstrip())
```


Sur un fichier d'essai qui contient volontairement trois anomalies :

```text
4 dépendances
- image-rapide : exécute un script à l'installation
- reglages : origine inhabituelle git+ssh://git@github.com/inconnu/reglages.git#79ac49e
- reglages : aucune empreinte
- dates : le nom et l'adresse diffèrent https://registry.npmjs.org/dattes/-/dattes-4.0.1.tgz
```


La dernière ligne est la plus sournoise. Le projet croit installer `dates` ; l'adresse mène à `dattes`. Une modification malveillante du fichier de verrouillage peut rediriger un paquet connu vers un autre, et une relecture rapide de milliers de lignes ne la verra pas. Un contrôle automatique la voit à chaque fois.

[^axios]: Microsoft, [*Mitigating the Axios npm supply chain compromise*](https://www.microsoft.com/en-us/security/blog/2026/04/01/mitigating-the-axios-npm-supply-chain-compromise/), 1er avril 2026.
[^npm12]: GitHub, [*Upcoming breaking changes for npm v12*](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/), juin 2026, et Socket, [*npm v12 ships with install scripts off by default*](https://socket.dev/blog/npm-12), 8 juillet 2026.
[^pnpm9]: pnpm, [*Mitigating supply chain attacks*](https://pnpm.io/supply-chain-security).
[^async9]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/).

---
