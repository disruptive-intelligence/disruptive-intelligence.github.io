---
title: 'Chapitre 27 — EBIOS RM, atelier 1 : le cadre et le socle'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VI — Les méthodes
  - index.md
---

Le chapitre 30 montre une étude terminée, celle de Néoforma. Ce chapitre et les deux suivants montrent comment on la **fabrique** : qui inviter, quoi demander, où l'on se trompe. Le cas est différent, pour éviter de recopier.

**Le cas.** Valtram (fictif) est la régie de transport d'une agglomération de 180 000 habitants : deux lignes de tramway, 26 lignes de bus, 540 agents. L'étude porte sur le système qui aide à l'exploitation : position des véhicules, information des voyageurs, radio des conducteurs.

## 27.1 Préparer la séance

L'atelier 1 dure une à trois demi-journées. On invite la direction du métier, l'exploitation, l'informatique, la maintenance et la sécurité. À Valtram, on ajoute une régulatrice, qui passe ses journées devant l'écran en question. C'est elle qui apportera le plus.

On envoie une page avant : l'objet, le périmètre proposé, trois questions. On n'envoie pas la méthode. Les participants viennent parler de leur travail, pas passer un examen.

On fixe aussi **le but** de l'étude. Est-ce pour homologuer, choisir des investissements, répondre à une obligation ? La réponse décide de la profondeur.

## 27.2 Missions, valeurs métier, biens supports

On part de la **mission** : transporter des voyageurs en sécurité, à l'heure, en les informant. Puis on cherche les **valeurs métier**, c'est-à-dire ce qui est important pour cette mission, informations ou processus. Quatre à huit suffisent.

| Valeur métier | Responsable | Biens supports |
|---|---|---|
| Régulation des circulations | Chef du poste de commande | Serveurs, postes opérateurs, réseau radio |
| Liaison avec les conducteurs | Chef du poste de commande | Radio, antennes, terminaux à bord |
| Information des voyageurs | Responsable clientèle | Écrans, application, serveur de diffusion |
| Historique des positions | Responsable des études | Base de données |

Une erreur fréquente consiste à écrire « le serveur de supervision » dans la première colonne. Un serveur est un **bien support**. On le reconnaît à une question : si on le remplaçait demain par un autre, l'activité serait-elle la même ? Si oui, ce n'est pas une valeur métier.

## 27.3 Les événements redoutés

Pour chaque valeur métier, on imagine ce qui pourrait lui arriver : arrêt, divulgation, modification, perte de traçabilité. On décrit l'effet et l'on note la **gravité**, sans parler d'attaquant ni de probabilité.

| Événement redouté | Effets | Gravité |
|---|---|:---:|
| Plus de liaison avec les conducteurs pendant une heure | Arrêt des tramways par précaution, voyageurs bloqués | 3 |
| Consigne de circulation falsifiée | Risque d'accident | 4 |
| Affichage d'un message choquant ou faux sur les écrans | Panique possible, image dégradée | 2 |
| Positions inconnues pendant une journée | Retards, régulation à la voix | 2 |

La régulatrice fait changer une note. On pensait que l'arrêt de l'écran de positions était le pire. « Non. On sait faire sans, on l'a fait pendant la panne de mars. Sans la radio, on arrête tout. » Le groupe vient de gagner des semaines de travail mal orienté.

## 27.4 L'échelle de gravité

Quatre niveaux suffisent, chacun illustré par des exemples du métier. On la construit avec ceux qui s'en serviront. « Critique : accident corporel possible, ou arrêt de plus de 24 heures. » Une échelle copiée d'un guide parle d'« atteinte grave aux intérêts de l'organisation ». Personne ne sait où cela commence.

## 27.5 Le socle

On choisit les référentiels à respecter : guide d'hygiène, règles applicables aux systèmes industriels, exigences légales. On regarde l'écart. Chaque écart reçoit une explication et une suite.

| Exigence | État | Pourquoi | Suite |
|---|---|---|---|
| Comptes individuels | Non | Poste partagé, changement d'équipe en deux minutes | Badge rapide, essai sur un poste |
| Correctifs | Partiel | Fournisseur qui les valide deux fois par an | Cloisonner en attendant |
| Sauvegarde testée | Non | Jamais demandé | Essai le mois prochain |

Le socle traite les attaques ordinaires. C'est l'idée la plus économique de la méthode. Inutile de bâtir un scénario élaboré pour démontrer qu'il faut sauvegarder. Si le socle est très faible, on peut même suspendre l'étude, corriger six mois, et reprendre ensuite. Certains auditeurs trouvent cela surprenant. C'est du bon sens.

## 27.6 Savoir que l'atelier est fini

On peut s'arrêter quand une personne absente comprendrait, en lisant deux pages : ce que l'on protège, ce que l'on redoute, ce qui manque déjà. Si les deux pages sont devenues vingt, on a décrit l'informatique.
