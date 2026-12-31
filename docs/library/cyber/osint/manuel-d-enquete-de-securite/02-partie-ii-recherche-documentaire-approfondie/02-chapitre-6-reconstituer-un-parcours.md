---
title: Chapitre 6 — Reconstituer un parcours
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie II — Recherche documentaire approfondie
  - index.md
---

Un parcours est une suite de périodes. On vérifie chacune, puis l'on regarde comment elles s'enchaînent. Le but n'est pas de prendre quelqu'un en défaut. Il est de pouvoir écrire, pour chaque ligne : « confirmé par telle pièce », « expliqué par la personne » ou « non vérifié ».

## 6.1 Trois couches de parcours

On distingue trois versions, que l'on ne fusionne jamais.

La couche **déclarée** vient de la personne : curriculum vitæ, questionnaire, entretien. La couche **documentée** vient d'un tiers qui était là : employeur, école, registre. La couche **publique** vient de ce qui a été publié à l'époque : organigramme, communiqué, actes de colloque.

Les trois diffèrent presque toujours un peu. Un curriculum vitæ arrondit les dates. Une attestation cite l'intitulé administratif du poste. Un communiqué annonce une nomination avant qu'elle ne soit effective. Ces écarts sont normaux. L'analyste s'intéresse à ceux qui changeraient l'appréciation du dossier.

## 6.2 Vérifier un diplôme

On demande la confirmation à l'**émetteur**, avec l'accord ou au moins l'information de la personne. Une école confirme en général trois éléments : l'existence du diplôme, son intitulé et sa date. On utilise les coordonnées trouvées sur le site officiel de l'établissement, jamais celles imprimées sur la copie.

Plusieurs bases publiques complètent la vérification. La **Commission des titres d'ingénieur** recense les écoles habilitées à délivrer le titre. **France compétences** tient le répertoire national des certifications. Le site **theses.fr** recense les thèses soutenues en France. Ces bases confirment qu'un titre **existe**. Elles ne confirment pas qu'une personne le détient, sauf pour une thèse nominative.

Pour un titre étranger, on vérifie que l'établissement existe, qu'il était autorisé à délivrer ce titre à cette date, puis on interroge son service des diplômes. Un établissement fermé ou un pays en guerre peuvent rendre la réponse impossible. On écrit alors « vérification impossible, pour telle raison », et l'on évalue autrement la compétence.

> **DOC-003.** L'École d'ingénieurs du Ponant répond le 22 janvier : « Nous confirmons la délivrance du diplôme d'ingénieur à M. Alexandre Martin le 25 septembre 2015. » Elle n'envoie pas les notes. Salomé ne les a pas demandées.

## 6.3 Vérifier un emploi

Le **certificat de travail** est la pièce de base. L'employeur doit le remettre à la fin du contrat, avec les dates d'entrée et de sortie et la nature des emplois occupés. Il ne dit rien du motif de départ, et c'est voulu.

Si un doute subsiste, on interroge le service des ressources humaines par le standard ou une adresse publiée. On pose des questions fermées : ces dates sont-elles exactes, cet intitulé est-il exact ? On ne demande ni appréciation personnelle, ni raison du départ, ni état de santé. Une réponse évasive comme « nous préférons ne rien dire » n'a aucune valeur négative. Beaucoup d'entreprises refusent toute référence par principe.

Une société disparue pose une difficulté classique. On cherche alors le registre, qui conserve la trace de son existence, puis les bulletins de paie ou le contrat que la personne veut bien présenter, en masquant les montants.

## 6.4 Le parcours à l'étranger

Un séjour à l'étranger se vérifie comme les autres, avec plus de patience. Les certificats de travail obligatoires n'existent pas partout. Les titres n'ont pas la même portée. Les dates peuvent suivre un autre calendrier, ou s'écrire dans l'ordre mois, jour, année : le « 03/04/2019 » d'une lettre américaine désigne le 4 mars.

