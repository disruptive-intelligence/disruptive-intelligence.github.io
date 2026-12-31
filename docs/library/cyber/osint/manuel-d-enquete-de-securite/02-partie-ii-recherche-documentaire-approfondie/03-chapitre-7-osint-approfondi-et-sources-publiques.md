---
title: Chapitre 7 — OSINT approfondi et sources publiques
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie II — Recherche documentaire approfondie
  - index.md
---

Une recherche approfondie n'est pas une recherche plus longue. C'est une recherche où chaque source a été choisie, interrogée correctement et comprise dans ses limites. Ce chapitre présente la méthode, puis les bases une par une.

## 7.1 La boucle de recherche

Toute recherche suit six temps. On **formule** la question. On **choisit** la source la mieux placée. On **interroge** avec des termes précis. On **lit** ce qui est réellement écrit. On **enregistre** le résultat, y compris lorsqu'il est vide. On **décide** de la suite : assez, une autre source, ou une question à poser.

L'enregistrement d'un résultat vide paraît inutile. Il évite pourtant de refaire trois fois la même recherche. Il permet aussi d'écrire honnêtement « nous avons cherché dans telle base, à telle date, avec ces termes, sans résultat ».

## 7.2 Interroger un moteur de recherche

Un moteur répond à ce que l'on écrit, pas à ce que l'on pense. Quelques opérateurs changent la qualité des réponses.

| Opérateur | Effet | Exemple |
|---|---|---|
| `"…"` | Cherche l'expression exacte | `"Arcadine Systèmes" essais` |
| `site:` | Limite à un site | `site:colloque.example "Arcadine"` |
| `filetype:` | Limite à un type de fichier | `"Cobaltine Conseil" filetype:pdf` |
| `-mot` | Exclut un mot | `"Alexandre Martin" ingénieur -football` |
| `OR` | Accepte l'un ou l'autre | `"responsable des essais" OR "chef des essais"` |
| `after:` et `before:` | Limitent les dates, de façon imparfaite | `"Estuaire Capteurs" after:2024` |

On commence par l'**organisation** et la **fonction**, avant la personne. `"Arcadine Systèmes" "responsable des essais"` donne un résultat plus sûr qu'un nom courant, et ramène peu d'éléments privés.

On varie ensuite les termes. Une même fonction s'appelle responsable, chef de service, *test manager* ou *head of testing*. Un même organisme change de sigle. On essaie au moins deux moteurs, car aucun ne voit tout. Les résultats dépendent aussi de l'historique et du lieu : on utilise une session séparée, et l'on note la requête exacte.

Enfin, on lit la page, jamais seulement l'extrait affiché. Le résumé d'un moteur, surtout lorsqu'il est rédigé par une intelligence artificielle, peut attribuer une phrase à la mauvaise personne.

## 7.3 L'Annuaire des entreprises

L'**Annuaire des entreprises** réunit des données publiques sur les entreprises, associations et services publics français.[^t1-i7-annu] On y trouve l'état administratif, l'activité, les établissements, des dirigeants et des liens vers d'autres documents. C'est la porte d'entrée la plus simple.

**Ce qu'il prouve.** Une entité existe sous ce numéro, avec cette activité déclarée, à la date de consultation.

**Ce qu'il ne prouve pas.** Qu'elle travaille réellement. Que le dirigeant affiché dirige encore. Que l'activité déclarée est la vraie. Une société « active » peut n'avoir ni client ni salarié depuis des années.

**Le piège.** Certaines personnes ont demandé que leurs données ne soient pas diffusées. La mention « non diffusible » protège une vie privée. Elle n'est pas un signe de dissimulation.

## 7.4 Le registre national des entreprises

**DATA INPI** donne accès au registre national des entreprises. On y consulte les dirigeants inscrits, les événements déclarés, les **actes** et, lorsqu'ils sont publics, les comptes. Les actes sont la partie la plus riche : statuts, procès-verbaux d'assemblée, nominations, démissions, modifications du capital.

La lecture d'un événement exige de distinguer **quatre dates** : la décision, l'effet, le dépôt et la publication. Une démission décidée le 15 décembre, à effet du 31 décembre, déposée le 18 mars et publiée quelques jours plus tard est une seule et même démission. Celui qui ne regarde que la dernière date conclut à un retard suspect.

