---
title: Chapitre 76 — Intégrer une société ou séparer une filiale
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XV — Décider dans des transformations complexes
  - index.md
---

## 76.1 Cent soixante personnes de plus

M41. HELIOMED annonce l'achat d'**Orsane**, fabricant grenoblois de capteurs : 160 salariés, 18 M€ de chiffre d'affaires. La signature est prévue pour M48. Vous faites une première visite. Le directeur commercial d'Orsane a déjà promis à un client une offre commune. Le responsable informatique, seul à son poste, vous accueille avec un café : *« Nous, on est agiles. Pas de mot de passe compliqué ici. »*

Pierre Vasseur veut « une seule entreprise en six mois ». Inès Caron veut que rien ne change chez Orsane, « c'est pour ça qu'on l'achète ».

Et vous, vous vous demandez si quelqu'un y est déjà entré.

*Ce chapitre suit l'opération jusqu'à son terme. L'atelier 15 reviendra au moment où il a fallu l'avancer.*

## 76.2 On achète aussi le passé

Entre 2014 et 2018, des attaquants ont été présents dans les systèmes de réservation des hôtels Starwood. Marriott a acheté Starwood en 2016 et n'a découvert l'intrusion que deux ans plus tard. L'autorité britannique l'a sanctionné de 18,4 millions de livres, pour les manquements constatés après l'entrée en application du RGPD[^c76-ico]. Elle a reconnu qu'un examen approfondi n'est pas toujours possible avant un rachat. Elle a aussi rappelé que la vigilance ne s'arrête pas à la signature.

Le cours [Due diligence](../../../../cyber/cti/due-diligence/index.md) explique ce que l'on cherche avant l'achat. Le problème de ce chapitre commence le lendemain. On dispose alors d'un droit de regard que l'on n'avait pas, et d'une fenêtre d'environ trois mois pendant laquelle les mauvaises nouvelles sont encore celles *« de l'ancienne direction »*.

La première action n'est donc pas de raccorder les réseaux. C'est de **chercher une présence étrangère**, avant d'ouvrir la porte.

## 76.3 Jusqu'où intégrer ?

Philippe Haspeslagh et David Jemison ont proposé une grille encore très utilisée, qui croise deux besoins : celui de travailler ensemble, et celui de préserver l'autonomie de l'entreprise achetée[^c76-hj].

| | Peu de besoin d'autonomie | Fort besoin d'autonomie |
|---|---|---|
| **Fort besoin de travailler ensemble** | *Absorption :* tout est unifié | *Symbiose :* on garde les frontières, et on les ouvre peu à peu |
| **Peu de besoin de travailler ensemble** | *Simple détention* | *Préservation :* on protège ce qui fait sa valeur |

Cette grille s'applique **fonction par fonction**, et non à l'entreprise entière. C'est là que les deux directeurs se réconcilient.

| Domaine | Choix pour Orsane | Pourquoi |
|---|---|---|
| Identités, sauvegarde, signalement d'incident | **Absorber**, sous six mois | Le socle du chapitre 64 : une faiblesse ici expose tout le groupe |
| Finance, paie | Absorber, au 1ᵉʳ janvier | Obligations comptables |
| Outils de conception des capteurs | **Préserver** | C'est ce que l'on a acheté ; les changer ferait partir les ingénieurs |
| Support client | Symbiose | Un client commun, deux métiers |
| Messagerie | Absorber, mais **en dernier** | Symbolique et dérangeant ; peu urgent |

Une entreprise qui change tout le premier mois montre qui commande et perd ceux qu'elle voulait garder. Une entreprise qui ne change rien pendant deux ans possède une filiale qu'elle ne connaît pas.

## 76.4 Le premier jour

Le **premier jour** (*day one*), quatre choses doivent fonctionner : les gens sont payés ; ils savent qui contacter ; les clients sont servis ; **quelqu'un peut couper un accès**. Tout le reste attend.

Pour Orsane, vous préparez ceci.

