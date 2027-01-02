---
title: Chapitre 58 — Mesurer l'adoption réelle
source: IT/10 Management & stratégie/Management stratégique — Tome III, Conduire le changement et en mesurer les effets.md
note: Management stratégique — Tome III, Conduire le changement et en mesurer les effets
up:
- - Management stratégique — Tome III, Conduire le changement et en mesurer les effets
  - ../index.md
- - Partie XII — Évaluer, corriger ou arrêter
  - index.md
---

## 58.1 Le tableau vert

M21. *« 98 % des techniciens utilisent l'outil. »* Olivier Sarre projette le chiffre avec soulagement. Salomé, au fond de la salle, note quelque chose. Vous lisez par-dessus son épaule : *« normal, l'ancien est coupé »*.

Que mesure ce 98 % ? Et que voudriez-vous savoir à la place ?

## 58.2 Six marches

Le mot « adoption » recouvre des réalités très différentes. On les distingue par degrés.

| Degré | Question | Mesure | HELIOMED, M21 |
|---|---|---|---:|
| 1. Accès | Peuvent-ils s'en servir ? | Comptes actifs, matériel disponible | 100 % |
| 2. Premier usage | L'ont-ils essayé ? | Au moins une connexion | 98 % |
| 3. Autonomie | Y arrivent-ils seuls ? | Cas traités sans aide | 81 % |
| 4. Qualité | Le font-ils bien ? | Fiches exactes, sur un échantillon contrôlé | 71 % |
| 5. Couverture | S'en servent-ils **quand c'est difficile** ? | Cas d'exception traités dans l'outil | 54 % |
| 6. Maintien | Est-ce encore vrai dans six mois ? | Mêmes mesures, plus tard | — |

La direction regardait la deuxième marche. L'utilité se joue sur la quatrième et la cinquième. Et plus on descend, plus la mesure coûte cher : un ordinateur compte les connexions tout seul, tandis que quelqu'un doit ouvrir les fiches pour savoir si elles sont exactes. C'est la raison pour laquelle on voit surtout des chiffres de la deuxième marche.

Le **dénominateur** mérite la même attention. 54 % des cas d'exception sont traités dans l'outil : 54 % de quoi ? Pour le savoir, il a fallu recenser les cas traités *ailleurs*, par téléphone ou sur papier. Un outil ne peut pas compter ce qui lui échappe.

## 58.3 L'usage forcé

Quand l'ancien outil est coupé, l'usage du nouveau ne dit rien de sa valeur. Il faut d'autres signes. Trois sont faciles à recueillir.

**L'usage minimal.** Les champs obligatoires sont remplis, les facultatifs vides. Les réponses les plus fréquentes sont « autre » et « inconnu ».
**La saisie groupée.** Tout est enregistré à 16 h 50. L'outil sert à rendre compte, et non à travailler.
**Le test du choix.** *« Si l'on vous rendait l'ancien demain, que feriez-vous ? »* Chez HELIOMED, 9 techniciens de nuit sur 9 garderaient le nouveau. En journée, 11 sur 25 reviendraient à l'ancien.

Cette différence est une surprise. L'équipe de nuit, la plus mal servie au départ, est devenue la plus favorable. Une explication plausible : c'est celle avec laquelle on a le plus travaillé. Une autre : la nuit, l'ancien système était pire. Nous ne pouvons pas trancher.

## 58.4 Les circuits parallèles

Un circuit parallèle indique une fonction manquante ou une confiance absente (chapitre 20). On le cherche sans traquer les gens. On demande : *« Montrez-moi ce que vous avez d'ouvert quand vous travaillez. »* On regarde aussi les exports : un fichier tiré chaque lundi de l'outil alimente forcément quelque chose.

