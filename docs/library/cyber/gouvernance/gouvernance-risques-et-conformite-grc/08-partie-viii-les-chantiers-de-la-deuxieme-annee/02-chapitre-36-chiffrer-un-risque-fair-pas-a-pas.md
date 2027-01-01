---
title: 'Chapitre 36 — Chiffrer un risque : FAIR pas à pas'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 36.1 Ce que l'on cherche à obtenir

Le chapitre 7 a présenté FAIR en un paragraphe. Ce chapitre fait le calcul. Le but est de répondre à la question d'un directeur financier : combien ce risque nous coûte-t-il par an, et que gagne-t-on à dépenser 260 K€ pour le réduire ?

Une note de 1 à 4 ne permet pas cette réponse, puisqu'elle ne s'additionne pas et ne se compare pas à une dépense. Un chiffre unique n'est guère meilleur. « Un rançongiciel nous coûterait 1,4 M€ » paraît précis, alors que personne ne peut savoir si ce serait 400 K€ ou 4 M€. La méthode travaille donc avec des **fourchettes**, et rend en sortie une fourchette assortie d'une probabilité.

FAIR est aujourd'hui décrite par deux documents publics de The Open Group : l'un fixe le vocabulaire (*Risk Taxonomy*), l'autre la façon de conduire l'analyse (*Risk Analysis*)[^c36-fair].

## 36.2 Décomposer le risque

Le risque y est défini comme la fréquence probable et l'ampleur probable d'une perte future. On le découpe jusqu'à trouver des questions auxquelles quelqu'un sait répondre.

```mermaid
flowchart TB
    R["Risque<br/>perte par an, en euros"] --> F["Fréquence<br/>des pertes"]
    R --> M["Ampleur<br/>d'une perte"]
    F --> T["Fréquence<br/>des attaques"]
    F --> V["Part des attaques<br/>qui réussissent"]
    M --> P["Pertes directes"]
    M --> S["Pertes secondaires"]
```


- La **fréquence des attaques** est le nombre de fois où un acteur s'en prend réellement à l'actif pendant une année. Les journaux et les rapports sectoriels aident à l'estimer.
- La **part des attaques qui réussissent** dépend de la force de l'attaquant comparée à celle des défenses. FAIR l'appelle *vulnerability*, un mot qui n'a donc pas ici son sens habituel de « faille ».
- Les **pertes directes** sont subies par l'organisation elle-même : activité arrêtée, prestataires de réponse, matériel remplacé.
- Les **pertes secondaires** viennent de la réaction des autres : clients qui partent, pénalités contractuelles, sanction, procès. Elles ne se produisent pas à chaque fois, mais ce sont souvent les plus lourdes.

Si l'on ne sait pas découper la fréquence, on l'estime d'un bloc. L'objectif est de raisonner, pas de remplir toutes les cases.

## 36.3 Poser la question avec précision

Une analyse chiffrée porte sur un seul scénario, écrit en entier : *un groupe criminel chiffre les serveurs de la plateforme de Néoforma et la rend indisponible pour les hôpitaux*. « Le risque cyber » ne se chiffre pas, car on ne saurait pas quelles pertes y mettre.

On précise aussi ce que l'on exclut. Le vol de données, par exemple, fait l'objet d'un second calcul. Sans cette précaution, la même perte est comptée deux fois.

## 36.4 Estimer sans inventer

Chaque grandeur est estimée par trois valeurs : basse, la plus probable, haute. Les personnes interrogées craignent souvent de donner un chiffre. Trois techniques les aident.

La première part de l'absurde et resserre. « Un arrêt pourrait-il nous coûter 100 millions ? Non. 50 000 euros ? Non plus, c'est moins d'une demi-journée. » On avance ainsi jusqu'à des bornes que la personne n'ose plus déplacer. La deuxième consiste à demander un intervalle dont on serait **sûr à 90 %**, puis à vérifier cette assurance : préférerait-on parier sur l'intervalle ou sur une roue qui gagne neuf fois sur dix ? Quand la roue paraît plus attirante, l'intervalle est trop étroit. La troisième est de noter la source de chaque borne, car c'est elle que l'on discutera, et non le résultat.

Voici les estimations pour Néoforma, avant toute mesure.

| Grandeur | Basse | Probable | Haute | D'où vient l'estimation |
|---|---:|---:|---:|---|
| Chance que le scénario survienne dans l'année | 10 % | 20 % | 40 % | Incidents connus chez des éditeurs comparables, état des défenses à M0 |
| Arrêt d'activité et pénalités | 300 K€ | 900 K€ | 3 M€ | Chiffre d'affaires de 123 K€ par jour, clauses de disponibilité |
| Réponse et reconstruction | 80 K€ | 200 K€ | 500 K€ | Devis de deux prestataires qualifiés |
| Clients perdus | 50 K€ | 300 K€ | 2 M€ | Marge des vingt plus gros contrats, avis du directeur commercial |

Pour savoir si l'ordre de grandeur est raisonnable, on le confronte à des données extérieures. L'étude LUCY de l'AMRAE, établie à partir de contrats réels, montre qu'une ETI assurée contre le risque cyber en France souscrit en moyenne 4,2 M€ de garantie, avec une franchise de 91 000 € et une prime de 34 000 €[^c36-lucy]. Le marché considère donc qu'un sinistre de plusieurs millions est possible pour une entreprise de cette taille. Un calcul interne qui annoncerait 50 K€ ou 80 M€ devrait être revu.

## 36.5 Faire tourner la simulation

