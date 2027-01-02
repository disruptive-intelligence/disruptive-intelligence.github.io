---
title: Chapitre 46 — Cartographier les acteurs et leurs dépendances
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie X — Construire une coalition et négocier
  - index.md
---

## 46.1 Les absents

M4. La première réunion sur la cible rassemble onze personnes. Vous notez leurs noms, puis vous tracez une seconde liste : ceux dont le travail va changer. Un seul nom figure sur les deux.

Manquent les équipes de nuit, les prestataires, les ingénieurs biomédicaux des hôpitaux, les assistantes qui saisissent les contrats. Et la personne qui établit les plannings d'astreinte, dont personne ne connaît le nom.

Par qui commencez-vous ?

## 46.2 Ce que montre la matrice habituelle, et ce qu'elle cache

Tous les manuels proposent un carré : en abscisse l'intérêt, en ordonnée le pouvoir. On « gère de près » ceux qui ont les deux, on « tient informés » les autres.

Cette matrice est rapide, et elle évite d'oublier un directeur. Elle a trois défauts. Elle suppose que le pouvoir se lit sur l'organigramme. Elle traite chaque personne isolément, alors que les gens se parlent. Et elle invite à négliger ceux qui ont beaucoup à perdre et peu de pouvoir, qui sont précisément ceux dont la parole contient le plus d'informations.

Un tableau de dépendances est plus long à faire et bien plus utile. Il pose cinq questions.

| | Ce qu'il gagne | Ce qu'il paie | Ce qu'il contrôle et dont nous avons besoin | De qui dépend-il ? | Présent aux réunions ? |
|---|---|---|---|---|---|
| **Olivier Sarre** | La garantie, du crédit | Sa réputation si cela échoue | Les équipes de jour | De Bastien et des chefs d'équipe | Oui |
| **Denis Aubry** | Moins d'appels le soir | L'affectation des urgences | La bonne volonté de 14 techniciens | D'Olivier | Non |
| **Bastien Roche** | Des nuits plus calmes | Son rôle d'expert | Le savoir | De personne | Non |
| **Norélis** | Des accès simples | Du temps de saisie, non payé | Les interventions en région | De l'usine, pour ses primes | **Non** |
| **Josiane L.**, planning | Rien | Un planning à refaire chaque semaine | L'astreinte tient grâce à elle | De personne | **Personne ne la connaissait** |
| **Hôpitaux** | Un délai, une interlocutrice | Une autorisation à donner | La validation de la connexion | — | Non |

La quatrième colonne est la plus importante. Le pouvoir de quelqu'un ne vient pas de son titre. Il vient de **ce qu'il contrôle et dont les autres ont besoin**, comme l'ont montré Crozier et Friedberg. Josiane L. n'apparaît sur aucun schéma. Si elle est malade en mars, personne ne sait qui est d'astreinte.

## 46.3 Qui paie le changement ?

Regardez la deuxième et la troisième colonne ensemble. Chaque fois que le gain est pour l'un et le coût pour l'autre, attendez-vous à une difficulté, et n'y cherchez pas d'explication psychologique.

Norélis doit saisir cinq minutes de plus par intervention. À 35 interventions par mois, cela représente près de trois heures. Personne n'a prévu de les payer. L'absence de Norélis à la réunion n'est pas un oubli de courtoisie : c'est un coût transféré sans être annoncé.

Trois façons de traiter ce décalage : **réduire** le coût (préremplir la saisie), le **compenser** (le payer), ou le **reconnaître** en l'imposant, avec les raisons. La quatrième, ne rien dire, est la plus répandue.

## 46.4 Les relais invisibles

Dans toute organisation, des gens sont consultés avant que les autres ne se fassent une opinion. Ils n'ont souvent aucun titre. On les trouve en posant à une dizaine de personnes une question banale : *« Quand vous avez un doute, à qui demandez-vous ? »* Trois noms reviennent.

Chez HELIOMED : Bastien, une assistante de Saint-Étienne, et un technicien de Médivia. Les deux derniers ne figuraient dans aucune présentation.

Que faire de cette information ? Certains y voient des cibles à convaincre en priorité, pour qu'ils « diffusent le message ». Cela se remarque et se paie. On gagne davantage à les considérer comme **ceux qui vous diront que vous vous trompez**. Si l'un d'eux doute, les autres doutent déjà.

## 46.5 Une carte de personnes est un document sensible

Écrire « Denis : opposé, faible influence » dans un fichier partagé est une faute, et pour plusieurs raisons. C'est un jugement sur une personne. Il est probablement faux. Il finira par circuler. Et si l'on y met des appréciations personnelles, la personne a des droits sur ces données.

La règle est simple : **n'écrivez que ce que vous pourriez lui montrer**. « Denis perd l'affectation des urgences ; nous ne lui en avons pas parlé » passe ce test. L'exercice améliore d'ailleurs la carte, parce qu'il oblige à décrire une situation et non un caractère.