**Les limites.** Le registre enregistre ce qui est **déclaré**. Une formalité oubliée le rend inexact pendant des mois. Les participations minoritaires dans une société par actions n'y apparaissent pas toujours, puisque les cessions d'actions n'ont pas à y être déposées. Une société étrangère n'y figure que si elle possède une présence déclarée en France.

Le registre des **bénéficiaires effectifs**, lui, n'est plus ouvert à tous depuis le 31 juillet 2024. Il faut justifier d'un intérêt légitime ou appartenir à une profession autorisée. Un décret du 24 avril 2026 précise la procédure.[^t1-i7-rbe] Une vérification au recrutement ne donne pas, par elle-même, ce droit d'accès.

## 7.5 Pas à pas : la fiche d'une société

Suivons Salomé sur Cobaltine Conseil, du premier clic à la note finale.

**Un.** Dans l'Annuaire des entreprises, elle saisit la dénomination. Deux sociétés apparaissent : l'une à Lorient, l'autre à Nancy, radiée depuis 2011. L'activité et la date de création désignent la première. Elle relève le **numéro SIREN**, à neuf chiffres. À partir de maintenant, elle n'utilise plus le nom.

**Deux.** Elle distingue la **société** de l'**établissement**. Le SIREN identifie la personne morale. Le SIRET ajoute cinq chiffres et désigne un lieu. Une fermeture d'établissement n'est pas une fermeture de société. Cette confusion a déjà fait écrire bien des « sociétés fantômes ».

**Trois.** Elle note l'état, la date de création, l'activité déclarée, la tranche d'effectif et l'année à laquelle elle se rapporte. Un effectif affiché en 2026 peut décrire 2024.

**Quatre.** Elle ouvre le registre national avec ce numéro. Elle lit la liste des dirigeants, puis descend aux **actes** et les classe par date de décision.

**Cinq.** Elle consulte les annonces légales avec le même numéro et vérifie qu'elles racontent la même histoire.

**Six.** Elle rédige cinq lignes : ce qui est établi, ce qui a changé, ce qui manque, ce qui surprend, ce qu'elle va demander.

> **Note du 27 janvier.** Société active, créée en octobre 2017, petite structure de conseil. Changement de président fin 2023, déposé en mars 2024. Trente actions au nom de M. Martin à cette date, sort ultérieur inconnu. Comptes 2024 confidentiels. À demander : acte de cession éventuel.

Le tout a pris quarante minutes. La sixième étape est celle que l'on saute quand on est pressé. Sans elle, il faudra tout relire la semaine suivante.

## 7.6 Lire un acte sans s'y perdre

Un acte de société impressionne par sa forme. On le lit en cherchant six réponses, dans cet ordre.

1. **Qui décide ?** Assemblée, associé unique, président.
2. **Quand ?** Date de la décision, puis date d'effet, parfois différente.
3. **Quoi ?** Nomination, démission, modification du capital, transfert du siège.
4. **Qui possède ?** Répartition des droits, si l'acte l'indique.
5. **Quelles conditions ?** Clause suspensive, délai, rémunération, garantie.
6. **Qu'est-ce qui n'est pas dit ?** Pacte d'associés, annexe non déposée, renvoi à un autre document.

La cinquième question a changé le dossier d'Alexandre Martin. Un prix de cession tient sur une ligne. Le complément de prix se trouvait à la page suivante, sous un titre banal, « modalités ».

On se méfie d'un acte ancien. Des statuts de 2017 décrivent la société de 2017. On cherche toujours la **dernière version**, et l'on vérifie qu'aucun acte postérieur ne l'a modifiée.

## 7.7 Le BODACC

Le **Bulletin officiel des annonces civiles et commerciales** publie les créations, modifications, ventes, dépôts de comptes et procédures collectives. Il est utile pour dater un événement et pour comprendre ce qui est arrivé à une société.

On y cherche par numéro d'immatriculation, pas par nom de personne. Une procédure collective s'interprète avec soin. Beaucoup d'entrepreneurs sérieux ont connu un échec. La question utile est étroite : cette procédure crée-t-elle aujourd'hui un lien, une dette ou une interdiction en rapport avec le poste ? En l'absence d'un tel rapport, elle ne figure pas au rapport.

