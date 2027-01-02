---
title: Atelier 16 — Auditer les départs en une matinée
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Partie XV — Contrôler et auditer
  - index.md
---

*Temps conseillé : 1 h 30. Livrable : trois constats rédigés, une cause probable et un avis.*

**La situation.** Vous auditez la gestion des départs chez Calista (fictive), 420 salariés. La règle : accès coupés le jour du départ, matériel rendu, accès aux services en ligne supprimés sous 48 heures. Vous recevez ces éléments.

Entretien avec le responsable des ressources humaines : « Nous envoyons un courriel à l'informatique, toujours. » Entretien avec l'informatique : « On traite dès qu'on le reçoit, le jour même. »

Dix départs choisis par vous sur 46 :

| N° | Départ | Courriel RH | Compte coupé | Service en ligne | Matériel |
|---|---|---|---|---|---|
| 1 | 5/01 | 3/01 | 5/01 | 6/01 | Rendu |
| 2 | 19/01 | 19/01 | 19/01 | 2/03 | Rendu |
| 3 | 2/02 | 11/02 | 11/02 | 12/02 | Rendu |
| 4 | 9/02 | 9/02 | 9/02 | Encore actif | Rendu |
| 5 | 28/02 (stagiaire) | Aucun | Encore actif | Encore actif | Non tracé |
| 6 | 15/03 | 14/03 | 15/03 | 15/03 | Rendu |
| 7 | 31/03 (prestataire) | Aucun | 30/06 | Encore actif | Sans objet |
| 8 | 4/04 | 4/04 | 4/04 | 29/05 | Rendu |
| 9 | 30/04 | 2/05 | 2/05 | 2/05 | Non rendu |
| 10 | 12/05 | 12/05 | 12/05 | 13/05 | Rendu |

Nous sommes le 1er juillet. Le compte n° 5 s'est connecté le 14 juin.

**Votre travail.** Les deux responsables mentent-ils ? Rédigez trois constats. Trouvez la cause probable. Que faites-vous du n° 5, et quand ?

??? success "Corrigé commenté"
    **Personne ne ment.** L'informatique coupe bien le compte au plus tard le jour du départ quand le courriel arrive à temps, et le jour même quand il arrive en retard. Les ressources humaines envoient bien un courriel pour les salariés qu'elles gèrent, mais deux fois après le départ (n° 3 et 9). Le trou se trouve **entre** les deux services, et personne ne le voit de sa place.

    **Le n° 5 d'abord.** On n'attend pas le rapport. On interrompt l'audit et l'on prévient le responsable et le RSSI dans la minute. Un compte de stagiaire, utilisé trois mois et demi après le départ, peut être une intrusion, une réutilisation interne ou un script oublié. On préserve les journaux, on coupe l'accès.

    **Constat 1, majeur.** Exigence : accès coupés le jour du départ. Fait : sur 10 cas, 4 comptes ont été coupés en retard ou sont encore actifs (n° 3, 5, 7, 9), de 2 à plus de 120 jours. Les stagiaires et prestataires ne déclenchent aucun courriel. Conséquence : un compte s'est connecté après le départ.

    **Constat 2, majeur ou mineur selon les données concernées.** Services en ligne : 6 cas sur 10 hors du délai de 48 heures ou toujours actifs (n° 2, 3, 4, 5, 7, 8). Pour trois d'entre eux (n° 2, 4, 8), le compte principal avait pourtant été coupé à temps. L'annuaire ne commande donc pas ces services.

    **Constat 3, mineur.** Matériel : un équipement non rendu, un cas non tracé.

    **La cause probable.** La règle repose sur un courriel, envoyé par un seul service, pour une seule catégorie de personnes. La mesure durable n'est pas « rappeler la procédure ». Il faut une date de fin obligatoire à la création de tout compte, une source commune pour salariés, stagiaires et prestataires, et le raccordement des services en ligne à l'annuaire.

    **La limite à écrire.** Dix cas sur 46, choisis et non tirés au sort : on démontre un problème, on n'en mesure pas la fréquence exacte. On recommande de vérifier les 36 autres.

    **Critères d'évaluation** (sur 20) : le n° 5 est traité immédiatement (5) ; les constats citent des faits exacts (5) ; la cause est organisationnelle (4) ; aucun reproche personnel (2) ; la limite de l'échantillon est écrite (4).
