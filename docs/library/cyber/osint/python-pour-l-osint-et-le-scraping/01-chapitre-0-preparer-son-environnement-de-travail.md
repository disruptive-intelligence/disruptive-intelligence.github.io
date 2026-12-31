---
title: Chapitre 0 — Préparer son environnement de travail
source: Cyber/02 OSINT/Méthode & enquête/Python pour l'OSINT et le scraping.md
note: Python pour l'OSINT et le scraping
up:
- - Python pour l'OSINT et le scraping
  - index.md
---

Avant d’écrire la moindre requête, on installe **l’atelier**. Un atelier propre, c’est ce qui distingue un script jetable d’un projet OSINT sérieux. Ce chapitre prend 15 minutes, et tu n’y reviendras presque jamais.

## Le minimum à savoir

### Pourquoi un atelier propre ?

Sans atelier, tes scripts vont :

- mélanger ton code, tes données collectées et tes configurations,
- installer des bibliothèques qui polluent ton Python système,
- perdre la trace de ce qui a été installé (et donc casser à la prochaine machine),
- exposer accidentellement tes clés API si tu versionnes le tout sur Git.

Un atelier propre règle ces quatre problèmes d’un coup.

### L’arborescence standard

Crée un dossier de travail pour le cours, et organise-le ainsi :

```
osint-collecte/
├── src/              ← ton code Python
├── data/
│   ├── raw/          ← collectes brutes (HTML, JSON), JAMAIS modifiées
│   └── processed/    ← données nettoyées et exploitables
├── logs/             ← journaux d’exécution
├── reports/          ← rapports lisibles par un humain
├── config/           ← paramètres (URLs, délais, etc.)
├── .gitignore        ← ce qu’on ne versionne pas
├── requirements.txt  ← liste des bibliothèques
└── README.md         ← documentation du projet
```


> **Règle d’or :** `data/raw/` est **intouchable**. Une fois une collecte écrite dedans, on n’y touche plus. Tout le travail se fait dans `data/processed/`. Si tu casses quelque chose, tu peux toujours rejouer depuis le brut.

### Les commandes pour créer la structure

**Linux / Mac :**

```bash
mkdir -p osint-collecte/{src,data/raw,data/processed,logs,reports,config}
cd osint-collecte
touch .gitignore requirements.txt README.md
```


**Windows (PowerShell) :**

```powershell
mkdir osint-collecte
cd osint-collecte
mkdir src, data\raw, data\processed, logs, reports, config
New-Item .gitignore, requirements.txt, README.md
```


### L’environnement virtuel : isoler les dépendances

Un environnement virtuel (`venv`) est un dossier qui contient une copie isolée de Python et ses bibliothèques. Tout ce que tu installes dedans **n’affecte que ce projet**.

**Créer et activer :**

```bash
# Création (une seule fois)
python3 -m venv .venv

# Activation (à chaque session)
# Linux / Mac :
source .venv/bin/activate
# Windows (PowerShell) :
.venv\Scripts\Activate.ps1
```


Tu sauras que c’est activé parce que ton prompt change : il commence par `(.venv)`.

Pour désactiver : `deactivate`.

> **À retenir :** dès que tu travailles sur le projet, tu actives le venv. Sinon, tu installes tes bibliothèques au mauvais endroit.

### Installer les bibliothèques du cours

Une fois le venv activé :

```bash
pip install requests beautifulsoup4 lxml
```


- **`requests`** : pour faire des requêtes HTTP.
- **`beautifulsoup4`** : pour parser le HTML.
- **`lxml`** : parser HTML/XML rapide, utilisé par BeautifulSoup.

Vérifie :

```bash
pip list
```


### Geler les dépendances dans `requirements.txt`

Pour qu’un autre puisse reproduire ton environnement :

```bash
pip freeze > requirements.txt
```


Ce fichier liste précisément les versions installées. Sur une autre machine :

```bash
pip install -r requirements.txt
```


> **Pourquoi c’est crucial en OSINT :** une enquête doit être **reproductible**. Sans `requirements.txt`, ton script qui marchait il y a six mois peut casser sur une version récente d’une bibliothèque, et tu ne pourras plus refaire la collecte.

### Le fichier `.gitignore`

Si tu utilises Git (recommandé), tu dois **exclure** :

- ton environnement virtuel (lourd, recréable),
- tes données collectées (parfois sensibles, parfois personnelles),
- tes logs (verbeux),
- tes secrets (clés API).

Contenu typique de `.gitignore` :

```
# Environnement virtuel
.venv/
__pycache__/
*.pyc

# Données et logs (selon le projet)
data/raw/
data/processed/
logs/

# Secrets
.env
config/secrets.*

# Système
.DS_Store
Thumbs.db
```


> **Risque réel :** sans `.gitignore`, tu peux pousser sur GitHub une clé API, et un bot la trouvera en moins d’une heure pour s’en servir à ta place.