Les annonces relatives au rétablissement des particuliers surendettés obéissent à une diffusion limitée dans le temps. On ne les recherche pas. Elles touchent à la vie privée et sortent du mandat.

## 7.8 Le BOAMP et les marchés publics

Le **Bulletin officiel des annonces des marchés publics** contient des avis de marché et des avis d'attribution. Pour une analyse d'intérêts, il répond à une question précieuse : ces deux sociétés ont-elles déjà travaillé ensemble ?

> **DOC-012.** Un avis d'attribution de mai 2025 concerne la surveillance d'un port. Titulaire : un groupement dont le mandataire est Orvane Défense et l'un des cotraitants Cobaltine Conseil. Durée : trois ans.

L'absence d'un avis ne prouve pas l'absence de relation. Beaucoup de contrats restent sous les seuils de publication, relèvent du droit privé, sont classifiés ou ne citent que le titulaire principal. La question se pose donc aussi, et d'abord, au service des achats.

## 7.9 HAL, theses.fr et les publications

**HAL** est une archive ouverte où des chercheurs déposent leurs travaux. **theses.fr** recense les thèses. **IdRef** aide à distinguer les auteurs. Un identifiant **ORCID**, lorsqu'il est renseigné par le chercheur, relie ses publications.

Une publication confirme trois choses : un domaine, une date et une **affiliation**. L'affiliation est la plus utile, car elle relie une personne à un organisme à un moment donné. On fait toutefois attention au décalage. Un article paraît souvent un an après le travail, parfois avec l'ancienne adresse de l'auteur.

L'archive possède une interface de recherche programmable. Voici comment mesurer le risque d'homonymie avant de lire la moindre publication.

```python
"""Compte les publications déposées dans HAL pour un nom d'auteur, puis pour ce nom ET une affiliation."""
import json
import urllib.parse
import urllib.request

def compter(requete):
    url = "https://api.archives-ouvertes.fr/search/?" + urllib.parse.urlencode(
        {"q": requete, "rows": 0, "wt": "json"})
    demande = urllib.request.Request(url, headers={"User-Agent": "exercice-cours"})
    with urllib.request.urlopen(demande, timeout=30) as reponse:
        return json.load(reponse)["response"]["numFound"]

for requete in ('authLastName_s:"Martin"',
                'authFullName_s:"Alexandre Martin"',
                'authFullName_s:"Alexandre Martin" AND domain_s:0.spi',
                'authFullName_s:"Alexandre Martin" AND domain_s:0.sdv'):
    print(f"{compter(requete):6d}  {requete}")
```


```text
36473  authLastName_s:"Martin"
    65  authFullName_s:"Alexandre Martin"
    31  authFullName_s:"Alexandre Martin" AND domain_s:0.spi
    12  authFullName_s:"Alexandre Martin" AND domain_s:0.sdv
```


Le programme compte, sans enregistrer un seul nom de coauteur ni un seul article. Le résultat suffit à prendre une décision : avec soixante-cinq publications réparties dans plusieurs disciplines, le nom seul ne permet aucune attribution. On ajoutera l'employeur, ou l'on posera la question.

## 7.10 Les associations et les fondations

Le **Journal officiel** publie les créations, modifications et dissolutions d'associations. Une recherche par nom donne l'objet, le siège et les dates. Les dirigeants n'y figurent généralement pas. Pour une grande association, les comptes annuels peuvent être publiés.

On cherche une association seulement si la personne l'a déclarée comme engagement professionnel ou si l'organisation entretient une relation financière avec elle. Parcourir la base avec le nom d'un candidat pour découvrir ses engagements conduirait à recueillir des opinions, des croyances ou une activité syndicale. La recherche elle-même serait alors fautive, y compris si l'on ne notait rien.

## 7.11 Les brevets et les marques

Un brevet mentionne un **déposant**, qui possède le droit, et un **inventeur**, qui a créé. Un salarié est souvent inventeur sans détenir quoi que ce soit : l'invention appartient à son employeur selon les règles du code de la propriété intellectuelle. Écrire « il possède deux brevets » à partir d'une liste d'inventeurs constitue une erreur classique.

