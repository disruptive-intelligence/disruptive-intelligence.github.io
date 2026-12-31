---
title: Chapitre 26 — Les comptes de secours
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VI — Les comptes qui peuvent tout
  - index.md
---

Que se passe-t-il si le fournisseur d'authentification à plusieurs facteurs tombe en panne, si une règle d'accès mal écrite bloque tous les administrateurs, ou si le dernier d'entre eux est injoignable ? Il faut une **vitre à briser**.

Microsoft recommande au moins deux comptes d'accès d'urgence, créés directement dans le cloud et réservés aux situations où les comptes normaux ne peuvent pas servir.[^ms-breakglass] Leur conception demande du soin, car on cherche à la fois à ce qu'ils fonctionnent quand tout est cassé et à ce qu'ils ne deviennent pas la porte la plus facile.

Ils sont **exclus** des règles d'accès conditionnel susceptibles de les bloquer, mais utilisent une authentification forte et **différente** de celle des autres, en général une clé physique. Ils ne dépendent ni de l'annuaire local, ni du téléphone d'une personne. Les clés se trouvent dans deux coffres, sur deux sites, avec une procédure imprimée. Toute connexion déclenche une **alerte immédiate** à plusieurs destinataires. Et on les **teste** deux fois par an, avec un compte rendu, parce qu'une vitre que l'on n'a jamais brisée cache parfois un extincteur vide.

On étend le même raisonnement à l'annuaire interne : le mot de passe de restauration des contrôleurs de domaine, presque toujours perdu, doit figurer dans la même enveloppe.

[^ms-breakglass]: Microsoft Learn, [*Manage emergency access accounts in Microsoft Entra ID*](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access).

---
