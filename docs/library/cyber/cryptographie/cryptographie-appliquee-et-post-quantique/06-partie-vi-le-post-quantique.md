---
title: Partie VI — Le post-quantique
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 23 — Ce que fait un ordinateur quantique

### 23.1 Une machine spécialisée

Un ordinateur quantique n'essaie pas toutes les solutions en même temps. Il exploite des interférences pour faire ressortir la réponse de **certains** problèmes. Il se trouve que la factorisation et le logarithme discret, sur lesquels reposent RSA, Diffie-Hellman et les courbes, en font partie. L'algorithme de Shor, publié en 1994, les résout efficacement.

Contre le chiffrement symétrique et le hachage, on ne connaît que l'algorithme de Grover, qui offre au mieux un gain en racine carrée, difficile à exploiter car le calcul se parallélise mal.

| Mécanisme | Effet d'une machine quantique suffisante |
|---|---|
| RSA, Diffie-Hellman, courbes elliptiques | **Cassés**, quelle que soit la taille raisonnable |
| AES-256, SHA-384 | Marge préservée |
| AES-128, SHA-256 | Marge réduite en théorie, encore jugée acceptable par le NIST |

L'ANSSI recommande des clés symétriques de 256 bits quand on vise une sécurité post-quantique. Le coût est faible, et l'on choisit donc AES-256 pour ce que l'on crée.

### 23.2 Quand ?

Aucune machine actuelle n'en est capable. Mais les estimations du nombre de composants nécessaires baissent. En 2019, il fallait vingt millions de qubits physiques pour factoriser une clé RSA de 2 048 bits en huit heures. En 2025, le même auteur l'estime à **moins d'un million**, en moins d'une semaine.[^gid] En mars 2026, une équipe de Google a estimé qu'une courbe de 256 bits demanderait moins de 500 000 qubits, pour un calcul de quelques minutes.[^tqi]

Les courbes elliptiques tomberaient donc **avant** RSA, parce que leurs clés sont plus petites.

Personne ne connaît la date. On n'a pas besoin de la connaître pour décider.

