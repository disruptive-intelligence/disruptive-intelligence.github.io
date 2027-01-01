---
title: Partie III — L'asymétrique
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 10 — Se mettre d'accord en public

### 10.1 L'idée de Diffie et Hellman

Deux personnes qui ne se sont jamais rencontrées veulent partager un secret, sur une ligne écoutée. Chacune choisit un nombre secret, le transforme par une opération facile dans un sens et difficile dans l'autre, et envoie le résultat. En combinant son propre secret et ce qu'elle reçoit, chacune arrive à la même valeur.

```python
"""jouet.py : Diffie-Hellman en miniature, puis l'attaque qui le casse quand il est trop petit."""
from math import isqrt

p, g = 2147483647, 7              # un nombre premier de 31 bits : ridicule, exprès
a, b = 1234567890, 987654321      # secrets d'Alice et de Bob
A, B = pow(g, a, p), pow(g, b, p)  # ce qu'ils s'envoient en clair
print("Alice envoie", A, "- Bob envoie", B)
print("secret commun :", pow(B, a, p), "=", pow(A, b, p))


def logarithme(y):
    """Pas de bébé, pas de géant : racine carrée du nombre de possibilités."""
    m = isqrt(p) + 1
    table = {}
    valeur = 1
    for j in range(m):
        table.setdefault(valeur, j)
        valeur = valeur * g % p
    saut = pow(g, -m, p)
    for i in range(m):
        if y in table:
            return i * m + table[y]
        y = y * saut % p


retrouve = logarithme(A)
print("secret d'Alice retrouvé par l'espion :", retrouve, "| même clé :", pow(B, retrouve, p) == pow(B, a, p))
print("essais : environ", 2 * isqrt(p), "au lieu de", p)
```


```text
Alice envoie 1715934579 - Bob envoie 1018773341
secret commun : 4417378 = 4417378
secret d'Alice retrouvé par l'espion : 1234567890 | même clé : True
essais : environ 92680 au lieu de 2147483647
```


L'espion voit les deux nombres échangés. Pour retrouver le secret, il doit résoudre un **logarithme discret**. Ici, avec un nombre de 31 bits, il y parvient presque aussitôt. L'astuce employée réduit le travail à la **racine carrée** du nombre de possibilités. C'est pourquoi une courbe de 256 bits offre 128 bits de sécurité, et non 256.

### 10.2 L'homme du milieu

Cet échange protège de celui qui écoute, pas de celui qui s'interpose. Rien ne prouve à Alice que le nombre reçu vient de Bob. Il faut donc une **authentification**, par signature ou par secret préalable. Un échange de clé sans authentification est une conversation confidentielle avec un inconnu.

### 10.3 Jetable

Quand on tire de nouveaux secrets à chaque connexion et qu'on les efface ensuite, on obtient la **confidentialité persistante** (*forward secrecy*). La clé du serveur volée dans deux ans ne permettra pas de lire les conversations d'aujourd'hui. TLS 1.3 l'impose.

Cette propriété protège du vol de clé. Elle ne protège pas d'une avancée mathématique : l'échange lui-même figure dans l'enregistrement, et celui qui sait le résoudre obtient tout.

---


## Chapitre 11 — RSA

RSA repose sur la difficulté de retrouver deux grands nombres premiers à partir de leur produit. Il sert à signer et, dans les systèmes anciens, à transporter une clé.

On retient trois règles. **La taille** : 3 072 bits au moins pour toute nouvelle clé ; l'ANSSI tolère 2 048 bits jusqu'à fin 2030 et recommande déjà 3 072.[^pg11] **Le remplissage** : RSA « nu » est dangereux ; on emploie OAEP pour chiffrer et PSS pour signer. **L'usage** : on ne s'en sert plus pour transporter des clés de session, car on perd la confidentialité persistante.

L'ancien remplissage PKCS#1 v1.5 en chiffrement mérite une mention. En 1998, Daniel Bleichenbacher a montré qu'un serveur qui signale une erreur de format, par un message ou par un simple délai, permet de déchiffrer peu à peu. La même attaque est revenue sous d'autres noms pendant plus de vingt ans. Une bonne construction évite ce genre de question au lieu de compter sur l'attention des développeurs.

