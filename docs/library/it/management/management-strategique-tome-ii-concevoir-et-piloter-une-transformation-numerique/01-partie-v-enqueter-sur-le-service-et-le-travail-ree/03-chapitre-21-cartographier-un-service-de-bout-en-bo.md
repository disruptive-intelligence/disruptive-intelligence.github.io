---
title: Chapitre 21 — Cartographier un service de bout en bout
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

## 21.1 Trois cartes du même pays

M2. Vous affichez au mur la procédure officielle : neuf cases reliées par des flèches, de gauche à droite. À côté, Bastien dessine la sienne, pleine de retours en arrière. Amina, l'ingénieure de l'hôpital, regarde les deux et dit : *« Il n'y a aucune case où j'attends. »*

Laquelle des trois personnes a la bonne carte ? Et de laquelle avez-vous besoin pour décider ?

## 21.2 Le point de vue d'abord

Une carte sert à répondre à une question. Il en existe plusieurs familles.

**Le parcours de l'usager** (*customer journey*) suit la personne servie : ce qu'elle fait, ce qu'elle voit, ce qu'elle attend, ce qu'elle ressent. Il révèle les attentes et les ruptures. Il ignore ce qui se passe derrière le comptoir.

**Le plan de service** (*service blueprint*), proposé par Lynn Shostack dans les années 1980, ajoute ce que l'usager ne voit pas[^c21-shostack]. Une ligne de visibilité sépare les deux mondes. En dessous figurent les activités internes et les services de soutien.

**Le processus** décrit l'enchaînement des tâches, les responsabilités, les décisions et les exceptions.

**Le flux d'information** montre où naît chaque donnée, où elle est recopiée et qui fait foi en cas de désaccord.

Voici le plan de service d'une panne critique, dans sa version courte.

| | L'hôpital appelle | Autorisation | Diagnostic | Réparation | Clôture |
|---|---|---|---|---|---|
| **Ce que fait l'hôpital** | Décrit la panne | Valide la connexion | Attend | Attend | Vérifie |
| **Ce qu'il voit** | Un numéro | Une demande de validation | Rien | Rien | Un courriel |
| *— ligne de visibilité —* | | | | | |
| **Ce que fait HELIOMED** | Qualifie, cherche le contrat | Ouvre un accès de 2 h | Consulte les journaux | Agit à distance | Ressaisit le dossier |
| **Soutien** | Référentiel clients | Équipe de sécurité | Norélis, parfois Nantes | Stock | Affaires réglementaires |
| **Attente typique** | 2 h | **11 h** | 9 h | — | 7 h |

*(Le diagnostic et la réparation prennent ensemble environ deux heures de travail. Le total médian est de 31 h.)*

Deux colonnes portent le mot « rien ». Pendant onze heures environ, l'hôpital ignore si quelqu'un s'occupe de lui. C'est la source des relances qu'Olivier voulait traiter par un calcul d'itinéraire. Un message automatique à chaque changement d'étape en supprimerait une bonne partie, et il coûterait presque rien.

## 21.3 Lire et écrire un processus

La notation la plus répandue est **BPMN** (*Business Process Model and Notation*), normalisée par l'Object Management Group et reprise par l'ISO[^c21-bpmn]. Elle est riche. Cinq signes suffisent pour commencer : le **rond** pour un événement (début, fin, minuterie), le **rectangle arrondi** pour une tâche, le **losange** pour un choix, la **flèche** pour l'ordre, et le **couloir** (*swimlane*) pour dire *qui*.

Une version simplifiée, dessinée à partir de l'observation et non de la procédure :

```mermaid
flowchart TD
    A(("Appel de l'hôpital")) --> B["Support : qualifier"]
    B --> C{"Panne critique ?"}
    C -- non --> Z["File normale, 72 h"]
    C -- oui --> D["Technicien : demander l'accès interne"]
    D --> E["Hôpital : valider la connexion"]
    E --> F{"Les deux autorisations<br/>sont-elles valides ?"}
    F -- "non, l'une a expiré" --> D
    F -- oui --> G{"Pompe utilisée<br/>par un patient ?"}
    G -- "oui : attendre" --> G
    G -- non --> H["Technicien : diagnostiquer"]
    H --> I{"Compétence<br/>disponible ?"}
    I -- non --> J["Attendre Norélis ou un expert"]
    J --> H
    I -- oui --> K["Réparer et tracer"]
    K --> L(("Service rétabli"))
```


