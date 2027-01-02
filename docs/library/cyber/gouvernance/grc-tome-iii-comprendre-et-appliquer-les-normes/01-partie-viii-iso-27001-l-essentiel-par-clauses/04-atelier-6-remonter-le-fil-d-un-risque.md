---
title: Atelier 6 — Remonter le fil d'un risque
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

*Temps conseillé : 1 heure. Livrable : une page avec les incohérences classées et corrigées.*

**La situation.** Vous auditez Clinéo (fictive), une société de 140 personnes qui gère les rendez-vous de cabinets médicaux. Elle passe son étape 1 dans trois semaines. Voici des extraits de ses documents.

- **Méthode.** « Les risques sont évalués de 1 à 25. Au-dessus de 12, un traitement est obligatoire. »
- **Registre, risque R7.** « Vol d'un ordinateur portable contenant des données de patients. Impact 4, vraisemblance 4, soit 16. Propriétaire : RSSI. Décision : accepter. »
- **Registre, risque R11.** « Indisponibilité de l'hébergeur. Impact 5, vraisemblance 2, soit 10. Propriétaire : directrice des opérations. Décision : réduire, par un contrat de secours. »
- **Plan de traitement.** Aucune ligne pour R11. Une ligne « chiffrement des portables, en cours, responsable : service informatique », sans date.
- **Déclaration d'applicabilité.** Mesure 8.1, terminaux des utilisateurs : « Applicable, en place ». Mesure 7.9, sécurité du matériel hors des locaux : « Non applicable, nous n'avons pas de salariés nomades. »
- **Objectifs.** « Renforcer la sécurité des postes. »

**Votre travail.** Trouvez les incohérences. Classez-les selon leur gravité. Proposez une correction réalisable en trois semaines.

??? success "Corrigé commenté"
    **La plus grave concerne R7.** La méthode impose un traitement au-dessus de 12. Le risque vaut 16 et il est accepté. L'entreprise ne respecte pas sa propre règle, ce qui touche le cœur de la clause 6.1. De plus, le propriétaire est le RSSI, qui n'a pas le pouvoir d'accepter au nom du métier. Correction : décision « réduire », propriétaire à la direction des opérations, et accord écrit.

    **Ensuite vient le lien rompu entre le registre et le plan.** R11 prévoit une action que personne n'a inscrite. À l'inverse, le chiffrement des portables figure dans le plan, sans date, et sans risque associé. Il répond manifestement à R7. Correction : relier les deux, ajouter une date et un nom, pas un service.

    **La déclaration d'applicabilité se contredit deux fois.** La mesure 8.1 est « en place » alors que le chiffrement est « en cours ». La mesure 7.9 est écartée au motif qu'il n'y a pas de nomades, mais on craint le vol d'un portable avec des données de patients. Quelqu'un emporte donc bien son ordinateur. Correction : 8.1 « partielle, échéance fixée », 7.9 applicable.

    **L'objectif n'est pas mesurable.** Correction : « 100 % des portables chiffrés au 31 mars, mesuré par l'outil de gestion de parc ».

    **Le piège** est de croire que R11 est mal traité parce que son score est de 10. Rien n'interdit de réduire un risque sous le seuil. C'est même une bonne décision si elle coûte peu.

    **Critères d'évaluation** (sur 20) : l'écart entre la méthode et R7 est placé en premier (6) ; le défaut de propriétaire est vu (3) ; les deux liens rompus sont trouvés (4) ; la contradiction sur 7.9 est expliquée (4) ; les corrections tiennent en trois semaines (3).
