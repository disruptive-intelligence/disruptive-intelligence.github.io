---
title: Chapitre 7 — Combien de temps, vraiment ?
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie II — Décider ce qu'IL faut sauver
  - index.md
---

Presque toutes les organisations surestiment leur vitesse de restauration. Elles ont restauré un fichier en quatre minutes, un serveur en quarante, et en déduisent que trois cents serveurs prendront une journée ou deux. Le calcul est simple à faire, et son résultat est presque toujours désagréable.

## 7.1 Le débit utile

La vitesse d'une restauration est celle de son maillon le plus lent : la lecture sur le support, le réseau, l'écriture sur le stockage de destination, ou le nombre de tâches que le logiciel mène de front. La valeur annoncée par le fabricant suppose des conditions idéales. En pratique, une sauvegarde dédupliquée se relit plus lentement qu'elle ne s'est écrite, parce que ses morceaux sont dispersés.

Prenons 80 téraoctets à relire avec un débit utile de 400 mégaoctets par seconde, ce qui est honorable. Il faut 80 000 000 mégaoctets divisés par 400, soit 200 000 secondes, un peu plus de **55 heures** de copie ininterrompue. Personne n'a encore démarré une machine, corrigé une adresse ni vérifié une base.

## 7.2 Le temps par machine

À la copie s'ajoute un travail humain. Une machine restaurée doit être démarrée, contrôlée, corrigée, reliée à l'annuaire, testée avec son application. Trente minutes par serveur représentent le cas favorable. Pour 300 serveurs, cela fait 150 heures : quatre personnes à dix heures par jour y passent presque quatre jours. Après une attaque, avec le système à réinstaller, les données à contrôler et les comptes à renouveler, quatre-vingt-dix minutes sont plus réalistes. Les quatre jours deviennent onze.

## 7.3 Un petit calculateur

Le programme suivant assemble ces éléments. Il ne remplace pas un essai réel, mais il permet de comparer des options et d'ouvrir les yeux d'un comité en deux minutes. Il fonctionne avec Python seul.

```python
"""duree.py : estimer la durée réelle d'une reprise."""
from dataclasses import dataclass


@dataclass
class Palier:
    nom: str
    serveurs: int
    teraoctets: float


def heures_copie(teraoctets, debit_mo_s):
    """Temps de transfert pur, en heures."""
    return teraoctets * 1_000_000 / debit_mo_s / 3600


def heures_travail(serveurs, minutes_par_serveur, personnes, heures_par_jour):
    """Temps de remise en état, en heures calendaires."""
    travail = serveurs * minutes_par_serveur / 60 / personnes
    return travail * 24 / heures_par_jour


def estimer(paliers, debit_mo_s, minutes, personnes, heures_par_jour, attente_h):
    """La copie et le travail avancent en parallèle : le plus lent commande."""
    horloge = attente_h
    print(f"{'Contenir, comprendre, préparer':34}{horloge:7.0f} h")
    for p in paliers:
        copie = heures_copie(p.teraoctets, debit_mo_s)
        travail = heures_travail(p.serveurs, minutes, personnes, heures_par_jour)
        horloge += max(copie, travail)
        frein = "copie" if copie > travail else "équipe"
        print(f"{p.nom:34}{horloge:7.0f} h   frein : {frein}")
    print(f"{'Total':34}{horloge / 24:7.1f} jours")
    return horloge


if __name__ == "__main__":
    paliers = [
        Palier("Socle", 12, 1.5),
        Palier("Vital", 28, 9),
        Palier("Important", 110, 34),
        Palier("Le reste", 160, 35),
    ]
    estimer(paliers, debit_mo_s=400, minutes=90, personnes=4,
            heures_par_jour=10, attente_h=96)
```


Avec les valeurs des Trois Rives, il affiche :

```text
Contenir, comprendre, préparer         96 h
Socle                                 107 h   frein : équipe
Vital                                 132 h   frein : équipe
Important                             231 h   frein : équipe
Le reste                              375 h   frein : équipe
Total                                15.6 jours
```


Changer un paramètre à la fois est instructif. Doubler le débit ne fait rien gagner, parce que l'équipe est le frein. Doubler les effectifs, ou diviser par deux le temps passé sur chaque machine grâce à l'automatisation, ramène le total sous les dix jours. Dans beaucoup d'entreprises, l'argent part dans une baie plus rapide alors que le goulet se trouve dans les mains disponibles.

## 7.4 La seule mesure qui compte

Une estimation se confronte à un essai. On prend une application du palier vital, avec toutes ses dépendances, et on la remonte sur un réseau isolé, chronomètre en main, en notant chaque minute perdue. L'exercice donne trois informations qu'aucun calcul ne fournit : le débit réel, les étapes oubliées et le temps passé à chercher un mot de passe.

> **Fil rouge, épisode 4**
>
> Le plan de reprise annonçait vingt-quatre heures. Le calculateur donne environ deux semaines, dont quatre jours avant la première restauration. L'essai réel, mené un samedi sur la seule application de collecte, prend onze heures au lieu des deux prévues. Six ont été perdues à cause d'un certificat expiré et d'un compte de service dont le mot de passe n'était écrit nulle part.
>
> Soline tient sa réponse chiffrée. « Est-ce que ça pourrait nous arriver ? Oui. Combien de temps ? Entre dix-sept et vingt-cinq jours, si les sauvegardes survivent. Et aujourd'hui, elles ne survivraient pas. »

---