Le document apporte une information solide sur un domaine technique, une période et un employeur. Il peut aussi révéler un intérêt durable, si la personne perçoit une redevance. On ne le déduit pas : on le demande.

Les bases de l'INPI et de l'Office européen des brevets se consultent gratuitement. Une demande est publiée en principe dix-huit mois après son dépôt. Une absence récente ne prouve donc rien.

## 7.12 Le profil professionnel

Un profil sur un réseau professionnel est rédigé par la personne elle-même. Il a donc la valeur d'une **déclaration publique**. Il confirme rarement quelque chose. Il peut en revanche différer du curriculum vitæ remis, ce qui justifie une question.

On le lit surtout pour la quatrième question du mandat : **quelles informations sensibles y sont exposées ?** Noms de projets, sites, performances, clients, niveau d'habilitation, matériel utilisé. On ne consulte ni les réactions, ni les contacts, ni les photographies. Les commentaires personnels sont hors sujet, même visibles.

On ne demande pas à entrer en relation sous un prétexte, et l'on ne crée pas de faux profil. Ces méthodes seraient déloyales, contraires aux règles du site et inutiles. On pose la question en entretien.

## 7.13 La presse et les archives

Un article confirme qu'un journaliste a écrit quelque chose à une date. On remonte à sa source. Un communiqué recopié par six sites reste **un** communiqué. La presse professionnelle locale est souvent la plus précise sur les nominations et les partenariats.

Les pages disparues se retrouvent parfois dans des **archives du Web**. On peut ainsi vérifier l'organigramme affiché par une société en 2021. L'archive montre ce qu'un robot a enregistré ce jour-là. Des images ou des éléments peuvent manquer, ou dater d'un autre jour. L'absence de copie ne prouve rien.

On n'emploie pas les archives pour retrouver une page personnelle que quelqu'un a volontairement effacée. Le droit de tourner une page n'est pas une anomalie.

## 7.14 Le Journal officiel et les nominations

Un agent public peut apparaître au **Journal officiel** : réussite à un concours, nomination, délégation de signature. Ces publications sont très fiables. Elles se vérifient sur Légifrance, à partir de la fonction et de la date déclarées.

Certaines informations nominatives font l'objet d'une protection contre l'indexation par les moteurs. Les contourner en aspirant les documents pour reconstituer un parcours complet trahirait l'esprit de cette protection. On vérifie **une** fonction, à **une** date, parce que la personne l'a déclarée.

## 7.15 Chercher hors de France

| Besoin | Point d'entrée | Limite |
|---|---|---|
| Société dans l'Union européenne | Portail e-Justice, puis registre national | Données gratuites variables selon les pays |
| Société au Royaume-Uni | Companies House, gratuit | Déclarations longtemps peu contrôlées |
| Société aux États-Unis | Registre de l'État de constitution | Peu ou pas d'informations sur les propriétaires |
| Publication scientifique | OpenAlex, ORCID, éditeur | Homonymes fréquents |
| Diplôme | Établissement, puis autorité d'accréditation | Délais, accord de la personne |
| Marché public européen | Journal officiel de l'Union, base TED | Seuils de publication |

Le cours [Due diligence](../../../cti/due-diligence/index.md) décrit ces sources pour une vingtaine de situations internationales. Ici, on s'en tient à la question du mandat.

On traduit avec prudence. « Director » désigne au Royaume-Uni un administrateur de société, et dans une grande entreprise un cadre intermédiaire. « Partner » peut signifier associé ou simple partenaire commercial. On garde le mot d'origine dans la fiche, avec la traduction entre parenthèses.

## 7.16 Les décisions de justice et les fonctions publiques

Les décisions publiées en ligne sont anonymisées. Chercher à deviner qui se cache derrière des initiales contredit l'objet même de cette protection. Les décisions concernant des **sociétés** restent exploitables, lorsqu'elles ont un rapport avec la mission.

Pour les responsables publics, la **Haute Autorité pour la transparence de la vie publique** publie certaines déclarations et un répertoire des représentants d'intérêts. On les consulte seulement si la personne a exercé une fonction concernée et si la question du mandat l'exige.

## 7.17 Conserver ce que l'on a vu

