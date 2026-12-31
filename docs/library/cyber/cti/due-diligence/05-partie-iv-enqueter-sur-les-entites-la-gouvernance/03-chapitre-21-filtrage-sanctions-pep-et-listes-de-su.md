---
title: Chapitre 21 — Filtrage sanctions, PEP et listes de surveillance
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie IV — Enquêter sur les entités, la gouvernance et les personnes
  - index.md
---

**Objectifs.** Connaître les listes utilisées pour le filtrage et leur nature ; définir précisément les personnes politiquement exposées, leurs familles et leurs proches associés ; comprendre le fonctionnement des moteurs de correspondance ; traiter une alerte de façon rigoureuse et documentée ; mettre en place un filtrage continu ; connaître les limites du filtrage.

**Prérequis.** Chapitres 0.4 (erreur du taux de base), 3, 4, 11 et 20.

> 🎯 **Livrable du chapitre.** Une **procédure de traitement des alertes** (étapes, identifiants à comparer, critères de clôture, escalade, documentation) et un **dossier de filtrage** complet pour une entité et ses personnes liées.

## 21.1 Les listes

| Catégorie | Exemples | Nature |
|---|---|---|
| **Sanctions financières** | Liste consolidée de l'Union européenne ; registre national des gels (France) ; liste SDN et autres listes de l'OFAC ; liste britannique ; listes du Conseil de sécurité des Nations unies ; liste suisse | **Obligations juridiques** : interdiction de mettre des fonds à disposition |
| **Contrôle des exportations** | Entity List et liste des utilisateurs finaux militaires (États-Unis) ; listes nationales | Restrictions sur les exportations de certains biens |
| **Exclusions** (*debarment*) | Liste des entreprises exclues de la Banque mondiale ; listes des autres banques multilatérales de développement, qui reconnaissent mutuellement leurs exclusions depuis 2010 ; système européen d'exclusion des marchés financés par l'Union | Exclusion des marchés financés par ces institutions, souvent pour fraude ou corruption |
| **Personnes politiquement exposées** | Bases commerciales ; listes nationales de fonctions publiques importantes | **Pas une interdiction** : un facteur de risque qui impose une vigilance renforcée |
| **Listes réglementaires et judiciaires** | Sanctions des autorités financières, avis de recherche internationaux, listes d'avertissement des régulateurs | Informations sur des manquements ou des procédures |
| **Presse négative structurée** | Profils de risque des bases de conformité | Agrégation d'informations publiques, de qualité variable (chapitre 23) |

> ⚠️ **Piège.** Mélanger les natures de listes. Une correspondance avec une liste de **sanctions** a des conséquences juridiques immédiates (gel, interdiction). Une correspondance avec une base de **PEP** n'interdit rien : elle impose une analyse renforcée. Une mention dans une base de **presse négative** est une piste à vérifier (chapitre 23).

## 21.2 Les personnes politiquement exposées

**Une personne politiquement exposée** (PEP) exerce ou a exercé une **fonction publique importante**. Les textes européens et les recommandations du GAFI visent notamment : chefs d'État et de gouvernement, ministres et secrétaires d'État ; parlementaires ; membres des organes dirigeants des partis politiques ; membres des cours suprêmes et constitutionnelles ; membres des cours des comptes et des conseils des banques centrales ; ambassadeurs et officiers généraux ; **membres des organes d'administration, de direction ou de surveillance des entreprises publiques** ; dirigeants d'organisations internationales.

**Les membres de la famille** (conjoint ou partenaire, enfants et leurs conjoints, parents, et, selon l'AMLR, d'autres membres de la famille proche à vérifier dans le texte applicable) et les **personnes étroitement associées** (associés d'affaires connus, bénéficiaires de structures créées au profit d'un PEP) sont soumis au même régime de vigilance.

**Le statut ne disparaît pas immédiatement** lorsque la personne quitte ses fonctions : les textes imposent de maintenir une vigilance pendant une période minimale après la cessation des fonctions, puis aussi longtemps que le risque le justifie.

> 💡 **Pourquoi les PEP sont-ils un facteur de risque ?** Parce que leur fonction leur donne un pouvoir de décision ou d'influence sur l'attribution de marchés, d'autorisations ou de fonds publics, ce qui les expose à la corruption. Être PEP n'implique **aucune** présomption de malhonnêteté.

