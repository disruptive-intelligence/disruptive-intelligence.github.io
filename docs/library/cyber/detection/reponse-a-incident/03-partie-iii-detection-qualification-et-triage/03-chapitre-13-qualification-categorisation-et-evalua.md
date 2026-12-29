---
title: Chapitre 13 — Qualification, catégorisation et évaluation de gravité
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 13.1 Catégorisation de l'incident

La question n'est pas encore « que s'est-il passé ? » mais « **quel type de problème avons-nous ?** ». La réponse ouvre le bon playbook et indique les notifications possibles.

| Catégorie | Procédure à ouvrir | À vérifier tout de suite |
|---|---|---|
| Rançongiciel | Chapitre 47 | Plainte dans les 72 h si l'on veut être assuré ; données personnelles ? |
| Compte détourné, fraude au virement | Chapitre 48 | Banque à prévenir dans l'heure |
| Annuaire compromis | Chapitre 49 | Entité régulée : ANSSI ? |
| Équipement de bordure | Chapitre 50 | Secrets et données passés par l'équipement ? |
| Vol de données | Chapitre 51 | CNIL sous 72 h, personnes à informer ? |
| Serveur web | Chapitre 52 | Données des clients accessibles ? |

La catégorie évolue. BLACKTIDE commence en « serveur critique compromis » et finit en « rançongiciel avec vol de données ».

## 13.2 Évaluation de la gravité

| Critère | Question |
|---|---|
| **Étendue** | Combien de machines, de comptes, de sites ? |
| **Privilèges** | Utilisateur, administrateur local, administrateur du domaine ou du cloud ? |
| **Criticité** | Annuaire, sauvegarde, paiement, industriel ? |
| **Données** | Personnelles, secrets d'affaires, classifiées ? |
| **Dynamique** | L'attaquant est-il encore actif ? |
| **Métier** | Quel service s'arrête, pour combien de clients ? |
| **Droit** | Quelle notification, sous quel délai ? |

Prendre le critère **le plus grave**, pas la moyenne. La grille P1 à P4 est en Annexe G.

**Quatre exemples :**

| Situation | Ce qui décide | Niveau |
|---|---|---|
| Publicité indésirable bloquée sur un poste | Rien n'a été exécuté | P4 |
| Compte de messagerie d'une assistante utilisé depuis l'étranger, un seul e-mail lu | Compte confirmé, étendue limitée | P3 |
| Même cas, mais le compte est celui de la personne qui administre Microsoft 365 | **Privilèges** : tout le tenant est exposé | P1 |
| Serveur web compromis, relié à la base des clients | **Données** personnelles accessibles | P2, puis P1 si le vol est confirmé |

Le deuxième et le troisième cas ont la même alerte au départ. Seule la question « **à qui est ce compte ?** » les sépare.

## 13.3 Évaluation dynamique

- Réévaluer à chaque point de situation, et à chaque découverte importante.
- Noter l'heure et la raison du changement de niveau.
- Ne pas hésiter à **redescendre** : une gravité gardée trop haut épuise l'équipe.

## 13.4 Fil rouge — BLACKTIDE : réévaluation en cascade

> **🔍 BLACKTIDE — Épisode 13**
>
> La gravité est réévaluée 4 fois en 8 heures.
> - 22h30 : **P2** — alerte EDR sur un DC, compromission de serveur probable.
> - 01h00 : **P1** — 3 DC touchés, ransomware en cours de déploiement, compromission majeure confirmée.
> - 06h00 : **P1 / Crise** — exfiltration de 380 Go confirmée, 3 sites impactés dont un OIV, données RH de 8 000 personnes exposées.
> - 10h00 : **Crise confirmée** — publication sur le canal Telegram de PhantomCrypt avec compte à rebours de 10 jours, presse spécialisée informée par la revendication.

---
