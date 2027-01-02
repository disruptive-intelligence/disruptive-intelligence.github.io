---
title: Chapitre 43 — Expliquer une pratique individuelle
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie IX — Comprendre les mécanismes du changement
  - index.md
---

## 43.1 Le champ vide

M20. Dans l'outil, chaque technicien doit indiquer si la pompe est utilisée par un patient. C'est obligatoire : l'écran ne se ferme pas sans réponse. Sur les 400 premiers dossiers, 31 % portent la mention *« inconnu »*. Or un contrôle montre que, dans la plupart de ces cas, l'hôpital aurait pu répondre si on lui avait posé la question.

Olivier Sarre demande une nouvelle formation. Qu'en pensez-vous ?

## 43.2 Trois conditions pour agir

Susan Michie et ses collègues ont synthétisé les modèles de comportement en une formule courte. Pour qu'une personne fasse une chose, il lui faut la **capacité** (physique et psychologique : savoir et pouvoir), l'**occasion** (*opportunity* : le temps, les moyens, et un entourage qui le rend acceptable) et la **motivation** (réfléchie ou automatique, comme l'habitude). C'est le modèle **COM-B**[^c43-michie].

Interrogeons-le à propos du champ vide.

*Capacité.* Les techniciens savent-ils à quoi sert la question ? Oui. Savent-ils la poser sans inquiéter l'hôpital ? Pas tous.

*Occasion.* Ont-ils quelqu'un à qui la poser ? Le jour, oui. La nuit, l'appel vient d'un automate : il n'y a pas d'interlocuteur. **41 % des « inconnu » sont saisis entre 22 h et 6 h**, où ne se produisent que 20 % des demandes.

*Motivation.* Que se passe-t-il s'ils répondent « oui, utilisée » ? Le dossier se bloque jusqu'à la libération de la pompe, et leur délai s'allonge. Avec « inconnu », il avance.

Trois causes différentes, avec trois réponses : un numéro à rappeler la nuit ; un arrêt du chronomètre pendant l'attente ; une phrase type pour la question. Aucune n'est une formation.

## 43.3 L'utilité perçue

Une autre tradition, née dans les systèmes d'information, cherche à prévoir si une personne acceptera un outil. Dans le **modèle d'acceptation de la technologie** (*Technology Acceptance Model*, TAM), Fred Davis retient deux perceptions : *cet outil m'aide-t-il à mieux travailler ? est-il facile à utiliser ?*[^c43-davis] L'utilité y pèse en général davantage que la facilité : on supporte un outil pénible s'il rend un vrai service.

La **théorie unifiée** (*Unified Theory of Acceptance and Use of Technology*, UTAUT) ajoute l'influence de l'entourage et les conditions matérielles. Elle tient compte de l'âge, du genre, de l'expérience et du caractère volontaire ou non de l'usage[^c43-venkatesh]. Ce dernier point est essentiel pour nous. Une bonne part des études mesure l'*intention* d'utiliser un outil que l'on peut refuser.

Or l'outil d'HELIOMED est **obligatoire**. Tout le monde l'utilise, puisqu'il n'y a pas d'autre moyen d'ouvrir un dossier. Mesurer l'acceptation par la fréquentation n'a alors aucun sens. L'utilité perçue réapparaît ailleurs, dans la **qualité** de l'usage : ceux qui n'y voient qu'un contrôle saisissent « inconnu ».

## 43.4 Comparer les deux regards

| | COM-B | TAM et UTAUT |
|---|---|---|
| Question | Qu'est-ce qui empêche ce geste précis ? | Cette personne voudra-t-elle se servir de l'outil ? |
| Point fort | Mène directement à une action | Mesure des perceptions par questionnaire |
| Point faible | Large : tout peut y entrer | S'arrête à l'intention ; faible en usage obligatoire |
| Devant le champ vide | « Il n'y a personne à appeler la nuit » | « Ils jugent ce champ inutile » |
| Ce qu'aucun ne voit | Le métier, le collectif, le conflit d'intérêts | Idem |

Le second regard aide *avant*, lorsque l'on hésite entre deux outils et que l'on interroge de futurs utilisateurs. Le premier aide *après*, devant un geste précis qui ne se fait pas.

## 43.5 L'habitude

Une grande part de ce que nous faisons au travail ne passe par aucune décision. Un lieu, une heure ou un geste déclenche le suivant. Cela libère l'esprit, et résiste aux bonnes intentions.

Deux conséquences. Une nouvelle pratique s'installe mieux si elle se greffe sur un moment existant : *poser la question juste après avoir demandé le nom du service*, plutôt que « penser à la poser ». Et une ancienne habitude disparaît mieux quand son déclencheur disparaît. Tant que l'icône de l'ancien outil reste sur le bureau, la main y va.

On lit souvent qu'une habitude se forme en vingt et un jours. Une étude connue, menée sur des volontaires, trouve une médiane de 66 jours, avec des écarts allant de quelques semaines à plusieurs mois[^c43-lally]. L'important n'est pas le nombre : c'est qu'un renfort de quatre semaines s'arrête en général avant la fin.

## 43.6 Une méthode : l'enquête sur un geste

1. **Nommer le geste** exactement. Non pas « adopter l'outil », mais *« demander si la pompe est utilisée, et le noter, à chaque appel »*.
2. **Regarder** dix personnes le faire ou ne pas le faire, à des heures différentes.
3. Pour chaque absence, demander : *savait-elle ? pouvait-elle ? avait-elle une raison de ne pas le faire ?*
4. **Chercher qui le fait bien**, et ce que sa situation a de particulier.
5. Agir sur l'occasion **d'abord**, parce qu'elle dépend de l'organisation ; puis sur les conséquences ; puis sur la compétence.

L'ordre de l'étape 5 est un choix. Il évite de commencer par ce qui coûte le moins à la direction, c'est-à-dire de demander un effort aux autres.

```mermaid
flowchart TD
    G["Un geste précis ne se fait pas"] --> O{"La situation le permet-elle ?<br/>temps, interlocuteur, matériel"}
    O -- non --> A1["Changer la situation"]
    O -- oui --> M{"Que se passe-t-il pour celui qui le fait ?"}
    M -- "il y perd" --> A2["Changer la conséquence"]
    M -- "rien, ou il y gagne" --> C{"Saurait-il le faire<br/>devant nous ?"}
    C -- non --> A3["Former et faire pratiquer"]
    C -- oui --> H["Greffer le geste sur une habitude,<br/>retirer l'ancien déclencheur"]
```


*La formation apparaît en troisième position. Dans beaucoup de projets, c'est la seule case.*

**Là où la méthode se retourne.** Expliquer un comportement par des facteurs individuels peut conduire à manipuler les gens plutôt qu'à leur parler. Et certains gestes ne se font pas parce que la personne **refuse**, pour une raison qu'elle peut formuler. L'analyser comme un problème de motivation serait une façon de ne pas l'entendre : le chapitre 45 traite ce cas. Chez Atelier Martin, un menuisier ne note pas ses heures sur la tablette. L'enquête prend trente secondes : ses mains sont couvertes de colle.

## 43.7 Exercice : le signalement d'hameçonnage

Dans une entreprise, un bouton permet de signaler un courriel suspect. 9 % des salariés l'ont utilisé. L'équipe de sécurité prévoit une campagne d'affichage. Éléments : le bouton n'existe pas sur téléphone, où sont lus 60 % des courriels ; celui qui signale reçoit un message automatique, *« Ticket n° 48213 créé »* ; l'an dernier, un salarié a été convoqué après avoir cliqué sur un lien et l'avoir signalé.

**À produire :** l'analyse par COM-B et trois actions dans l'ordre.

??? success "Corrigé"

    *Occasion :* absente pour 60 % des lectures. *Motivation :* la convocation a enseigné à tous que signaler est dangereux ; le message automatique enseigne que cela ne sert à rien. *Capacité :* rien ne montre qu'elle manque, et l'on ne le sait pas.

    *Actions.* 1. Permettre le signalement sur téléphone, ne serait-ce que par transfert à une adresse simple. 2. Faire dire par la direction qu'un signalement, même après un clic, ne sera jamais sanctionné, et **s'y tenir**. Répondre à chacun sous une heure : *« C'était bien un piège, merci »* ou *« celui-ci était normal »*. 3. Ensuite, montrer le geste.

    L'affiche peut venir en quatrième. Elle rappellera une possibilité qui existe.

    Il faut ajouter une réserve : 9 % est difficile à juger sans savoir combien de personnes ont reçu un courriel suspect. Le chapitre 58 apprend à choisir le bon dénominateur.

    **Erreur fréquente.** Conclure que « les gens ne sont pas sensibilisés ».

## 43.8 À retenir

On explique un geste précis et non une attitude générale. Il y faut capacité, occasion et motivation, et l'on agit d'abord sur l'occasion. Les modèles d'acceptation prévoient mal l'usage d'un outil obligatoire ; c'est alors la qualité de l'usage qu'il faut regarder. Une habitude se greffe sur un moment existant et demande plus longtemps que le renfort prévu.

**Question de transfert.** Choisissez un geste de sécurité que vos collègues ne font pas. Que se passe-t-il, concrètement, pour celui qui le fait ?

**Pour continuer.** Chapitre 54 pour faire acquérir une compétence, chapitre 68 pour l'authentification.

**Bibliographie commentée.** *Modèle :* Michie, van Stralen et West, 2011, en accès libre, né de la santé publique. *Études d'acceptation :* Davis, 1989, et Venkatesh et ses coauteurs, 2003, parmi les articles les plus cités du domaine ; ils mesurent surtout des intentions et un usage déclaré ou enregistré, rarement un résultat de travail.

[^c43-michie]: S. Michie, M. M. van Stralen et R. West, [« The Behaviour Change Wheel »](https://doi.org/10.1186/1748-5908-6-42), *Implementation Science*, vol. 6, art. 42, 2011.
[^c43-davis]: F. D. Davis, « Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology », *MIS Quarterly*, vol. 13, n° 3, 1989, p. 319-340.
[^c43-venkatesh]: V. Venkatesh, M. G. Morris, G. B. Davis et F. D. Davis, « User Acceptance of Information Technology: Toward a Unified View », *MIS Quarterly*, vol. 27, n° 3, 2003, p. 425-478.
[^c43-lally]: P. Lally et al., « How Are Habits Formed: Modelling Habit Formation in the Real World », *European Journal of Social Psychology*, vol. 40, 2010, p. 998-1009. 96 volontaires ; habitudes simples, hors du travail.

---