Une page peut changer dans l'heure. Pour les éléments qui comptent, on conserve la page, l'adresse, la date, l'heure et le **motif** de la conservation. Voici un petit programme qui enregistre une page publique et complète un journal.

```python
"""Enregistre une page publique avec sa date, son empreinte et une ligne de journal."""
import csv
import hashlib
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

adresse, reference, motif = sys.argv[1:4]
dossier = Path("captures")
dossier.mkdir(exist_ok=True)

demande = urllib.request.Request(adresse, headers={"User-Agent": "exercice-cours"})
with urllib.request.urlopen(demande, timeout=30) as reponse:
    contenu = reponse.read()
    finale = reponse.geturl()

moment = datetime.now().astimezone()
fichier = dossier / f"{reference}_{moment:%Y%m%d-%H%M}.html"
fichier.write_bytes(contenu)
empreinte = hashlib.sha256(contenu).hexdigest()

with open(dossier / "journal.csv", "a", newline="", encoding="utf-8") as journal:
    csv.writer(journal, delimiter=";").writerow(
        [reference, moment.isoformat(timespec="seconds"), finale, len(contenu), empreinte, motif])

print("Référence :", reference)
print("Adresse   :", finale)
print("Enregistré:", fichier.name, "-", len(contenu), "octets")
print("Empreinte :", empreinte[:32] + "…")
```


Exécuté sur la page d'accueil d'une institution, avec la question du mandat en motif, il répond ainsi.

```text
Référence : DOC-020
Adresse   : https://www.hatvp.fr/
Enregistré: DOC-020_20261231-0857.html - 59082 octets
Empreinte : f4e2f9eeb2b70b51730caf5479efb36a…
```


L'empreinte est un résumé du fichier. Si un seul caractère change, elle devient différente. Elle prouve que le fichier n'a pas été modifié **depuis** son enregistrement. Elle ne prouve pas que la page disait vrai, ni qu'elle avait cet aspect à l'écran, car des éléments peuvent être chargés séparément. Une copie d'écran datée complète utilement le fichier. Le motif, obligatoire dans la commande, agit comme un garde-fou : celui qui ne sait pas quoi écrire n'avait sans doute pas de raison d'enregistrer.

On n'emploie jamais ce programme sur des profils personnels. Beaucoup de sites l'interdisent, et le mandat aussi.

## 7.18 Automatiser sans aspirer

Interroger des bases publiques avec un programme fait gagner du temps, pour des **organisations**. Voici un exemple qui réunit l'état d'une société et ses dernières annonces à partir de son numéro. Il est exécuté ici sur un grand groupe coté.

```python
"""Interroge quatre bases publiques sur une ORGANISATION, à partir de son numéro SIREN."""
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime

SIREN = sys.argv[1] if len(sys.argv) > 1 else "552032534"

def lire(adresse, **parametres):
    url = adresse + "?" + urllib.parse.urlencode(parametres)
    demande = urllib.request.Request(url, headers={"User-Agent": "exercice-cours"})
    try:
        with urllib.request.urlopen(demande, timeout=30) as reponse:
            return json.load(reponse)
    except Exception as erreur:
        print(f"  source indisponible : {erreur}")
        return None

print("Consulté le", datetime.now().strftime("%d/%m/%Y à %H:%M"))

fiche = lire("https://recherche-entreprises.api.gouv.fr/search", q=SIREN, per_page=1)
if fiche and fiche["results"]:
    e = fiche["results"][0]
    print("Annuaire :", e["nom_raison_sociale"], "| créée le", e["date_creation"],
          "| état", e["etat_administratif"], "|", e["nombre_etablissements_ouverts"], "établissements ouverts")

ODS = "https://{0}-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/{1}/records"
annonces = lire(ODS.format("bodacc", "annonces-commerciales"), limit=3,
                where=f'registre like "{SIREN}"', order_by="dateparution desc")
if annonces:
    print("BODACC :", annonces["total_count"], "annonces, dont les plus récentes :")
    for a in annonces["results"]:
        print("  ", a["dateparution"], "-", a["familleavis_lib"], "-", a["tribunal"])
```


