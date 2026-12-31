---
title: Chapitre 8 — L'ordre de reprise
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie II — Décider ce qu'IL faut sauver
  - index.md
---

Savoir ce qui est vital ne dit pas dans quel ordre appuyer sur les boutons. L'ordre découle des dépendances, et il se prépare comme une recette : à tête reposée, puis on le suit.

## 8.1 Le socle d'abord

Quel que soit le métier, les premières marches se ressemblent. On rétablit un **réseau** réduit et maîtrisé, puis une **administration saine**, c'est-à-dire quelques postes neufs et des comptes neufs. On remonte ensuite de quoi exécuter des machines, soit des **hyperviseurs** réinstallés. L'**annuaire**, le service de noms et l'horloge arrivent juste après. La **supervision** doit suivre immédiatement, avant toute application, sinon on rouvre les yeux fermés. Alors seulement viennent les bases de données, les applications vitales et leurs échanges avec l'extérieur.

La tentation est toujours de sauter une marche pour satisfaire un métier en détresse. Une application remontée avant l'annuaire se raccorde à des comptes provisoires, que l'on oubliera, et qu'il faudra démonter plus tard.

## 8.2 Calculer l'ordre

Quand les dépendances sont écrites, l'ordre se déduit. Python fournit l'outil dans sa bibliothèque standard. Le programme ci-dessous produit des **vagues** : tout ce qui figure dans une même vague peut être remonté en même temps. Il repère aussi les boucles, ce qui est sa fonction la plus précieuse.

```python
"""ordre.py : vagues de redémarrage à partir des dépendances."""
from graphlib import CycleError, TopologicalSorter

DEPEND_DE = {
    "Réseau d'administration": [],
    "Postes d'administration": ["Réseau d'administration"],
    "Hyperviseurs": ["Postes d'administration"],
    "Sauvegarde": ["Postes d'administration"],
    "Annuaire, noms, temps": ["Hyperviseurs", "Sauvegarde"],
    "Supervision": ["Annuaire, noms, temps"],
    "Autorité de certification": ["Annuaire, noms, temps"],
    "Bases de données": ["Annuaire, noms, temps", "Supervision"],
    "Laboratoire": ["Bases de données"],
    "Collecte": ["Bases de données", "Autorité de certification"],
    "Traçabilité": ["Laboratoire", "Collecte"],
}


def vagues(depend_de):
    tri = TopologicalSorter(depend_de)
    tri.prepare()
    while tri.is_active():
        vague = sorted(tri.get_ready())
        yield vague
        tri.done(*vague)


def afficher(depend_de):
    try:
        for n, vague in enumerate(vagues(depend_de), 1):
            print(f"Vague {n} : {', '.join(vague)}")
    except CycleError as erreur:
        print("Boucle à couper :", " -> ".join(erreur.args[1]))


if __name__ == "__main__":
    afficher(DEPEND_DE)
    print()
    # Le coffre de mots de passe est sauvegardé, et la sauvegarde
    # demande un mot de passe rangé dans le coffre.
    piege = dict(DEPEND_DE)
    piege["Coffre de mots de passe"] = ["Sauvegarde"]
    piege["Sauvegarde"] = ["Coffre de mots de passe"]
    afficher(piege)
```


```text
Vague 1 : Réseau d'administration
Vague 2 : Postes d'administration
Vague 3 : Hyperviseurs, Sauvegarde
Vague 4 : Annuaire, noms, temps
Vague 5 : Autorité de certification, Supervision
Vague 6 : Bases de données
Vague 7 : Collecte, Laboratoire
Vague 8 : Traçabilité

Boucle à couper : Sauvegarde -> Coffre de mots de passe -> Sauvegarde
```


## 8.3 Une fiche par service

L'ordre général tient sur une page. Pour chaque service des deux premiers paliers, on ajoute une fiche d'une page, utilisable par quelqu'un qui ne connaît pas l'application. Elle dit où sont les données, où sont les programmes d'installation et les licences, quels comptes il faut recréer, comment on vérifie que le service fonctionne, qui dans le métier a le droit de déclarer « c'est bon ». Un modèle figure en annexe B.

Ces fiches s'impriment. Le jour où l'on en a besoin, le serveur qui les héberge est chiffré.

---
