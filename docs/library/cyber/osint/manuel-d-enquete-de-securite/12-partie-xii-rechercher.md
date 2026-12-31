---
title: Partie XII — Rechercher
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - index.md
---

## Chapitre 57 — Lire les documents

La plupart des affaires se résolvent dans les papiers que l'organisation possède déjà. On les néglige, parce qu'ils n'ont rien de secret.

### 57.1 Partir du processus

On demande d'abord comment les choses se passent **quand tout va bien**. Qui prépare une offre ? Dans quel outil ? Qui la relit, la signe, l'envoie ? Une assistante qui fait ce travail depuis dix ans l'explique mieux qu'une procédure. On dessine le chemin, puis on y place les personnes et les systèmes. L'anomalie apparaît souvent d'elle-même : une étape sautée, une copie inutile, un compte partagé.

Chez Arvel, Maud découvre que chaque offre passe par la boîte de **Lise Ferrand**, qui met en page la version définitive. Lise n'avait pas été citée. Personne n'avait pensé à elle, justement parce que tout passe par elle.

### 57.2 Lire un document comme une trace

Un document a un contenu et une vie. Qui l'a créé ? Combien de versions ? Quand a-t-il été imprimé ? Les métadonnées aident, mais elles se modifient et dépendent des réglages d'un ordinateur. Elles orientent, elles ne concluent pas seules.

On compare aussi un document à ceux qui lui ressemblent. Une facture isolée est convaincante. Posée à côté de vingt autres du même fournisseur, elle révèle une police différente, un numéro hors séquence ou une adresse apparue le mois où un acheteur est arrivé.

### 57.3 Les absences

Ce qui manque est une information. Un compte rendu introuvable, un trou de deux jours dans un journal, un mail auquel on répond et qui n'existe plus. On note l'absence sans l'interpréter. Une panne, un déménagement ou une règle d'archivage expliquent la plupart des trous. On vérifie ces explications avant d'en imaginer de plus excitantes.


## Chapitre 58 — Les traces numériques

L'enquêteur n'a pas besoin d'être informaticien. Il doit savoir **quoi demander**, comprendre ce que la réponse prouve et reconnaître quand elle dépasse ses compétences.

### 58.1 Les bonnes questions à l'informatique

« Donnez-moi tout sur Marc » produit une montagne illisible et illégale. On demande plutôt : « Quels comptes ont ouvert le fichier de l'offre n° 3 entre le 5 et le 9 octobre, et depuis quels appareils ? » Une question fermée sur un **objet** plutôt que sur une personne est plus respectueuse et plus efficace. Elle peut révéler quelqu'un que l'on n'attendait pas.

Pour chaque extraction, on demande aussi le nom du système, le fuseau horaire de ses heures, ce qu'il n'enregistre pas, et qui peut modifier ses journaux.

### 58.2 Les sources utiles

La messagerie garde les envois, les connexions et les **règles** de classement. Le partage de fichiers garde les ouvertures et les versions. L'annuaire garde les connexions et les changements de droits. Le portique garde les passages, avec une horloge parfois fantaisiste. Le poste garde les supports branchés et les programmes lancés. L'imprimante garde plus que l'on ne croit. Le cours [Gestion des identités et des accès (IAM)](../../hardening/gestion-des-identites-et-des-acces-iam/index.md) explique comment un compte se vole malgré un mot de passe correct.

### 58.3 L'erreur du compte et de la personne

On l'a dit au chapitre 37, et l'on y revient, car elle fait condamner des innocents. Pour relier un compte à une personne, on croise au moins deux éléments indépendants : un badge, une présence en réunion, un appel téléphonique, un appareil habituel. On cherche ensuite ce qui **romprait** le lien : une connexion simultanée ailleurs, un mot de passe collé sous le clavier, une session laissée ouverte, un accès délégué.

### 58.4 Ce que Samia trouve

Le 6 octobre à 18 h 50, la boîte de Lise a été ouverte depuis une adresse qui appartient à un hébergeur étranger. Trente-cinq secondes plus tard, une **règle de transfert** a été créée : tout message contenant le mot « offre » est copié vers une adresse externe. À cette heure, Lise était dans une réunion qui a débordé, devant six témoins.

