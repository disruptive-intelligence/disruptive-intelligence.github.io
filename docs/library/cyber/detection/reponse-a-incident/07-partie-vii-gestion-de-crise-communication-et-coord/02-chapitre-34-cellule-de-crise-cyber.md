---
title: Chapitre 34 — Cellule de crise cyber
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VII — Gestion de crise, communication et coordination
  - index.md
---

## 34.1 Composition

DG ou représentant mandaté (décisions stratégiques), RSSI (charnière technique/exécutif), IR lead (situation technique, en visioconférence depuis la salle technique), DRH (impact employés, communication interne), directeur juridique (obligations réglementaires, dépôt de plainte, exposition), directeur de la communication (communication externe et interne, relation presse), DPO (RGPD, CNIL), directeur des opérations/métiers (impact production, priorisation de la reprise), DSI (ressources IT, infrastructure, budgets d'urgence).

Deux fonctions manquent souvent à cette liste. Les **finances** débloquent les dépenses d'urgence, suivent l'assurance et surveillent la trésorerie : une entreprise qui ne peut plus facturer pendant trois semaines a un problème de liquidités avant d'avoir un problème d'image. Le **secrétariat de crise** tient la main courante, l'agenda et les relèves ; sans lui, chaque participant repart avec sa propre version des décisions.

On se limite à une dizaine de personnes autour de la table. L'IR lead intervient cinq minutes au début, puis retourne travailler. Pour chaque fonction, ce que l'on attend d'elle tient en quelques mots :

| Fonction | Ce qu'on attend d'elle |
|---|---|
| **Direction générale** | Trancher |
| **RSSI** | Traduire la technique, porter les options |
| **DSI** | Moyens, ordre de reprise |
| **Métiers** | Impact réel, solutions de contournement |
| **Juridique** | Notifications, plainte, contrats |
| **DPO** | Données personnelles, CNIL |
| **Communication** | Messages interne et externe |
| **RH** | Salariés, horaires, paie, fatigue |
| **Finances** | Dépenses, assurance, trésorerie |
| **Secrétariat de crise** | Main courante, agenda, relèves |

## 34.2 Fonctionnement

Le rythme des points de situation est de toutes les 4 à 6 heures en phase aiguë (les premières 48h), puis 1 à 2 fois par jour en phase de stabilisation. Chaque point suit un format standardisé : situation technique (par l'IR lead ou le RSSI — 5 minutes, pas 30), situation communication (messages envoyés, retours reçus, demandes presse), situation juridique (notifications effectuées, plainte, assurance), décisions à prendre (options formulées, pas de discussions techniques), et prochaine échéance.

La réunion commence toujours par les décisions du point précédent : faites ou non faites. C'est la question la plus simple et la plus efficace pour éviter que la cellule ne redécide indéfiniment la même chose. Une réunion de **trente minutes** suit donc cet ordre, et s'arrête même si tout n'est pas dit :

1. décisions du point précédent : faites ou non ;
2. situation technique, 5 minutes ;
3. activité : ce qui marche, ce qui est arrêté ;
4. juridique et échéances ;
5. communication ;
6. décisions à prendre ;
7. heure du prochain point.

Le tableau de bord de crise résume en une page : périmètre technique (systèmes touchés / total), impact business (production arrêtée / en cours), notifications (ANSSI fait/à faire, CNIL fait/à faire, plainte fait/à faire), communication (interne fait/à faire, externe fait/à faire), et prochains jalons (prochaine décision, prochaine échéance réglementaire).

| Rubrique | État |
|---|---|
| Machines touchées / total | |
| Services arrêtés, avec le contournement | |
| Notifications : ANSSI, CNIL, assureur, plainte | fait / heure limite |
| Messages envoyés, prochains messages | |
| Trois risques principaux | |
| Prochaine décision | |

Reste la logistique, qui a sauvé plus d'une cellule de crise : une salle dédiée, des téléphones hors du réseau de l'entreprise, une imprimante autonome, des repas, et les relèves affichées au mur.

## 34.3 Erreurs classiques de la cellule de crise

Vouloir tout décider en plénière (paralysie — les discussions techniques de 45 minutes sur les Event IDs Windows n'ont pas leur place en cellule exécutive). Mélanger la cellule technique et la cellule exécutive (l'analyste forensic et le CEO n'ont rien à se dire directement — c'est le RSSI qui fait l'interface). Changer de stratégie à chaque point de situation (inconstance — les décisions prises doivent être maintenues sauf fait nouveau majeur). Sous-estimer la durée (« ce sera réglé lundi » → ce sera réglé dans 2 semaines minimum). Et négliger la fatigue des équipes (au bout de 72h sans dormir, les décisions sont mauvaises — la rotation est un enjeu de santé ET de qualité).

Trois autres erreurs sont plus discrètes. **Promettre une date de reprise pour rassurer** : elle sera citée partout, et chaque jour de retard sera vécu comme un nouvel incident. **Convoquer les analystes toutes les heures** pour savoir « où on en est », ce qui garantit qu'ils n'en seront nulle part. Et **oublier les métiers**, alors qu'ils connaissent les solutions de contournement : l'atelier sait souvent faire trois jours avec du papier, à condition qu'on le lui demande.

---
