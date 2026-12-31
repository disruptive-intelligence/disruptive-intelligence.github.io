---
title: Chapitre 25 — Quelle date restaurer ?
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie VI — L'endroit et la méthode
  - index.md
---

La sauvegarde la plus récente est la plus complète et la plus suspecte. La plus ancienne est la plus sûre et la moins utile. Entre les deux, il faut choisir, et le bon choix diffère selon ce que l'on restaure.

## 25.1 Séparer le système et les données

Un serveur contient deux choses de nature différente. Le **système**, c'est-à-dire Windows ou Linux, les programmes et la configuration, peut cacher une porte dérobée. Les **données**, comme une base de clients ou des documents, n'exécutent rien par elles-mêmes, ou presque.

On en tire la règle centrale de la reprise. Le système se **réinstalle** à partir de sources officielles, ou se restaure à une date antérieure à la première trace de l'intrus. Les données se restaurent à la date la **plus récente** où elles sont intactes, après contrôle. On ne perd ainsi que quelques heures de travail, sans ramener l'attaquant. L'ANSSI formule la même recommandation : systèmes d'exploitation depuis des images de confiance, applications depuis des programmes signés, analyse des données avant de les réimporter.[^bp25]

Le « presque » concerne les données qui contiennent du code : macros de documents, procédures stockées dans une base, pages d'un site web, scripts déposés sur un partage. On les examine à part.

## 25.2 Dater l'intrusion

Ce choix suppose de connaître la première date de présence de l'attaquant. L'enquête la fournit, souvent en plusieurs fois : le 12 au soir, puis le 9, puis le 26 du mois précédent. Il faut en tenir compte. On retient la date la plus ancienne **plausible** et l'on ajoute une marge.

Quand rien ne permet de dater, on considère que tous les systèmes sont suspects et on réinstalle. C'est plus long et plus simple.

## 25.3 Automatiser le tri

Pour trois cents serveurs, le choix de la bonne copie se fait par calcul. Le programme suivant applique la règle : pour le système, dernière copie antérieure à l'intrusion moins une marge ; pour les données, dernière copie vérifiée avant le chiffrement.

```python
"""point.py : choisir la sauvegarde à restaurer, système et données à part."""
from datetime import datetime, timedelta

INTRUSION = datetime(2026, 10, 9, 22, 40)      # plus ancienne trace plausible
CHIFFREMENT = datetime(2026, 11, 14, 2, 10)
MARGE = timedelta(days=3)

COPIES = {
    "LABO-BDD": [("2026-09-30", True), ("2026-10-31", True), ("2026-11-12", True), ("2026-11-13", True)],
    "FICHIERS": [("2026-10-31", True), ("2026-11-12", True), ("2026-11-13", False)],
    "PAIE-LAIT": [("2026-11-01", True), ("2026-11-13", True)],
}


def choisir(copies):
    dates = [(datetime.fromisoformat(d) + timedelta(hours=23), ok) for d, ok in copies]
    systeme = [d for d, ok in dates if d < INTRUSION - MARGE]
    donnees = [d for d, ok in dates if ok and d < CHIFFREMENT]
    return max(systeme, default=None), max(donnees, default=None)


if __name__ == "__main__":
    for serveur, copies in COPIES.items():
        systeme, donnees = choisir(copies)
        s = f"restaurer le {systeme:%d/%m}" if systeme else "RÉINSTALLER"
        if donnees:
            perte = (CHIFFREMENT - donnees).total_seconds() / 3600
            d = f"copie du {donnees:%d/%m}, {perte:.0f} h de travail perdu"
        else:
            d = "AUCUNE COPIE SAINE"
        print(f"{serveur:10} système : {s:20} données : {d}")
```


```text
LABO-BDD   système : restaurer le 30/09   données : copie du 13/11, 3 h de travail perdu
FICHIERS   système : RÉINSTALLER          données : copie du 12/11, 27 h de travail perdu
PAIE-LAIT  système : RÉINSTALLER          données : copie du 13/11, 3 h de travail perdu
```


Le deuxième champ de chaque copie indique si sa vérification a réussi. Sans vérification régulière, cette colonne serait vide, et le programme ne servirait à rien.

## 25.4 La cohérence entre applications

Deux applications restaurées à deux dates différentes se contredisent. La comptabilité connaît une facture que la gestion commerciale ignore. Avant de choisir, on repère les groupes d'applications qui échangent en permanence, et on les restaure **à la même heure**, quitte à perdre un peu plus sur l'une d'elles. Le métier refait ensuite les opérations manquantes à partir des traces papier et des courriels, ce qui se prépare avec lui.

[^bp25]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), recommandation R27.

---