On commence par l'**organisme**. Existait-il à cette date, sous ce nom, dans quel registre ? Beaucoup de pays mettent un registre des sociétés en ligne. Le portail européen e-Justice permet de chercher une entreprise dans les registres des États membres. Le Royaume-Uni publie gratuitement les fiches et les dépôts de ses sociétés. Une université se retrouve sur le site de l'autorité qui l'accrédite, et jamais seulement sur le sien.

On demande ensuite une confirmation, en anglais ou dans la langue du pays, avec une phrase courte et des cases à cocher. Une réponse peut demander un mois. Si elle ne vient pas, on indique les démarches effectuées. **L'absence de réponse d'un pays n'est pas un défaut de la personne.** Une ancienne salariée d'une entreprise détruite par une guerre ne produira pas de certificat, et le lui reprocher serait absurde. On s'appuie alors sur des éléments indirects : contrats, publications, références, travaux qu'elle sait expliquer.

## 6.5 L'indépendant, l'intérimaire, l'artiste

Un parcours linéaire se vérifie facilement. Un indépendant a eu trente clients en cinq ans. On ne vérifie pas les trente. On confirme l'existence de l'activité au registre, sa période, puis deux ou trois missions **en rapport avec le poste**, choisies avec lui parce que des clients peuvent être liés par un secret.

Les périodes d'une mission sont rarement nettes. « Consultant pour Untel de 2019 à 2021 » peut signifier trois interventions d'une semaine. La question utile est donc : « Combien de jours environ, et sur quoi ? » La réponse corrige l'impression sans accuser.

## 6.6 Les professions réglementées

Médecins, avocats, architectes, experts-comptables et d'autres professions figurent sur des **tableaux** ou des **listes** tenus par leur ordre ou une autorité. L'inscription confirme le droit d'exercer à la date de consultation. Une absence peut s'expliquer par un changement de département, une interruption ou une fonction qui n'exige pas l'inscription.

Certaines qualifications techniques expirent. Un certificat de soudeur, une habilitation électrique ou une certification informatique obtenus en 2018 ne valent peut-être plus rien en 2026. On vérifie donc trois éléments : le titre a existé, il est **valide**, il est **nécessaire** au poste.

## 6.7 Construire la chronologie

Salomé place les périodes déclarées et confirmées dans un fichier très simple. Un petit programme les compare et recherche les périodes vides.

```python
"""Compare le parcours déclaré et le parcours confirmé, puis cherche les périodes sans activité."""
import csv
from pathlib import Path

def mois(texte):
    if not texte:
        return None
    annee, m = map(int, texte.split("-"))
    return annee * 12 + m - 1

def clair(n):
    return "en cours" if n is None else f"{n % 12 + 1:02d}/{n // 12}"

dossier = {}
with open(Path(__file__).with_name("parcours.csv"), encoding="utf-8") as fichier:
    for l in csv.DictReader(fichier):
        dossier.setdefault(l["organisme"], {})[l["type"]] = (mois(l["debut"]), mois(l["fin"]), l["piece"])

print("ÉCARTS ENTRE DÉCLARÉ ET CONFIRMÉ")
for organisme, versions in dossier.items():
    d, c = versions["declare"], versions["confirme"]
    for rang, nom in ((0, "début"), (1, "fin")):
        if d[rang] is not None and c[rang] is not None and d[rang] != c[rang]:
            print(f"  {organisme} : {nom} {clair(d[rang])} ({d[2]}) / {clair(c[rang])} ({c[2]}), "
                  f"{abs(d[rang] - c[rang])} mois")

print("PÉRIODES SANS EMPLOI CONFIRMÉ")
emplois = sorted(v["confirme"][:2] for o, v in dossier.items() if o.split()[0] not in ("Direction", "Mandat"))
for (_, fin), (debut, _) in zip(emplois, emplois[1:]):
    if fin is not None and debut - fin > 1:
        print(f"  de {clair(fin + 1)} à {clair(debut - 1)} : {debut - fin - 1} mois")
```


Voici les données et le résultat.