[^pg11]: ANSSI, [*Règles et recommandations concernant le choix et le dimensionnement des mécanismes cryptographiques*](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), version 3.00, 20 mars 2026.

---


## Chapitre 12 — Les courbes elliptiques

### 12.1 Pourquoi elles ont gagné

Une courbe elliptique permet la même construction que Diffie-Hellman avec des nombres beaucoup plus petits. Une clé de 32 octets remplace une clé de 384. Les calculs sont rapides. En quinze ans, les courbes de 256 bits sont devenues la norme de fait.

| Nom | Sert à | Où on la trouve |
|---|---|---|
| **P-256** | Échange et signature | Certificats, cartes, clés d'accès (passkeys) |
| **P-384**, P-521 | Échange et signature | Administrations, environnements exigeants |
| **X25519** | Échange | TLS, SSH, WireGuard, messageries |
| **Ed25519** | Signature | SSH, signatures de logiciels |
| **secp256k1** | Signature | Bitcoin, Ethereum |
| Courbes à **couplage** | Preuves, signatures groupées | Blockchains, protocoles avancés |

### 12.2 Un problème voisin

Toutes ces courbes reposent sur le même type de problème. On disait volontiers qu'elles étaient à l'abri des progrès réalisés contre RSA et Diffie-Hellman classique, parce que ces méthodes ne s'y appliquent pas. Cette confiance justifiait de petites clés sans grande marge. Les annonces de décembre 2026 invitent à revoir ce raisonnement.

---


## Chapitre 13 — Signer

### 13.1 Ce que dit une signature

On calcule l'empreinte du document, puis une opération avec la clé privée. Quiconque possède la clé publique vérifie. La signature établit que **la clé** a approuvé ce document exact. Elle ne dit pas qui tenait la clé, ni si la personne a lu le document, ni quand elle a signé. Pour le dernier point, on ajoute un **horodatage** par un tiers.

### 13.2 La fragilité d'ECDSA

ECDSA demande un nombre aléatoire secret à chaque signature. S'il se répète une seule fois, un calcul simple livre la **clé privée**. En 2010, la clé de signature de la PlayStation 3 a été retrouvée ainsi : le nombre « aléatoire » était toujours le même.

Ed25519 et les versions déterministes d'ECDSA calculent ce nombre à partir du message et suppriment le risque. C'est un bon exemple de conception : on n'a pas demandé aux développeurs de faire attention, on a rendu la faute impossible.

### 13.3 Le temps long

Une signature électronique de contrat doit rester vérifiable dans trente ans. Une signature de logiciel embarqué doit être vérifiée par un appareil installé pour vingt ans. Pour ces usages, l'algorithme choisi aujourd'hui compte plus que partout ailleurs.

---


## Chapitre 14 — Les fuites de la mise en œuvre

Un algorithme parfait s'exécute sur une machine imparfaite. Elle met plus ou moins de temps, consomme plus ou moins de courant, renvoie des erreurs différentes. Ces **canaux auxiliaires** suffisent parfois à retrouver la clé.

En 2024, des chercheurs ont extrait la clé de jetons de sécurité répandus en mesurant leur rayonnement pendant une signature ECDSA. La faille, dans une bibliothèque du fabricant de composants, existait depuis quatorze ans et avait traversé de nombreuses certifications.[^euc] L'attaque demandait l'objet, du matériel et des compétences : un risque réel pour quelques personnes, faible pour les autres.

On en tire des consignes simples :

- utiliser des bibliothèques entretenues et les **mettre à jour**, comme tout logiciel exposé ;
- ne pas afficher la raison précise d'un échec de déchiffrement ;
- exiger, pour le matériel, une possibilité de mise à jour, ou un plan de remplacement ;
- ne jamais réécrire une primitive « pour aller plus vite ».

[^euc]: NinjaLab, [*EUCLEAK*](https://ninjalab.io/eucleak/), septembre 2024.

---
