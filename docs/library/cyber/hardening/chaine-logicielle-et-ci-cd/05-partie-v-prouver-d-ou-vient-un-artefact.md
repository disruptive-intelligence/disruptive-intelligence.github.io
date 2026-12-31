---
title: Partie V — Prouver d'où vient un artefact
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Chapitre 18 — Empreinte, signature, attestation

Trois mots se mélangent souvent. Ils répondent à trois questions différentes.

### 18.1 Trois questions

L'**empreinte** répond à : *est-ce exactement ce fichier ?* Une fonction comme SHA-256 calcule un nombre à partir du contenu. Le moindre changement donne un autre nombre. L'empreinte ne dit pas qui a produit le fichier. Publiée sur la même page que lui, elle ne protège pas contre celui qui contrôle la page.

La **signature** répond à : *qui s'en porte garant ?* Le détenteur d'une clé privée signe l'empreinte, et chacun peut vérifier avec la clé publique. SolarWinds signait ses mises à jour. La signature était authentique, le contenu ne l'était plus.

L'**attestation** répond à : *comment a-t-il été produit ?* C'est une déclaration structurée et signée : tel artefact, telle empreinte, construit par tel workflow, à partir de telle version du code, sur telle machine. La **provenance** en est la forme la plus courante. D'autres attestent des tests, d'une analyse ou d'un inventaire.

### 18.2 Désigner par l'empreinte

Une image de conteneur s'appelle souvent `tournees:3.2`. Ce nom est une étiquette : il peut désigner un contenu aujourd'hui et un autre demain. La désignation stable utilise l'empreinte.

```text
registre.cadence.example/tournees:3.2.0@sha256:9f2c…d41a
└──────────── nom ─────────────┘ └─┬─┘ └────── contenu ─────┘
                              étiquette
```


On garde l'étiquette pour les humains et l'on déploie l'empreinte. Ce simple changement supprime une classe entière d'incidents, y compris accidentels : deux serveurs qui exécutent « la même version » exécutent vraiment la même chose.

### 18.3 Signer sans garder de clé

Conserver une clé de signature pendant dix ans est difficile. Le projet **Sigstore** propose une autre voie. Le signataire prouve son identité, par exemple celle de son workflow. Une autorité lui délivre un certificat valable quelques minutes. Il signe, puis jette la clé. L'opération est inscrite dans un **journal public**, où l'on peut constater après coup qu'elle a eu lieu pendant la validité du certificat.

Il n'y a plus de clé à voler. Et le journal permet de surveiller : si une signature apparaît au nom de Cadence sans que Cadence ait rien publié, quelqu'un peut le remarquer.

Ce journal est public. Une organisation qui y inscrit ses artefacts internes révèle leurs noms et ceux de ses dépôts. Pour des projets confidentiels, on utilise une instance privée ou une clé conservée dans un module matériel.

---


## Chapitre 19 — Produire et vérifier une provenance

### 19.1 Produire

Les plateformes s'en chargent. Sur GitHub, une étape suffit après la construction, dans une tâche qui possède le droit d'attester.

```yaml
permissions:
  id-token: write
  contents: read
  attestations: write

steps:
  # … après la construction de sortie/tournees-3.2.0.tgz
  - uses: actions/attest@5555555555555555555555555555555555555555 # v4
    with:
      subject-path: sortie/tournees-3.2.0.tgz
```


Pour un dépôt privé, cette fonction exige l'offre Enterprise Cloud ; elle est ouverte à tous pour les dépôts publics.[^ghatt] npm ajoute automatiquement une provenance lorsqu'un paquet public est publié par l'identité d'un workflow.

### 19.2 Vérifier

Une attestation que personne ne vérifie est une décoration. Et la vérifier demande de dire **ce que l'on attend**.

```bash
# Vérification large : un workflow quelconque du dépôt
gh attestation verify tournees-3.2.0.tgz --repo cadence-soins/tournees

# Vérification utile : ce workflow, cette étiquette, une machine de la plateforme
gh attestation verify tournees-3.2.0.tgz \
  --repo cadence-soins/tournees \
  --signer-workflow cadence-soins/tournees/.github/workflows/publier.yml \
  --source-ref refs/tags/v3.2.0 \
  --deny-self-hosted-runners
```


