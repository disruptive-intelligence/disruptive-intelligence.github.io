---
title: Partie VII — Conduire la migration
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 29 — Savoir ce que l'on a

### 29.1 L'inventaire

On ne remplace pas ce que l'on ne connaît pas. L'inventaire cryptographique recense, pour chaque usage : le système, l'algorithme, la taille, la bibliothèque, l'endroit où se trouve la clé, sa durée, les données protégées, et le responsable. Un format existe pour l'échanger, la **CBOM**, extension de la nomenclature logicielle présentée dans [Chaîne logicielle et CI-CD](../../hardening/chaine-logicielle-et-ci-cd/index.md).

### 29.2 Cinq façons de chercher

| Source | Ce qu'elle révèle |
|---|---|
| **Balayage du réseau** | Versions TLS, groupes, certificats, propositions IKE, algorithmes SSH |
| **Trafic observé** | Ce qui est réellement négocié |
| **Configurations** | VPN, répartiteurs, annuaires |
| **Code et dépendances** | Appels à des bibliothèques, algorithmes écrits en dur |
| **Fournisseurs** | Produits fermés, services en ligne, boîtiers |

Les questionnaires viennent en dernier. Les équipes répondent de bonne foi sur ce qu'elles connaissent, et les vieux mécanismes survivent justement là où personne ne regarde.

### 29.3 Classer

Le programme suivant applique les règles vues dans ce cours : retirer ce qui est interdit, traiter les échanges de clé dont les données sont durables, commencer ce qui prend longtemps.

```python
"""inventaire.py : classer un inventaire cryptographique selon l'urgence."""
import csv
import sys
from datetime import date

# Fin d'autorisation pour une nouvelle protection, calendrier du NIST du 30 décembre 2026
FIN = {
    "DSA": 2026, "DH-groupe-24": 2026,
    "ECDSA-P256": 2027, "Ed25519": 2027, "ECDH-P256": 2027, "X25519": 2027,
    "RSA-2048": 2032, "RSA-3072": 2032, "RSA-4096": 2032, "ECDSA-P384": 2032, "ECDH-P384": 2032,
}
SURS = {"AES-128", "AES-256", "SHA-256", "ML-KEM-768", "X25519MLKEM768", "ML-DSA-65", "SLH-DSA"}


def classer(ligne, aujourdhui):
    algo, usage = ligne["algorithme"], ligne["usage"]
    if algo in SURS:
        return 9, "rien à faire"
    fin = FIN.get(algo)
    if fin is None:
        return 0, "algorithme inconnu : enquêter"
    if fin <= aujourdhui.year:
        return 1, "retirer maintenant"
    secret_jusqua = aujourdhui.year + int(ligne["secret_ans"])
    if usage == "echange" and secret_jusqua >= 2030:
        return 2, f"récolte possible : données sensibles jusqu'en {secret_jusqua}"
    if aujourdhui.year + int(ligne["migration_ans"]) >= fin:
        return 3, f"commencer : {ligne['migration_ans']} an(s) de travaux, fin {fin}"
    return 5, f"planifier avant fin {fin}"


if __name__ == "__main__":
    lignes = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    resultat = [(*classer(l, date(2026, 12, 31)), l) for l in lignes]
    for rang, motif, l in sorted(resultat, key=lambda r: r[0]):
        print(f"[{rang}] {l['systeme']:26} {l['algorithme']:15} {motif}")
```


```text
[0] Boîtier de 2014            PROPRIETAIRE-X  algorithme inconnu : enquêter
[1] VPN vers le notaire        DH-groupe-24    retirer maintenant
[2] VPN des agences            ECDH-P256       récolte possible : données sensibles jusqu'en 2056
[2] Portail des assurés        ECDH-P384       récolte possible : données sensibles jusqu'en 2036
[3] Site public (certificat)   ECDSA-P256      commencer : 1 an(s) de travaux, fin 2027
[3] Autorité interne racine    RSA-4096        commencer : 6 an(s) de travaux, fin 2032
[3] Clés SSH des administrateurs Ed25519         commencer : 1 an(s) de travaux, fin 2027
[3] Signature du micrologiciel RSA-2048        commencer : 8 an(s) de travaux, fin 2032
[5] Signature des contrats     RSA-3072        planifier avant fin 2032
[9] Site public (échange)      X25519MLKEM768  rien à faire
[9] Archives chiffrées         AES-256         rien à faire
```


Le premier résultat n'est pas un algorithme faible. C'est un boîtier dont on **ignore** l'algorithme. L'inconnu passe en tête, parce qu'on ne peut rien en dire.

La signature du micrologiciel et l'autorité racine se classent avant des systèmes plus visibles : huit et six ans de travaux, pour une échéance de fin 2032. Le retard se prend aujourd'hui.

Enfin, les archives en AES-256 ne demandent rien, à une condition que le programme ne vérifie pas : la façon dont leurs clés sont enveloppées.

---


## Chapitre 30 — Dans quel ordre

### 30.1 Vague 1 : ce qui est urgent ou gratuit

