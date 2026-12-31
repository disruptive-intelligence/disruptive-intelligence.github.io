---
title: Chapitre 19 — Qualifier les sources et recouper
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie V — Renseignement et analyse
  - index.md
---

## 19.1 Deux questions séparées

Face à une information, on se pose deux questions qu'il faut tenir éloignées. **La source est-elle fiable ?** **Cette information est-elle crédible ?** Une excellente source peut se tromper. Une mauvaise source peut dire vrai.

Le renseignement utilise depuis longtemps une double échelle, une lettre pour la source, un chiffre pour l'information. En voici une adaptation simple.

| Source | Sens | Information | Sens |
|---|---|---|---|
| A | Totalement fiable | 1 | Confirmée par une origine indépendante |
| B | Généralement fiable | 2 | Probablement vraie |
| C | Assez fiable | 3 | Peut-être vraie |
| D | Peu fiable | 4 | Douteuse |
| E | Non fiable | 5 | Improbable |
| F | Fiabilité inconnue | 6 | Impossible à juger |

Le **F** et le **6** sont les cotes les plus honnêtes, et les plus évitées. Un débutant préfère écrire C3, qui paraît prudent. Mais C3 affirme que l'on a examiné la source. F6 dit que l'on ne sait pas encore.

## 19.2 Coter un dossier de personne

| Élément | Source | Information | Raison |
|---|---|---|---|
| Diplôme (DOC-003) | A | 1 | L'école répond elle-même, et la copie concorde |
| Date de nomination (DOC-006) | B | 1 | Employeur, corroboré par le colloque |
| Démission de Cobaltine (DOC-009) | B | 1 | Société, corroborée par le registre |
| « Directeur depuis 2021 » (DOC-001) | C | 4 | Déclaration contredite par deux pièces |
| Contact « pour un cabinet étranger » | F | 6 | Identité du contact inconnue |

Notez la quatrième ligne. La **personne** reçoit C pour *cette* information, parce qu'elle a intérêt à se présenter avantageusement. Cela ne la rend pas menteuse. On évalue une position, et non une valeur morale. Pour la situation de son conjoint, la même personne mérite B : elle a parlé contre son intérêt immédiat.

## 19.3 Compter les origines

Le chapitre 7 a énoncé le principe. En voici l'application. Le petit programme suivant remonte chaque source jusqu'à celle qu'elle recopie, puis compte les origines réellement différentes.

```python
"""Compte les origines indépendantes d'une information, et non le nombre de sources qui la répètent."""

SOURCES = {
    # source : (information, reprend quelle source ?)
    "Registre national": ("Martin a cessé de présider Cobaltine", None),
    "Annuaire des entreprises": ("Martin a cessé de présider Cobaltine", "Registre national"),
    "Site d'informations légales": ("Martin a cessé de présider Cobaltine", "Annuaire des entreprises"),
    "Procès-verbal d'assemblée": ("Martin a cessé de présider Cobaltine", None),
    "Actes du colloque 2022": ("Martin est responsable des essais", None),
    "Attestation d'Arcadine": ("Martin est responsable des essais", None),
    "Article en ligne": ("Cobaltine double ses effectifs", "Communiqué de Cobaltine"),
    "Blog spécialisé": ("Cobaltine double ses effectifs", "Article en ligne"),
    "Communiqué de Cobaltine": ("Cobaltine double ses effectifs", None),
}

def origine(source):
    parent = SOURCES[source][1]
    return source if parent is None else origine(parent)

tableau = {}
for source, (information, _) in SOURCES.items():
    tableau.setdefault(information, []).append(origine(source))

for information, origines in tableau.items():
    uniques = sorted(set(origines))
    print(f"{information}\n   {len(origines)} sources, {len(uniques)} origine(s) : {', '.join(uniques)}")
```


```text
Martin a cessé de présider Cobaltine
   4 sources, 2 origine(s) : Procès-verbal d'assemblée, Registre national
Martin est responsable des essais
   2 sources, 2 origine(s) : Actes du colloque 2022, Attestation d'Arcadine
Cobaltine double ses effectifs
   3 sources, 1 origine(s) : Communiqué de Cobaltine
```


Le premier résultat contient quatre sources, mais **deux** origines. Le troisième paraît solide avec ses trois publications, et il ne repose que sur un communiqué. On remplit la colonne « reprend quelle source ? » à la main, en lisant. C'est ce travail de lecture qui a de la valeur, bien plus que le calcul.

Une subtilité mérite réflexion. Le registre et le procès-verbal sont-ils vraiment indépendants ? Le registre a été mis à jour **grâce** au procès-verbal, déposé par la société. Ce sont deux documents, mais une seule volonté. L'attestation d'un employeur et les actes d'un colloque offrent une indépendance plus nette. L'indépendance n'est donc pas un oui ou un non. On l'explique en une phrase.

## 19.4 Une déclaration de la personne est-elle une source ?

Oui, et une source précieuse. Elle connaît sa vie mieux que quiconque. On la place simplement dans une catégorie à part : **déclaré**. Une déclaration précise, vérifiable et désavantageuse a plus de poids qu'une déclaration vague et flatteuse.

On évite un cercle fréquent. Le candidat affirme avoir dirigé un projet. Un article le confirme. On découvre que l'article est un entretien avec le candidat. La confirmation n'en est pas une. Il s'est cité lui-même.

## 19.5 Quand deux bonnes sources se contredisent

On ne tranche pas à l'instinct. On suit un ordre. Parlent-elles de la **même chose** ? Le registre parlait d'un dépôt, le procès-verbal d'une démission. Parlent-elles du **même moment** ? Emploient-elles le **même mot** dans le même sens ? L'une a-t-elle **copié** une erreur ? Enfin, qui était **le mieux placé** pour savoir ?

La majorité des contradictions disparaissent aux trois premières questions. Celles qui demeurent se disent dans le rapport. On peut parfaitement écrire : « ces deux sources sont incompatibles et nous n'avons pas pu les départager ».

## 19.6 Exercice

**Mission.** L'information à qualifier : « Adèle Montreuil a quitté la société Ortensia à la suite d'un conflit. » Sources : (a) un message anonyme reçu par le service ; (b) un ancien collègue, qui dit l'avoir appris d'un ami ; (c) un site d'avis où un inconnu écrit « ambiance horrible, même la directrice est partie » ; (d) un certificat de travail avec une date de fin ; (e) un communiqué d'Ortensia remerciant Adèle « pour son engagement ». Cotez, comptez les origines, concluez.

**Corrigé.** (a) F6. (b) C ou D pour la source, 6 pour l'information : elle provient d'un tiers inconnu. (c) F6. Le site ne nomme personne. (d) A1 pour la date de départ, muet sur la raison. (e) B pour l'existence du départ ; un remerciement public ne prouve ni l'entente, ni le conflit. **Trois** sources évoquent un conflit et aucune n'est exploitable. Peut-être (a), (b) et (c) ont-elles la même origine : on n'en sait rien.

**Conclusion.** « Départ confirmé au 30 avril 2024. Aucune source exploitable sur ses raisons, sans rapport avec le mandat. » Le mot « conflit » ne figure pas au rapport, même précédé de « il semblerait ». L'écrire suffirait à le faire exister.
