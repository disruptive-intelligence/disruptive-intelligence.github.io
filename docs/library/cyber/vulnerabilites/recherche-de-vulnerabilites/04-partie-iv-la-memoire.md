---
title: Partie IV — La mémoire
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 10 — Ce qui peut mal tourner

### 10.1 Deux zones

La **pile** contient les variables locales et l'adresse à laquelle une fonction doit revenir. Le **tas** contient ce que l'on réserve à la demande. En C, rien ne vérifie que l'on reste dans ses limites. [Assembleur](../../../it/scripting/assembleur/index.md) montre ces zones instruction par instruction.

### 10.2 Les fautes

| Faute | Ce qui se passe |
|---|---|
| **Débordement** | On écrit plus loin que la zone réservée |
| **Lecture hors limites** | On lit ce qui se trouve à côté : Heartbleed, en 2014 |
| **Utilisation après libération** | On se sert d'une adresse rendue, et réattribuée depuis |
| **Double libération** | On rend deux fois la même zone |
| **Débordement d'entier** | Un calcul de taille dépasse le maximum et repart de zéro |
| **Confusion de type** | On traite un objet comme s'il en était un autre |
| **Mémoire non initialisée** | On affiche ce qui traînait là |
| **Course** | Une valeur change entre la vérification et l'usage |

### 10.3 L'utilisation après libération, lentement

C'est la plus contre-intuitive. Une maquette aide à la voir.

```python
"""tas.py : une utilisation après libération, racontée avec une mémoire de trois cases."""


class Tas:
    def __init__(self):
        self.cases, self.libres = [None] * 3, [2, 1, 0]

    def reserver(self, contenu):
        case = self.libres.pop()          # la dernière case libérée sert en premier
        self.cases[case] = contenu
        return case

    def liberer(self, case):
        self.libres.append(case)          # le contenu et les anciennes adresses restent


tas = Tas()
session = tas.reserver({"nom": "visiteur", "admin": False})
print("session rangée en case", session, ":", tas.cases[session])
tas.liberer(session)                      # déconnexion, mais « session » n'est pas oubliée
message = tas.reserver({"nom": "n'importe quoi", "admin": True})
print("message rangé en case", message)
print("le programme relit sa vieille session :", tas.cases[session])
```


```text
session rangée en case 0 : {'nom': 'visiteur', 'admin': False}
message rangé en case 0
le programme relit sa vieille session : {'nom': "n'importe quoi", 'admin': True}
```


Le gestionnaire a redonné la case libérée au premier venu. L'ancienne référence, que personne n'a effacée, désigne maintenant des données choisies par quelqu'un d'autre. Le programme lit « sa » session, et y trouve un administrateur.

Aucune limite n'a été franchie, et tout paraît valide. L'erreur porte sur la **durée de vie** de l'objet.

---


## Chapitre 11 — Un cas complet en C

### 11.1 Le programme

Voici un lecteur minuscule. Le premier octet donne la longueur, la suite est un nom de port.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Lit un relevé : un octet de longueur, puis le nom du port. */
static void lire(const unsigned char *d, size_t n) {
    if (n < 1) return;
    unsigned char annoncee = d[0];
    char *nom = malloc(16);
    if (!nom) return;
    memcpy(nom, d + 1, annoncee);      /* ni la source ni la destination ne sont vérifiées */
    nom[15] = '\0';
    printf("port : %s\n", nom);
    free(nom);
}

int main(int argc, char **argv) {
    unsigned char tampon[256];
    FILE *f = argc > 1 ? fopen(argv[1], "rb") : NULL;
    if (!f) return 1;
    size_t n = fread(tampon, 1, sizeof tampon, f);
    fclose(f);
    lire(tampon, n);
    return 0;
}
```


### 11.2 L'observer

On crée deux fichiers : l'un normal, l'autre qui annonce 32 octets pour une zone de 16.

```bash
printf '\005Brest' > bon.bin
printf '\040Saint-Malo, bassin Vauban, quai 4' > long.bin
gcc -g -O0 maree.c -o simple && ./simple long.bin
gcc -g -O1 -fsanitize=address,undefined maree.c -o asan && ./asan long.bin
```


La version simple s'arrête avec un message obscur, émis par le gestionnaire de mémoire **après** les faits : `malloc(): corrupted top size`. La version instrumentée dit tout. Les adresses sont abrégées.

```text
ERROR: AddressSanitizer: heap-buffer-overflow on address 0x…0020
WRITE of size 32 at 0x…0020 thread T0
    #0 memcpy
    #1 lire maree.c:11
    #2 main maree.c:23

0x…0020 is located 0 bytes after 16-byte region [0x…0010,0x…0020)
allocated by thread T0 here:
    #1 lire maree.c:9