Samia ne conclut pas que « Lise a été piratée ». Elle écrit : « Le compte a été utilisé depuis un appareil inconnu à un moment où Mme Ferrand était physiquement ailleurs. » Elle cherche ensuite d'autres règles, et en trouve une plus ancienne, créée en mars.

### 58.5 Parler avec un expert

L'expert répond à la question qu'on lui pose. S'il reçoit « Est-ce que Lise a été piratée ? », il doit deviner ce que ce mot signifie. S'il reçoit « Quels appareils ont ouvert cette boîte entre le 1er et le 9 octobre, et lesquels n'avaient jamais été vus auparavant ? », il peut répondre et dire comment il l'a su.

On lui demande de séparer ce qu'il **observe**, ce qu'il en **déduit**, et ce qu'il **ne peut pas** savoir. On lui fait relire la phrase du rapport qui résume son travail. C'est là que se produisent les déformations : « une connexion depuis une adresse attribuée à un hébergeur situé dans tel pays » devient en trois relectures « une attaque de tel pays ». Une adresse désigne un point de passage, et un point de passage se loue pour quelques euros.


## Chapitre 59 — Les sources ouvertes

Registres d'entreprises, décisions de justice, presse, pages archivées, réseaux professionnels : beaucoup de réponses sont publiques. **Public ne signifie pas libre d'usage.** Le RGPD s'applique à une information trouvée sur Internet comme à celle d'un tiroir.

### 59.1 Des limites à respecter

On consulte ce qui est accessible à tous, sans contourner un accès, sans fausse identité et sans demander une amitié sous un prétexte. On ne photographie pas la vie familiale d'un salarié pour vérifier une fuite de prix. On garde l'adresse de la page, l'heure, une capture complète et son empreinte, car une page change ou disparaît.

Le **protocole de Berkeley**, rédigé pour les enquêtes internationales avec le Haut-Commissariat des Nations unies aux droits de l'homme, propose des principes utiles à toute recherche numérique : responsabilité, compétence, objectivité, légalité et sécurité.[^berkeley] Les cours [OSINT — cours complet](../osint-cours-complet/index.md) et [Due diligence](../../cti/due-diligence/index.md) donnent les techniques et les registres.

### 59.2 Les homonymes

C'est le piège le plus courant et le plus injuste. Un nom, une ville et une profession identiques ne suffisent pas. On cherche un identifiant qui ne se partage pas, comme un numéro d'immatriculation de société ou une date de naissance obtenue régulièrement. À défaut, on écrit « homonymie possible » et l'on n'utilise pas l'information contre quelqu'un.

### 59.3 Se rendre visible

Chercher laisse aussi des traces. Un réseau professionnel peut annoncer votre visite. Une requête sur un domaine contrôlé par un attaquant l'avertit que vous l'avez trouvé. Samia ne visite pas l'adresse qui reçoit les copies. Elle interroge des bases publiques qui ont déjà enregistré ce domaine : il a été créé en février et imite, à une lettre près, celui d'un sous-traitant d'Arvel.

### 59.4 Les outils d'IA

Un modèle de langage résume un long document ou propose des hypothèses oubliées. Il invente aussi des faits et des références avec un ton parfaitement assuré. On ne lui confie pas un dossier nominatif dans un service grand public. On ne lui demande **jamais** si quelqu'un ment ou s'il est coupable. Les images, les voix et les documents peuvent désormais être fabriqués ; une pièce surprenante se vérifie à sa source, par un canal que l'on connaissait déjà. Le cours [IA et sécurité](../../ia/ia-et-securite/index.md) traite de ces usages.