```text
Consulté le 31/12/2026 à 08:57
Annuaire : DANONE | créée le 1955-01-01 | état A | 3 établissements ouverts
BODACC : 107 annonces, dont les plus récentes :
   2026-09-02 - Modifications diverses - Greffe du Tribunal des Activités Economiques de Paris
   2026-06-28 - Modifications diverses - Greffe du Tribunal des Activités Economiques de Paris
   2026-06-12 - Dépôts des comptes - Greffe du Tribunal des Activités Economiques de paris
```


Le programme affiche l'heure de consultation et signale une source indisponible au lieu de la passer sous silence. Il ne cherche aucune personne, et c'est un choix. Aspirer des données nominatives en masse, les croiser et les conserver constituerait un traitement d'une tout autre ampleur, que rien ne justifie ici.

## 7.19 Indépendance des sources

L'Annuaire des entreprises, un site commercial d'informations légales et un moteur de cartes affichent tous le même dirigeant. Avons-nous trois confirmations ? Non. Les trois recopient le même registre. **Une information administrative reproduite dix fois reste une seule information.**

On se demande d'où chaque source tient ce qu'elle dit. Un certificat de l'employeur et des actes de colloque sont indépendants : deux organisations différentes ont écrit, à des moments différents, pour des raisons différentes. Le chapitre 19 donne une méthode pour compter les origines et non les copies.

## 7.20 Tableau de synthèse

| Source | Bonne pour | Aveugle à | Vérifier aussi |
|---|---|---|---|
| Annuaire des entreprises | Existence, activité, établissements | Activité réelle | Date de mise à jour |
| Registre national (DATA INPI) | Dirigeants, actes, comptes | Cessions d'actions, retards de dépôt | Les quatre dates |
| BODACC | Dater un événement | Raisons de l'événement | Numéro d'immatriculation |
| BOAMP | Relations contractuelles publiques | Contrats privés ou classifiés | Service des achats |
| HAL, theses.fr | Domaine, affiliation, date | Travaux non déposés, homonymes | Identifiant du chercheur |
| Profil professionnel | Déclaration publique, exposition | Exactitude | Curriculum vitæ remis |
| Presse | Contexte, dates | Sources reprises | Origine première |
| Archives du Web | État ancien d'un site | Pages non enregistrées | Date de la capture |

## 7.21 Une demi-journée de recherche, minute par minute

Rien ne remplace l'observation d'un travail réel. Voici le 28 janvier de Salomé, consacré à une seule question : *la direction des essais a-t-elle commencé en 2021 ou en 2022 ?*

**9 h 00.** Elle relit les pièces. Le candidat dit « directeur des essais depuis 2021 ». Elle n'a pas encore reçu l'attestation. Elle écrit deux possibilités : prise de fonction en 2021, ou arrondi. Elle note ce que chacune prédit. Si la fonction date de 2021, un document de cette année devrait la mentionner.

**9 h 10.** `"Arcadine Systèmes" "directeur des essais"`. Aucun résultat pertinent. Elle essaie `"responsable des essais"`, puis `"test manager"`. La troisième forme renvoie une page de colloque.

**9 h 25.** Le programme du colloque de juin 2022 cite « A. Martin, responsable des essais ». Le lien vers les actes est rompu. Elle cherche le titre exact de la communication, puis le trouve sur le site de l'association organisatrice.

**9 h 50.** Elle lit les actes en entier, et pas seulement le nom. Une note de bas de page indique que les mesures ont été réalisées « entre janvier et mars 2022 ». L'élément ne concerne pas la question. Elle ne le relève pas.

**10 h 10.** Archives du Web, page « équipe » d'Arcadine. Une copie de septembre 2021 existe : la fonction de responsable des essais est occupée par **quelqu'un d'autre**. Elle est tentée de conclure. Elle s'arrête. La page pouvait être en retard. Elle conserve la copie et note : « fonction occupée par un tiers sur la page de septembre 2021, à confirmer ». Elle n'écrit pas le nom de cette personne, qui n'a rien à voir avec le dossier.

**10 h 40.** Elle cherche une annonce de nomination dans la presse professionnelle, avec deux moteurs. Rien. Elle l'inscrit au journal.

**11 h 00.** L'attestation d'Arcadine arrive par courrier. Intérim depuis le 2 novembre 2021, nomination au 1er mars 2022. Tout concorde : l'ancienne page de septembre, l'intérim de novembre, le colloque de juin.