```


On lit : une **écriture** de 32 octets, à la ligne 11, juste après une zone de 16 octets réservée à la ligne 9. La cause, l'endroit et la taille tiennent en quatre lignes.

L'analyse statique de GCC, avec l'option `-fanalyzer`, trouve la même faute sans rien exécuter :

```text
maree.c:11:5: warning: use of attacker-controlled value as size
without upper-bounds checking [CWE-129] [-Wanalyzer-tainted-size]
```


### 11.3 Une seconde faute, par surprise

Le fichier **normal** réservait une découverte. Avec la version instrumentée, il affiche `port : Brest` suivi de caractères illisibles. Le nom fait cinq lettres, mais le programme place la fin du texte à la seizième position. Entre les deux se trouve de la mémoire jamais initialisée. Dans un service réel, ces octets pourraient contenir un morceau de mot de passe ou une adresse utile à un attaquant.

On retient deux choses. Une fonction qui contient une faute en contient souvent deux. Et il faut regarder les résultats **normaux**, pas seulement les plantages.

### 11.4 Corriger la cause

Une mauvaise correction refuserait les longueurs supérieures à 15. Elle supprime le symptôme, laisse l'affichage douteux et la lecture au-delà du fichier. La bonne correction rétablit ce qui devait être vrai : la source contient bien ces octets, et la destination a la bonne taille.

```c
/* Lit un relevé : un octet de longueur, puis le nom du port. */
static void lire(const unsigned char *d, size_t n) {
    if (n < 1) return;
    size_t annoncee = d[0];
    if (annoncee > n - 1) return;      /* la source contient-elle vraiment ces octets ? */
    char *nom = malloc(annoncee + 1);  /* la destination est à la bonne taille */
    if (!nom) return;
    memcpy(nom, d + 1, annoncee);
    nom[annoncee] = '\0';
    printf("port : %s\n", nom);
    free(nom);
}
```


On vérifie avec trois fichiers : le normal, le long, et un troisième qui annonce plus qu'il ne contient. Les deux premiers s'affichent proprement, le dernier est ignoré, et ni l'assainisseur ni l'analyse statique ne signalent plus rien. Ces trois fichiers rejoignent les **tests** du projet, pour que la faute ne revienne pas.

---


## Chapitre 12 — De la faute à la prise de contrôle

### 12.1 Le principe

Une corruption de mémoire donne à l'attaquant un pouvoir limité : écrire quelques octets quelque part. Il cherche à l'élargir, par étapes.

```mermaid
flowchart LR
    A["Faute<br/>quelques octets"] --> B["Fuite d'adresse<br/>savoir où l'on est"]
    B --> C["Lecture et écriture<br/>choisies"]
    C --> D["Détournement<br/>du programme"]
    D --> E["Sortie du bac à sable"]
    E --> F["Droits élevés"]
```


Chaque flèche demande souvent une faille de plus. Une attaque moderne contre un navigateur ou un téléphone est une **chaîne** de plusieurs vulnérabilités. C'est pourquoi un défaut jugé « modéré » peut être le maillon qui manquait.

### 12.2 Les protections

| Protection | Effet |
|---|---|
| **Mémoire non exécutable** (NX, DEP) | Les données ne peuvent pas servir de code |
| **Placement aléatoire** (ASLR) | Les adresses changent à chaque lancement |
| **Canari de pile** | Une valeur témoin révèle un débordement avant le retour |
| **Intégrité du flot de contrôle** (CFI, CET, PAC) | Les sauts et retours imprévus sont refusés |
| **Étiquetage de la mémoire** (MTE) | Une adresse périmée ne correspond plus à sa zone |
| **Bac à sable** | Le programme compromis ne peut presque rien faire |

Face à la mémoire non exécutable, les attaquants ont appris à réutiliser des fragments du programme lui-même. Face au placement aléatoire, ils cherchent d'abord une fuite d'information. D'où l'importance des lectures hors limites, que l'on sous-estimait.

Ces protections **augmentent le coût** et ne suppriment pas la faute. On les active toutes, et l'on corrige quand même.

### 12.3 Ce qu'il faut prouver

Pour un signalement, il est rarement utile d'aller au bout. Montrer une écriture contrôlée, avec l'entrée minimale et la trace de l'assainisseur, suffit à justifier une correction. Développer une exploitation complète prend des semaines, crée un objet dangereux, et n'aide pas le mainteneur.

---


## Chapitre 13 — Supprimer la famille entière

La meilleure correction est celle qui rend la faute impossible à écrire.

Google a choisi d'écrire le **nouveau** code d'Android dans des langages sûrs, sans réécrire l'ancien. En 2025, les failles de mémoire sont passées sous 20 % du total, pour la première fois. L'équipe estime la densité de ces failles mille fois plus faible dans son code Rust que dans son code C et C++.[^and] Le résultat s'explique : les failles se concentrent dans le code récent, et le vieux code, corrigé au fil des ans, devient plus sûr en vieillissant.

La même idée vaut pour les autres familles :

- les requêtes préparées suppriment l'injection SQL ;
- un moteur de gabarits qui échappe par défaut supprime l'essentiel du XSS ;
- un contrôle d'accès placé au centre, qui **refuse** en l'absence de règle, supprime l'oubli ;
- un format de données simple remplace la désérialisation d'objets.

Après chaque faille, on se demande donc : *que faudrait-il changer pour ne plus jamais avoir à chercher celle-ci ?*

[^and]: Google, [*Rust in Android: move fast and fix things*](https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html), novembre 2025.

---
