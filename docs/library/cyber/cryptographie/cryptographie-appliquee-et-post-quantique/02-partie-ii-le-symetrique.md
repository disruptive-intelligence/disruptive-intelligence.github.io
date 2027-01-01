---
title: Partie II — Le symétrique
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 5 — Chiffrer un bloc, chiffrer un fichier

### 5.1 AES

AES transforme un bloc de 16 octets en un autre bloc de 16 octets, sous le contrôle d'une clé de 128, 192 ou 256 bits. Il est public depuis plus de vingt-cinq ans, intégré aux processeurs, et aucune attaque pratique n'est connue. Les calendriers les plus récents du NIST le maintiennent sans date de fin.[^tl5]

ChaCha20 est l'autre choix courant, plus rapide sur les appareils dépourvus d'accélération AES.

### 5.2 Le mode compte autant que l'algorithme

Un fichier contient plus de 16 octets. Il faut une façon d'enchaîner les blocs, appelée **mode**. La plus simple, ECB, chiffre chaque bloc séparément. Voici un texte qui répète trois fois le même motif, chiffré avec AES-256 dans deux modes, avec la même clé.

```text
Mode ECB                              Mode CTR
c59a348cd733eee302da9326437fd484      3a6c0c447571400138bdd241cc91d59c
c59a348cd733eee302da9326437fd484      a2636b537eb72fc56a90595ca64e0a55
c59a348cd733eee302da9326437fd484      c9cafb876f314d21524a39eb4230647c
```


En ECB, les répétitions se voient. Personne ne peut lire le contenu, et pourtant on apprend que ces trois lignes sont identiques. Pour une image, on en devine les contours. L'algorithme est excellent et le résultat est mauvais.

### 5.3 Les modes que l'on rencontre

| Mode | Usage | Remarque |
|---|---|---|
| ECB | Aucun, pour des données | À signaler dans tout audit |
| CBC | Anciens protocoles | Pas d'intégrité ; a donné lieu à de nombreuses attaques |
| CTR | Brique interne | Pas d'intégrité seul |
| **GCM** | TLS, IPsec, applications | Chiffre **et** authentifie |
| **CCM** | Wi-Fi, objets connectés | Même principe, petites machines |
| **XTS** | Disques | Pas d'intégrité ; adapté aux secteurs |