Multiplier entre elles les valeurs probables donnerait un seul chiffre et ferait disparaître les cas graves. On laisse plutôt l'ordinateur tirer au sort. Il imagine une année, choisit une valeur dans chaque fourchette, regarde si l'incident a lieu, additionne les pertes, puis recommence cent mille fois. Cette technique porte le nom de **simulation de Monte-Carlo**, d'après le casino. Aucun logiciel spécialisé n'est indispensable : le programme suivant fonctionne avec Python seul.

```python
import random, statistics as st
random.seed(2027)

def pert(bas, probable, haut):            # tirage dans une fourchette à trois points
    a = 1 + 4 * (probable - bas) / (haut - bas)
    b = 1 + 4 * (haut - probable) / (haut - bas)
    return bas + random.betavariate(a, b) * (haut - bas)

def annee(frequence, couts):              # pertes simulées sur une année
    proba = pert(*frequence)              # chance qu'un incident survienne dans l'année
    return sum(pert(*c) for c in couts) if random.random() < proba else 0

def eur(v):
    return f"{v:,.0f} €".replace(",", " ")

def simuler(nom, frequence, couts, n=100_000):
    pertes = sorted(annee(frequence, couts) for _ in range(n))
    sinistres = [p for p in pertes if p]
    print(f"{nom} : perte moyenne par an {eur(st.mean(pertes))}")
    print(f"  si l'incident survient : médiane {eur(st.median(sinistres))}, "
          f"un cas sur dix dépasse {eur(sinistres[int(.9 * len(sinistres))])}")
    print(f"  chance de perdre plus de 1 M€ dans l'année : {sum(p > 1e6 for p in pertes) / n:.1%}")

avant = [(300e3, 900e3, 3e6), (80e3, 200e3, 500e3), (50e3, 300e3, 2e6)]   # arrêt, réponse, clients
apres = [(60e3, 200e3, 900e3), (60e3, 150e3, 350e3), (20e3, 100e3, 900e3)]
simuler("Avant", (0.10, 0.20, 0.40), avant)
simuler("Après", (0.04, 0.10, 0.20), apres)
```


La fonction `pert` tire un nombre entre la valeur basse et la valeur haute, en tombant plus souvent près de la valeur probable. La seconde série de fourchettes décrit la situation après le plan de traitement du chapitre 8 : l'intrusion devient plus rare et l'arrêt plus court, puisque les sauvegardes sont isolées et testées. Le programme affiche :

```text
Avant : perte moyenne par an 412 681 €
  si l'incident survient : médiane 1 880 147 €, un cas sur dix dépasse 2 709 930 €
  chance de perdre plus de 1 M€ dans l'année : 20.7%
Après : perte moyenne par an 71 525 €
  si l'incident survient : médiane 661 180 €, un cas sur dix dépasse 962 814 €
  chance de perdre plus de 1 M€ dans l'année : 0.8%
```


![Répartition des pertes simulées avant et après les mesures](../../../../assets/gouvernance-risques-et-conformite-grc-36-pertes-avant-apres.svg)

*Sur cent années simulées, combien ne coûtent rien, et combien coûtent plus d'un million. Valeurs calculées par le programme ci-dessus.*

## 36.6 Lire le résultat et le présenter

La **perte moyenne par an** se comprend comme une prime d'assurance théorique : si l'on vivait un très grand nombre d'années identiques, l'incident coûterait environ 410 K€ par an avant les mesures, et 70 K€ après. Aucune année réelle ne ressemble à cette moyenne. La plupart ne coûtent rien, et une sur cinq coûte très cher. C'est pourquoi on donne toujours les deux autres chiffres : ce que coûte l'incident quand il survient, et la chance de dépasser un seuil qui compte pour la direction. Ici, la probabilité de perdre plus d'un million dans l'année passe de 21 % à moins de 1 %.

Le plan de traitement coûte 80 K€ d'investissement et 60 K€ par an, soit 260 K€ sur trois ans. Il évite en moyenne 340 K€ de pertes par an, soit environ 1 M€ sur la même période. L'arbitrage devient lisible par quelqu'un qui n'a jamais entendu parler d'EDR.

On présente le résultat arrondi. Écrire « 412 681 € » laisserait croire à une mesure, alors que toutes les entrées sont des estimations. « De l'ordre de 400 K€ par an » est plus honnête et plus convaincant.

## 36.7 Ce que la méthode ne fait pas

Trois limites doivent figurer dans la présentation. Le résultat ne vaut que ce que valent les fourchettes, et il faut les montrer. Certaines pertes ne se traduisent pas en euros : un patient dont l'opération est reportée ou dont la maladie est rendue publique ne se compense pas par une ligne de tableur, et ce critère reste traité à part. Enfin, le calcul compare des options, il ne prédit pas l'avenir.

Une dernière vérification évite les discussions stériles. On modifie chaque hypothèse une par une et l'on regarde si la **décision** change. Si le plan reste rentable même en divisant la fréquence par deux, il est inutile de débattre pendant une heure de sa valeur exacte. Si la conclusion bascule, on sait quelle donnée mérite une recherche.

[^c36-fair]: The Open Group, [Risk Taxonomy (O-RT)](https://pubs.opengroup.org/security/o-rt) et [Risk Analysis (O-RA)](https://pubs.opengroup.org/security/o-ra) ; FAIR Institute, [What is FAIR](https://www.fairinstitute.org/what-is-fair).
[^c36-lucy]: AMRAE, [LUCY, Lumière sur la cyberassurance, édition 2026](https://www.amrae.fr/sites/default/files/public/2026-06/AMRAE_LUCY_2026_FR_Hdef.pdf), données de 2025. L'étude classe comme ETI les entreprises de 50 M€ à 1 Md€ de chiffre d'affaires ; Néoforma se situe juste en dessous.

---