## Très utile en pratique

### Le fichier `README.md` minimal

Un README, c’est la première chose qu’on lit. Même pour un projet personnel, écris-en un dès le début :

```markdown
# osint-collecte

Mon atelier d’apprentissage pour le cours OSINT & scraping.

## Installation

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Usage

À venir.

## Limites et cadre

Projet pédagogique. Ne pas utiliser contre des cibles non autorisées.
```


### Tester que tout fonctionne

Crée un fichier `src/test_install.py` :

```python
import requests
from bs4 import BeautifulSoup

print("Modules importés avec succès.")
print(f"Version requests : {requests.__version__}")
```


Lance-le :

```bash
python src/test_install.py
```


Si tu vois les versions sans erreur, ton atelier est prêt.

### L’éditeur

N’importe quel éditeur fait l’affaire, mais **VS Code** avec l’extension Python est un excellent choix pour ce cours :

- coloration syntaxique,
- détection automatique du venv,
- terminal intégré,
- gestion de Git directement dans l’interface.

### Se protéger des paquets piégés

`pip install` télécharge et peut exécuter le code d’un inconnu. Une faute de frappe suffit pour installer un paquet au nom presque identique à celui que tu voulais. Un paquet connu peut aussi être compromis. Le 24 mars 2026, des versions piégées de LiteLLM ont été publiées sur PyPI, le dépôt officiel des paquets Python. Elles ont été téléchargées plus de 119 000 fois avant leur retrait.[^litellm] Les victimes n’avaient pas forcément commis d’erreur : elles avaient seulement installé la mauvaise version au mauvais moment.

Trois habitudes réduisent beaucoup ce risque. D’abord, copie le nom depuis la documentation officielle du projet. Ensuite, évite les versions publiées il y a quelques heures : la plupart des paquets malveillants sont repérés rapidement. Les versions récentes de `pip` savent appliquer ce délai :

```bash
python -m pip install --upgrade pip
python -m pip install --uploaded-prior-to P7D requests beautifulsoup4 lxml
```


Ici, `P7D` veut dire « publié depuis au moins sept jours ». Garde une exception pour les corrections de sécurité urgentes, après avoir lu l’annonce du projet. Enfin, conserve la liste exacte des versions avec ton enquête. Une clé d’API précieuse ne doit pas se trouver dans l’environnement où tu testes un nouveau paquet.

### Et `uv` ?

Tu verras souvent `uv` dans les projets récents. Cet outil crée l’environnement, installe les bibliothèques et enregistre leurs versions dans un fichier de verrouillage. Il est très rapide. Pour ce cours, `venv` et `pip` restent un bon choix : ils arrivent avec Python et montrent clairement chaque étape. Une fois ces étapes comprises, passer à `uv` ne change pas la méthode d’enquête.

Choisis aussi une version de Python encore maintenue. La version 3.15 est sortie en octobre 2026.[^python315] La précédente reste un excellent choix si l’une de tes bibliothèques n’est pas encore prête. Le bon critère n’est pas « la plus récente », mais « corrigée, comprise par mes outils et notée dans le README ». Sous Windows, si `python3` n’est pas reconnu, utilise `py -m venv .venv`.

[^litellm]: PyPI, [rapport sur la compromission de LiteLLM et Telnyx](https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/), 2 avril 2026.
[^python315]: Python, [présentation de Python 3.15.0](https://www.python.org/downloads/release/python-3150/), 9 octobre 2026.

## ❌ Erreur classique

```bash
# Installer sans avoir activé le venv
$ pip install requests
# → installe dans le Python système, pollue, et la prochaine fois
#   sur un autre projet tu auras des conflits.

# Solution : toujours activer le venv AVANT pip install.
```


```
# Versionner ses données collectées
git add data/raw/
# → tu pousses potentiellement des données personnelles sur GitHub.
#   Le .gitignore est là pour éviter ça.
```


```bash
# Croire que le venv est actif alors qu’il ne l’est pas
$ python script.py
# → « ModuleNotFoundError: No module named 'requests' »
# Vérifie quel Python répond (le chemin doit contenir .venv) :
$ python -c "import sys; print(sys.executable)"
```


## Exercices

**Guidé :** Crée l’arborescence ci-dessus, active un venv, installe `requests` et `beautifulsoup4`, génère `requirements.txt`, et lance le script `test_install.py`.

**Autonome :** Écris un `README.md` complet pour ton atelier, avec : objectif, prérequis, installation, structure des dossiers, et un rappel sur le cadre éthique (3-4 lignes).

## ✅ Tu sais maintenant…

- Pourquoi un atelier propre est indispensable en OSINT
- Créer une arborescence standard `src` / `data` / `logs` / `reports` / `config`
- Créer et activer un environnement virtuel
- Installer des bibliothèques et figer les versions dans `requirements.txt`
- Protéger tes secrets et données avec `.gitignore`

-----
