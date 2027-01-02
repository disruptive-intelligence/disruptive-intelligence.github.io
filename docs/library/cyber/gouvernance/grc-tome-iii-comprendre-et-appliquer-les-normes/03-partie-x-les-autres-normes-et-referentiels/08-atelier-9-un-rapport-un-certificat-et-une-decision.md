---
title: Atelier 9 — Un rapport, un certificat et une décision
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

*Temps conseillé : 1 heure. Livrable : une recommandation d'une page au directeur des achats.*

**La situation.** Votre entreprise veut confier l'archivage de contrats clients à un service en ligne. Deux candidats restent.

**Archivo** (fictif) présente un certificat ISO/IEC 27001:2022, émis par un organisme accrédité, valable encore vingt mois. Périmètre : « activités de siège, ressources humaines et développement commercial, Lyon ». Il affirme que « tout est couvert ».

**Docuvault** (fictif) présente un rapport SOC 2 type 2, période du 1er janvier au 30 juin dernier. Critères : sécurité et confidentialité. Opinion sans réserve. Exceptions : sur 25 départs testés, 3 comptes ont été fermés après 11, 14 et 20 jours ; la direction indique avoir automatisé la fermeture en mai. Contrôles attendus du client : activer la double authentification, revoir les accès chaque trimestre, chiffrer les envois. Hébergement chez un sous-traitant, « exclu de l'examen ».

Nous sommes en novembre. Le service doit être disponible 24 heures sur 24.

**Votre travail.** Dites ce que chaque document prouve. Listez ce qu'il faut demander. Recommandez.

??? success "Corrigé commenté"
    **Archivo.** Le certificat est authentique et ne couvre pas le service. Ni le développement du produit, ni son exploitation n'y figurent. Son affirmation est fausse, peut-être de bonne foi. En l'état, vous n'avez aucune preuve sur ce que vous achetez. À demander : la déclaration d'applicabilité, et tout élément portant sur la plateforme.

    **Docuvault.** Le rapport couvre le fonctionnement réel, avec une exception honnêtement décrite. Trois comptes sur 25, soit 12 %, c'est notable. La correction datant de mai, seule la fin de la période peut la confirmer. À demander : un état des départs depuis mai, une lettre pour la période de juillet à novembre, le rapport de l'hébergeur, et des éléments sur la disponibilité, puisque ce critère n'a pas été examiné.

    **La recommandation** la plus solide : poursuivre avec Docuvault sous trois conditions inscrites au contrat (preuve de l'automatisation, rapport de l'hébergeur, engagement de disponibilité), et s'assurer que **vous** pourrez faire ce qui est attendu de vous. Écarter Archivo tant que le périmètre n'est pas traité.

    **Le point le plus manqué** est la liste des contrôles attendus du client. Si personne chez vous ne revoit les accès chaque trimestre, l'opinion sans réserve ne vous protège pas.

    **Critères d'évaluation** (sur 20) : le périmètre d'Archivo est lu et compris (5) ; l'exception est mesurée sans être dramatisée (4) ; la période manquante et l'hébergeur sont traités (4) ; la disponibilité absente est repérée (3) ; les devoirs du client entrent dans la décision (4).
