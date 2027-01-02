---
title: Chapitre 23 — Choisir ce qu'il faut simplifier, supprimer ou automatiser
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

## 23.1 Le double visa

M3. Toute connexion d'un prestataire exige un visa du responsable d'astreinte **et** un visa de l'équipe de sécurité. Claire Nadeau y tient. L'éditeur propose d'automatiser l'envoi des deux demandes : chacun recevra une alerte sur son téléphone.

Vous consultez six mois d'historique. Sur 1 140 demandes, l'équipe de sécurité en a refusé **trois**. Les trois étaient des doublons.

Faut-il automatiser le second visa, le supprimer, ou le garder ?

## 23.2 L'ordre des questions

En 1990, Michael Hammer publie un article au titre brutal : *Ne pas automatiser, supprimer*[^c23-hammer]. Il reproche aux entreprises d'utiliser l'informatique pour accélérer des façons de faire héritées du papier. L'excès de cette idée, la réingénierie radicale menée depuis un bureau, a fait des dégâts et sa réputation en a souffert. L'ordre des questions, lui, reste juste.

```mermaid
flowchart TD
    A["Une étape du processus"] --> B{"Que se passe-t-il<br/>si on la supprime ?"}
    B -- "rien d'important" --> S["SUPPRIMER"]
    B -- "un risque réel" --> C{"Peut-on traiter ce risque<br/>plus simplement ?"}
    C -- oui --> T["SIMPLIFIER<br/>fusionner, déléguer, contrôler après coup"]
    C -- non --> D{"La règle est-elle claire,<br/>stable et fréquente ?"}
    D -- oui --> E["AUTOMATISER<br/>et prévoir l'exception"]
    D -- non --> H["GARDER À LA MAIN<br/>et aider la personne"]
```


*On descend dans cet ordre. Automatiser d'abord rend la suppression plus difficile, puisque l'étape a désormais un logiciel, un budget et un propriétaire.*

## 23.3 Avant d'abattre la barrière

Le contrôle qui paraît inutile a parfois une raison oubliée. L'écrivain G. K. Chesterton en a tiré une règle de prudence : celui qui ne voit pas à quoi sert une barrière au milieu d'un champ n'a pas le droit de l'enlever. Qu'il aille d'abord découvrir pourquoi on l'a posée.

On cherche donc l'origine. Le second visa date de quatre ans. Un prestataire s'était connecté à la mauvaise machine, dans le mauvais hôpital. Le contrôle visait **l'erreur de cible**. Or la personne qui vise aujourd'hui ne voit qu'un nom de prestataire et une heure : elle n'a aucun moyen de détecter une erreur de cible. Le contrôle a survécu à sa propre efficacité.

Les contrôles historiques se trient en quatre catégories.

| Le contrôle… | Signe | Que faire |
|---|---|---|
| Répond à une obligation en vigueur | On peut citer le texte | Le garder, au moindre coût |
| Arrête de vrais problèmes | Il refuse ou corrige régulièrement | Le garder, et traiter la cause |
| Rassure sans arrêter | Presque jamais de refus | Le remplacer par un contrôle qui *voit* le risque |
| Protège quelqu'un | « Au moins, c'est signé » | Clarifier qui répond de quoi |

La troisième ligne demande une précaution. Un contrôle qui ne refuse jamais peut être inutile, *ou* si dissuasif que personne ne tente plus rien d'anormal. Le fait qui départage est ce que le contrôleur regarde. S'il n'a pas l'information nécessaire pour refuser, ce n'est pas un contrôle.

La quatrième ligne est la plus humaine. Un visa dilue la responsabilité : quand deux personnes signent, chacune compte sur l'autre.

## 23.4 Ce que l'automatisation enlève

Automatiser une étape change aussi ce qui reste à faire. En 1983, la psychologue Lisanne Bainbridge a décrit l'**ironie de l'automatisation** : plus un système est automatisé, plus la contribution de l'opérateur devient cruciale, et moins il est préparé à l'apporter[^c23-bainbridge]. La machine prend les cas faciles. L'humain ne reçoit plus que les difficiles, sans l'entraînement que lui donnaient les faciles. Et on lui demande de surveiller un système qui se trompe rarement, ce que les êtres humains font mal.

Bastien diagnostique vite parce qu'il a vu des centaines d'alimentations défectueuses. Si le système les règle toutes seul, qui saura, dans trois ans, reconnaître la panne qui leur ressemble sans en être une ? La question n'interdit pas d'automatiser. Elle oblige à prévoir l'entretien de la compétence, sujet du chapitre 55.

## 23.5 L'organisation seule, l'outil seul, ou les deux

Avant d'acheter, on compare toujours avec un **changement d'organisation sans outil nouveau**. C'est l'option que personne ne vient vendre.

Claire, Olivier et vous proposez ceci : un technicien identifié reçoit une *pré-autorisation* pour les actes courants, sur les hôpitaux dont il a la charge. Il déclare la machine visée, et un second contrôle compare automatiquement la déclaration à la connexion réelle. L'équipe de sécurité relit un échantillon chaque semaine. Seuls les actes à risque gardent un visa préalable.