*Trois boucles, dont aucune n'apparaît dans la procédure. La première, entre les deux autorisations, a concerné 19 demandes sur 50.*

Trois conseils pour dessiner. **Commencez par la fin** : qu'est-ce qui déclare le service rétabli, et qui ? **Dessinez ce qui arrive**, non ce qui devrait arriver. **Marquez les attentes**, que les outils de modélisation oublient, parce qu'ils ont été conçus pour des tâches.

## 21.4 Pourquoi le temps se perd entre les étapes

Un dossier passe l'essentiel de sa vie à attendre. À Rivemont, 55 minutes de travail pour 34 jours de délai. Chez HELIOMED, 2 heures pour 31. Cela vient d'un mécanisme que l'on peut comprendre sans mathématiques avancées.

**La loi de Little** relie trois grandeurs dans n'importe quel système stable[^c21-little] :

> nombre de dossiers en cours = nombre de dossiers qui arrivent par jour × temps moyen passé dans le système

Si 40 demandes arrivent chaque jour et restent en moyenne deux jours, il y en a 80 en cours. Pour réduire le délai à arrivées constantes, il faut réduire le nombre de dossiers ouverts en même temps. Commencer davantage de dossiers « pour avancer » allonge donc le délai de tous.

**L'effet de l'occupation** est plus surprenant. Supposons une personne seule face à des demandes irrégulières. Dans le modèle le plus simple, l'attente moyenne, exprimée en nombre de durées de traitement, augmente ainsi.

| Taux d'occupation | Attente moyenne |
|---:|---:|
| 50 % | 1 fois la durée d'un traitement |
| 70 % | 2,3 fois |
| 80 % | 4 fois |
| 90 % | 9 fois |
| 95 % | **19 fois** |

Les neuf techniciens capables de diagnostiquer une panne complexe sont occupés à près de 90 %. Un responsable y voit une bonne gestion. La formule y voit la cause de l'attente. **Occuper les gens à 100 % et promettre un délai court sont deux objectifs incompatibles.** Les valeurs exactes dépendent du modèle, et la tendance est générale : à l'approche de la saturation, l'attente explose.

## 21.5 Jusqu'à quel détail ?

Deux écoles s'affrontent. L'une veut une modélisation complète de l'entreprise, parce qu'on ne transforme bien que ce qu'on a décrit. L'autre tient que toute carte est périmée le jour où on la termine, et qu'un croquis suffit.

Un critère pratique les départage : **la carte doit changer une décision**. On détaille là où l'on hésite. Pour HELIOMED, la boucle des autorisations mérite une carte fine. La clôture, non. On s'arrête quand trois dossiers de suite n'ajoutent plus rien.

L'exploration automatique des traces (*process mining*) reconstitue des enchaînements à partir des journaux des systèmes. Elle est précieuse pour de gros volumes, et révèle des variantes que personne n'imaginait. Elle ne voit ni les appels à Jeanne, ni *vrai_suivi_v7*. Et elle décrit des personnes : les précautions du chapitre 50 s'y appliquent.

## 21.6 Une méthode : suivre cinq dossiers

Plutôt que de réunir douze personnes autour d'un processus théorique, prenez **cinq dossiers réels** et suivez-les à la trace, du début à la fin : deux ordinaires, un très rapide, un très lent, un qui a mal tourné. Pour chacun, notez à chaque étape l'heure d'arrivée, l'heure de début du travail, l'heure de fin et l'outil.

Trois nombres s'en déduisent. Le **temps de travail** cumulé. Le **temps total**. Le nombre de **passages de main en main**. Chaque passage est une occasion d'attendre et de perdre de l'information.

Le dossier « très rapide » est le plus instructif. Pourquoi celui-ci a-t-il été réglé en neuf heures ? Parce que Bastien connaissait l'hôpital et qu'Amina avait laissé une autorisation ouverte. Ce n'est pas une exception à écarter : c'est un prototype de la cible.

