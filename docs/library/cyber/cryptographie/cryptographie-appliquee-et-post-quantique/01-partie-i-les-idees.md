---
title: Partie I — Les idées
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 1 — Ce que la cryptographie garantit

### 1.1 Quatre besoins

| Besoin | Question | Brique |
|---|---|---|
| **Confidentialité** | Qui peut lire ? | Chiffrement |
| **Intégrité** | A-t-on modifié ? | Hachage avec clé, chiffrement authentifié |
| **Authenticité** | Qui parle ? | Code d'authentification, signature |
| **Imputabilité** | Peut-on nier avoir signé ? | Signature |

On les confond souvent, et l'erreur coûte cher. Chiffrer un message ne prouve pas qui l'a écrit, et n'empêche pas de le modifier. Signer un document ne le cache pas. Calculer l'empreinte d'un fichier ne le protège pas contre quelqu'un qui peut aussi remplacer l'empreinte.

### 1.2 Ce qu'elle ne fait pas

Le chiffrement déplace un problème : au lieu de protéger un million de dossiers, on protège une clé. C'est un progrès considérable, à condition de protéger réellement la clé.

Il ne protège pas un poste compromis, puisque l'utilisateur, lui, voit les données en clair. Il ne cache pas qui parle à qui, ni quand, ni en quelle quantité. Il ne corrige pas une application qui affiche le dossier du voisin. Un disque chiffré protège d'un vol de machine éteinte, pas d'un intrus sur une machine allumée.

### 1.3 Le principe de Kerckhoffs

Un système doit rester sûr même si l'adversaire en connaît tout le fonctionnement, sauf la clé. Ce principe date de 1883. Il a deux conséquences. Un algorithme secret est un mauvais signe, parce que personne ne l'a examiné. Et une clé se change, alors qu'un secret de fabrication éventé est perdu pour toujours.

---


## Chapitre 2 — La force d'une clé

### 2.1 Compter en bits

On mesure la résistance par le nombre d'opérations que demande la meilleure attaque connue. Une sécurité de *n* bits signifie environ 2ⁿ opérations. Chaque bit ajouté **double** le travail.

| Sécurité | Ce que cela représente |
|---|---|
| 64 bits | À la portée d'une organisation équipée |
| 80 bits | Considéré comme insuffisant |
| 112 bits | Ancien minimum |
| 128 bits | Hors de portée du calcul classique |
| 256 bits | Marge confortable, y compris contre le quantique |

### 2.2 Longueur et résistance

La longueur d'une clé et sa résistance ne sont pas la même chose. Avec AES, l'attaquant n'a pas mieux à faire que d'essayer toutes les clés, et 128 bits de clé donnent 128 bits de sécurité. Avec RSA, il peut chercher les facteurs d'un nombre, ce qui est bien plus rapide. Il faut donc 3 072 bits pour atteindre un niveau comparable. Avec une courbe elliptique, il en faut 256.

Ces équivalences reposent sur « la meilleure attaque **connue** ». Le mot important est le dernier. Quand un meilleur procédé est découvert, la clé garde sa longueur et perd de sa force. C'est exactement l'objet de la partie V.

### 2.3 Trois façons de tomber

Un mécanisme cède rarement devant la force brute. Il cède par les **mathématiques**, quand quelqu'un trouve mieux ; par la **mise en œuvre**, quand le programme laisse fuir la clé ; ou par l'**usage**, quand on réutilise une valeur qui devait être unique. La troisième cause est la plus fréquente, et la seule qui dépende entièrement de nous.

---


## Chapitre 3 — Le hasard

### 3.1 Tout repose dessus

Une clé de 256 bits tirée parmi mille valeurs possibles vaut dix bits. Le générateur aléatoire est donc la pièce la plus critique, et la moins surveillée.

