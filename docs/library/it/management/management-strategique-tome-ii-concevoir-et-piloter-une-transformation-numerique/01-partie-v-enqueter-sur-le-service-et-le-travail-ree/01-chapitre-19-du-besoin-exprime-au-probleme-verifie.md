---
title: Chapitre 19 — Du besoin exprimé au problème vérifié
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

## 19.1 Un cahier des charges déjà écrit

M1. Olivier Sarre vous tend un document de quarante pages. *« Le besoin est là-dedans. Il n'y a plus qu'à consulter. »* Le texte décrit les écrans, les couleurs d'alerte et le calcul d'itinéraire des techniciens. Une note de bas de page remercie un éditeur « pour son aide à la formalisation ».

Vous cherchez la phrase qui explique ce qui ne va pas aujourd'hui. Il n'y en a pas.

Que demandez-vous à Olivier, sans le vexer ?

## 19.2 Quatre choses qui arrivent sous le même nom

Ce que l'on appelle « un besoin » mélange presque toujours quatre éléments. Les séparer constitue l'essentiel du travail.

**Le symptôme** est ce que quelqu'un a constaté : *des hôpitaux rappellent pour savoir où en est leur demande.* Il est observable.

**La cause supposée** est l'explication que l'on en donne : *parce que les techniciens sont mal affectés.* C'est une hypothèse, même quand elle est énoncée avec assurance.

**La contrainte imposée** limite les solutions : *l'outil doit être en service avant le salon professionnel.* Elle peut être réelle, négociable ou imaginaire.

**La solution déjà vendue** est ce que le document décrit : *un calcul d'itinéraire.* Elle a souvent été choisie avant que le problème soit posé, et pour de bonnes raisons humaines. Olivier a vu une démonstration, l'outil lui a paru clair, et il porte ce dossier seul depuis un an.

Prenons trois phrases du cahier des charges et trions-les.

| Phrase du document | Nature | Ce qu'il faudrait savoir |
|---|---|---|
| « Le système devra affecter le technicien le plus proche » | Solution | L'attente vient-elle de la distance ? |
| « 30 % des demandes sont relancées par le client » | Symptôme | Compté comment, sur quelle période ? |
| « L'hébergement sera assuré en France » | Contrainte | Qui l'exige : la loi, un client, une habitude ? |

## 19.3 Interroger sans souffler la réponse

L'entretien est l'outil principal de cette étape, et il se rate facilement. Trois principes le rendent utile.

**Demandez des faits, pas des avis.** « Êtes-vous satisfait de l'outil ? » produit une politesse. « Racontez-moi la dernière demande qui s'est mal passée » produit une histoire, avec une date, des personnes et des attentes. La mémoire d'un cas précis est bien meilleure que l'impression générale.

**Laissez du silence.** La phrase qui compte arrive souvent après une pause, précédée de « en fait ».

**Évitez de proposer la cause.** « Est-ce que l'affectation vous ralentit ? » sera approuvé par quiconque a envie d'être aimable. « Qu'est-ce qui se passe entre le moment où l'hôpital appelle et le moment où vous vous connectez ? » laisse l'autre désigner lui-même l'obstacle.

Il faut aussi choisir *qui* l'on interroge. La direction connaît l'intention. Les managers connaissent l'organisation. Ceux qui savent ce qui se passe sont ailleurs : les personnes qui font le travail, celles qui le reçoivent, et le support, qui entend toutes les plaintes. Dans le cas d'HELIOMED, il faut au moins Bastien Roche, qui intervient la nuit, une personne chez Norélis, et Amina Keller, ingénieure biomédicale d'un hôpital client.

Voici un extrait de l'entretien avec Amina.

> *— Racontez-moi la dernière panne.*
> — Mardi, la passerelle du quatrième étage. J'appelle à 9 h. On me donne un numéro. À 11 h, un monsieur très gentil me rappelle, il a besoin que j'autorise sa connexion. Je suis en réunion jusqu'à 14 h.
> *— Et à 14 h ?*
> — Je valide. Il me dit que son autorisation à lui a expiré entre-temps, il faut qu'il en redemande une chez vous.
> *— Combien de temps a duré la réparation ?*
> — Dix minutes. Enfin… en fait, je crois qu'il savait depuis le matin ce que c'était.