- Retirer DSA et les groupes Diffie-Hellman 22, 23 et 24.
- Mettre à jour les serveurs web, répartiteurs et navigateurs, puis activer TLS 1.3 et `X25519MLKEM768`.
- Mettre à jour OpenSSH des deux côtés.
- Changer les autorités publiques en P-256.
- Chiffrer en AES-256 les nouveaux systèmes.
- Inscrire le post-quantique dans **tous les achats** en cours.

### 30.2 Vague 2 : la confidentialité durable

Tunnels entre sites, échanges avec les partenaires, enveloppes des sauvegardes et des archives, messagerie, transferts de fichiers. On commence par les données dont le secret doit durer le plus longtemps.

Pour des données déjà stockées dont la clé est enveloppée par RSA, on **réenveloppe** la clé. Il n'est pas utile de rechiffrer les fichiers. Cela ne rattrape pas une copie déjà volée.

### 30.3 Vague 3 : l'identité

Autorités internes, certificats de machines, cartes, authentification réseau, signature de code et de documents. C'est le chantier le plus long, car **tout** doit comprendre les nouveaux formats : le serveur, le client, le module matériel, l'imprimante. [Certificats numériques et PKI en entreprise](../certificats-numeriques-et-pki-en-entreprise/index.md) en détaille les étapes.

### 30.4 Vague 4 : ce qui ne peut pas migrer

Il restera des équipements définitivement incapables. On les isole, on place devant eux un relais qui parle les protocoles modernes, on leur donne une date de remplacement et un responsable qui signe le risque.

---


## Chapitre 31 — Pouvoir changer encore

### 31.1 L'agilité

Cette migration ne sera pas la dernière. L'**agilité cryptographique** est la capacité de changer d'algorithme sans reconstruire. Elle tient à des choix d'architecture.

- Appeler un **service** ou une bibliothèque par fonction, « sceller », « ouvrir », « signer », et non par algorithme.
- Écrire dans chaque donnée chiffrée la **version** du procédé et l'identifiant de la clé.
- Prévoir des champs de taille variable : une base qui réserve 64 octets à une signature devra être modifiée.
- Automatiser le renouvellement des certificats et des clés.
- Tenir une liste d'algorithmes autorisés, appliquée par la configuration.

Elle a un revers. Un protocole qui négocie librement peut être entraîné vers son option la plus faible. On garde donc une liste **courte**, et l'on retire réellement les anciens choix.

### 31.2 Les questions aux fournisseurs

- [ ] Quels algorithmes utilisez-vous, pour l'échange, la signature, le stockage ?
- [ ] Fournissez-vous une CBOM ?
- [ ] Quelle version prend en charge ML-KEM hybride ? À quelle date ?
- [ ] Et ML-DSA, pour les certificats et les mises à jour de votre produit ?
- [ ] Le matériel actuel suffira-t-il, ou faudra-t-il le remplacer ?
- [ ] Comment vos propres mises à jour sont-elles signées ?
- [ ] Le changement d'algorithme est-il un réglage, une mise à jour ou un nouveau contrat ?
- [ ] Quels calendriers suivez-vous : ANSSI, NIST, les deux ?

On se méfie des formules comme « prêt pour le quantique » ou « chiffrement de niveau militaire ». Une réponse utile contient un nom de norme, un paramètre, une version et une date.

---


## Chapitre 32 — Une feuille de route

| Période | Objectif | Preuve |
|---|---|---|
| **Janvier 2027** | Un responsable, un registre, la vague 1 commencée | Groupes 22 à 24 absents du balayage |
| **Mars 2027** | Aucune chaîne publique avec une autorité P-256 | Contrôle avant le 15 mars |
| **Juin 2027** | Inventaire des systèmes exposés et des données durables | Registre relu par les métiers |
| **Fin 2027** | Échange hybride sur tout ce qui est exposé ; plus de courbe de 256 bits **seule** | Mesure du trafic réel |
| **2028** | Tunnels, partenaires, sauvegardes ; pilote de signature | Partenaires listés, avec date |
| **2029 à 2030** | Autorités, identités, signature de code | Nouvelle racine en service |
| **Ensuite** | Équipements restants, retrait de l'ancien | Registre des exceptions vide |

On suit peu de chiffres : la part des connexions réellement négociées en hybride, le nombre d'algorithmes interdits encore visibles, la part des systèmes dont l'algorithme est **connu**, et le temps nécessaire pour remplacer une clé en urgence.

Un dernier conseil porte sur la communication. On ne dit pas à une direction que « tout le chiffrement est cassé ». On dit : « Nos données restent protégées aujourd'hui. Certaines doivent le rester trente ans. Pour celles-là, nous changeons la serrure maintenant. »

> **Fil rouge, épilogue**
>
> Printemps 2027. Le premier registre d'Inès compte 143 lignes. Vingt-six portent la mention « inconnu ». Son directeur trouve le chiffre inquiétant. Elle lui montre celui du 2 décembre : cent quarante-trois.
>
> Le tunnel du notaire est passé en hybride. Les dossiers sont en AES-256, comme on le lui avait dit douze fois, et leurs clés ne voyagent plus sous une enveloppe de 2015.
>
> À la machine à café, la question revient. « Est-ce que nos données sont protégées ? » Cette fois, elle ouvre le registre. « Voici avec quoi. Et voici la date à laquelle nous changerons. »

---