> ⚠️ **Piège.** Se limiter aux PEP nationaux de premier rang. Les risques de corruption les plus concrets en due diligence concernent souvent des **fonctions intermédiaires** (directeurs d'entreprises publiques, élus locaux, hauts fonctionnaires d'agences d'attribution) et leurs **proches**, que les bases commerciales couvrent mal.

## 21.3 Comment fonctionnent les moteurs de correspondance

Un outil de filtrage compare des noms à des listes. Une correspondance exacte ne suffit pas : les noms s'écrivent de multiples façons (chapitre 11). Les moteurs utilisent donc des techniques de **correspondance approximative** :

| Technique | Principe | Exemple de variante détectée |
|---|---|---|
| Distance d'édition | Nombre de lettres à modifier pour passer d'un nom à l'autre | Seitkali / Seitkaly |
| Phonétique | Comparaison de la prononciation | Mohammed / Muhammad |
| Ordre des éléments | Prénom et nom inversés, noms composés | Marques Ribeiro António / António Marques Ribeiro |
| Translittération | Correspondance entre écritures | Сейткали / Seitkali |
| Alias | Noms alternatifs connus | Alias inscrits sur les listes |

**Le seuil de correspondance** détermine la sensibilité de l'outil. Un seuil bas génère beaucoup d'alertes (beaucoup de faux positifs, peu de cas manqués) ; un seuil élevé en génère peu (moins de faux positifs, mais un risque de manquer une vraie correspondance mal orthographiée). Le choix du seuil est une décision de gestion des risques, qui doit être documentée et testée.

> 🔎 **Rappel du chapitre 0.4.** Même un outil très performant produit, sur des milliers de noms, une grande majorité de **faux positifs**, parce que les vrais cas sont rares. Le traitement des alertes est donc l'étape décisive.

## 21.4 Traiter une alerte

**Étape 1 — Comparer les identifiants.** Pour une personne : date de naissance, nationalité, lieu de naissance, numéros de documents, adresse, fonctions. Pour une entité : numéro d'immatriculation, pays, adresse, dirigeants. Les listes de sanctions comportent souvent ces données ; les bases de PEP aussi, dans une moindre mesure.

**Étape 2 — Conclure selon des critères écrits :**

| Résultat | Critère | Suite |
|---|---|---|
| **Faux positif** | Au moins un identifiant fort **discordant** (date de naissance différente, nationalité différente, numéro d'immatriculation différent) | Clôture documentée |
| **Correspondance probable** | Plusieurs identifiants concordants, aucun discordant, mais pas de certitude | Escalade ; demande d'informations complémentaires ; suspension de l'opération si sanctions |
| **Vraie correspondance** | Identifiants forts concordants | Sanctions : gel, interdiction, déclaration aux autorités compétentes selon les règles applicables ; PEP : vigilance renforcée |
| **Indéterminé** | Données insuffisantes pour conclure | Demande d'informations à la personne ou à l'entité ; pas de clôture en faux positif par défaut |

**Étape 3 — Documenter.** Chaque alerte traitée laisse une trace : la liste, l'entrée, les identifiants comparés, la conclusion, la date, l'analyste, et le validateur pour les cas escaladés.

> ⚠️ **Piège.** Clôturer une alerte « indéterminée » en faux positif pour vider la file d'attente. C'est la faute la plus fréquente, et la plus lourde de conséquences en matière de sanctions.

## 21.5 Le filtrage continu

Le filtrage à l'entrée en relation ne suffit pas : les listes changent (nouveaux paquets de sanctions, nouvelles désignations, élections qui créent de nouveaux PEP), et les tiers aussi (changement d'actionnaire ou de dirigeant).

**Le filtrage continu** compare régulièrement, souvent chaque jour, la base des tiers aux mises à jour des listes. Il génère des alertes « delta » limitées aux nouvelles correspondances. Il doit couvrir non seulement les entités, mais aussi leurs dirigeants et bénéficiaires effectifs connus, ce qui suppose que ces informations soient tenues à jour (chapitre 31).

## 21.6 Les limites du filtrage

- **Les listes ne contiennent que ce qui est connu** : une société détenue par une personne listée n'y figure généralement pas (chapitre 4).
- **Les bases de PEP sont incomplètes**, surtout pour les fonctions locales, les proches et les pays où l'information publique est rare.
- **La qualité des données d'entrée** conditionne tout : un nom mal saisi, une date de naissance absente, un bénéficiaire effectif inconnu rendent le filtrage inopérant.
- **Le filtrage ne voit pas le contournement** : seule l'analyse de cohérence (produits, volumes, pays, payeurs) le révèle.
- **Un score de correspondance est un signal**, pas une décision (chapitre 37).

## 21.7 Atelier : rapprocher des noms d'une liste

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

## Le fil rouge

> 🧵 **Fil rouge — mardi 12 janvier 2027.** Le passeport de M. Aidar Seitkali, enfin transmis par Caspian Gate, indique une naissance en 1983 à Almaty et une nationalité kazakhe. L'entrée de la liste européenne concerne une personne née en 1971, de nationalité russe. Deux identifiants forts discordants : Léa clôture l'alerte en **faux positif**, en documentant la comparaison. Elle note cependant que le contrôle doit être refait à chaque mise à jour des listes.
>
> Le même jour, le filtrage de **M. Youssef El Amrani**, le consultant marocain, ne donne aucune alerte. Karim insiste pour aller plus loin. En consultant le registre central du commerce marocain, Léa trouve une société de négoce immobilier créée en 2019 à Rabat, dont les deux associés sont M. El Amrani et M. Driss Bennani. Une recherche dans la presse marocaine montre que M. Bennani est le **directeur général de l'office public** qui lance l'appel d'offres de dessalement. Il est donc PEP au titre de ses fonctions de direction d'une entreprise publique. Un article mentionne par ailleurs que M. El Amrani est son beau-frère.
>
> Léa écrit : « ✔ M. El Amrani est associé, dans une société privée, du directeur général de l'office public adjudicateur (registre marocain ; presse). ◐ Lien familial rapporté par la presse, non confirmé par une source primaire. Que M. El Amrani soit ou non formellement un "membre de la famille" au sens des textes, il est au minimum une **personne étroitement associée** à un PEP, par la société commune. » Karim : « L'outil de filtrage n'a rien vu. C'est précisément pour ça qu'on ne s'arrête jamais au filtrage. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Confondre liste de sanctions et base de PEP | Distinguer interdiction juridique et facteur de risque |
| Croire qu'un filtrage sans alerte écarte le risque PEP | Rechercher les liens avec des agents publics, notamment locaux |
| Conclure sur un nom proche | Comparer les identifiants forts |
| Clôturer en faux positif une alerte indéterminée | Demander des informations, escalader |
| Filtrer seulement à l'entrée en relation | Mettre en place un filtrage continu |
| Choisir un seuil de correspondance sans le documenter | Justifier et tester le seuil |

## Bonnes pratiques

- ✅ **P0** — Filtrer l'entité, ses dirigeants, ses actionnaires et ses bénéficiaires effectifs.
- ✅ **P0** — Appliquer une procédure écrite de traitement des alertes, avec critères de clôture et escalade.
- ✅ **P0** — Documenter chaque alerte traitée.
- ✅ **P1** — Mettre en place un filtrage continu sur l'ensemble des tiers et de leurs personnes liées.
- ✅ **P1** — Compléter le filtrage par une recherche des liens avec des agents publics, en particulier pour les intermédiaires.
- ✅ **P2** — Tester périodiquement l'outil de filtrage avec des cas connus (variantes orthographiques, translittérations).

## Limites

Le filtrage est une **étape nécessaire mais très insuffisante** de la due diligence d'intégrité. Il ne détecte que des personnes déjà connues et répertoriées, sous réserve de données d'entrée correctes. Les risques les plus importants, notamment de corruption, passent souvent par des personnes qui ne figurent sur aucune liste.

## Exercice guidé

> 📝 **Exercice.** Votre outil génère trois alertes.
>
> 1. Votre client « Ivan Petrov », né le 3 mai 1980, de nationalité bulgare, correspond à une entrée de sanctions « Ivan Petrov », né le 12 janvier 1965, de nationalité russe.
> 2. Le dirigeant d'un fournisseur, « Ana Lucía Gómez », correspond à une PEP « Ana Lucía Gómez Ruiz », sénatrice en exercice d'un pays d'Amérique latine. Vous ne disposez que du nom et de la nationalité du dirigeant, identique à celle de la sénatrice.
> 3. Une société cliente « Orion Trading LLC » correspond à une entité sanctionnée « Orion Trading LLC », sans autre information.
>
> Quelle conclusion et quelle suite pour chacune ?

**Corrigé.**

1. **Faux positif** : date de naissance et nationalité discordantes. Clôture documentée.
2. **Indéterminé** : nom et nationalité concordants, pas d'identifiant discordant, mais pas de certitude. Demander la date de naissance et vérifier les fonctions (une sénatrice en exercice dirigeant un fournisseur serait inhabituel, mais pas impossible). Pas de clôture avant vérification.
3. **Indéterminé, à traiter en priorité** : comparer le pays d'immatriculation, le numéro, l'adresse, les dirigeants avec l'entrée de la liste. Suspendre toute opération jusqu'à la conclusion, puisqu'il s'agit d'une liste de sanctions.

## Synthèse

- Les listes ont des **natures différentes** : sanctions (interdiction), exclusions, PEP (facteur de risque), presse négative (piste).
- Les **PEP** incluent les dirigeants d'entreprises publiques, leurs familles et leurs proches associés ; les fonctions intermédiaires sont mal couvertes par les bases.
- Les **moteurs de correspondance** utilisent des techniques approximatives ; le **seuil** est un choix de gestion des risques.
- Une alerte se traite par comparaison d'**identifiants forts**, selon des critères écrits, et se documente.
- Le **filtrage continu** est indispensable ; le filtrage ne remplace jamais l'enquête.

## Auto-évaluation

1. Quelle différence de conséquence entre une correspondance « sanctions » et une correspondance « PEP » ?
2. Pourquoi le directeur d'une entreprise publique est-il une PEP ?
3. Qu'est-ce qu'une personne étroitement associée à une PEP ?
4. Quand une alerte peut-elle être clôturée en faux positif ?
5. Pourquoi un seuil de correspondance trop élevé est-il dangereux ?

*Réponses : (1) la première entraîne des interdictions juridiques immédiates, la seconde une vigilance renforcée ; (2) parce que les membres des organes de direction des entreprises publiques exercent une fonction publique importante au sens des textes ; (3) notamment un associé d'affaires connu, ou le bénéficiaire d'une structure créée au profit du PEP ; (4) lorsqu'au moins un identifiant fort est discordant ; (5) parce qu'il risque de manquer de vraies correspondances mal orthographiées ou translittérées.*

---
