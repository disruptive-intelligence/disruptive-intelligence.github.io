---
title: Partie III — Le fuzzing
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 6 — Bombarder intelligemment

### 6.1 L'idée

Le **fuzzing** consiste à soumettre à un programme des millions d'entrées inattendues et à regarder ce qui casse. Rustique en apparence, la méthode est redoutable. Le service OSS-Fuzz, qui teste en continu des logiciels libres, annonçait déjà, en août 2023, plus de 10 000 vulnérabilités corrigées dans mille projets.[^oss]

### 6.2 Aveugle ou guidé

Des octets purement aléatoires échouent à la première vérification. Le progrès décisif est venu d'une observation simple : si une entrée fait parcourir au programme un chemin **nouveau**, elle est intéressante. On la garde, et l'on part d'elle pour la suite.

Voici une cible. Elle demande une signature de trois lettres, une version, puis une longueur. La faute se trouve tout au fond.

```python
"""cible.py : un lecteur de fichiers de marées, avec une faute cachée au fond."""


def lire(donnees):
    if len(donnees) < 6:
        return "trop court"
    if donnees[0:1] != b"M":
        return "signature"
    if donnees[1:2] != b"A":
        return "signature"
    if donnees[2:3] != b"R":
        return "signature"
    version = donnees[3]
    if version != 2:
        return "version ancienne"
    annoncee = donnees[4]
    corps = donnees[5:]
    if annoncee > 200:
        return "trop grand"
    # La faute : on croit la longueur annoncée au lieu de mesurer le corps
    total = 0
    for i in range(annoncee):
        total += corps[i]
    return total
```


Et voici un fuzzer, en deux versions : à l'aveugle, puis guidé par les lignes parcourues.

```python
"""fuzz.py : un fuzzer guidé par la couverture, en quarante lignes."""
import random
import sys

import cible


def executer(donnees):
    """Lance la cible et note les lignes parcourues."""
    lignes = set()

    def espion(cadre, evenement, _):
        if cadre.f_code.co_filename != cible.__file__:
            return None
        if evenement == "line":
            lignes.add(cadre.f_lineno)
        return espion

    sys.settrace(espion)
    try:
        cible.lire(donnees)
        erreur = None
    except Exception as e:
        erreur = f"{type(e).__name__}: {e}"
    finally:
        sys.settrace(None)
    return lignes, erreur


def muter(graine, hasard):
    d = bytearray(graine)
    for _ in range(hasard.randint(1, 3)):
        geste = hasard.randrange(3)
        if geste == 0 and d:
            d[hasard.randrange(len(d))] = hasard.randrange(256)
        elif geste == 1:
            d.insert(hasard.randint(0, len(d)), hasard.randrange(256))
        elif d:
            del d[hasard.randrange(len(d))]
    return bytes(d)


def chasser(guide, limite=200_000, germe=7):
    hasard = random.Random(germe)
    corpus, vues = [b"AAAAAAAA"], set()
    for essai in range(1, limite + 1):
        entree = muter(hasard.choice(corpus), hasard)
        lignes, erreur = executer(entree)
        if erreur:
            return essai, entree, erreur, len(corpus)
        if guide and not lignes <= vues:
            vues |= lignes
            corpus.append(entree)
            print(f"   essai {essai:6} : chemin nouveau, {len(vues)} lignes vues, entrée {entree!r}")
    return None


if __name__ == "__main__":
    for guide in (False, True):
        print("guidé par la couverture" if guide else "à l'aveugle")
        r = chasser(guide)
        print("   rien en 200 000 essais" if r is None else f"   ERREUR à l'essai {r[0]} : {r[2]} avec {r[1]!r}")
```


```text
à l'aveugle
   rien en 200 000 essais
guidé par la couverture
   essai      1 : chemin nouveau, 3 lignes vues, entrée b'%AAAAAAAA'
   essai     75 : chemin nouveau, 4 lignes vues, entrée b'AAAAA'
   essai   1459 : chemin nouveau, 7 lignes vues, entrée b'MAA\xc0AA'
   essai   1469 : chemin nouveau, 8 lignes vues, entrée b'MsAA\xc0A\x08'
   essai  11068 : chemin nouveau, 11 lignes vues, entrée b'MARA\xc0AA'
   ERREUR à l'essai 28864 : IndexError: index out of range avec b'MAR\x02A\xc0AA'
```