- *Avant la signature, avec son accord :* une recherche de compromission de dix jours, par un tiers.
- *Premier jour :* un numéro d'urgence commun ; la seconde vérification pour les quatre administrateurs ; une sauvegarde isolée des plans de capteurs.
- *Aucune liaison directe entre les réseaux.* Les échanges passent par un espace partagé, surveillé, pendant six mois.
- *Avant et après :* des visites, sans questionnaire. Vous demandez au responsable informatique ce dont il est fier et ce qui l'inquiète.

Sa réponse à la seconde question : un ancien associé a gardé un accès. Il n'avait jamais osé le lui retirer. Il avait lâché, lors de votre première visite, que cet accès était « un peu ancien ». Vous l'avez fermé ensemble, le premier jour.

## 76.5 La dette des contrats transitoires

Une séparation pose le problème inverse. La même année, HELIOMED vend **HelioMove**, son application de bien-être. Cinq personnes, 12 000 utilisateurs, et un acheteur qui n'a pas encore d'informatique.

Pendant quelques mois, le vendeur continue de fournir des services à la société cédée, dans un **contrat de services transitoires** (*transitional services agreement*, TSA). Messagerie, hébergement, support. Ces contrats ont deux défauts. Ils sont signés vite. Et ils durent, car aucune des deux parties n'a envie d'y travailler.

| Service | Fin prévue | Prix mensuel | Prix au-delà | Ce qui doit être prouvé |
|---|---|---:|---:|---|
| Hébergement | 4 mois | 6 k€ | **12 k€** | L'application tourne ailleurs pendant une semaine |
| Identités | 2 mois | 2 k€ | 6 k€ | Plus aucun compte HELIOMED |
| Support | 3 mois | 4 k€ | 8 k€ | Trois demandes traitées sans nous |

Le prix qui double n'est pas une punition : il donne à l'acheteur une raison de préparer sa sortie. La **date d'autonomie** se vérifie avec un essai de séparation : on coupe les liens pendant une journée, et l'on regarde ce qui s'arrête. Au premier essai, ce fut l'envoi des courriels de réinitialisation de mot de passe. Personne n'y avait pensé.

Pensez aussi à ce qui reste chez vous : copies de données des utilisateurs, clés, noms de domaine, code. L'acheteur est désormais responsable de ces données. Vous n'avez plus de raison de les garder.

## 76.6 Les personnes

Dans une acquisition, chacun se demande s'il sera encore là dans un an. Le responsable informatique d'Orsane plus que tout autre. S'il part, il emporte la seule carte des lieux.

Vous lui avez proposé un rôle précis : responsable du socle pour Grenoble, rattaché à sa directrice, avec un appui de votre équipe. Et vous lui avez demandé, devant ses collègues, d'expliquer leur méthode de tests, **meilleure que la vôtre**. Nantes l'a adoptée. Une intégration où les pratiques ne circulent que dans un sens s'appelle une conquête, et tout le monde s'en aperçoit.

```mermaid
flowchart TD
    S["Signature"] --> C["Chercher une présence étrangère"]
    C --> J["Premier jour : payer, joindre,<br/>servir, pouvoir couper"]
    J --> F["Domaine par domaine :<br/>absorber, préserver ou rapprocher"]
    F --> T["Solutions provisoires :<br/>propriétaire, prix, date de fin"]
    T --> E{"Essai de la situation finale<br/>réussi ?"}
    E -- non --> T
    E -- oui --> X["Éteindre le provisoire"]
```


*Une acquisition et une cession suivent le même schéma. L'essai final montre, dans un cas, que l'on fonctionne ensemble, et dans l'autre que l'on fonctionne séparément.*

## 76.7 Une méthode : le registre du provisoire

Tout ce qui est temporaire figure dans une seule liste : l'espace partagé, l'exception accordée à quatre machines, le contrat transitoire, le compte du consultant. Chaque ligne porte **un propriétaire, un coût, une date et un budget d'extinction**. On la relit chaque mois. Une ligne dont la date a été repoussée deux fois remonte au directeur général.