**11 h 15.** Elle rédige trois lignes. « Fonction exercée à titre intérimaire à partir du 2 novembre 2021 et à titre définitif à partir du 1er mars 2022 (DOC-006), sous l'intitulé "responsable". Mention publique concordante en juin 2022 (DOC-007). Le parcours déclaré indique "directeur depuis 2021". »

**11 h 30.** Elle supprime les onze onglets restants sans les enregistrer.

Deux heures et demie pour trois lignes. Un lecteur extérieur pourrait trouver cela long. Ces trois lignes, en revanche, ne bougeront plus.

## 7.22 L'intelligence artificielle dans la recherche

Un assistant peut rendre quatre services. Proposer des synonymes et des traductions d'un intitulé de poste. Résumer un document **que l'on a déjà** et que l'on relira. Relire un rapport pour y repérer un mot accusateur. Écrire un petit programme.

Il en rend trois mauvais. Identifier une personne, parce qu'il fusionne les homonymes. Affirmer un fait sans source vérifiable. Juger une fiabilité ou un risque, parce que ses raisons ne sont pas examinables et peuvent refléter des préjugés.

La DGSI cite l'exemple d'une entreprise qui confiait à un outil étranger l'évaluation complète de ses partenaires, sans vérifier ses réponses.[^t1-i7-ia] Pour une personne, l'erreur serait encore plus grave. On ajoute une règle de confidentialité : aucun nom, aucune pièce, aucun détail du dossier n'entre dans un service grand public. Le cours [IA et sécurité](../../../ia/ia-et-securite/index.md) en explique les raisons techniques.

## 7.23 Dix erreurs de recherche

1. Chercher la personne avant la question.
2. S'arrêter au premier résultat qui convient.
3. Lire l'extrait du moteur au lieu de la page.
4. Prendre la date de publication pour la date du fait.
5. Compter les copies comme des confirmations.
6. Oublier d'enregistrer une recherche vide.
7. Confondre société, établissement et marque.
8. Déduire un intérêt d'un simple nom sur une page.
9. Conserver une information « au cas où ».
10. Chercher plus longtemps sur les personnes que l'on trouve antipathiques.

La dixième ne se voit jamais dans un rapport. On la repère en comparant le temps consacré à chaque dossier.

## 7.24 Exercice

**Mission.** Vous devez vérifier si une société fictive, Tellurine, a été en relation avec votre organisation, et si une candidate la dirigeait encore en 2024. Écrivez les cinq premières lignes de votre journal de recherche, avec la source, la requête et ce que vous conclurez si le résultat est vide.

**Corrigé possible.** 1. Annuaire des entreprises, recherche par nom puis relevé du numéro ; vide : vérifier l'orthographe et les anciens noms. 2. Registre national, liste des dirigeants et des actes, avec ce numéro ; vide : la société est peut-être étrangère. 3. BODACC, avec le numéro, pour les annonces de 2023 à 2025 ; vide : aucun changement **publié**, ce qui ne prouve pas l'absence de changement. 4. Service des achats, question fermée sur les commandes de 2022 à aujourd'hui ; vide : pas de relation directe connue, penser à la sous-traitance. 5. BOAMP, noms des deux sociétés ; vide : pas de marché public publié en commun.

**Point d'attention.** La candidate elle-même n'apparaît dans aucune requête avant la deuxième ligne. On a cherché la société, puis lu qui la dirigeait.

[^t1-i7-ia]: DGSI, « flash ingérence » n° 117, décembre 2025, disponible sur le [site de la DGSI](https://www.dgsi.interieur.gouv.fr/).
[^t1-i7-annu]: DINUM, [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/), données publiques réunies à partir de plusieurs administrations.
[^t1-i7-rbe]: Service-Public Entreprendre, [accès au registre des bénéficiaires effectifs](https://entreprendre.service-public.gouv.fr/actualites/A17554?lang=fr), et Lefebvre Dalloz, [règles en vigueur depuis le 26 avril 2026](https://formation.lefebvre-dalloz.fr/actualite/registre-des-beneficiaires-effectifs-nouvelles-regles-dacces-et-procedure-renforcee-depuis-le-26-avril-2026).