La première commande accepte n'importe quel workflow du dépôt. La seconde n'accepte que celui qui a le droit de publier, sur une étiquette de version, exécuté par une machine de la plateforme. La documentation de GitHub le recommande elle-même : plus l'identité attendue est précise, plus la garantie est forte.[^ghav]

### 19.3 Le raisonnement en vingt lignes

Le programme suivant isole cette logique. Il suppose que la signature a déjà été contrôlée par un outil sérieux, et compare le contenu de l'attestation à une attente.

```python
"""provenance.py : une attestation valide ne suffit pas, il faut la comparer à une attente."""
import hashlib

ATTENDU = {
    "source": "https://github.com/cadence-soins/tournees",
    "branche": "refs/tags/v",
    "flux": ".github/workflows/publier.yml",
    "atelier": "https://github.com/actions/runner/github-hosted",
}


def verifier(paquet, attestation):
    """Renvoie la liste des écarts. La signature est supposée déjà vérifiée par cosign ou npm."""
    ecarts = []
    if hashlib.sha256(paquet).hexdigest() != attestation["empreinte"]:
        ecarts.append("l'empreinte ne correspond pas au paquet")
    for champ in ("source", "flux", "atelier"):
        if attestation[champ] != ATTENDU[champ]:
            ecarts.append(f"{champ} inattendu : {attestation[champ]}")
    if not attestation["branche"].startswith(ATTENDU["branche"]):
        ecarts.append(f"référence inattendue : {attestation['branche']}")
    return ecarts


if __name__ == "__main__":
    paquet = b"contenu du paquet 3.2.0"
    bonne = dict(ATTENDU, branche="refs/tags/v3.2.0", empreinte=hashlib.sha256(paquet).hexdigest())
    cas = {
        "publication normale": (paquet, bonne),
        "paquet remplacé": (b"contenu modifie", bonne),
        "branche oubliée": (paquet, dict(bonne, branche="refs/heads/next")),
        "copie du dépôt": (paquet, dict(bonne, source="https://github.com/cadence-soin/tournees")),
    }
    for nom, (p, a) in cas.items():
        ecarts = verifier(p, a)
        print(f"{nom:20}", "ACCEPTÉ" if not ecarts else "REFUSÉ : " + " ; ".join(ecarts))
```


```text
publication normale  ACCEPTÉ
paquet remplacé      REFUSÉ : l'empreinte ne correspond pas au paquet
branche oubliée      REFUSÉ : référence inattendue : refs/heads/next
copie du dépôt       REFUSÉ : source inattendu : https://github.com/cadence-soin/tournees
```


Le troisième cas est celui d'AsyncAPI : le bon dépôt, le bon workflow, la mauvaise branche. Le quatrième est une copie dont le nom diffère d'une lettre. Dans les deux, la signature serait parfaitement valide.

Le cas de TanStack, lui, passerait. Dépôt, workflow et branche étaient les bons. Aucune vérification en aval ne peut détecter une usine correctement identifiée et empoisonnée de l'intérieur. C'est pourquoi la partie IV vient avant celle-ci.