| | Aujourd'hui | Organisation seule | Outil seul | Les deux |
|---|---:|---:|---:|---:|
| Attente d'autorisation | 11 h | 3 h | 9 h | 1 h |
| Attente d'une compétence | 9 h | 9 h | 7 h | 6 h |
| Travail | 2 h | 2 h | 2 h | 2 h |
| Autres échanges | 9 h | 9 h | 6 h | 4 h |
| **Délai médian estimé** | **31 h** | **23 h** | **24 h** | **13 h** |
| Dépense initiale | — | 40 k€ | 310 k€ et plus | 350 k€ et plus |

Ces valeurs sont des estimations, à vérifier pendant le pilote. Additionner les médianes de chaque étape est d'ailleurs une approximation, qui suffit ici pour comparer.

L'enseignement est net. Le changement de règle, qui coûte huit fois moins, apporte autant que l'outil. Les deux ensemble apportent davantage que leur somme. Et le risque de sécurité diminue, puisque l'on remplace une signature aveugle par une comparaison entre ce qui est déclaré et ce qui est fait.

Claire hésite : *« Si un accident arrive, on me reprochera d'avoir supprimé un visa. »* Elle a raison de le dire. La réponse n'est pas technique. Le chapitre 32 expliquera comment la direction peut prendre cette décision à son compte, par écrit.

## 23.6 Une méthode : le procès des règles

Réunissez pendant deux heures ceux qui appliquent le processus et ceux qui en ont écrit les règles. Pour chaque règle, quatre questions.

1. Quel événement l'a fait naître, et quand ?
2. Quel texte l'impose ? *(On demande la référence. « C'est le RGPD » n'en est pas une.)*
3. Combien de fois a-t-elle changé le résultat l'an dernier ?
4. Qui souffrirait, et quand, si elle disparaissait ?

Chacune reçoit ensuite l'un des quatre verdicts : supprimer, simplifier, automatiser, garder. Les suppressions se font **à l'essai**, pour trois mois, avec une mesure et une personne qui peut les annuler. L'essai désarme la plupart des craintes et fait parfois apparaître la raison oubliée.

**Là où la méthode se retourne.** Certaines règles tirent leur valeur de leur rigidité. En salle d'opération, la check-list est lue même quand tout le monde connaît les réponses, et son intérêt est d'être lue *chaque fois*. Une règle qui prévient un événement très rare et très grave n'aura jamais « changé le résultat l'an dernier » ; le nombre de refus est alors un mauvais juge, et il faut raisonner sur le scénario. Dans l'administration, enfin, une règle peut être inscrite dans un décret : la simplifier demande de changer le texte. Cela se fait, plus lentement, et c'est parfois la partie la plus rentable du projet.

## 23.7 Exercice : la note de frais

Une entreprise de 300 personnes traite 4 000 notes de frais par an. Chacune passe par le manager, puis par la comptabilité, qui vérifie chaque justificatif (12 minutes), puis par le directeur financier si elle dépasse 50 €. Historique d'une année : 31 notes corrigées, pour 1 460 € au total ; une fraude découverte, 2 300 €, grâce à un signalement de collègue. Un éditeur propose un outil de lecture automatique des justificatifs à 28 000 € par an.

**À produire :** le coût du contrôle comptable (35 € l'heure), une proposition sans outil, et ce que vous gardez.

??? success "Corrigé"

    *Coût du contrôle :* 4 000 × 12 / 60 = 800 heures, soit **28 000 € de temps** pour corriger 1 460 €. L'outil coûterait exactement le même montant, et le temps libéré ne deviendrait une économie que si l'on décide de son usage (chapitre 12).

    *Sans outil :* contrôle complet au-dessus de 150 €, et **tirage au hasard** de 10 % des autres, annoncé à tous. Relever à 500 € le seuil du directeur financier, dont la signature à 50 € ne protège que l'habitude. On passerait à moins de 200 heures selon la répartition des montants, que les pièces ne donnent pas et qu'il faut demander.

    *À garder :* la conservation des justificatifs, exigée par les règles fiscales et sociales ; le signalement par un collègue, seul dispositif qui ait détecté une fraude.

    Retenir l'outil est soutenable si le volume doit doubler, ou si les salariés perdent beaucoup de temps à coller des tickets : il faut alors compter **leur** temps aussi.

    **Erreur fréquente.** Supprimer tout contrôle parce qu'il rapporte peu. Une partie de son effet est dissuasive, et elle est conservée par le tirage au hasard.

## 23.8 À retenir

On supprime, on simplifie, puis on automatise, dans cet ordre, après avoir retrouvé la raison d'être de la règle. Un contrôle qui ne dispose pas de l'information pour refuser ne contrôle rien. L'automatisation laisse à l'humain les cas les plus difficiles. On compare toujours la solution équipée à un changement d'organisation seul.

**Question de transfert.** Quel visa donnez-vous par habitude ? De quelle information auriez-vous besoin pour pouvoir refuser ?

**Pour continuer.** Chapitre 28 pour le cas de l'IA, chapitre 47 pour les effets sur les métiers, chapitre 69 pour les droits d'administration.

**Bibliographie commentée.** *Article de doctrine :* Hammer, 1990, à lire avec le souvenir de ce que la réingénierie est devenue. *Article scientifique :* Bainbridge, 1983, cinq pages que l'IA a rendues plus actuelles qu'à leur parution.

[^c23-hammer]: M. Hammer, « Reengineering Work: Don't Automate, Obliterate », *Harvard Business Review*, juillet-août 1990.
[^c23-bainbridge]: L. Bainbridge, « Ironies of Automation », *Automatica*, vol. 19, n° 6, 1983, p. 775-779.

---