En six répliques, le calcul d'itinéraire a disparu. Personne ne s'est déplacé. L'attente vient de **deux autorisations qui ne sont jamais valides en même temps**. Aucune page du cahier des charges n'en parle.

Un entretien n'est toutefois qu'un cas. Il donne une hypothèse, que les chapitres suivants mettront à l'épreuve sur cinquante demandes.

## 19.4 Remonter aux causes, et savoir s'arrêter

La méthode des **cinq pourquoi** (*five whys*), issue de Toyota, consiste à demander « pourquoi ? » jusqu'à atteindre une cause sur laquelle on peut agir.

*L'hôpital a attendu cinq heures. Pourquoi ?* L'autorisation avait expiré. *Pourquoi ?* Elle dure deux heures. *Pourquoi deux heures ?* Parce qu'un audit a demandé des accès de courte durée. *Pourquoi compter depuis la demande, et non depuis la connexion ?* Parce que le formulaire a été conçu ainsi. *Pourquoi personne ne l'a-t-il signalé ?* Parce que chacun a cru que c'était une exigence de la sécurité.

La démarche est efficace, et critiquée à juste titre. Elle suppose une cause unique au bout d'une seule chaîne. Deux personnes arriveraient à deux racines différentes selon leurs réponses. Et elle s'arrête volontiers à la faute d'une personne. On la complète donc en demandant à chaque étape : *quelles autres causes auraient produit le même effet ?*

Ici, l'enquête est inconfortable pour vous. La règle qui bloque vient de **votre propre service**. C'est un cas fréquent, et la façon dont vous le rapporterez déterminera la confiance que l'on vous accordera ensuite.

## 19.5 Un symptôme peut désigner un coupable

Se tromper de problème n'a pas toujours pour seule conséquence un logiciel inutile. Au Royaume-Uni, pendant plus de dix ans, le logiciel de caisse Horizon a affiché des manquants dans les comptes d'agences postales. Un symptôme : *l'argent n'y est pas.* Deux causes possibles : *quelqu'un l'a pris*, ou *le chiffre est faux*. L'organisation a retenu la première et traité les gérants d'agence en suspects. Le chapitre 20 reprend ce dossier, dont les conséquences humaines ont été désastreuses.

La leçon tient en une règle. **Quand le symptôme est produit par un système, le système fait partie des causes possibles**, et il faut le dire avant de chercher un responsable.

## 19.6 Une méthode : l'énoncé de problème

L'enquête se conclut par un texte de quelques lignes que toutes les parties peuvent signer. Il contient cinq éléments et **aucune solution**.

> **Qui** subit le problème, **quoi** exactement, **combien** et **depuis quand**, avec quelles **conséquences**, et ce que **l'on ne sait pas encore**.

Version d'HELIOMED, après douze entretiens :

> *Quand la passerelle d'un hôpital tombe en panne, le service est rétabli en 31 heures en médiane, sur cinquante demandes suivies en M0. L'intervention elle-même dure deux heures. Le reste est une succession d'attentes, dont la plus longue, onze heures, est celle des autorisations de connexion. Deux marchés sur trois ont été perdus parce que nous ne pouvions garantir aucun délai. Nous ignorons encore ce qui distingue les demandes les plus longues, et si les nuits se passent autrement que les journées.*

Testez-le ainsi : si quelqu'un peut y lire le nom d'un produit, l'énoncé est à refaire. Et faites-le relire à Olivier *avant* toute diffusion. Il y perd son calcul d'itinéraire. Il y gagne un argument bien plus fort pour obtenir un budget.

```mermaid
flowchart TD
    S["« Il nous faut tel outil »"] --> Q["Racontez-moi la dernière fois<br/>que cela s'est mal passé"]
    Q --> F["Un fait, compté et daté"]
    F --> E["Énoncé : qui, quoi, combien,<br/>depuis quand, conséquences, inconnues"]
    E --> T{"Peut-on y lire<br/>le nom d'un produit ?"}
    T -- oui --> Q
    T -- non --> P{"Toutes les parties<br/>le signent-elles ?"}
    P -- non --> Q
    P -- oui --> C["Chercher des réponses,<br/>dont celle qui était demandée"]
```


