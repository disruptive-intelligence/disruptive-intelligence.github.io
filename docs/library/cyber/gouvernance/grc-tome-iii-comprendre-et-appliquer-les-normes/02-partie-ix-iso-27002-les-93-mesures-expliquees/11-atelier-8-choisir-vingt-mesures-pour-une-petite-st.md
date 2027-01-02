---
title: Atelier 8 — Choisir vingt mesures pour une petite structure
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

*Temps conseillé : 1 h 30. Livrable : une liste de vingt mesures ordonnées, et trois mesures écartées avec une justification.*

**La situation.** Atelier Morin (fictif) conçoit des prothèses dentaires. 34 personnes, un site, un atelier d'impression 3D. Les empreintes arrivent par un portail web géré par un éditeur. Les fichiers des patients sont sur un serveur local et dans un service de stockage en ligne. Un informaticien indépendant passe deux jours par mois. Un donneur d'ordre demande « l'application des bonnes pratiques ISO 27002 » d'ici neuf mois. Budget : 18 000 euros, plus une journée par semaine de la responsable administrative.

**Les faits connus.**

- La sauvegarde est un disque branché en permanence sur le serveur.
- Tout le monde connaît le mot de passe de l'imprimante 3D et du compte « atelier ».
- La messagerie n'a pas de double authentification.
- Deux anciens salariés ont encore accès au stockage en ligne.
- Personne ne sait qui appeler en cas d'attaque.

**Votre travail.** Choisissez vingt mesures et placez-les sur neuf mois. Justifiez les cinq premières. Écartez-en trois, avec une raison qu'un auditeur accepterait.

??? success "Corrigé commenté"
    **Les cinq premières, le premier mois.** 8.5, double authentification sur la messagerie et le stockage : gratuite ou presque, effet immédiat. 6.5 et 5.18, fermer les deux comptes et vérifier les autres : une heure. 8.13, une copie hors ligne et une restauration d'essai : quelques centaines d'euros. 5.24 avec 5.5, une feuille avec les numéros utiles, affichée. 5.9, l'inventaire, en une demi-journée, parce qu'il conditionne tout le reste.

    **Ensuite, jusqu'au troisième mois** : 8.8 (mises à jour automatiques), 8.7, 8.1 (chiffrement des portables), 8.2 (comptes d'administration séparés), 5.17 (un coffre de mots de passe et la fin du compte partagé).

    **Jusqu'au sixième** : 5.19 et 5.20 pour trois fournisseurs seulement (l'éditeur du portail, le stockage, l'informaticien), 5.23, 6.3, 6.8, 8.22 (isoler l'imprimante 3D).

    **Jusqu'au neuvième** : 5.1 (une politique de deux pages, écrite maintenant que l'on sait ce que l'on fait), 5.34, 8.15, 5.30, 7.2.

    **Trois mesures écartées.** 8.4, code source : aucun développement, même confié à l'extérieur. 7.12, câblage : un seul local loué, le risque d'écoute est négligeable et la baie est fermée. 8.34, audits techniques : aucun test n'est prévu cette année ; à revoir si le donneur d'ordre en demande un.

    **Les deux pièges.** Commencer par la politique, parce qu'elle porte le numéro 5.1. Et écarter la 5.21 au motif que l'entreprise est petite : sa dépendance à l'éditeur du portail est au contraire très forte. On peut la laisser hors des vingt, mais pas la déclarer sans objet.

    **Critères d'évaluation** (sur 20) : les cinq premières réduisent un risque réel en moins d'un mois (6) ; le budget et la journée hebdomadaire sont respectés (4) ; les fournisseurs essentiels apparaissent (3) ; les exclusions reposent sur un fait (4) ; la politique vient après les premiers gestes (3).