Le budget d'extinction est le point décisif. On finance volontiers une acquisition. On oublie de financer le démontage de l'échafaudage.

**Là où la méthode se retourne.** Une recherche de compromission peut passer pour une accusation ; présentez-la comme une protection réciproque, et proposez la même chose chez vous. Le socle commun peut être trop lourd pour une société de douze personnes. Et certaines acquisitions ne devraient pas être intégrées du tout, parce que l'on ne sait pas encore pourquoi on les a faites. Chez Atelier Martin, le patron a repris la clientèle d'un confrère parti en retraite. Il a reçu un ordinateur, un carton de dossiers et un mot de passe sur un papier. Il a demandé au prestataire de vérifier l'ordinateur **avant** de le brancher. Il contenait deux programmes malveillants, et les photos de mariage du confrère.

## 76.8 Exercice : la filiale danoise

Votre groupe vend sa filiale danoise (90 personnes). Signature dans dix semaines. Elle utilise votre messagerie, votre annuaire, votre logiciel de paie et 2 téraoctets de documents, dont 15 % concernent aussi d'autres filiales. L'acheteur, un concurrent, demande un contrat transitoire « de douze mois, renouvelable ».

**À produire :** votre réponse sur la durée, les deux risques principaux et l'essai à réussir.

??? success "Corrigé"

    *Durée.* Trois durées, et non une seule : annuaire et messagerie, trois mois ; paie, jusqu'à la fin de l'année civile si c'est plus sûr ; documents, **avant** la signature. Aucun renouvellement automatique. Prix multiplié par deux au-delà.

    *Risques.* Un **concurrent** aura des comptes dans votre annuaire pendant des mois : domaine séparé dès la signature, aucune visibilité sur les autres sociétés. Et les 15 % de documents communs peuvent contenir des informations commerciales sur des filiales non vendues : tri par les métiers, avec le service juridique. Le droit de la concurrence encadre aussi ce que l'on peut partager avant la conclusion de la vente.

    *Essai.* Deux semaines avant chaque date, une journée sans aucun lien. Les 90 personnes ouvrent leur session, envoient un courriel, accèdent à leurs dossiers, et l'on édite un bulletin de paie de contrôle.

    Accepter six mois pour l'annuaire se défend si l'acheteur paie et si les comptes sont isolés.

    **Erreur fréquente.** Céder sur la durée pour faire plaisir aux négociateurs, qui auront quitté le dossier le lendemain.

## 76.9 À retenir

On achète aussi les intrus et les oublis. On cherche avant de raccorder. L'intégration se décide fonction par fonction, et le socle de sécurité fait partie de ce que l'on unifie. Quatre choses doivent marcher le premier jour. Le provisoire a un propriétaire, un prix qui monte, une date et un budget d'extinction. On prouve l'autonomie en coupant le lien.

**Question de transfert.** Quels accès temporaires d'un ancien projet de fusion, ou de déménagement, existent encore chez vous ?

**Pour continuer.** Atelier 15, chapitre 64 pour le groupe et ses filiales, chapitre 40 pour l'extinction.

**Bibliographie commentée.** *Ouvrage classique :* Haspeslagh et Jemison, 1991, fondé sur l'étude détaillée d'acquisitions. *Décision publique :* l'avis de sanction de Marriott décrit précisément les défaillances techniques ; une lecture utile pour un ingénieur.

[^c76-ico]: Information Commissioner's Office, *Penalty Notice: Marriott International Inc*, 30 octobre 2020 ; analyse de [Herbert Smith Freehills](https://www.hsfkramer.com/notes/cybersecurity/2020-11/the-other-not-so-mega-mega-fine-ico-fines-marriott-18-4-million-in-relation-to-starwood-hotels-2014-data-breach). L'autorité n'a pas retenu de manquement propre à l'examen préalable au rachat.
[^c76-hj]: P. C. Haspeslagh et D. B. Jemison, *Managing Acquisitions: Creating Value Through Corporate Renewal*, Free Press, 1991.

---
