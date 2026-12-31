---
title: Chapitre 9 — Identifier sans se tromper
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — La méthode
  - index.md
---

L'erreur d'identité est la plus banale et la plus grave. On écarte un partenaire honnête parce qu'il porte le nom d'un escroc, ou l'on valide une société qui a emprunté celui d'une autre. Avant toute analyse, on doit pouvoir dire : **c'est bien celle-là**.

## 9.1 Une société

Une dénomination ne suffit jamais. Il peut exister vingt sociétés au même nom. On retient le **numéro d'immatriculation**, le pays, la forme juridique et la date de création. En France, le SIREN identifie l'entreprise et le SIRET l'établissement. À l'échelle mondiale, l'identifiant LEI à vingt caractères désigne sans ambiguïté les entités actives sur les marchés financiers, et sa base est gratuite.

On vérifie ensuite que la personne en face représente bien cette société. L'usurpation est fréquente : l'escroc reprend le nom, le numéro et l'adresse d'une vraie entreprise, avec un nom de domaine qui en diffère d'une lettre. Les données légales sont donc toutes exactes. Seuls le domaine, le téléphone et le compte bancaire trahissent. On rappelle toujours au numéro trouvé indépendamment.

## 9.2 Une personne

Un nom et un prénom ne désignent personne. On cherche au moins deux éléments concordants de plus : année de naissance, nationalité, ville, fonction, parcours. Les noms transcrits d'un autre alphabet ont plusieurs orthographes légitimes. Certaines cultures inversent nom et prénom, ou n'utilisent pas de nom de famille. Une femme peut apparaître sous son nom de naissance ou d'usage.

La règle est stricte : **une correspondance de nom est une piste, jamais un résultat**. Tant qu'un second élément ne la confirme pas, on écrit « homonyme possible, non confirmé ». Cette prudence protège la personne et protège l'enquêteur.

## 9.3 Atelier : rapprocher des noms d'une liste

Le petit programme suivant montre ce qui se passe dans un outil de filtrage. Il compare des noms de tiers à une liste fictive. Avant de comparer, il **normalise** : il retire les accents, met en minuscules, ignore la forme juridique, trie les mots et remplace quelques variantes d'écriture. Il calcule ensuite une ressemblance entre 0 et 1.

```python
import unicodedata, re
from difflib import SequenceMatcher

LISTE = [("L-01", "Ivo Radan", "1968"), ("L-02", "Mohamed El Khatib", "1975"),
         ("L-03", "Vostok Marine Trading LLC", "")]
TIERS = [("Radan Ivo", "1968"), ("Ivo Raden", ""), ("Muhammad Al-Khatib", "1991"),
         ("Vostok Marine Trading", ""), ("Hélène Vasseur", "1980")]
FORMES = {"llc", "ltd", "sa", "sas", "sarl", "gmbh", "inc"}
VARIANTES = {"muhammad": "mohamed", "mohammed": "mohamed", "al": "el"}

def cle(nom):
    n = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode().lower()
    mots = [VARIANTES.get(m, m) for m in re.findall(r"[a-z0-9]+", n)]
    return " ".join(sorted(m for m in mots if m not in FORMES))

def score(a, b):
    return SequenceMatcher(None, cle(a), cle(b)).ratio()

for seuil in (0.95, 0.80):
    print(f"--- seuil {seuil:.2f}")
    for nom, ne in TIERS:
        for ident, cite, annee in LISTE:
            s = score(nom, cite)
            if s >= seuil:
                avis = "date différente" if ne and annee and ne != annee else \
                       "date concordante" if ne and annee else "à compléter"
                print(f"{nom:<24} {ident}  {s:.2f}  {avis}")
```


Son exécution donne ceci.

```text
--- seuil 0.95
Radan Ivo                L-01  1.00  date concordante
Muhammad Al-Khatib       L-02  1.00  date différente
Vostok Marine Trading    L-03  1.00  à compléter
--- seuil 0.80
Radan Ivo                L-01  1.00  date concordante
Ivo Raden                L-01  0.89  à compléter
Muhammad Al-Khatib       L-02  1.00  date différente
Vostok Marine Trading    L-03  1.00  à compléter
```


Trois leçons s'en dégagent. Muhammad Al-Khatib obtient la note maximale alors que l'année de naissance le met probablement hors de cause : **le score mesure la ressemblance des noms, pas l'identité des personnes**. Avec un seuil élevé, « Ivo Raden » disparaît sans bruit, alors qu'il peut s'agir d'une simple faute de frappe. Abaisser le seuil le fait apparaître, au prix d'alertes plus nombreuses à traiter. Il n'existe donc pas de bon réglage universel. Il y a un réglage choisi, justifié par écrit et testé sur des cas connus.
