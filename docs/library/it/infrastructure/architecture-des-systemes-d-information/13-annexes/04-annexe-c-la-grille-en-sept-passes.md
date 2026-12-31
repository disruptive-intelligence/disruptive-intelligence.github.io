---
title: Annexe C — La grille en sept passes
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

```text
1. ZONES        Combien ? Qu'est-ce qui matérialise chaque frontière ?
                Y a-t-il une seconde frontière après la DMZ ?
                Un composant est-il à cheval ?

2. ENTRÉE       Utilisateur externe : par où ?
                Utilisateur interne : par où ? (souvent plus court)
                Administrateur : par où ? (rarement dessiné)

3. DONNÉES      Où sont-elles ? En combien d'endroits existent-elles ?
                Répliques, sauvegardes, recette, exports, rapports

4. IDENTITÉ     Contre quoi s'authentifie-t-on ? Combien de fois ?
                Que se passe-t-il si ce composant tombe ?

5. FLUX         Quel chemin suit une requête, en douze étapes ?
                À quelle famille appartient chaque flux ?

6. RUPTURES     Quels composants sont uniques ?
                Les exemplaires sont-ils sur des hôtes différents ?
                La bascule a-t-elle été testée ? Où sont les sessions ?

7. INVISIBLE    La liste de l'annexe H
```


Le résultat attendu tient sur une page et se termine par trois questions, pas par un jugement. Comptez une heure pour une architecture simple, une demi-journée pour un système réel.
