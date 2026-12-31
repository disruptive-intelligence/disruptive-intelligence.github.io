---
title: Chapitre 20 — Formuler et tester des hypothèses
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie V — Renseignement et analyse
  - index.md
---

## 20.1 Pourquoi plusieurs hypothèses

Une hypothèse unique attire tout à elle. Chaque élément nouveau semble la confirmer, parce que l'on ne se demande pas s'il conviendrait aussi bien à une autre. Il en faut au moins **trois**, dont une innocente et une qui met en cause l'organisation elle-même.

Une bonne hypothèse remplit trois conditions. Elle explique les faits connus. Elle **interdit** quelque chose : si elle est vraie, on ne devrait pas trouver tel élément. Elle peut être vérifiée par des moyens autorisés. « Il cache quelque chose » échoue aux deux dernières.

## 20.2 L'oubli du complément de prix

Alexandre Martin a déclaré n'avoir plus aucun lien avec Cobaltine. L'acte de cession prévoit des versements jusqu'en 2028. Comment l'expliquer ?

H1 : il a oublié de bonne foi. H2 : il y a pensé, l'a jugé sans importance et n'a rien dit. H3 : il a voulu le cacher. H4 : il ne reste en réalité aucun intérêt, la clause étant sans effet.

L'instinct pousse vers H3, parce que c'est l'histoire la plus frappante. On procède autrement : on dresse la liste des éléments et l'on se demande, pour chacun, ce qu'il **contredit**.

```python
"""Quatre hypothèses sur l'oubli du complément de prix : ce que chaque élément contredit.

Chaque élément : libellé, fiabilité de 1 à 3, contradiction avec H1, H2, H3, H4
(0 aucune, 1 gêne, 2 forte)."""

HYPOTHESES = {
    "H1": "Oubli de bonne foi",
    "H2": "Intérêt jugé sans importance et passé sous silence",
    "H3": "Dissimulation volontaire",
    "H4": "Aucun intérêt restant",
}

ELEMENTS = [
    ("L'acte prévoit des versements jusqu'en 2028", 3, (0, 0, 0, 2)),
    ("Le formulaire ne posait aucune question sur les avantages à venir", 3, (0, 0, 1, 0)),
    ("Acte remis le lendemain, sans relance", 3, (0, 0, 2, 0)),
    ("Premier versement prévu en juin 2026, donc rien encore perçu", 3, (0, 1, 0, 0)),
    ("Il a déclaré spontanément deux autres situations", 2, (0, 1, 2, 0)),
    ("Il a paru gêné pendant l'entretien", 1, (0, 0, 0, 0)),
]

def total(elements):
    return [sum(fiabilite * notes[i] for _, fiabilite, notes in elements) for i in range(4)]

for (code, nom), points in sorted(zip(HYPOTHESES.items(), total(ELEMENTS)), key=lambda x: x[1]):
    print(f"{code} {nom:<52} contradictions : {points}")

print("\nÉcart entre H1 et H2 si l'on retire un élément :")
for rang, (nom, _, _) in enumerate(ELEMENTS):
    t = total(ELEMENTS[:rang] + ELEMENTS[rang + 1:])
    print(f"  {t[1] - t[0]:2d}  sans : {nom}")
```


```text
H1 Oubli de bonne foi                                   contradictions : 0
H2 Intérêt jugé sans importance et passé sous silence   contradictions : 5
H4 Aucun intérêt restant                                contradictions : 6
H3 Dissimulation volontaire                             contradictions : 13

Écart entre H1 et H2 si l'on retire un élément :
   5  sans : L'acte prévoit des versements jusqu'en 2028
   5  sans : Le formulaire ne posait aucune question sur les avantages à venir
   5  sans : Acte remis le lendemain, sans relance
   2  sans : Premier versement prévu en juin 2026, donc rien encore perçu
   3  sans : Il a déclaré spontanément deux autres situations
   5  sans : Il a paru gêné pendant l'entretien
```


H4 tombe devant une seule pièce, mais une pièce décisive : l'acte prévoit bien des versements. H3 est contredite par trois éléments. H2 est seulement affaiblie, par deux indices légers. Le second tableau le confirme : si l'on retire l'un ou l'autre de ces indices, l'écart entre H1 et H2 se réduit nettement. L'avance de H1 repose donc sur peu de chose.

L'analyste ne conclut donc pas « il a oublié ». Elle écrit : « La dissimulation volontaire n'est pas soutenue par les éléments réunis. Nous ne pouvons pas distinguer avec certitude un oubli d'une mauvaise appréciation de l'importance de la clause. » Cette phrase est moins satisfaisante. Elle est vraie, et la mesure proposée est la même dans les deux cas.

## 20.3 Lire les éléments qui ne disent rien

