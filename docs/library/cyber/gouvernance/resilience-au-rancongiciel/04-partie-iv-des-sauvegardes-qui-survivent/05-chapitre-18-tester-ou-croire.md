---
title: Chapitre 18 — Tester, ou croire
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie IV — Des sauvegardes qui survivent
  - index.md
---

Une sauvegarde qui n'a jamais été restaurée est une hypothèse. Le voyant vert affirme que des données ont été écrites. Il ne dit pas qu'elles sont relisibles, complètes, cohérentes entre elles, ni que quelqu'un sait s'en servir.

## 18.1 Quatre marches

**Le fichier.** On restaure un document pris au hasard et on l'ouvre. L'essai vérifie que le support se relit. Il prend dix minutes et peut être hebdomadaire.

**La machine.** On démarre un serveur restauré sur un réseau isolé, et on vérifie que son service répond. Plusieurs logiciels l'automatisent chaque nuit sur un échantillon.

**L'application.** On remonte une chaîne complète avec ses dépendances, et une personne du métier effectue une vraie opération : saisir une commande, éditer un bulletin. C'est à cette marche que les surprises apparaissent.

**Le socle.** On part de rien. Un serveur vide, le kit de reprise, le classeur, et l'on reconstruit l'administration, l'hyperviseur, l'annuaire. Une fois par an, avec des personnes qui n'ont pas écrit les procédures.

## 18.2 Ce que l'on mesure

À chaque essai, on note l'heure de début et de fin de chaque étape, le débit obtenu, les blocages et leur cause. Trois chiffres suffisent pour suivre les progrès d'une année sur l'autre : le temps total, la part de ce temps passée à chercher une information, et le nombre d'étapes absentes de la procédure.

Le deuxième est le plus rentable. Dans un premier exercice, il n'est pas rare que la moitié du temps parte en recherche d'un mot de passe, d'un numéro de version ou d'une personne. Cela se corrige sans rien acheter.

## 18.3 Regarder ce que l'on sauvegarde

La sauvegarde est aussi un capteur. Des données chiffrées ne se compriment plus et ne se dédupliquent plus. Le volume quotidien d'un serveur de fichiers attaqué bondit donc brusquement, parfois plusieurs jours avant que quelqu'un ne remarque quoi que ce soit. L'ANSSI recommande un contrôle systématique des volumes, des lenteurs et des changements de politique.[^bp18]

Un calcul simple suffit : comparer le volume de la nuit à la médiane des précédentes. La médiane résiste aux valeurs exceptionnelles, ce que la moyenne ne fait pas.

```python
"""volume.py : signaler une sauvegarde au volume anormal."""
from statistics import median


def anormal(historique, nuit, facteur=15):
    """Compare la nuit à la médiane, en unités d'écart habituel."""
    centre = median(historique)
    ecart = median(abs(v - centre) for v in historique) or 0.05 * centre
    score = (nuit - centre) / ecart
    return score, abs(score) > facteur


if __name__ == "__main__":
    # Volume copié chaque nuit par le serveur de fichiers, en Go
    habituel = [41, 38, 44, 40, 39, 12, 11, 43, 40, 42, 37, 41, 13, 12]
    semaine = [v for v in habituel if v > 20]      # on compare des jours comparables
    for nuit in (45, 58, 310, 0.4):
        score, alerte = anormal(semaine, nuit)
        print(f"{nuit:>6} Go   écart {score:+7.1f}   {'ALERTE' if alerte else 'normal'}")
```


```text
    45 Go   écart    +3.0   normal
    58 Go   écart   +11.7   normal
   310 Go   écart  +179.7   ALERTE
   0.4 Go   écart   -26.7   ALERTE
```


La dernière ligne compte autant que la troisième. Un volume presque nul signifie qu'un serveur a cessé d'être sauvegardé, ce que beaucoup de tableaux de bord affichent comme une réussite très rapide.

> **Fil rouge, épisode 9**
>
> Le premier essai de socle a lieu en juin, dans une salle de réunion, avec deux serveurs d'occasion. Il échoue à 16 h 40 : la clé de licence du logiciel de sauvegarde se trouve dans la messagerie d'un collègue en congé.
>
> Le deuxième, en août, va au bout en dix-neuf heures. Soline affiche les deux chronologies côte à côte dans le couloir. L'équipe y ajoute des commentaires au feutre, dont un, encadré deux fois : « Le classeur, c'est bête, mais ça marche. »

[^bp18]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), recommandations R21 et R22.

---
