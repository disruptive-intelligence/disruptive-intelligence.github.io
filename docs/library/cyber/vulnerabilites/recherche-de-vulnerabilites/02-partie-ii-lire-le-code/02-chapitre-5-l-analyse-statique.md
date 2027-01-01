---
title: Chapitre 5 — L'analyse statique
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - ../index.md
- - Partie II — Lire le code
  - index.md
---

## 5.1 Suivre la donnée

Un outil d'analyse **statique** examine le code sans l'exécuter. Sa technique principale contre les injections est le suivi de contamination. Une donnée venue de l'extérieur est « sale » à sa **source**. Elle salit tout ce qu'elle touche. Si elle atteint un **puits**, c'est-à-dire un endroit dangereux, sans passer par un **nettoyage**, on signale.

```python
"""trace.py : suivre une donnée non sûre de sa source jusqu'à un endroit dangereux."""
import ast

CODE = '''
def exporter(requete):
    nom = requete.args["port"]
    chemin = "/donnees/" + nom
    journal(nom)
    return open(chemin)

def chercher(requete):
    port = requete.args["port"]
    texte = "SELECT * FROM marees WHERE port = '" + port + "'"
    return base.execute(texte)

def chercher_bien(requete):
    port = requete.args["port"]
    return base.execute("SELECT * FROM marees WHERE port = ?", (port,))

def hauteur(requete):
    jour = int(requete.args["jour"])
    return base.execute("SELECT h FROM marees WHERE jour = " + str(jour))
'''
PUITS = {"open": "chemin de fichier", "execute": "requête SQL"}
NETTOYEURS = {"int"}


def sale(noeud, sales):
    """Vrai si l'expression contient une donnée venue de l'extérieur."""
    if isinstance(noeud, ast.Call) and getattr(noeud.func, "id", "") in NETTOYEURS:
        return False
    if isinstance(noeud, ast.Attribute) and noeud.attr == "args":
        return True
    if isinstance(noeud, ast.Name) and noeud.id in sales:
        return True
    return any(sale(enfant, sales) for enfant in ast.iter_child_nodes(noeud))


for fonction in ast.parse(CODE).body:
    sales, trouve = set(), False
    for instruction in fonction.body:
        for noeud in ast.walk(instruction):
            if isinstance(noeud, ast.Call):
                nom = getattr(noeud.func, "attr", getattr(noeud.func, "id", ""))
                if nom in PUITS and noeud.args and sale(noeud.args[0], sales):
                    print(f"{fonction.name}, ligne {noeud.lineno} : donnée extérieure dans {PUITS[nom]}")
                    trouve = True
        if isinstance(instruction, ast.Assign) and sale(instruction.value, sales):
            sales.add(instruction.targets[0].id)
    if not trouve:
        print(f"{fonction.name} : rien à signaler")
```


```text
exporter, ligne 6 : donnée extérieure dans chemin de fichier
chercher, ligne 11 : donnée extérieure dans requête SQL
chercher_bien : rien à signaler
hauteur : rien à signaler
```


Le programme distingue correctement les quatre cas. La requête préparée envoie le texte fixe d'un côté et la valeur de l'autre. La conversion en entier élimine tout ce qui n'est pas un nombre.

## 5.2 Ce qu'il rate

Il ne suit pas la donnée d'une fonction à l'autre. Il ignore les boucles et les conditions. Il croit qu'un nettoyage vaut pour tous les usages, alors que protéger un texte pour SQL ne le protège pas pour une page web. Et il ne sait rien des sources qu'on ne lui a pas décrites.

Les vrais outils font beaucoup mieux, avec les mêmes limites de principe. Aucun ne peut être à la fois complet et sans fausse alerte. On choisit son compromis.

## 5.3 Les outils

**Semgrep** cherche des motifs écrits dans une syntaxe proche du code. Une règle s'écrit en dix minutes, et c'est l'outil idéal pour interdire une pratique dans une équipe.

```yaml
rules:
  - id: sous-processus-avec-shell
    languages: [python]
    severity: ERROR
    message: "Commande passée à un interpréteur : utiliser une liste d'arguments."
    pattern: subprocess.$F(..., shell=True, ...)
```


**CodeQL** transforme le code en **base de données** que l'on interroge. Il suit les données à travers tout le programme. On pose une question, par exemple : « Quelles données venues d'une requête web atteignent l'exécution d'une commande ? »

```text
/**
 * @name Donnée web dans une commande
 * @kind path-problem
 * @id py/exemple-commande
 * @problem.severity error
 */
import python
import semmle.python.security.dataflow.CommandInjectionQuery
import CommandInjectionFlow::PathGraph

from CommandInjectionFlow::PathNode source, CommandInjectionFlow::PathNode sink
where CommandInjectionFlow::flowPath(source, sink)
select sink.getNode(), source, sink, "Commande construite avec $@.",
  source.getNode(), "une donnée extérieure"
```


Ses requêtes demandent un apprentissage. Leur puissance vient de la **réutilisation** : une requête écrite après une faille retrouve ses sœurs dans des centaines de projets.

**Les compilateurs** participent aussi. Au chapitre 11, GCC signale de lui-même la faute de notre exemple.

## 5.4 Les employer sans se noyer

La première exécution sur un vieux projet produit des milliers de résultats. Personne ne les lira. On commence par quelques règles sûres, sur les **nouvelles** modifications seulement, et l'on élargit. Une règle qui se trompe une fois sur deux est retirée ou réécrite. [Sécurité applicative (AppSec)](../../../hardening/securite-applicative-appsec/index.md) explique comment l'installer dans une équipe.

> **Fil rouge, épisode 1**
>
> Anouk lance l'analyse de `libmaree`. Quarante-trois résultats. Elle en élimine trente-huit en une matinée : code mort, valeurs constantes, outils de test.
>
> Les cinq restants se trouvent dans la même fonction, `lire_corps`. Le commentaire au-dessus dit : « TODO vérifier la longueur (Malo, 14 juillet 2009) ».

---
