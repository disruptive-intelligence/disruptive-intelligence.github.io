---
title: Chapitre 2 — Huit endroits où glisser la main
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie I — Comprendre la chaîne
  - index.md
---

## 2.1 La carte

Le cadre SLSA, sur lequel on reviendra, range les menaces selon l'endroit du trajet. On en retient huit.

| Endroit | L'attaque | Exemple public |
|---|---|---|
| **Le poste du développeur** | Extension piégée, vol de session | Extensions d'éditeur compromises, voleurs de mots de passe |
| **Le dépôt** | Modification sans relecture, compte volé | AsyncAPI, juillet 2026 |
| **Le mainteneur** | Manipulation humaine, pression, usurpation | XZ Utils, 2024 |
| **Les dépendances** | Paquet légitime repris ou imité | Axios, mars 2026 |
| **La construction** | Code injecté pendant la compilation | SolarWinds, 2020 |
| **Les modules d'automatisation** | Étiquette déplacée vers une version piégée | tj-actions, 2025 ; Trivy, 2026 |
| **La publication** | Jeton volé, chaîne détournée | TanStack, mai 2026 |
| **La distribution** | Serveur de mise à jour ou nom imité | Codecov, 2021 |

## 2.2 Pourquoi les outils habituels passent à côté

Un outil d'analyse de composants compare les versions utilisées à une base de failles connues. Un paquet piégé depuis vingt minutes n'y figure pas. Ce n'est pas une vulnérabilité, au sens d'une erreur à corriger : c'est un programme qui fait exactement ce que son auteur a voulu.

Le classement OWASP a pris acte de ce changement. L'édition 2025 a remplacé la rubrique « composants vulnérables et obsolètes » par une catégorie plus large, les **défaillances de la chaîne logicielle**, qui englobe la construction, la distribution et les outils de développement. La moitié des professionnels consultés l'ont placée en tête de leurs préoccupations.[^owasp2]

## 2.3 Le rayon d'une explosion

La profondeur des dépendances rend le risque difficile à percevoir. Une équipe connaît la trentaine de bibliothèques qu'elle a choisies, et ignore les huit cents qu'elles entraînent. Le petit programme suivant remonte le graphe à l'envers, à partir d'un paquet compromis.

```python
"""rayon.py : qui est touché quand un paquet est compromis ?"""
from collections import deque

DEPEND_DE = {
    "appli-tournees": ["cadre-web", "client-http", "dates"],
    "appli-facturation": ["client-http", "pdf"],
    "portail-familles": ["cadre-web", "connexion"],
    "outil-interne": ["dates"],
    "cadre-web": ["routeur", "journal"],
    "client-http": ["redirections", "journal"],
    "connexion": ["client-http"],
    "pdf": ["polices"],
    "routeur": ["couleurs"],
    "journal": ["couleurs"],
}


def touches(compromis):
    """Remonte le graphe : tout ce qui dépend, de près ou de loin, du paquet compromis."""
    parents = {}
    for paquet, besoins in DEPEND_DE.items():
        for besoin in besoins:
            parents.setdefault(besoin, []).append(paquet)
    chemin, file = {compromis: None}, deque([compromis])
    while file:
        courant = file.popleft()
        for parent in parents.get(courant, []):
            if parent not in chemin:
                chemin[parent] = courant
                file.append(parent)
    return chemin


def expliquer(chemin, cible):
    trace = [cible]
    while chemin[trace[-1]]:
        trace.append(chemin[trace[-1]])
    return " -> ".join(trace)


if __name__ == "__main__":
    chemin = touches("couleurs")
    for produit in ("appli-tournees", "appli-facturation", "portail-familles", "outil-interne"):
        print(f"{produit:18}", expliquer(chemin, produit) if produit in chemin else "non touché")
```


```text
appli-tournees     appli-tournees -> cadre-web -> routeur -> couleurs
appli-facturation  appli-facturation -> client-http -> journal -> couleurs
portail-familles   portail-familles -> cadre-web -> routeur -> couleurs
outil-interne      non touché
```


Personne, chez Cadence, n'a jamais choisi d'utiliser `couleurs`, un paquet de quarante lignes qui colore du texte dans un terminal. Trois produits sur quatre l'embarquent. Le chemin affiché sert à savoir quelle dépendance directe mettre à jour pour s'en débarrasser.

> **Fil rouge, épisode 1**
>
> Le 11 mai au soir, un cabinet de Quimper écrit : son antivirus a bloqué « quelque chose » venant de l'application. Fausse alerte, sans rapport. Mais en vérifiant, Nour tombe sur les titres du jour : des paquets de TanStack ont été piégés. L'application de Cadence utilise l'un d'eux.
>
> Ont-ils été touchés ? Il lui faut quatre heures pour répondre. Non, par chance : la dernière construction datait de l'après-midi. Quatre heures pour une question à laquelle on devrait répondre en deux minutes. Elle ouvre un document et écrit un titre : *Greffe*.

[^owasp2]: OWASP, [*A03:2025 Software Supply Chain Failures*](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/).

---