À l'aveugle, rien en deux cent mille essais. Guidé, il franchit les étapes une à une et atteint la faute au vingt-neuf millième essai environ. Personne ne lui a donné la signature. Il l'a **découverte**, parce que chaque lettre juste ouvrait un chemin nouveau.

### 6.3 Les outils réels

**AFL++** et **libFuzzer** appliquent ce principe à du code compilé, avec des milliers d'essais par seconde. D'autres existent pour Go, Rust, Java, Python, les noyaux et les navigateurs. Ils ajoutent des astuces : observer les comparaisons pour deviner les valeurs attendues, utiliser un dictionnaire de mots-clés, respecter une grammaire.

[^oss]: Google, [documentation d'OSS-Fuzz](https://google.github.io/oss-fuzz/).

---


## Chapitre 7 — Un bon point d'entrée

### 7.1 Le harnais

On ne fuzze pas un programme entier, avec ses fenêtres et ses fichiers de configuration. On écrit un petit programme, le **harnais** (*harness*), qui prend des octets et les donne à une fonction.

```c
#include <stddef.h>
#include <stdint.h>
#include "maree.h"

int LLVMFuzzerTestOneInput(const uint8_t *donnees, size_t taille) {
    releve *r = maree_lire(donnees, taille);
    if (r) maree_liberer(r);
    return 0;
}
/* clang -g -O1 -fsanitize=fuzzer,address,undefined harnais.c maree.c -o fuzz
   ./fuzz corpus/ -dict=maree.dict */
```


Un bon harnais est **rapide**, **déterministe** et sans mémoire : deux exécutions avec la même entrée donnent le même résultat. Il n'écrit pas sur le disque, n'ouvre pas de connexion, libère tout. Surtout, il ressemble à l'usage réel. S'il appelle une fonction d'une manière que le programme n'emploie jamais, il trouvera des plantages sans intérêt.

### 7.2 Le corpus

On fournit au départ quelques dizaines de fichiers valides, petits et variés. Ils évitent au fuzzer de redécouvrir le format. Les fichiers de test du projet et les exemples de la documentation conviennent très bien. Les entrées ayant causé d'anciennes fautes sont encore meilleures.

### 7.3 Les obstacles

Une **somme de contrôle** bloque tout : la moindre mutation la rend fausse. On la neutralise dans la version de test. Un **chiffrement** fait de même. Une **longueur** à respecter aussi. Le rapport de couverture montre où le fuzzer s'arrête. C'est l'instrument principal : si une partie du code n'est jamais atteinte, l'absence de plantage n'y signifie rien.

### 7.4 Quand s'arrêter ?

Jamais tout à fait. On lance d'abord quelques heures, on regarde la couverture, on améliore le harnais. Puis on l'installe en continu, avec quelques minutes à chaque modification et des heures la nuit. Le code change, donc les fautes aussi.

---


## Chapitre 8 — Rendre la faute visible

### 8.1 Le silence

Un programme en C qui écrit un octet trop loin ne plante pas forcément. Il abîme une donnée voisine et continue. Le défaut passe inaperçu. Il faut des **assainisseurs** (*sanitizers*), qui surveillent chaque accès et arrêtent le programme à la première faute.

| Outil | Ce qu'il détecte |
|---|---|
| **AddressSanitizer** | Accès hors limites, utilisation après libération |
| **UndefinedBehaviorSanitizer** | Débordements d'entiers, conversions invalides |
| **MemorySanitizer** | Lecture de mémoire non initialisée |
| **ThreadSanitizer** | Accès concurrents |

Ils ralentissent l'exécution et servent aux tests, pas à la production.

### 8.2 Au-delà du plantage

Beaucoup de fautes ne font rien planter. On aide le fuzzer en exprimant ce qui devrait **toujours** être vrai.

- **Aller-retour** : compresser puis décompresser redonne l'original.
- **Comparaison** : deux logiciels qui lisent le même format donnent le même résultat. S'ils diffèrent, l'un se trompe. Cette technique, dite différentielle, a révélé de nombreuses failles de protocoles.
- **Invariant** : un solde n'est jamais négatif, un utilisateur ne voit jamais les données d'un autre.

La troisième catégorie ouvre le fuzzing aux défauts de logique, que l'on croyait hors de sa portée.

---


## Chapitre 9 — Réduire et trier

### 9.1 L'entrée minimale

Le fuzzer livre un fichier de quatre mille octets dont trois comptent. On le réduit automatiquement : on retire un morceau, on regarde si le programme plante encore, on recommence.

```python
"""reduire.py : rétrécir une entrée fautive jusqu'à l'essentiel."""
import cible


def plante(donnees):
    try:
        cible.lire(donnees)
    except IndexError:
        return True
    return False


def reduire(donnees):
    taille = len(donnees) // 2
    while taille:
        i = 0
        while i < len(donnees):
            essai = donnees[:i] + donnees[i + taille:]
            if plante(essai):
                donnees = essai
            else:
                i += taille
        taille //= 2
    return donnees


depart = b"MAR\x02\xc8" + b"releve du port de Saint-Malo, 1er janvier, coefficient 84"
fin = reduire(depart)
print(len(depart), "octets ->", len(fin), "octets :", fin)
```


```text
62 octets -> 6 octets : b'MAR\x02\xc8r'
```


Six octets suffisent. Ils racontent toute l'histoire : la signature, la version, une longueur de 200 (`\xc8`), et un seul octet de contenu. Le programme croit l'annonce et lit au-delà.

### 9.2 Regrouper

Mille plantages peuvent avoir trois causes. On les regroupe d'après la pile d'appels, sans les fonctions du système.

```python
"""trier.py : regrouper des plantages qui ont sans doute la même cause."""
from collections import defaultdict

BRUIT = ("libc", "__asan", "raise", "abort")
PLANTAGES = [
    ("c01", "heap-buffer-overflow WRITE", ["__asan_memcpy", "lire_corps", "lire_fichier", "main"]),
    ("c02", "heap-buffer-overflow WRITE", ["__asan_memcpy", "lire_corps", "lire_fichier", "rejouer", "main"]),
    ("c03", "SEGV READ adresse 0x0", ["nom_du_port", "afficher", "main"]),
    ("c04", "heap-use-after-free READ", ["fermer_port", "nettoyer", "main"]),
    ("c05", "heap-buffer-overflow WRITE", ["__asan_memcpy", "lire_corps", "lire_fichier", "main"]),
    ("c06", "SEGV READ adresse 0x0", ["nom_du_port", "exporter", "main"]),
]
ORDRE = ["WRITE", "use-after-free", "heap-buffer-overflow", "SEGV"]

groupes = defaultdict(list)
for nom, genre, pile in PLANTAGES:
    utile = [f for f in pile if not f.startswith(BRUIT)]
    groupes[(genre, tuple(utile[:2]))].append(nom)
rang = lambda genre: next(i for i, mot in enumerate(ORDRE) if mot in genre)
for (genre, pile), noms in sorted(groupes.items(), key=lambda g: rang(g[0][0])):
    print(f"{len(noms)} cas  {genre:28} {' < '.join(pile):28} {', '.join(noms)}")
```


```text
3 cas  heap-buffer-overflow WRITE   lire_corps < lire_fichier    c01, c02, c05
1 cas  heap-use-after-free READ     fermer_port < nettoyer       c04
1 cas  SEGV READ adresse 0x0        nom_du_port < afficher       c03
1 cas  SEGV READ adresse 0x0        nom_du_port < exporter       c06
```


Le premier groupe est bien formé. Les deux derniers se ressemblent : même fonction `nom_du_port`, même lecture à l'adresse zéro. C'est probablement **une** cause, atteinte par deux chemins. Le regroupement automatique se trompe dans les deux sens, et un humain vérifie en corrigeant : si une correction fait disparaître plusieurs groupes, ils n'en faisaient qu'un.

### 9.3 Par où commencer

Une **écriture** hors limites passe avant une lecture. Une utilisation après libération est prise au sérieux. Une lecture à l'adresse zéro provoque en général un simple arrêt. Ce sont des priorités d'examen, et non des verdicts.

> **Fil rouge, épisode 2**
>
> Anouk écrit un harnais de douze lignes et le lance avant de déjeuner. À son retour, il y a cent quatre-vingt-six plantages. Après regroupement, il en reste quatre.
>
> Elle réduit le premier. Six octets. Elle les écrit sur un papier et les regarde un moment. Quatre ports, deux applications et un simulateur, arrêtés par quelque chose de plus court qu'un prénom.

---