```csv
piece,type,organisme,debut,fin
DOC-001,declare,Dorsale Études,2015-10,2016-08
DOC-004,confirme,Dorsale Études,2015-10,2016-06
DOC-001,declare,Bastelle Ingénierie,2016-09,2020-08
DOC-005,confirme,Bastelle Ingénierie,2016-09,2020-08
DOC-001,declare,Arcadine Systèmes,2020-09,
DOC-006,confirme,Arcadine Systèmes,2020-09,
DOC-001,declare,Direction des essais,2021-01,
DOC-006,confirme,Direction des essais,2022-03,
DOC-001,declare,Mandat Cobaltine,,2023-12
DOC-008,confirme,Mandat Cobaltine,,2024-03
```


```text
ÉCARTS ENTRE DÉCLARÉ ET CONFIRMÉ
  Dorsale Études : fin 08/2016 (DOC-001) / 06/2016 (DOC-004), 2 mois
  Direction des essais : début 01/2021 (DOC-001) / 03/2022 (DOC-006), 14 mois
  Mandat Cobaltine : fin 12/2023 (DOC-001) / 03/2024 (DOC-008), 3 mois
PÉRIODES SANS EMPLOI CONFIRMÉ
  de 07/2016 à 08/2016 : 2 mois
```


Le programme signale trois écarts et une période de deux mois. Il ne sait rien de leur importance. C'est à l'analyste d'y réfléchir.

## 6.8 Lire les écarts

**Dorsale Études, deux mois.** Le candidat déclare un départ en août 2016, le certificat indique juin. L'écart correspond exactement à la période sans emploi. L'explication la plus simple est un arrondi, ou la gêne d'avouer deux mois de recherche d'emploi. L'effet sur le poste est nul. On posera la question par souci d'exactitude.

**La direction des essais, quatorze mois.** L'écart est plus intéressant. Le curriculum vitæ dit « directeur des essais depuis 2021 ». L'attestation, DOC-006, indique « responsable des essais à compter du 1er mars 2022 » et ajoute « intérim assuré depuis le 2 novembre 2021 ». Les actes du colloque de juin 2022 emploient aussi « responsable ». Deux différences apparaissent donc : la date, que l'intérim explique en partie, et le titre, qui a été embelli.

**Le mandat de Cobaltine, trois mois.** Le candidat dit « terminé en 2023 ». Le registre fait apparaître la modification le 18 mars 2024. Le chapitre 8 montrera que les deux sont exacts : l'un parle de la démission, l'autre de son dépôt.

## 6.9 Une échelle pour les écarts

| Niveau | Description | Conduite |
|---|---|---|
| 1. Arrondi | Un à trois mois, sans effet | Noter, demander si l'occasion se présente |
| 2. Présentation | Titre embelli, rôle élargi | Demander, corriger dans la chronologie |
| 3. Omission | Emploi, mandat ou période non signalés | Demander, comprendre la raison |
| 4. Contradiction | Deux sources sérieuses incompatibles | Vérifier auprès des émetteurs |
| 5. Pièce douteuse | Document qui ne correspond pas à l'émetteur | Suspendre, consulter le juriste |

Un écart de niveau 1 ou 2 ne dit rien de l'honnêteté générale d'une personne. Presque tous les parcours en contiennent. Un écart de niveau 3 peut avoir une excellente raison : une maladie, un deuil, un licenciement humiliant, un litige couvert par une clause de confidentialité. La question se pose donc ainsi : « Je vois une période sans indication entre ces deux dates. Souhaitez-vous la compléter ? » La personne peut répondre « raisons personnelles ». On écrit « période non professionnelle, sans incidence sur les questions du mandat », et l'on ne va pas plus loin.

## 6.10 Les périodes vides

Un « trou » dans un parcours fascine les débutants. Il ne prouve rien. Les gens élèvent des enfants, soignent un parent, voyagent, reprennent des études, cherchent du travail. L'expression même porte une accusation. On lui préfère **période non documentée**.