[^berkeley]: Human Rights Center, université de Californie à Berkeley, et HCDH, [*Berkeley Protocol on Digital Open Source Investigations*](https://humanrights.berkeley.edu/publications/berkeley-protocol-on-digital-open-source-investigations/), disponible aussi en français.


## Chapitre 60 — L'argent et les relations

Dans une fraude, on suit les flux. Dans une fuite, on suit les intérêts. Dans les deux cas, on dessine **qui est relié à qui**, puis on se méfie du dessin.

### 60.1 Les flux financiers

On reconstitue un paiement de bout en bout : la demande, le bon de commande, la livraison, la facture, la validation, le compte bancaire. Une fraude se glisse là où deux de ces étapes sont faites par la même personne. On recherche des montants juste au-dessous d'un seuil de validation, des factures aux numéros qui se suivent alors que le fournisseur prétend avoir d'autres clients, un compte bancaire modifié peu avant un paiement, ou une même adresse pour un salarié et un prestataire. Le cours [FININT — investigation financière](../finint-investigation-financiere/index.md) va plus loin.

Aucun de ces signes n'est une preuve. Un fournisseur débutant peut n'avoir qu'un client. Un seuil attire naturellement les montants voisins, parce que les gens négocient pour rester dessous.

### 60.2 Les liens entre personnes

Un schéma de relations aide à voir un intermédiaire oublié. Il a un défaut : un trait dessiné ressemble à une complicité. On inscrit donc sur chaque trait sa **nature**, sa **date** et sa **source**. « Collègues de 2016 à 2018, selon leurs profils publics » n'accuse personne. Un trait sans légende est effacé.

### 60.3 Le mobile

On cherche rarement le mobile en premier. Il fournit une histoire séduisante, et beaucoup de gens ont des raisons d'en vouloir à leur employeur sans jamais rien faire. L'étude citée au chapitre 47 indique qu'un train de vie supérieur aux revenus connus est le signe d'alerte le plus fréquent, observé chez presque 40 % des auteurs de fraude.[^acfe-2] Il manque l'autre moitié du calcul : combien d'honnêtes gens vivent au-dessus de leur salaire grâce à un conjoint, un héritage ou un crédit ? Un signe fréquent chez les coupables n'est pas pour autant un signe de culpabilité.

[^acfe-2]: Association of Certified Fraud Examiners, [*Occupational Fraud 2026: A Report to the Nations*](https://www.acfe.com/en-us/-/media/files/acfe/pdfs/rttn/2026/2026-report-to-the-nations.pdf), 2026.


## Chapitre 61 — Regarder les lieux

Une demi-heure sur place évite parfois trois semaines de raisonnement. On découvre qu'une imprimante partagée se trouve dans un couloir ouvert aux visiteurs, qu'une porte ne ferme plus, ou que tout le monde connaît le code.

### 61.1 Une méthode simple

On prévient le responsable du lieu, sauf raison contraire écrite. On observe sans toucher. On photographie d'abord l'ensemble, puis la zone, puis le détail, avec un repère de taille. On évite les visages. On dessine un plan à main levée. On note l'heure, l'éclairage, le bruit et les personnes présentes. On ne déplace un objet qu'après l'avoir photographié et avec une raison.

S'il y a eu une infraction sérieuse, on ne fait rien de tout cela. On écarte les gens, on ferme et l'on appelle la police.

### 61.2 Refaire le chemin

Un témoin dit avoir vu quelqu'un depuis sa place. On s'y assoit. L'angle est bouché par une armoire installée en août. Le témoin ne ment pas : il a peut-être confondu deux souvenirs. On pose la question plus tard, sans triompher.

### 61.3 Le constat par un tiers

Lorsqu'un état des lieux ou une page web risque de disparaître et d'être contesté, un **commissaire de justice** peut établir un constat. Son intervention coûte moins cher qu'un débat sur l'authenticité d'une capture. On lui montre exactement ce qu'il doit constater, sans lui demander d'interpréter.


## Chapitre 62 — Construire la chronologie

S'il ne fallait garder qu'un outil, ce serait celui-ci. Une chronologie met les sources côte à côte, révèle les trous et tue les fausses causes : ce qui arrive après ne peut pas avoir provoqué ce qui arrive avant.

### 62.1 Le problème des horloges

Chaque système a son heure. L'un enregistre en temps universel, l'autre à l'heure de Paris, un troisième avance de quatre minutes parce que personne ne l'a réglé. En octobre, l'écart entre l'heure universelle et Paris est de deux heures ; en décembre, il est d'une heure. Une comparaison faite à l'œil produit des coupables imaginaires.

On mesure l'écart d'une horloge en la comparant à une heure sûre, et l'on note la mesure, la date et la méthode. Puis l'on convertit tout dans un seul fuseau.

### 62.2 Atelier : fusionner six sources

Le fichier suivant rassemble des événements du 6 octobre. La colonne `ecart_s` indique de combien de secondes l'horloge de la source avance ou retarde. Celle du portique a quatre minutes de retard.

```csv
source;horodatage;fuseau;ecart_s;piece;fait
badge;2026-10-06 18:42:10;Europe/Paris;-240;P04;Sortie de Marc Aubrac par le portique
messagerie;2026-10-06 16:51:33;UTC;0;P07;Règle de transfert créée sur la boîte de Lise Ferrand
connexion;2026-10-06 16:50:58;UTC;0;P06;Connexion à la boîte de Lise Ferrand depuis un hébergeur étranger
agenda;2026-10-06 18:30:00;Europe/Paris;0;P09;Fin prévue de la réunion de chiffrage
fichier;2026-10-06 19:20:00;Europe/Paris;0;P11;Offre finale envoyée par messagerie à Lise Ferrand
messagerie;2026-10-06 17:20:04;UTC;0;P08;Copie de l'offre transférée vers une adresse externe
```


```python
"""Fusionner des sources aux horloges différentes en une seule chronologie UTC."""
import csv
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
lignes = []
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for l in csv.DictReader(f, delimiter=";"):
        fuseau = timezone.utc if l["fuseau"] == "UTC" else ZoneInfo(l["fuseau"])
        t = datetime.fromisoformat(l["horodatage"]).replace(tzinfo=fuseau)
        # écart = horloge de la source moins heure exacte, en secondes
        t -= timedelta(seconds=int(l["ecart_s"]))
        lignes.append((t.astimezone(timezone.utc), l))

lignes.sort(key=lambda x: x[0])
precedent = None
for t, l in lignes:
    delai = "" if precedent is None else f"+{int((t - precedent).total_seconds())} s"
    print(f"{t:%H:%M:%S} UTC | {t.astimezone(PARIS):%H:%M:%S} Paris | "
          f"{delai:>8} | {l['piece']} | {l['fait']}")
    precedent = t
```


Le résultat remet les événements dans leur ordre réel.

```text
16:30:00 UTC | 18:30:00 Paris |          | P09 | Fin prévue de la réunion de chiffrage
16:46:10 UTC | 18:46:10 Paris |   +970 s | P04 | Sortie de Marc Aubrac par le portique
16:50:58 UTC | 18:50:58 Paris |   +288 s | P06 | Connexion à la boîte de Lise Ferrand depuis un hébergeur étranger
16:51:33 UTC | 18:51:33 Paris |    +35 s | P07 | Règle de transfert créée sur la boîte de Lise Ferrand
17:20:00 UTC | 19:20:00 Paris |  +1707 s | P11 | Offre finale envoyée par messagerie à Lise Ferrand
17:20:04 UTC | 19:20:04 Paris |     +4 s | P08 | Copie de l'offre transférée vers une adresse externe
```


### 62.3 Lire le résultat sans l'embellir

Que voit-on ? L'offre est sortie quatre secondes après son arrivée : c'est une machine qui l'a transférée, pas une main. Marc a quitté le bâtiment près de cinq minutes avant la connexion suspecte. Cela ne le disculpe pas à lui seul, puisqu'une connexion peut se faire de n'importe où. L'heure de fin de réunion est **prévue**, non constatée ; les témoins diront qu'elle a débordé. Chaque ligne porte un numéro de pièce, pour que le lecteur puisse vérifier.


## Chapitre 63 — Confronter les hypothèses

On a maintenant des hypothèses et des éléments. L'instinct pousse à compter ce qui confirme la favorite. La méthode demande l'inverse : chercher ce qui **contredit** chacune, et garder celle qui résiste le mieux.

### 63.1 Le tableau

On place les éléments en lignes et les hypothèses en colonnes. À chaque croisement, on se demande : *si cette hypothèse était vraie, serais-je surpris de trouver cet élément ?* Cette analyse des hypothèses concurrentes vient du renseignement ; le cours [Modèles d'analyse de la menace](../../cti/modeles-d-analyse-de-la-menace/index.md) la présente avec d'autres techniques.

### 63.2 Atelier : mesurer les contradictions

Le programme ci-dessous additionne les contradictions, pondérées par la fiabilité de chaque élément, puis vérifie si le classement dépend d'un seul d'entre eux.

```python
"""Matrice d'hypothèses : compter ce qui contredit, pas ce qui confirme.

Chaque élément : libellé, fiabilité de 1 à 3, compatibilité avec A, B et C.
"+" compatible, "0" sans effet, "-" gêne, "--" contredit."""
HYPOTHESES = ["A. Départ du commercial", "B. Boîte compromise", "C. Fuite chez un client"]
ELEMENTS = [
    ("Entretien d'embauche chez un concurrent", 3, "+", "0", "0"),
    ("Règle de transfert créée à distance",      3, "-", "+", "--"),
    ("Troisième offre jamais vue du commercial", 3, "--", "+", "0"),
    ("Client n° 2 jamais destinataire du détail", 2, "0", "0", "--"),
    ("Rumeur : « il en veut à la direction »",   1, "+", "0", "0"),
]
POIDS = {"--": 2, "-": 1, "0": 0, "+": 0}


def score(elements):
    return [sum(fiab * POIDS[notes[i]] for _, fiab, *notes in elements)
            for i in range(len(HYPOTHESES))]


base = score(ELEMENTS)
for nom, s in sorted(zip(HYPOTHESES, base), key=lambda x: x[1]):
    print(f"{nom:<28} contradictions pondérées : {s}")

print("\nSi l'on retire un élément, qui reste en tête ?")
for i, e in enumerate(ELEMENTS):
    s = score(ELEMENTS[:i] + ELEMENTS[i + 1:])
    tete = [h[0] for h, v in zip(HYPOTHESES, s) if v == min(s)]
    print(f"- sans « {e[0]} » : {', '.join(tete)}")

print("\nÉléments qui ne départagent rien :")
for nom, _, *notes in ELEMENTS:
    if len({POIDS[n] for n in notes}) == 1:
        print("-", nom)
```


```text
B. Boîte compromise          contradictions pondérées : 0
A. Départ du commercial      contradictions pondérées : 9
C. Fuite chez un client      contradictions pondérées : 10

Si l'on retire un élément, qui reste en tête ?
- sans « Entretien d'embauche chez un concurrent » : B
- sans « Règle de transfert créée à distance » : B
- sans « Troisième offre jamais vue du commercial » : B
- sans « Client n° 2 jamais destinataire du détail » : B
- sans « Rumeur : « il en veut à la direction » » : B

Éléments qui ne départagent rien :
- Entretien d'embauche chez un concurrent
- Rumeur : « il en veut à la direction »
```


Les deux éléments sur lesquels reposait toute la certitude du directeur sont précisément ceux qui ne départagent rien.

### 63.3 Ce que ce calcul n'est pas

Un score de zéro n'est pas une preuve. Il signifie qu'**aucun élément recueilli** ne contredit l'hypothèse, ce qui arrive aussi lorsqu'on n'a pas cherché. Les notes sont des jugements humains, et une autre personne en mettrait d'autres. Deux enquêteurs remplissent donc le tableau séparément, puis discutent de leurs différences. Le profit vient de cette discussion, bien plus que de l'addition.

Il reste une question que le tableau ne pose pas : un salarié aurait-il pu **aider** celui qui a compromis la boîte ? Les hypothèses peuvent se combiner. Maud l'inscrit pour les entretiens.

### 63.4 Exercice de synthèse

**Mission.** Trois sources décrivent une sortie de fichier. Le serveur indique 14 h 02, en temps universel. Le badge du salarié A indique une sortie à 15 h 50, heure de Paris, en été. Le compte utilisé est celui du salarié B, dont le mot de passe était noté sur son bureau. Que peut-on conclure ?

**Corrigé.** En été, 14 h 02 en temps universel correspond à **16 h 02** à Paris. Le salarié A était donc sorti depuis douze minutes, si le badge est exact et s'il n'est pas rentré par un autre accès. Le compte de B prouve l'usage du compte, pas la présence de B. Le mot de passe affiché élargit la liste des personnes possibles. On vérifie l'horloge du badge, l'adresse de connexion et la présence de B. On écrit pour l'instant : « Le fichier a été copié à 16 h 02 depuis le compte de B. L'auteur du geste n'est pas identifié. »
