---
title: Annexe J — Grille de conception et registre des compromis
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

## J.1 Fiche de contraintes

```text
SERVICE         formulé côté métier :
UTILISATEURS    Combien :            Où :               Quand :
DONNÉES         Nature :             Sensibilité :
DISPONIBILITÉ   Interruption tolérable :
                Perte de données tolérable :
PERFORMANCE     Temps de réponse :   Volume :
COÛT            Investissement :     Récurrent :
EXPLOITATION    Personnes réellement disponibles :      (la ligne décisive)
SÉCURITÉ        Exposition nécessaire :
CONFORMITÉ      Obligations :        Preuve à produire :
HISTOIRE        Existant à intégrer :
                Ce qu'on ne peut pas changer :
```


## J.2 Registre des compromis

| Compromis | Contrainte privilégiée | Contrainte dégradée | Conséquence acceptée | Décideur | Date | Revoir si |
|---|---|---|---|---|---|---|
| | | | | | | |

C'est le vrai livrable d'une conception. Le schéma montre le résultat, le registre montre pourquoi.

## J.3 Ce qui reste à vérifier

| À vérifier | Pourquoi | Qui | Avant quand |
|---|---|---|---|
| | | | |

Une proposition sans cette section est un engagement déguisé.

## J.4 Grille de critique en six points

```text
1. POINT FORT          Ce qui est bien pensé, et pourquoi (toujours en premier)
2. POINT FAIBLE        Ce qui est fragile, et sous quelle condition
3. POINT DE RUPTURE    Ce qui n'a pas de doublure
4. DÉPENDANCE CACHÉE   Ce dont tout dépend et qui n'est pas dessiné
5. RISQUE PRINCIPAL    Le scénario le plus probable et le plus coûteux
6. AMÉLIORATION        Une seule, avec son coût et son effet
```


La restitution tient en cinq lignes : ce qui fonctionne, ce que j'ai observé, ce que je n'ai pas su, le risque, ce que je propose.
