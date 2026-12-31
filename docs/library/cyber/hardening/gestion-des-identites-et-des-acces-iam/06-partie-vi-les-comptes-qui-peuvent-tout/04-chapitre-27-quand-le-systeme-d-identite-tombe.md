---
title: Chapitre 27 — Quand le système d'identité tombe
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VI — Les comptes qui peuvent tout
  - index.md
---

L'identité est devenue un point de passage obligé. Sa disponibilité mérite autant d'attention que sa sécurité.

## 27.1 La panne

Le 23 février 2026, le service de second facteur de Microsoft a renvoyé des erreurs pendant une partie de la journée. Les utilisateurs n'étaient pas refusés, ils n'obtenaient pas de réponse.[^mfa-outage] Un incident de ce genre se produit chaque année chez l'un ou l'autre des grands fournisseurs. La question à se poser n'est pas « quand reviendra-t-il ? », sur laquelle on n'a pas de prise, mais « **que pouvons-nous encore faire sans lui ?** »

On dresse pour cela la liste des activités qui ne peuvent pas attendre quatre heures, et l'on vérifie pour chacune comment on y accède sans le guichet central. Un atelier, un service d'urgence ou une salle de marché doivent disposer d'un mode dégradé écrit, testé, et capable de se refermer ensuite. Les fournisseurs prolongent parfois les sessions existantes pendant une panne, ce qui aide ceux qui étaient déjà connectés.

## 27.2 La compromission

L'autre scénario est pire : le système fonctionne, mais on ne peut plus lui faire confiance. Après la compromission d'un domaine Active Directory, restaurer les serveurs sans assainir l'annuaire revient à rendre la maison au cambrioleur. L'ANSSI a consacré un guide entier à la reconstruction de ce cœur de confiance.[^anssi-remed]

La préparation se joue avant. Il faut des sauvegardes de l'annuaire **hors ligne**, inaccessibles aux administrateurs du domaine, une procédure de restauration de forêt répétée au moins une fois en laboratoire, et un export régulier de la **configuration** du fournisseur d'identité dans le cloud. Cette dernière est presque toujours oubliée : la corbeille permet de récupérer un utilisateur supprimé, pas de retrouver quarante règles d'accès conditionnel modifiées une à une par un attaquant.

Il faut aussi des moyens de communication qui ne dépendent pas de ces comptes. Si la messagerie, l'annuaire téléphonique et la salle de réunion virtuelle exigent la connexion qui vient de tomber, la cellule de crise n'existe pas. Le cours [Réponse à incident](../../../detection/reponse-a-incident/index.md) traite l'organisation de ces moments.

[^mfa-outage]: [Avis d'incident de l'université de Northern Iowa](https://it.uni.edu/node/315), 23 février 2026.
[^anssi-remed]: ANSSI, [*Cyberattaques et remédiation : la remédiation du tier 0 Active Directory*](https://cyber.gouv.fr/sites/default/files/document/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), décembre 2023.

---