*On revient à la solution de départ à la fin. Elle est parfois la bonne, et l'on sait alors pourquoi.*

**Là où la méthode se retourne.** Il arrive que la solution demandée soit la bonne et que l'enquête fasse perdre un mois. Si la réglementation impose une fonction, si l'outil actuel cesse d'être maintenu en mars, l'énoncé de problème tient en une ligne et il faut avancer. L'enquête devient aussi un abus quand elle sert à user la patience du demandeur. Fixez une durée avant de commencer : deux semaines et douze entretiens suffisent dans la plupart des cas. Chez Atelier Martin, une heure dans l'atelier, pendant que la machine tourne, remplace avantageusement les douze.

## 19.7 Exercice : la salle d'attente numérique

Le directeur d'un centre de santé demande « une borne d'accueil, parce que les patients attendent trop ». Vous obtenez ces informations.

- *Secrétaire :* « Le matin, j'ai la file devant moi et le téléphone qui sonne. Je ne peux pas faire les deux. »
- *Patient :* « J'arrive à l'heure. C'est le médecin qui a quarante minutes de retard. »
- *Relevé d'une semaine :* attente à l'accueil, 6 minutes en moyenne ; attente avant consultation, 38 minutes.
- *Médecin :* « On me met des rendez-vous de quinze minutes. Les nouveaux patients en prennent trente. »
- *Vendeur de la borne :* « Nos clients constatent 80 % d'attente en moins à l'accueil. »

**À produire :** le tri entre symptôme, cause supposée et solution ; l'énoncé de problème ; deux actions peu coûteuses.

??? success "Corrigé"

    *Symptôme :* les patients attendent. *Cause supposée par le directeur :* l'enregistrement est lent. *Solution déjà choisie :* la borne.

    Même si la borne tient sa promesse, 80 % de 6 minutes font moins de 5 minutes gagnées sur 44. L'affirmation du vendeur peut être exacte et sans rapport avec le problème.

    *Énoncé possible :* « Les patients attendent 44 minutes en moyenne, dont 38 après l'enregistrement. Les consultations de nouveaux patients durent environ deux fois le créneau prévu, selon un médecin ; nous n'avons pas mesuré leur nombre ni leur répartition. Séparément, la secrétaire ne peut pas répondre au téléphone aux heures d'affluence, et nous ignorons combien d'appels sont perdus. »

    *Deux actions :* réserver des créneaux de trente minutes aux nouveaux patients, et compter les appels perdus pendant deux semaines.

    La borne peut redevenir pertinente si l'on montre qu'elle libère la secrétaire pour le téléphone. Ce serait alors la solution d'un **autre** problème, celui des appels, et elle se jugerait là-dessus.

    **Erreur fréquente.** Répondre au directeur que sa demande est mauvaise. Il a raison sur le symptôme, et c'est par là qu'il faut commencer.

## 19.8 À retenir

Une demande mélange symptôme, cause supposée, contrainte et solution. Les entretiens rapportent des faits quand on demande un cas récent, et des opinions quand on demande un avis. Une cause trouvée au bout d'une chaîne reste une hypothèse. L'énoncé de problème ne contient aucun produit et avoue ce qu'il ignore.

**Question de transfert.** La dernière exigence de sécurité que vous avez imposée était-elle une contrainte, ou une solution déjà choisie ?

**Pour continuer.** Chapitre 20 pour l'observation, chapitre 23 pour le choix de la réponse. [Manuel d'enquête de sécurité](../../../../cyber/osint/manuel-d-enquete-de-securite/index.md) développe la conduite d'un entretien dans un autre contexte.

**Bibliographie commentée.** *Doctrine :* la méthode des cinq pourquoi est décrite par Taiichi Ohno dans *Toyota Production System* (1988 pour l'édition anglaise). *Pratique :* les conseils d'entretien de ce chapitre reprennent des usages courants de la recherche auprès des utilisateurs et de la sociologie de terrain ; ils s'apprennent en enregistrant, avec l'accord de la personne, ses propres entretiens, puis en comptant ses questions fermées.

---