[^gid]: C. Gidney, [*How to factor 2048 bit RSA integers with less than a million noisy qubits*](https://arxiv.org/abs/2505.15917), 2025.
[^tqi]: The Quantum Insider, [*Three Papers in Three Months Are Rewriting the Quantum Threat Timeline*](https://thequantuminsider.com/2026/03/31/q-day-just-got-closer-three-papers-in-three-months-are-rewriting-the-quantum-threat-timeline/), 31 mars 2026.

---


## Chapitre 24 — Récolter aujourd'hui, lire demain

### 24.1 Deux menaces, deux calendriers

Un adversaire peut enregistrer aujourd'hui un trafic chiffré et attendre. Le jour venu, il l'ouvre. Pour la **confidentialité**, la menace est donc déjà présente, au moment où la donnée circule.

Pour l'**authentification**, il en va autrement. Fausser une signature en 2035 ne permet pas de se connecter en 2026. Il faut avoir migré avant que l'attaque existe. Attention toutefois aux signatures qui doivent durer, et aux racines de confiance, longues à remplacer.

### 24.2 L'inégalité de Mosca

Le chercheur Michele Mosca propose trois durées :

- **x**, pendant combien d'années la donnée doit rester secrète ;
- **y**, combien d'années prendra la migration ;
- **z**, dans combien d'années l'attaque sera possible.

Si **x + y > z**, il est déjà trop tard pour une partie des données.

Pour la mutuelle, un dossier médical doit rester secret trente ans, et la migration prendra trois ans. Même en supposant que l'attaque n'arrive que dans vingt ans, le compte n'y est pas. Pour une réservation de restaurant, il n'y a pas d'urgence.

Cette inégalité a une vertu : elle ne demande pas de prédire l'avenir. Elle demande de connaître ses **données**.

---


## Chapitre 25 — Cacher un secret dans du bruit

### 25.1 L'idée

La principale famille post-quantique repose sur une observation simple. Un système d'équations exactes se résout facilement. Si l'on ajoute à chaque résultat une **petite erreur** aléatoire, il devient extrêmement difficile, même pour une machine quantique, à ce que l'on sait aujourd'hui.

Celui qui détient le secret, lui, peut annuler l'essentiel du calcul et ne garder que l'erreur, qui est petite. Il lui suffit de voir si le résultat est proche de zéro ou de la moitié du module.

```python
"""bruit.py : l'idée des réseaux euclidiens en miniature. Jouet pédagogique, aucune sécurité."""
import random

random.seed(2026)                  # reproductible, donc à l'opposé de ce qu'il faut en vrai
q, n, m = 3329, 8, 24              # 3329 est le vrai module de ML-KEM ; n et m sont minuscules
petit = lambda: random.choice([-1, 0, 1])
produit = lambda u, v: sum(x * y for x, y in zip(u, v)) % q

secret = [petit() for _ in range(n)]
ligne_au_hasard = lambda: [random.randrange(q) for _ in range(n)]
A = [ligne_au_hasard() for _ in range(m)]
b = [(produit(ligne, secret) + petit()) % q for ligne in A]   # presque A x secret


def chiffrer(bit):
    choix = [random.randrange(2) for _ in range(m)]           # quelques lignes au hasard
    u = [sum(c * A[i][j] for i, c in enumerate(choix)) % q for j in range(n)]
    v = (sum(c * b[i] for i, c in enumerate(choix)) + bit * (q // 2)) % q
    return u, v


def dechiffrer(u, v):
    ecart = (v - produit(u, secret)) % q
    return ecart, int(q // 4 < ecart < 3 * q // 4)            # près de 0, ou près de q/2 ?


print("équation 1 :", " + ".join(f"{a}·s{i}" for i, a in enumerate(A[0][:3])), "+ ... ≈", b[0])
for bit in (0, 1, 1, 0):
    ecart, lu = dechiffrer(*chiffrer(bit))
    print(f"bit {bit} -> écart {ecart:4} sur {q} -> lu {lu}")
```


```text
équation 1 : 2545·s0 + 2279·s1 + 1722·s2 + ... ≈ 2674
bit 0 -> écart    1 sur 3329 -> lu 0
bit 1 -> écart 1667 sur 3329 -> lu 1
bit 1 -> écart 1667 sur 3329 -> lu 1
bit 0 -> écart 3328 sur 3329 -> lu 0
```


Avec huit inconnues, ce jouet se casse à la main. ML-KEM utilise des centaines de dimensions, avec une structure qui réduit la taille des clés. Le module, 3329, est le même.

### 25.2 La confiance

Cette famille s'appelle « réseaux euclidiens », ou *lattices*. Elle est étudiée depuis les années 1990. Elle n'a pas l'ancienneté de RSA, et la recherche avance.

Début décembre 2026, Anthropic a publié des travaux sur ses fondements, dont une attaque quantique théorique. Elle demanderait plus de 2¹⁰⁰⁰ opérations, soit bien davantage que les meilleures attaques déjà connues. L'ANSSI et un groupe d'experts ont conclu que cela ne justifiait pas de retarder la migration.[^lmi25] Le NIST a déclaré, le 30 décembre, garder confiance dans ses normes.

Un autre épisode rappelle la prudence. En 2022, SIKE, un candidat très étudié d'une autre famille, a été cassé en environ une heure sur un seul cœur de processeur ordinaire. D'où l'intérêt de ne pas mettre tous ses œufs dans le même panier.

[^lmi25]: Le Monde informatique, [*IA et cryptographie : l'ANSSI maintient le cap sur 2030*](https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030), décembre 2026.

---


## Chapitre 26 — Signer avec des empreintes

### 26.1 Une vieille idée très solide

On peut signer en n'utilisant qu'une fonction de hachage. Le principe date de 1979. On prépare, pour chaque bit de l'empreinte du message, deux secrets : un pour 0, un pour 1. On publie l'empreinte de tous ces secrets. Pour signer, on **révèle** celui qui correspond à chaque bit.

```python
"""lamport.py : signer avec une fonction de hachage et rien d'autre (Lamport, 1979)."""
import hashlib
import secrets

H = lambda x: hashlib.sha256(x).digest()
bits = lambda m: [(octet >> k) & 1 for octet in H(m) for k in range(8)]

prive = [(secrets.token_bytes(32), secrets.token_bytes(32)) for _ in range(256)]
public = [(H(a), H(b)) for a, b in prive]


def signer(message):
    return [prive[i][bit] for i, bit in enumerate(bits(message))]


def verifier(message, signature):
    return all(H(s) == public[i][bit] for i, (bit, s) in enumerate(zip(bits(message), signature)))


s = signer(b"Mise a jour 4.2")
print("message signé :", verifier(b"Mise a jour 4.2", s))
print("message changé :", verifier(b"Mise a jour 4.3", s))
print("clé publique :", 256 * 2 * 32, "octets ; signature :", 256 * 32, "octets")
s2 = signer(b"Mise a jour 5.0")
reveles = sum(a != b for a, b in zip(bits(b"Mise a jour 4.2"), bits(b"Mise a jour 5.0")))
print("après deux signatures,", reveles, "positions sur 256 ont livré leurs deux secrets")
```


```text
message signé : True
message changé : False
clé publique : 16384 octets ; signature : 8192 octets
après deux signatures, 126 positions sur 256 ont livré leurs deux secrets
```


La dernière ligne montre la limite. À la seconde signature, près de la moitié des positions ont livré leurs deux secrets, et l'on peut commencer à fabriquer des faux. Une clé de ce type sert **une fois**.

### 26.2 Les versions utilisables

Des constructions en arbre permettent de signer de nombreuses fois.

**LMS et XMSS** ont un **état** : il faut noter quelles clés ont servi. Restaurer une sauvegarde de cet état peut être catastrophique, puisqu'on réutilise alors des clés. On les réserve à des signatures rares, faites dans un module matériel, comme celles d'un micrologiciel.

**SLH-DSA** n'a pas d'état. On le paie par la taille de la signature, près de 8 kilo-octets dans sa plus petite version, et par la lenteur.

Leur grande qualité est de ne reposer que sur la solidité d'une fonction de hachage. L'ANSSI considère pour cette raison que l'hybridation y est **facultative**.[^pg26] Pour une racine de confiance gravée dans un appareil pendant vingt ans, c'est un excellent candidat.

[^pg26]: ANSSI, [*Règles et recommandations*](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), version 3.00, mars 2026, section 2.2.1.

---


## Chapitre 27 — Les nouveaux noms

### 27.1 Les normes

| Norme | Nom | Sert à | Famille | État fin 2026 |
|---|---|---|---|---|
| FIPS 203 | **ML-KEM** (Kyber) | Établir une clé | Réseaux euclidiens | Final |
| FIPS 204 | **ML-DSA** (Dilithium) | Signer | Réseaux euclidiens | Final |
| FIPS 205 | **SLH-DSA** (SPHINCS+) | Signer | Hachage | Final |
| À paraître | **FN-DSA** (Falcon) | Signer, compact | Réseaux euclidiens | En préparation |
| À paraître | **HQC** | Établir une clé | Codes correcteurs | Choisi en 2025, norme en préparation |
| Hors NIST | **FrodoKEM** | Établir une clé | Réseaux non structurés | Reconnu par l'ANSSI, plus volumineux |

Un **KEM**, ou mécanisme d'encapsulation, remplace Diffie-Hellman avec une logique un peu différente. L'un des deux tire un secret et l'enferme dans une capsule avec la clé publique de l'autre, qui l'ouvre avec sa clé privée.

Le NIST recommande **ML-KEM-768** et **ML-DSA-65** par défaut. Les systèmes les plus sensibles prennent les paramètres supérieurs, ML-KEM-1024 et ML-DSA-87.

### 27.2 Le prix : la taille

| Mécanisme | Clé publique | Capsule ou signature |
|---|---|---|
| X25519 | 32 octets | 32 octets |
| **ML-KEM-768** | 1 184 octets | 1 088 octets |
| Ed25519 | 32 octets | 64 octets |
| RSA 3 072 | 384 octets | 384 octets |
| **ML-DSA-65** | 1 952 octets | 3 309 octets |
| **SLH-DSA** (128s) | 32 octets | 7 856 octets |

Ces algorithmes ne sont pas lents. ML-KEM est même très rapide. C'est leur **volume** qui gêne : le premier message d'une connexion ne tient plus dans un seul paquet, et certains équipements réseau le rejettent. Des pare-feu anciens interrompent la connexion sans explication. On le teste **avant** de généraliser.

---


## Chapitre 28 — Porter une ceinture et des bretelles

### 28.1 Le principe

L'**hybridation** associe un mécanisme classique et un mécanisme post-quantique, de telle sorte que l'ensemble résiste tant que **l'un des deux** tient. On se protège à la fois de l'ordinateur quantique et d'une mauvaise surprise dans un algorithme jeune.

Pour un échange de clé, on dérive la clé finale des **deux** secrets. Pour une signature, on exige que les deux soient valides.

```mermaid
flowchart LR
    A["Secret classique<br/>X25519 ou P-384"] --> D["Dérivation"]
    B["Secret post-quantique<br/>ML-KEM"] --> D
    D --> E["Clé de session"]
```


### 28.2 Un désaccord entre agences

L'ANSSI considère que ML-KEM et ML-DSA utilisés **seuls**, quels que soient leurs paramètres, ne respectent pas ses règles ; ils y sont conformes une fois hybridés.[^pg28] La NSA, pour les systèmes de sécurité nationale américains, vise à terme les algorithmes post-quantiques seuls. Le NIST autorise les deux.

Pour l'échange de clé, l'hybridation est simple, déployée et peu coûteuse. On l'adopte sans hésiter. Pour les signatures, elle complique les certificats et les logiciels, et les standards arrivent à peine. On suit ses fournisseurs et les exigences de son secteur.

[^pg28]: ANSSI, [*Règles et recommandations*](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), version 3.00, mars 2026, section 2.2.3.

---