```mermaid
flowchart TD
    P["Josiane L. — planning"] -->|"fait tenir"| A["Astreinte"]
    B["Bastien — savoir"] -->|"dépanne"| A
    A -->|"rend possible"| G["Garantie de 24 h"]
    N["Norélis — interventions"] -->|"rend possible"| G
    H["Hôpitaux — autorisation"] -->|"rend possible"| G
    O["Olivier — promesse"] -->|"s'engage sur"| G
    D["Denis — 14 techniciens"] -->|"fournit"| N2["Interventions de jour"]
    N2 --> G
```


*Les flèches se lisent « a besoin de », en remontant. Celui qui promet, Olivier, ne contrôle directement aucun des quatre appuis.*

## 46.6 Une méthode : trois cercles

1. **Partez du geste** qui va changer, et non de l'organigramme. Qui le fait ? Qui en reçoit le résultat ? Qui le rend possible ?
2. **Remplissez les cinq colonnes**, avec un point d'interrogation dès que vous n'en savez rien.
3. **Allez voir** ceux qui ont le plus de points d'interrogation, et finissez chaque conversation par : *« À qui d'autre devrais-je parler ? »*
4. **Arrêtez** quand deux conversations de suite n'apportent plus de nom.
5. **Corrigez** la liste des invités.

Comptez une semaine. La carte sera périmée dans trois mois : datez-la.

**Là où la méthode se retourne.** Une carte trop complète conduit à inviter tout le monde en même temps, et la réunion compte vingt-six personnes. La représentation n'exige pas la présence de tous : deux techniciens de nuit choisis par leurs collègues valent mieux qu'une invitation générale. À Rivemont, les plus concernés sont les habitants qui ont renoncé à demander. On ne les trouvera pas dans une liste ; il faut passer par l'épicerie sociale et par une infirmière. Chez Atelier Martin, la carte tient sur une serviette. La seule case surprenante était l'épouse du patron, qui fait la comptabilité le dimanche et que le nouvel outil allait doubler de travail.

## 46.7 Exercice : la carte du badge

Une clinique veut remplacer les mots de passe par des badges sur les postes de soins. Vous disposez de ceci. Le directeur : *« Tout le monde est pour. »* La responsable informatique attend une baisse des appels. Les infirmières changent de poste trente fois par jour. Les intérimaires représentent 20 % des effectifs la nuit. Les badges sont fabriqués par le service de sécurité incendie, ouvert de 9 h à 17 h. Les médecins libéraux ne sont pas salariés de la clinique.

**À produire :** le tableau à cinq colonnes pour quatre acteurs, l'acteur oublié le plus dangereux et la première visite.

??? success "Corrigé"

    | | Gagne | Paie | Contrôle | Présent ? |
    |---|---|---|---|---|
    | Infirmières | Du temps, trente fois par jour | Un objet à ne pas oublier | La réussite réelle | À vérifier |
    | Intérimaires de nuit | Rien, s'ils n'ont pas de badge | Ne peuvent pas travailler | La continuité des soins | Non |
    | Service incendie | Rien | Des dizaines de badges à faire, tous les jours | **La fabrication** | Non |
    | Médecins libéraux | Du temps | Une contrainte d'un établissement qui n'est pas leur employeur | Les prescriptions | Non |

    *L'acteur oublié le plus dangereux :* le service de sécurité incendie. À 20 h, un intérimaire arrive, et personne ne peut lui fabriquer de badge. Il empruntera celui d'une collègue. Le projet de sécurité aura créé le partage d'identifiants qu'il devait supprimer.

    *Première visite :* ce service, puis une nuit dans un étage avec des intérimaires. Commencer par les infirmières de nuit est tout aussi bon, car elles vous enverront au même endroit.

    **Erreur fréquente.** Commencer par convaincre les médecins, parce qu'ils sont influents.

## 46.8 À retenir

Le pouvoir vient de ce que l'on contrôle et dont les autres ont besoin. Chaque fois que l'un gagne et que l'autre paie, il y aura une difficulté. Les relais se trouvent en demandant à qui l'on s'adresse en cas de doute, et servent d'abord à vous contredire. On n'écrit sur une personne que ce que l'on pourrait lui montrer.

**Question de transfert.** Dans votre dernier projet de sécurité, qui a payé en temps ce que vous avez gagné en protection ?

**Pour continuer.** Chapitre 47 pour les impacts détaillés, chapitre 49 pour les entretiens, chapitre 72 pour l'usine.

**Bibliographie commentée.** *Sociologie :* Crozier et Friedberg, *L'acteur et le système*, 1977, pour l'analyse du pouvoir. *Article de doctrine :* R. K. Mitchell, B. R. Agle et D. J. Wood, « Toward a Theory of Stakeholder Identification and Salience », *Academy of Management Review*, 1997, ajoute au pouvoir la légitimité et l'urgence, ce qui améliore la matrice habituelle.

---
