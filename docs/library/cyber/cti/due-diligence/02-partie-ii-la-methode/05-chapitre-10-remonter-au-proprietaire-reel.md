---
title: Chapitre 10 — Remonter au propriétaire réel
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — La méthode
  - index.md
---

Une société est un nom sur un registre. Derrière, il y a toujours des personnes qui décident et qui encaissent. On les appelle les **bénéficiaires effectifs**. Les trouver est souvent la partie la plus utile du travail, et la plus résistante.

## 10.1 Deux critères : détenir et contrôler

En droit français, le bénéficiaire effectif est la personne physique qui détient plus de 25 % du capital ou des droits de vote, ou qui exerce par un autre moyen un pouvoir de contrôle. À partir du **10 juillet 2027**, le règlement européen harmonisera la règle : le seuil sera de **25 % ou plus**, et la Commission pourra l'abaisser pour certaines catégories de sociétés à risque, en principe jusqu'à 15 % au maximum.[^amlr]

Le seuil ne doit pas hypnotiser. Une personne qui détient 24,9 % et nomme le directeur, prête l'argent et possède les locaux contrôle la société sans apparaître. On examine donc aussi les pactes d'actionnaires, les prêts, les procurations, les liens familiaux et la question toute simple : qui prend les décisions ?

## 10.2 Où chercher

En France, le registre des bénéficiaires effectifs n'est plus public depuis le 31 juillet 2024. Il reste ouvert aux autorités, aux professions soumises à la lutte contre le blanchiment, et à toute personne qui justifie d'un **intérêt légitime**. Une entreprise peut ainsi demander l'accès aux données d'un futur cocontractant pour remplir ses obligations.[^rbe] Le guide de l'AFA précise que les sociétés soumises à l'article 17 disposent d'une case dédiée dans le formulaire de l'INPI.[^afa-guide-4] Un décret d'avril 2026 a réorganisé ces accès et créé un certificat valable trois ans pour certains demandeurs.

À l'étranger, on combine le registre local, les comptes consolidés, les documents boursiers, les brevets, les marchés publics et la presse économique. Les fuites de données publiées par les consortiums de journalistes donnent des pistes, jamais des preuves : figurer dans une base de sociétés offshore n'est pas illégal en soi.

Le plus simple est encore de demander. On réclame un **organigramme de détention signé**, jusqu'aux personnes physiques, avec les pourcentages à chaque étage. On vérifie ensuite ce que l'on peut. Un partenaire honnête sait dessiner ce schéma en dix minutes.

## 10.3 Atelier : suivre les étages

Voici la structure de détention de Kestrel, telle que les vendeurs l'ont remise. Kestrel SAS appartient entièrement à Kestrel Holding. Trois associés se partagent la holding, et l'un d'eux est une société étrangère.

```csv
detenu,detenteur,part
Kestrel SAS,Kestrel Holding,100
Kestrel Holding,Paul Astier,34
Kestrel Holding,Fonds Lancelot,26
Kestrel Holding,Marlow Invest Ltd,40
Marlow Invest Ltd,Ivo Radan,60
Marlow Invest Ltd,Paul Astier,20
Marlow Invest Ltd,Trust Bellevue,20
```


```mermaid
flowchart TB
    I["Ivo Radan"] -->|60 %| M["Marlow Invest Ltd"]
    P["Paul Astier"] -->|20 %| M
    T["Trust Bellevue"] -->|20 %| M
    M -->|40 %| H["Kestrel Holding"]
    P -->|34 %| H
    F["Fonds Lancelot"] -->|26 %| H
    H -->|100 %| K["Kestrel SAS"]
```


Le programme parcourt chaque chemin et multiplie les pourcentages. Il applique aussi une seconde règle, dite **en cascade**, dont on verra l'usage au chapitre 20.

```python
import csv
from collections import defaultdict
from fractions import Fraction

CIBLE = "Kestrel SAS"
LISTES = {"Ivo Radan"}                 # noms confirmés sur une liste de gel
liens = defaultdict(dict)
for l in csv.DictReader(open("detention.csv", encoding="utf-8")):
    liens[l["detenu"]][l["detenteur"]] = Fraction(l["part"]) / 100

def remonter(societe, part=Fraction(1), chemin=()):
    """Rend chaque détenteur final avec sa part, chemin par chemin."""
    if societe in chemin:
        raise ValueError("participation croisée : " + " > ".join(chemin + (societe,)))
    if societe not in liens:
        yield societe, part, chemin
        return
    for detenteur, p in liens[societe].items():
        yield from remonter(detenteur, part * p, chemin + (societe,))

totaux = defaultdict(Fraction)
for final, part, chemin in remonter(CIBLE):
    totaux[final] += part
for nom, part in sorted(totaux.items(), key=lambda t: -t[1]):
    print(f"{nom:<16} {float(part):6.1%}")
print(f"{'total':<16} {float(sum(totaux.values())):6.1%}")

def tenue(societe):
    """Règle en cascade : une société tenue à 50 % ou plus compte à son tour."""
    if societe in LISTES:
        return True
    return sum(p for d, p in liens.get(societe, {}).items() if tenue(d)) >= Fraction(1, 2)

for societe in liens:
    print(f"{societe:<18} détenue à 50 % ou plus par une personne listée : {'OUI' if tenue(societe) else 'non'}")
```


```text
Paul Astier       42.0%
Fonds Lancelot    26.0%
Ivo Radan         24.0%
Trust Bellevue     8.0%
total            100.0%
Kestrel SAS        détenue à 50 % ou plus par une personne listée : non
Kestrel Holding    détenue à 50 % ou plus par une personne listée : non
Marlow Invest Ltd  détenue à 50 % ou plus par une personne listée : OUI
```


En multipliant, Ivo Radan ne possède que 24 % de Kestrel. Il passe donc sous le seuil de 25 %, et un outil automatique l'ignorerait. Regardons maintenant qui **vote**. Radan contrôle Marlow à 60 %. Il décide donc seul de l'usage des 40 % de voix que Marlow détient dans la holding. C'est le premier bloc de l'assemblée, devant Paul Astier et ses 34 % directs. L'homme invisible du calcul est peut-être celui qui choisit le directeur.

Autre question laissée ouverte : qui se trouve derrière le Trust Bellevue ? Un trust n'a pas d'actionnaires. Il faut identifier celui qui l'a constitué, celui qui le gère, et ceux qui en profitent.

> **Fil rouge — JALON**
> Les vendeurs de Kestrel ont annoncé trois associés « bien connus ». Maud pose donc deux questions par écrit : qui est M. Radan, et qui sont les bénéficiaires du trust ? La réponse met neuf jours à venir. Le délai, déjà, l'intéresse. Le nom de Radan donnera lieu à une recherche approfondie au chapitre 20.

[^amlr]: [Règlement (UE) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj/fra), articles 51 et suivants, applicable au 10 juillet 2027.
[^rbe]: Infogreffe, [*Registre des bénéficiaires effectifs : les conditions d'accès évoluent*](https://www.infogreffe.fr/actualites/registre-des-beneficiaires-effectifs---les-conditions-d-acces-evoluent), et WebLex, [présentation du décret de 2026](https://www.weblex.fr/weblex-actualite/registre-des-beneficiaires-effectifs-un-acces-reglemente).
[^afa-guide-4]: Agence française anticorruption, [*Évaluation des tiers au regard du risque de corruption en entreprise*](https://www.agence-francaise-anticorruption.gouv.fr/toutes-les-ressources/guide-evaluation-des-tiers-au-regard-du-risque-de-corruption-en-entreprise), fiches pratiques, 8 septembre 2026.