On en trouve quatre à M21. Un tableur des pompes prêtées (fonction manquante, ajoutée depuis). Une messagerie entre techniciens (utile, à encadrer). Un cahier à Saint-Étienne (*« si l'outil tombe »* : une bonne idée, officialisée). Et un fichier tenu par un chef d'équipe avec les temps de chacun, ce que l'accord de l'atelier 10 interdit. Celui-là est supprimé le jour même, et Marianne Tissot rencontre le chef.

Un circuit parallèle appelle donc quatre réponses : intégrer, encadrer, officialiser, interdire.

## 58.5 Mesurer l'usage sans surveiller les gens

Pour ceux qui pilotent, des mesures fines par personne permettraient d'aider chacun. Pour ceux qui sont mesurés, elles deviendraient vite des notes. Les deux ont raison, et l'accord signé tranche : on mesure par **équipe** et par **type de cas**.

Que perd-on ? La possibilité de repérer une personne en difficulté. On la retrouve autrement : son relais et son chef, qui la voient travailler, et elle-même, si elle peut demander de l'aide sans risque. C'est moins précis et plus humain. Cela fonctionne si la partie XI a été faite.

## 58.6 Une méthode : la mesure en quatre lignes

Choisissez **un geste** qui porte la valeur du projet. Pour HELIOMED : *ouvrir un dossier complet au premier appel*. Mesurez ensuite quatre choses, toujours ensemble.

1. **Fréquence**, avec le bon dénominateur, circuits parallèles compris.
2. **Qualité**, sur cinquante cas tirés au hasard et relus.
3. **Couverture des cas difficiles.**
4. **Ce que cela coûte à ceux qui le font**, en minutes.

Publiez les quatre lignes au même endroit. Une seule, isolée, sera améliorée au détriment des autres.

```mermaid
flowchart TD
    A["98 % d'utilisateurs"] --> B{"Avaient-ils le choix ?"}
    B -- non --> C["Regarder la qualité<br/>et les cas difficiles"]
    B -- oui --> D["Demander à ceux qui<br/>n'ont pas choisi pourquoi"]
    C --> E{"Existe-t-il un circuit parallèle ?"}
    D --> E
    E -- oui --> F["Intégrer, encadrer,<br/>officialiser ou interdire"]
    E -- non --> G["Mesurer de nouveau<br/>dans trois et six mois"]
    F --> G
```


*La première question élimine la plupart des taux d'adoption que l'on vous présentera.*

**Là où la méthode se retourne.** Certains outils sont réussis quand on ne s'en sert presque pas : un accès de secours, un défibrillateur, un plan de crise. Leur mesure est l'exercice, et non l'usage. Une forte fréquence peut aussi signaler un défaut, comme une page d'aide consultée cent fois par jour. Chez Atelier Martin, l'adoption se mesure d'un coup d'œil : la tablette a de la sciure sur l'écran.

## 58.7 Exercice : le gestionnaire de mots de passe

Une entreprise de 600 personnes a déployé un gestionnaire de mots de passe. Bilan : 600 licences, 552 installations, 71 % des personnes ont enregistré au moins un mot de passe, et 2 100 mots de passe sont enregistrés. Objectif annoncé : supprimer la réutilisation des mots de passe.

**À produire :** la marche atteinte, trois mesures manquantes et la phrase que vous accepteriez de signer.

??? success "Corrigé"

    *Marche 2.* 71 % de 600 font 426 personnes, pour 2 100 mots de passe : environ **cinq par personne**. Un salarié en utilise souvent plusieurs dizaines. L'outil ne contient probablement qu'une petite partie.

    *Mesures manquantes.* La part des mots de passe **uniques** parmi ceux enregistrés (l'outil sait souvent l'indiquer sans révéler leur contenu). La part des applications professionnelles couvertes. Le maintien de l'usage à trois mois. On peut ajouter : où sont les autres ? dans le navigateur, sur un carnet ?

    *Phrase.* « 426 salariés sur 600 ont commencé à l'utiliser, pour cinq mots de passe en moyenne. Nous ne savons pas encore si la réutilisation a diminué. »

    Abandonner l'objectif initial au profit de l'authentification unique, qui supprime une partie des mots de passe, est une conclusion recevable.

    **Erreur fréquente.** Annoncer 92 % d'adoption (552 / 600).

## 58.8 À retenir

L'accès, le premier usage, l'autonomie, la qualité, la couverture des cas difficiles et le maintien sont six choses différentes. Un usage obligatoire ne prouve rien. Le dénominateur doit inclure ce qui échappe à l'outil. Un circuit parallèle s'intègre, s'encadre, s'officialise ou s'interdit. On mesure par équipe et par type de cas.

**Question de transfert.** Quelle marche votre dernier indicateur d'adoption en sécurité mesurait-il ?

**Pour continuer.** Chapitre 59 pour attribuer un effet, chapitre 62 pour le maintien, chapitre 68 pour l'authentification.

**Bibliographie commentée.** *Cadre de recherche :* E. Proctor et ses coauteurs, « Outcomes for Implementation Research », *Administration and Policy in Mental Health*, 2011, distinguent acceptabilité, adoption, fidélité, pénétration et durabilité ; notre échelle s'en inspire librement.

---
