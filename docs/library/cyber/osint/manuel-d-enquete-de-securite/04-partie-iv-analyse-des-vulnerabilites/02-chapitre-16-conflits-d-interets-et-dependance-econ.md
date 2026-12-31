---
title: Chapitre 16 — Conflits d'intérêts et dépendance économique
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie IV — Analyse des vulnérabilités
  - index.md
---

## 16.1 Évaluer un conflit

On apprécie un conflit d'intérêts selon trois axes : l'**ampleur** de l'intérêt, le **pouvoir** de la personne sur la décision, et la **visibilité** de la situation. Le troisième surprend, car il paraît subjectif. Il compte pourtant : une décision excellente mais prise par une personne intéressée sera contestée, et l'organisation devra la défendre.

| Axe | Faible | Moyen | Fort |
|---|---|---|---|
| Ampleur | Intérêt symbolique | Gain sensible, limité | Gain important ou durable |
| Pouvoir | Aucun rôle | Avis parmi d'autres | Décision, ou avis presque toujours suivi |
| Visibilité | Déclaré et géré | Connu de quelques-uns | Inconnu de ceux qui décident |

Appliquons cette grille aux trois situations d'Alexandre Martin.

| Situation | Ampleur | Pouvoir | Visibilité avant l'enquête | Appréciation |
|---|---|---|---|---|
| Complément de prix de Cobaltine | Moyenne | Fort | Inconnue | **À traiter avant la prise de poste** |
| Emploi du conjoint chez Fennel | Moyenne | Moyen | Déclarée | À organiser avant la décision d'avril |
| 8 % d'Estuaire Capteurs | Faible à moyenne | Moyen, si Estuaire est consultée | Déclarée | À surveiller |

On ne multiplie pas les cases entre elles. « Moyen fois fort égale six » donnerait une illusion de calcul. La grille sert à comparer et à expliquer, pas à produire une note.

## 16.2 Choisir une mesure

Les mesures forment une échelle. On prend la première qui suffit.

1. **Déclarer** : la situation est écrite et connue des bonnes personnes.
2. **Accompagner** : une seconde personne valide.
3. **Se déporter** : la personne ne participe plus à certaines décisions.
4. **Réorganiser** : on retire une attribution du poste.
5. **Mettre fin à l'intérêt** : cession, démission d'un mandat.
6. **Renoncer** : le poste et l'intérêt sont incompatibles.

La cinquième mesure paraît la plus propre, et elle coûte cher à la personne. On ne l'exige que si les précédentes échouent. Imposer à quelqu'un de vendre en urgence ses actions dans une petite société revient à lui faire perdre de l'argent pour un risque qu'un déport aurait suffi à maîtriser.

Pour Cobaltine, le **déport** suffit. Il couvre la rédaction du besoin, le choix, le contrôle et le paiement. Il dure jusqu'au 30 juin 2028, date du dernier versement. Pour Estuaire, la **déclaration** suffit tant que la société n'est pas consultée. Si elle l'est, le déport s'ajoute.

## 16.3 Vérifier qu'une mesure fonctionne

Une mesure écrite dans un rapport et oubliée le lendemain ne protège personne. Pour chacune, on répond à une question simple : **à quoi verrait-on qu'elle n'est pas respectée ?**

Pour un déport : le nom de la personne n'apparaît dans aucun document de la consultation, et le remplaçant est désigné par écrit. Pour une double validation : on tire au hasard cinq dossiers par an et l'on y cherche une seconde signature accompagnée d'une remarque. Une signature qui n'a jamais rien corrigé n'est peut-être qu'un réflexe.

## 16.4 La dépendance économique

On parle de dépendance lorsqu'une personne ne pourrait refuser une demande sans subir une perte importante **liée à un engagement en rapport avec le poste**. Trois exemples la rendent concrète : un consultant dont neuf factures sur dix sont payées par un fournisseur ; un dirigeant dont le prêt professionnel est garanti par un client ; un salarié dont la prime différée dépend de la réussite d'un ancien employeur.

La question utile est la suivante : **que se passerait-il si elle disait non ?** Si la réponse est « rien de grave », la dépendance est faible. Alexandre Martin perdrait, dans le pire des cas, un complément annuel d'environ 30 000 euros. Son salaire futur est nettement plus élevé. L'intérêt existe, la dépendance non.

On se garde de confondre dépendance et modestie. Une personne qui gagne peu n'est pas plus corruptible qu'une autre. De grandes fraudes ont été commises par des gens très bien payés.

## 16.5 Les avantages et les cadeaux

Un repas, une invitation, un voyage d'étude créent rarement une dépendance. Ils créent une **obligation de politesse**, qui agit sans que l'on s'en rende compte. Les organisations sérieuses fixent un seuil, tiennent un registre et prévoient une réponse toute prête pour refuser sans vexer.

> « Merci beaucoup, l'attention me touche. Nos règles m'interdisent de l'accepter. Je serai heureux de participer à la réunion de travail à nos frais. »

## 16.6 Exercice

**Mission.** Nora Lindqvist doit rejoindre une agence fictive qui certifie des drones. Documents remis. A, sa déclaration : « J'ai été consultante pour Altaïr Drones jusqu'en juin 2025. » B, une facture d'Altaïr datée de novembre 2025, d'un montant de 4 000 euros. C, un contrat de licence : elle perçoit 1 % des ventes d'un composant d'Altaïr, sans limite de durée. D, l'organigramme : elle signerait seule les certificats de la catégorie d'Altaïr. Évaluez et proposez une mesure.

**Corrigé.** Les pièces A et B semblent se contredire. Elle explique, en produisant le bon de commande, que la facture de novembre porte sur un travail achevé en juin. L'écart est résolu : la date d'une facture n'est pas la date du travail. La pièce C change tout. L'intérêt est **actuel, durable et proportionnel** au succès du produit qu'elle certifierait. La pièce D lui donne tout le pouvoir. Le conflit est réel et fort.

La déclaration ne suffit pas. L'accompagnement non plus, puisque son nom resterait au bas du certificat. On propose un déport complet sur Altaïr **et** sur ses concurrents directs, car refuser un certificat à un concurrent servirait aussi son intérêt. Si cette catégorie représente l'essentiel du poste, il faut réorganiser l'attribution ou mettre fin à la licence. **Le point le plus fin** est l'extension aux concurrents. Rares sont les copies qui y pensent.