**Là où la méthode se retourne.** Elle suppose que l'on puisse suivre un dossier. Dans le traitement d'une crise ou dans la recherche, il n'existe pas de « dossier » qui circule, et forcer une représentation en étapes ferait disparaître l'essentiel. La cartographie a aussi un effet politique : rendre visibles les attentes, c'est désigner les services où elles se trouvent. Prévenez-les avant d'afficher quoi que ce soit, et commencez par exposer celles du vôtre.

## 21.7 Exercice : la création d'un compte

Dans une entreprise, un nouvel arrivant reçoit ses accès au bout de neuf jours ouvrés en moyenne. Vous suivez un dossier.

| Étape | Arrivée | Début | Fin |
|---|---|---|---|
| Demande du manager | Lundi 9 h | Lundi 9 h | Lundi 9 h 10 |
| Validation RH | Lundi 9 h 10 | Mercredi 14 h | Mercredi 14 h 05 |
| Création du compte | Mercredi 14 h 05 | Vendredi 10 h | Vendredi 10 h 15 |
| Validation du responsable de l'application | Vendredi 10 h 15 | Mercredi suivant 16 h | 16 h 02 |
| Ouverture des droits | Mercredi 16 h 02 | Jeudi 11 h | Jeudi 11 h 20 |

L'informatique propose d'automatiser la création du compte.

**À produire :** le temps de travail total, le gain maximal de l'automatisation sur ce dossier, et deux autres pistes.

??? success "Corrigé"

    *Travail :* 10 + 5 + 15 + 2 + 20 = **52 minutes**, pour un délai de dix jours calendaires (du lundi au jeudi de la semaine suivante).

    *Automatiser la création* supprime 15 minutes de travail et l'attente qui les précède, du mercredi 14 h 05 au vendredi 10 h. C'est un gain réel d'environ deux jours, à condition que l'étape suivante en profite. Rien ne le garantit : le responsable de l'application traite peut-être ses validations une fois par semaine, le mercredi. Dans ce cas, le dossier arriverait plus tôt dans une file qui ne bouge pas, et **le délai total ne changerait pas**.

    *Autres pistes.* Supprimer la validation des ressources humaines lorsque l'embauche est déjà enregistrée dans leur système : elle ne confirme que ce qu'elles savent. Remplacer la validation de l'application par une règle fondée sur le métier (un comptable reçoit les droits de comptable), avec une revue trimestrielle. Lancer les deux validations en parallèle.

    Il faut vérifier avant de supprimer quoi que ce soit : pourquoi cette validation existe-t-elle ? Le chapitre 23 apprend à poser la question.

    **Erreur fréquente.** Diviser le délai par le travail et conclure que « les gens ne font rien ». Chacun est occupé, à autre chose.

## 21.8 À retenir

Une carte répond à une question et adopte un point de vue. Celle de l'usager fait apparaître l'attente, que les procédures ignorent. Un dossier attend bien plus qu'on ne le traite, et l'attente explose quand les personnes rares sont occupées en permanence. Suivre cinq dossiers réels apprend davantage qu'un atelier de modélisation.

**Question de transfert.** Dans la gestion d'une vulnérabilité grave chez vous, quelle est la durée du travail et celle de l'attente ?

**Pour continuer.** Chapitre 22 pour mesurer, chapitre 31 pour la saturation des spécialistes à l'échelle d'un portefeuille.

**Bibliographie commentée.** *Norme :* la spécification BPMN est libre d'accès, et bien trop longue pour commencer. *Article fondateur :* Shostack, court et concret. *Résultat mathématique :* la loi de Little est démontrée sous des conditions très générales ; le tableau d'attente correspond au modèle dit M/M/1, arrivées et durées aléatoires, un seul poste.

[^c21-shostack]: G. L. Shostack, « Designing Services That Deliver », *Harvard Business Review*, janvier 1984.
[^c21-bpmn]: Object Management Group, [*Business Process Model and Notation (BPMN)*, version 2.0.2](https://www.omg.org/spec/BPMN/) ; norme ISO/IEC 19510:2013.
[^c21-little]: J. D. C. Little, « A Proof for the Queuing Formula: L = λW », *Operations Research*, vol. 9, n° 3, 1961, p. 383-387.

---