Elle ne mérite une question que si elle répond à un critère du mandat. Pour un poste très protégé, l'autorité publique posera ses propres questions dans son propre cadre. L'employeur, lui, vérifie des emplois. Il n'exige pas le récit de chaque mois d'une existence.

## 6.11 Repérer une pièce suspecte

Quelques contrôles simples suffisent à écarter la plupart des faux grossiers. L'émetteur existait-il à cette date, sous ce nom, à cette adresse ? Le numéro d'immatriculation correspond-il ? Le signataire occupait-il cette fonction ? Les jours cités tombent-ils un dimanche ? La mise en page correspond-elle à d'autres documents de la même époque ?

Les informations techniques d'un fichier, comme sa date de création, apportent peu. Un document numérisé hier peut être parfaitement authentique. Un faux peut avoir une date ancienne. Et depuis que des outils produisent une attestation plausible en quelques secondes, l'apparence ne prouve plus rien. **On ne prouve pas l'authenticité d'une pièce en la regardant. On demande à celui qui l'a émise.**

En cas de doute sérieux, on ne le dit pas à la personne de façon brutale. On informe le commanditaire et le juriste, on conserve la pièce sans la modifier, et l'on interroge l'émetteur.

## 6.12 Vérifier qui est derrière l'écran

Le recrutement à distance a créé une difficulté nouvelle. Des informaticiens liés à la Corée du Nord se sont fait embaucher sous de fausses identités, avec l'aide de complices qui hébergeaient les ordinateurs. Le ministère américain de la Justice a fait état de plus de trois cents sociétés concernées.[^t1-dprk] Dans ces affaires, le parcours vérifié était parfois **exact**, mais il appartenait à quelqu'un d'autre.

Quelques précautions suffisent souvent : une rencontre en personne ou une vérification d'identité sérieuse avant l'envoi du matériel ; un appel à l'ancien employeur par son standard et non par le numéro fourni ; un compte bancaire au nom de la personne ; un ordinateur livré à l'adresse déclarée. On les applique à **tout le monde**. Viser un accent ou une nationalité serait discriminatoire, et inefficace, puisque ces personnes se présentent justement sous une autre origine.

## 6.13 Exercice

**Mission.** Une candidate à un poste de responsable de laboratoire déclare : doctorat en 2012 ; postdoctorat de 2012 à 2014 ; cheffe de projet chez Lumeval de 2014 à 2019 ; directrice scientifique de Nacrine depuis 2019. Vous obtenez : une thèse soutenue le 11 janvier 2013 ; une publication de 2013 avec l'affiliation du laboratoire de postdoctorat ; un certificat Lumeval du 1er avril 2014 au 31 mai 2019, « ingénieure de recherche puis cheffe de projet » ; un communiqué de Nacrine de juillet 2019 annonçant une « directrice scientifique ». Analysez.

**Corrigé.** La thèse a été soutenue en janvier 2013 et non en 2012. L'écart est faible. Il s'explique souvent par l'année universitaire, ou par un manuscrit déposé en 2012. Le postdoctorat est corroboré pour 2013, mais son début en 2012 ne peut pas précéder la soutenance dans un sens strict : la question porte sur la nature du contrat avant janvier. Chez Lumeval, le titre de cheffe de projet n'a pas couvert toute la période : écart de présentation, niveau 2. Le communiqué de Nacrine confirme la date et la fonction. Il émane toutefois de l'entreprise elle-même : une confirmation des ressources humaines reste souhaitable.

**Note à rédiger.** « Parcours confirmé dans son ensemble. Trois précisions à obtenir : contrat de 2012, date de promotion chez Lumeval, confirmation de la fonction actuelle. Aucun écart n'affecte à ce stade la capacité à occuper le poste. »

[^t1-dprk]: Yahoo News, [*When the insider is the adversary: North Korea's remote work espionage campaign*](https://www.yahoo.com/news/articles/insider-adversary-north-korea-remote-102650582.html), et Skadden, [*North Korean Remote IT Worker Fraud*](https://skadden.com/insights/publications/2026/06/north-korean-remote-it), juin 2026.