[^tl5]: NIST, [*Transition Timelines*](https://csrc.nist.gov/projects/crypto-transitions/timelines), 30 décembre 2026.

---


## Chapitre 6 — La valeur qui ne sert qu'une fois

### 6.1 Le nonce

La plupart des modes demandent, en plus de la clé, une valeur différente à chaque message : un *nonce*, « nombre utilisé une seule fois ». Il n'est pas secret. Il doit seulement être **unique** pour une clé donnée.

Que se passe-t-il si on le réutilise ? Avec un chiffrement par flot, la clé et le nonce fabriquent une suite d'octets, que l'on combine au message. Même nonce, même suite. En combinant deux messages chiffrés, la suite disparaît.

```python
"""flux.py : ce qui arrive quand un nonce sert deux fois. Démonstration, jamais en production."""
import hashlib


def flux(cle, nonce, longueur):
    """Fabrique une suite d'octets imprévisible à partir d'une clé et d'un nonce."""
    sortie, compteur = b"", 0
    while len(sortie) < longueur:
        sortie += hashlib.sha256(cle + nonce + compteur.to_bytes(8, "big")).digest()
        compteur += 1
    return sortie[:longueur]


def melanger(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


cle = hashlib.sha256(b"cle de demonstration").digest()
connu = "VIREMENT 000100 EUR VERS COMPTE A".encode()
secret = "VIREMENT 987000 EUR VERS COMPTE Z".encode()

# Faute : le même nonce pour deux messages
c1 = melanger(connu, flux(cle, b"nonce-1", len(connu)))
c2 = melanger(secret, flux(cle, b"nonce-1", len(secret)))
print("chiffré 1 :", c1.hex()[:40], "...")
print("chiffré 2 :", c2.hex()[:40], "...")
# L'attaquant possède c1, c2 et connaît le premier message. Il n'a pas la clé.
print("deviné    :", melanger(melanger(c1, c2), connu).decode())

# Sans authentification, il peut aussi modifier un message sans le lire
faux = bytearray(c1)
faux[9] ^= ord("0") ^ ord("9")
print("modifié   :", melanger(bytes(faux), flux(cle, b"nonce-1", len(faux))).decode())
```


```text
chiffré 1 : a94d92394537e5f8c2e9e7214be32e4411d92d7a ...
chiffré 2 : a94d92394537e5f8c2e0ef264ae32e4411d92d7a ...
deviné    : VIREMENT 987000 EUR VERS COMPTE Z
modifié   : VIREMENT 900100 EUR VERS COMPTE A
```


L'attaquant a lu le second message sans la clé, parce qu'il connaissait le premier. Les messages connus ne sont pas rares : en-têtes, formules de politesse, pages d'accueil.

### 6.2 Modifier sans lire

La dernière ligne montre autre chose. L'attaquant a changé le montant du premier virement de 100 à 900 100 euros, en modifiant un seul octet du message chiffré. Le destinataire déchiffre sans erreur. **Chiffrer ne protège pas contre la modification.** Il faut un sceau.

### 6.3 En pratique

Avec AES-GCM, un nonce réutilisé est plus grave encore : il permet de fabriquer de faux messages acceptés comme vrais. On laisse la bibliothèque gérer les nonces. Si on les tire au hasard, sur 96 bits, on change de clé bien avant quatre milliards de messages. Si l'on a un compteur, on s'assure qu'il ne repart **jamais** de zéro, ni après une panne, ni après la restauration d'une sauvegarde. En cas de doute, on préfère un mode tolérant, comme AES-GCM-SIV, ou un nonce long, comme avec XChaCha20.

---


## Chapitre 7 — Chiffrer et sceller ensemble

### 7.1 Le chiffrement authentifié

Un chiffrement **authentifié**, dit AEAD, produit deux choses : le message chiffré et un sceau. Au déchiffrement, on vérifie d'abord le sceau. S'il est faux, on ne rend **rien**, pas même un début de texte.

C'est le choix par défaut, sans exception courante : AES-256-GCM ou ChaCha20-Poly1305.

### 7.2 Les données associées

Le *AD* de AEAD désigne des données que l'on veut sceller sans les cacher. Dans la base de la mutuelle, chaque dossier médical est chiffré. Sans précaution, quelqu'un qui peut écrire dans la base peut **échanger** deux dossiers : chacun reste valide, simplement au mauvais endroit. On ajoute donc le numéro d'assuré aux données associées. Un dossier déplacé ne s'ouvre plus.

La règle se généralise : on lie toujours ce que l'on chiffre à son **contexte**, c'est-à-dire à qui, à quoi et à quelle version il appartient.

---


## Chapitre 8 — Empreintes et codes d'authentification

### 8.1 L'empreinte

Une fonction de hachage réduit n'importe quelle donnée à une empreinte de taille fixe. Une modification minime change tout, on ne peut pas revenir en arrière, et l'on ne sait pas fabriquer deux données de même empreinte.

MD5 et SHA-1 ont perdu cette dernière propriété. En 2012, le programme espion Flame s'est servi d'une collision MD5 pour se faire passer pour une mise à jour de Microsoft. En 2017, une collision SHA-1 a été publiée.[^sha] On emploie SHA-256, SHA-384 ou SHA-3.

### 8.2 L'empreinte ne suffit pas

Publier un fichier et son empreinte sur la même page protège d'une erreur de téléchargement, et non d'un pirate : il remplacera les deux. Il faut une empreinte dépendant d'un **secret**.

### 8.3 Le code d'authentification

**HMAC** calcule une empreinte à partir d'un message et d'une clé partagée. Celui qui ne connaît pas la clé ne peut ni la produire ni la vérifier. C'est la brique des jetons, des notifications entre services, des cookies signés.

On n'improvise pas en collant la clé devant le message : avec SHA-256, cette construction permet à un attaquant de **prolonger** un message et d'obtenir un code valide. HMAC a été conçu pour éviter ce piège.

On compare deux codes avec une fonction à **temps constant**, comme `hmac.compare_digest`. Une comparaison ordinaire s'arrête au premier octet différent, et la durée renseigne l'attaquant.

[^sha]: [*SHAttered*](https://shattered.io/), 2017.

---


## Chapitre 9 — Les mots de passe

### 9.1 Un problème à part

Un mot de passe humain est court et prévisible. Une fonction de hachage rapide permet d'en essayer des milliards par seconde. On utilise donc une fonction délibérément **lente** et gourmande en mémoire.

| Fonction | Statut | Réglage de départ |
|---|---|---|
| **Argon2id** | Premier choix | 19 Mio de mémoire, 2 passages, 1 fil |
| **scrypt** | Bon | N = 2¹⁷, r = 8, p = 1 |
| **bcrypt** | Acceptable pour l'existant | Coût 10 ou plus ; limite de 72 octets |
| **PBKDF2** | Quand une norme l'impose | 600 000 tours avec SHA-256 |

Ces réglages sont les minimums publiés par OWASP.[^owasp] On les augmente jusqu'à ce qu'une vérification prenne une durée encore acceptable sur ses propres serveurs.

### 9.2 Le sel et le poivre

Le **sel** est une valeur aléatoire, propre à chaque compte, rangée à côté de l'empreinte. Il empêche de calculer une fois pour toutes, et masque les mots de passe identiques. Le **poivre** est un secret commun, rangé **ailleurs**, par exemple dans un module matériel. Une base volée seule devient alors inexploitable.

### 9.3 Dériver des clés

Quand on part d'un secret déjà fort, comme le résultat d'un échange de clé, la lenteur est inutile. On emploie une fonction de dérivation, **HKDF**, qui produit plusieurs clés indépendantes : une par usage et par sens de communication. On n'utilise jamais la même clé pour deux fonctions différentes.

> **Fil rouge, épisode 1**
>
> Inès commence par le plus simple : demander. Elle envoie un questionnaire aux équipes. « Quel chiffrement utilisez-vous ? » Elle reçoit douze réponses « AES-256 », trois « oui » et un « on a le cadenas ».
>
> Elle comprend que ses collègues savent ce qui chiffre les **données**. Personne ne lui parle de ce qui transporte les **clés**. C'est pourtant là que se trouve le problème.

[^owasp]: OWASP, [*Password Storage Cheat Sheet*](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

---