« Il a paru gêné » porte zéro partout. Une personne honnête et une personne malhonnête sont toutes deux gênées lorsqu'on leur montre une erreur. L'élément n'apporte rien. On l'inscrit quand même au tableau, **pour montrer qu'il ne compte pas**. Sans cela, il reviendrait dans la discussion sous la forme : « et en plus, il était gêné. »

## 20.4 Les limites du tableau

Les chiffres sont des jugements déguisés en nombres. Un autre analyste mettrait peut-être 1 là où l'on a mis 2. Le tableau vaut par la discussion qu'il oblige à avoir. Il est donc rempli **par deux personnes séparément**, puis comparé.

Une hypothèse sans contradiction n'est pas démontrée. Peut-être n'a-t-on simplement rien cherché contre elle. Face à H1, Salomé se pose la question inverse : qu'est-ce qui la détruirait ? Un courriel de janvier 2026 où le candidat évoquerait son versement à venir. Elle n'a ni le moyen, ni le droit de le chercher. Elle l'inscrit parmi les **limites**.

Le tome III reprend cette méthode dans une enquête où les conséquences sont plus lourdes. On y voit comment elle disculpe un innocent que tout semblait désigner.

## 20.5 Les biais qui guettent

| Biais | Manifestation dans un dossier de personne | Parade |
|---|---|---|
| Confirmation | On ne cherche que ce qui conforte la première impression | Écrire ce qui la contredirait |
| Ancrage | La première information reçue colore toutes les autres | Relire le dossier dans l'ordre inverse |
| Halo | Un diplôme prestigieux fait croire le reste | Coter chaque pièce séparément |
| Similitude | On fait confiance à qui nous ressemble | Mêmes questions pour tous |
| Accumulation | Cinq détails anodins paraissent un faisceau | Demander ce que vaut chacun seul |
| Rétrospection | Après un incident, tout paraissait évident | Conserver les raisons écrites à l'époque |

Le biais de similitude agit fortement dans les métiers de sécurité, où l'on recrute souvent des parcours voisins du sien. Un candidat dont l'histoire est inhabituelle demande plus de questions, parce qu'on la connaît mal. Cela ne le rend pas plus risqué.

## 20.6 Trois techniques pour se contredire

**L'autopsie imaginaire.** On suppose que l'on est dans deux ans et que la conclusion s'est révélée fausse. On écrit en dix minutes l'histoire de cette erreur. « Nous avions cru que la clause était le seul avantage restant. Il existait un second accord, que personne n'avait demandé. » On cherche ensuite si une question permettrait d'écarter ce récit. Salomé ajoute ainsi : « Existe-t-il un autre document lié à cette cession ? » La réponse est la garantie donnée à l'acquéreur, sans effet financier.

**L'inversion.** On imagine la même pièce dans le dossier d'une personne que l'on admire. L'interprétation change-t-elle ? Si oui, elle dépendait de la personne et non de la pièce.

**Le tri par diagnostic.** On classe les éléments selon leur capacité à **départager** les hypothèses, et non selon leur importance apparente. L'acte remis le lendemain départage beaucoup. Le montant de la cession, très commenté, ne départage rien. Le cours [Red teaming analytique](../../../cti/red-teaming-analytique/index.md) développe ces méthodes et plusieurs autres.

## 20.7 Exercice

**Mission.** Une ingénieure, Soline Achard, a déclaré « aucune activité secondaire ». Vous disposez de cinq éléments. 1 : un site présente « Soline Achard, formatrice », sans date. 2 : le nom de domaine a été renouvelé cette année. 3 : le registre indique la cessation de sa micro-entreprise en 2022. 4 : une archive montre que le site était identique en 2020. 5 : une participante écrit en 2025 « merci à Soline pour cette formation ». Posez quatre hypothèses, testez-les et dites quelle vérification les départage.

**Corrigé possible.** H1 : l'activité a cessé en 2022 et le site a été laissé en ligne. H2 : l'activité continue sans être déclarée. H3 : il s'agit de formations données pour son employeur actuel. H4 : c'est une homonyme. L'élément 2 ne départage rien, car un renouvellement est souvent automatique. Les éléments 3 et 4 soutiennent H1. L'élément 5 contredit H1, mais il s'accorde avec H2 et H3, et peut-être H4.

La vérification la plus efficace n'est pas en ligne. On demande à Soline : « Avez-vous donné des formations en 2025, et dans quel cadre ? » Elle répond que son employeur l'envoie former des clients. Le service des ressources humaines confirme. **H3** l'emporte. Elle peut mettre à jour son vieux site.

**Évaluation du risque.** Aucun conflit. Une recommandation légère sur le site, qui crée une confusion. Une copie qui s'arrête à « elle a menti » a pris l'élément 5 pour une preuve.