[^ghatt]: GitHub, [*Using artifact attestations to establish provenance for builds*](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations).
[^ghav]: GitHub CLI, [*gh attestation verify*](https://cli.github.com/manual/gh_attestation_verify).

---


## Chapitre 20 — Construire deux fois la même chose

### 20.1 L'idée

Une construction est **reproductible** si deux personnes, sur deux machines, obtiennent le même fichier à l'octet près à partir du même code. On n'a alors plus besoin de croire l'usine. On reconstruit ailleurs et l'on compare. Un sabotage comme celui de SolarWinds devient visible.

### 20.2 Pourquoi cela échoue par défaut

Dates, ordre des fichiers, nom de l'utilisateur, chemin du dossier, langue du système : une foule de détails sans importance se glissent dans le résultat. Le programme suivant construit la même archive deux fois, de deux façons.

```python
"""reproductible.py : deux constructions identiques donnent-elles la même empreinte ?"""
import hashlib
import io
import tarfile
import time

SOURCES = {"appli/main.py": b"print('bonjour')\n", "appli/version.txt": b"3.2.0\n"}


def construire(date, ordre, auteur):
    tampon = io.BytesIO()
    with tarfile.open(fileobj=tampon, mode="w") as archive:
        for nom in ordre(SOURCES):
            fiche = tarfile.TarInfo(nom)
            fiche.size, fiche.mtime, fiche.uname = len(SOURCES[nom]), date, auteur
            archive.addfile(fiche, io.BytesIO(SOURCES[nom]))
    return hashlib.sha256(tampon.getvalue()).hexdigest()[:16]


if __name__ == "__main__":
    maintenant = int(time.time())
    print("naïve, poste A   ", construire(maintenant, list, "ana"))
    print("naïve, poste B   ", construire(maintenant + 40, lambda s: reversed(list(s)), "bob"))
    DATE_DU_COMMIT = 1_790_000_000
    print("stable, poste A  ", construire(DATE_DU_COMMIT, sorted, ""))
    print("stable, poste B  ", construire(DATE_DU_COMMIT, sorted, ""))
```


```text
naïve, poste A    f059837dd097dbce
naïve, poste B    d417e4cf5ba630b0
stable, poste A   945647f30b072a53
stable, poste B   945647f30b072a53
```


Dans la version naïve, la date, l'ordre et l'auteur suffisent à changer l'empreinte. Dans la version stable, on fixe la date à celle de la modification du code, on trie les fichiers et l'on efface l'auteur. Le projet *Reproducible Builds* a normalisé la première de ces astuces sous la forme d'une variable d'environnement, `SOURCE_DATE_EPOCH`, que beaucoup d'outils respectent.[^sde]

### 20.3 Jusqu'où aller

La reproductibilité totale d'une grande application est un long travail. On vise d'abord les composants les plus sensibles et ceux que l'on distribue. À défaut, on obtient déjà beaucoup avec une construction **hermétique** : toutes les entrées sont déclarées, téléchargées avant, vérifiées par empreinte, puis le réseau est coupé pendant la compilation.

[^sde]: Reproducible Builds, [*SOURCE_DATE_EPOCH*](https://reproducible-builds.org/docs/source-date-epoch/).

---


## Chapitre 21 — Les images de conteneurs

Une image contient un petit système entier, dont l'essentiel vient d'ailleurs. Les notions de base se trouvent dans [Conteneurs — Docker & Kubernetes](../../../it/conteneurs/conteneurs-docker-kubernetes/index.md). On regarde ici la confiance.

### 21.1 La base

On choisit une image de départ **officielle ou maison**, désignée par son empreinte, aussi petite que possible. Quelques images « durcies » ou « minimales » sont publiées avec inventaire et provenance, et Docker en propose désormais un catalogue.[^dhi] On évite l'image d'un particulier trouvée dans une réponse de forum.

L'organisation gagne à entretenir trois ou quatre images de base, une par langage, reconstruites chaque semaine. Une correction se propage alors par simple reconstruction, au lieu de demander quarante modifications dans quarante dépôts.

### 21.2 Construire en deux temps

Une construction en plusieurs étapes sépare l'atelier du produit. L'image finale ne contient ni compilateur, ni gestionnaire de paquets, ni code source.

```dockerfile
# Étape 1 : l'atelier, avec tous les outils
FROM node:24-slim@sha256:<empreinte> AS atelier
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

# Étape 2 : le produit, sans outils
FROM gcr.io/distroless/nodejs24-debian13@sha256:<empreinte>
WORKDIR /app
COPY --from=atelier /src/dist ./dist
COPY --from=atelier /src/node_modules ./node_modules
USER 65532
CMD ["dist/serveur.js"]
```


La dernière instruction évite l'exécution en administrateur. La directive `--mount=type=secret` fournit un secret pendant une étape sans l'inscrire dans l'image. Un secret copié puis effacé reste lisible dans la couche précédente : c'est la version conteneur du chapitre 7.

### 21.3 Le registre

Le registre d'images concentre les droits. Une seule identité, celle de la chaîne, peut écrire. Les étiquettes de version y sont **immuables**. Les images non signées et anciennes sont supprimées. Et la production n'a le droit de tirer que depuis ce registre, jamais depuis Internet.

[^dhi]: Docker, [*Docker Hardened Images*](https://docs.docker.com/dhi/).

---