En 2008, une modification malheureuse du paquet OpenSSL de Debian a réduit le hasard à presque rien : pendant près de deux ans, les clés produites se comptaient en dizaines de milliers.[^debian] En 2012, des chercheurs ont recueilli les clés publiques visibles sur Internet et ont retrouvé la clé **privée** de 0,5 % des serveurs TLS, surtout des équipements qui créaient leur clé au premier démarrage, avant d'avoir accumulé assez d'imprévu.[^pq12]

### 3.2 L'attaque qui tient en une ligne

Une clé publique RSA est le produit de deux grands nombres premiers. La retrouver à partir du produit est très difficile. Mais si deux équipements ont tiré par malchance le **même** nombre premier, un calcul enseigné au collège, le plus grand commun diviseur, le révèle.

```python
"""premiers.py : deux clés RSA, un mauvais générateur de hasard, un simple pgcd."""
from math import gcd

p, q1, q2 = 1000000007, 1000000009, 998244353   # p a été tiré deux fois
n1, n2, e = p * q1, p * q2, 65537
print("clé publique du routeur 1 :", n1)
print("clé publique du routeur 2 :", n2)

commun = gcd(n1, n2)               # quelques microsecondes, même pour de vraies tailles
print("facteur commun :", commun)
prive = pow(e, -1, (commun - 1) * (n1 // commun - 1))
chiffre = pow(20261231, e, n1)
print("message déchiffré sans la clé :", pow(chiffre, prive, n1))
```


```text
clé publique du routeur 1 : 1000000016000000063
clé publique du routeur 2 : 998244359987710471
facteur commun : 1000000007
message déchiffré sans la clé : 20261231
```


Aucune puissance de calcul particulière. Aucune faille dans RSA. Seulement un hasard qui n'en était pas.

### 3.3 En pratique

On utilise le générateur du système : `getrandom` sous Linux, `BCryptGenRandom` sous Windows, le module `secrets` en Python. Jamais `random`, prévu pour les simulations et prévisible. On se méfie des machines virtuelles **clonées** après la création de leurs clés, qui partagent alors la même identité. On régénère les clés d'un équipement après son installation, et non pendant.

[^debian]: Debian, [DSA-1571-1 : générateur de nombres aléatoires prévisible](https://www.debian.org/security/2008/dsa-1571), 2008.
[^pq12]: Heninger, Durumeric, Wustrow et Halderman, [*Mining Your Ps and Qs*](https://factorable.net/), 2012.

---


## Chapitre 4 — Deux familles, un attelage

### 4.1 Symétrique

Une même clé ferme et ouvre. C'est rapide, solide, et bien compris. Reste une difficulté : comment remettre la clé à l'autre personne, sans qu'on l'intercepte ?

### 4.2 Asymétrique

Deux clés liées. L'une est **publique** et se distribue à tous. L'autre reste **privée**. On chiffre avec la première, seul le détenteur de la seconde ouvre. On signe avec la seconde, tout le monde vérifie avec la première. C'est lent, fondé sur des problèmes mathématiques précis, et c'est la famille que menacent les annonces récentes.

### 4.3 L'attelage

Presque tous les systèmes réels combinent les deux. L'asymétrique sert, au début, à se mettre d'accord sur une clé et à prouver son identité. Le symétrique chiffre ensuite les données.

```mermaid
flowchart LR
    A["Échange de clé<br/>asymétrique"] --> B["Secret partagé"]
    S["Signature<br/>asymétrique"] --> C["Identité prouvée"]
    B --> D["Dérivation"]
    D --> E["Clés de session"]
    E --> F["Chiffrement des données<br/>symétrique"]
```


Ce schéma est à garder en tête pour la suite. Les deux premières boîtes, l'échange de clé et la signature, sont à **remplacer**. La dernière ne l'est pas.

Un mot de vocabulaire évite une confusion fréquente. On a longtemps appelé « chiffrement hybride » cet attelage de l'asymétrique et du symétrique. Depuis quelques années, « hybride » désigne aussi la combinaison d'un algorithme **classique** et d'un algorithme **post-quantique**. Ici, le mot *hybridation* aura toujours ce second sens.

---
