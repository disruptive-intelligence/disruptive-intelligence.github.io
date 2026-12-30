---
title: Chapitre 30 — Migrer
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 30.1 Les sept chemins

On résume souvent les choix par des mots commençant par la lettre R. Derrière le jeu de mots se trouvent sept décisions très différentes.

| Choix | Ce que l'on fait | Quand |
|---|---|---|
| **Retirer** | On arrête l'application | Personne ne l'utilise plus |
| **Conserver** | On ne bouge pas, pour l'instant | Trop lié à l'usine, trop récent |
| **Réhéberger** | On copie la machine telle quelle | Il faut quitter une salle rapidement |
| **Déplacer la plateforme** | On transporte l'environnement virtuel entier | Grande quantité, peu de temps |
| **Remplacer une pièce** | On passe la base en service géré | Gain net, faible risque |
| **Racheter** | On prend un SaaS à la place | Fonction banale |
| **Réécrire** | On reconstruit pour le cloud | Application stratégique |

Le premier choix est le plus rentable et le plus négligé. Dans presque tout inventaire, une partie des applications n'a plus d'utilisateur.

## 30.2 Les dépendances

Une application déplacée seule laisse derrière elle sa base, son serveur de fichiers, son imprimante d'étiquettes. Chaque appel traverse désormais la liaison, avec dix ou vingt millisecondes de plus. Un écran qui faisait trois cents requêtes devient soudain insupportable.

On cartographie donc les échanges *avant*, en observant les flux réels et non la documentation. On déplace ensuite des *groupes* d'applications qui se parlent beaucoup.

## 30.3 Le déroulement d'une vague

1. Choisir un groupe cohérent et un responsable métier.
2. Construire la cible par le code, avec les réglages de sécurité.
3. Copier les données une première fois, puis synchroniser les différences.
4. Répéter la bascule, mesurer sa durée et écrire le retour arrière.
5. Basculer à une heure convenue, vérifier avec de vrais utilisateurs.
6. Garder l'ancien système éteint mais intact pendant quelques semaines.
7. Le supprimer *réellement*, avec ses comptes, ses règles de pare-feu et ses sauvegardes à échéance.

La dernière étape est celle que l'on oublie. HELIOMED a payé pendant onze mois la salle qu'elle croyait avoir quittée.

## 30.4 Une vague racontée

HELIOMED déplace son outil de gestion des réclamations : une application web, une base et un partage de fichiers.

L'inventaire annonçait trois flux. L'observation pendant quatre semaines en a trouvé onze, dont un envoi nocturne vers un organisme réglementaire et une impression d'étiquettes à Saint-Étienne. L'équipe a donc inclus un relais d'impression, et prévenu l'organisme que l'adresse d'origine changerait.

La base a été copiée une première fois pendant un week-end, puis synchronisée en continu. Deux répétitions ont eu lieu avec des données masquées. La première a échoué : le compte de service utilisait un vieux protocole d'authentification. La seconde a duré quarante minutes.

Le vrai basculement a commencé un mardi à 18 heures, et non un vendredi. En cas de difficulté, les équipes et les fournisseurs seraient disponibles le lendemain. À 19 h 10, trois utilisatrices ont vérifié dix opérations écrites à l'avance. L'ancien serveur a été arrêté, puis supprimé six semaines plus tard, après la clôture mensuelle.

Rien de spectaculaire. C'est le but.

## 30.5 Les raisons d'échec

Les migrations échouent rarement à cause d'une technologie. Elles échouent parce que personne ne connaissait plus l'application, parce que l'éditeur interdit ou surfacture ses licences dans le cloud, parce que le volume de données demande trois semaines de transfert, ou parce que l'équipe métier a été prévenue la veille.

Chacune de ces raisons se découvre en posant une question au début. On les réunit dans un questionnaire d'une page, rempli *avant* de fixer une date.

## 30.6 Transporter de gros volumes

Un calcul rapide évite des promesses impossibles. Une liaison de 1 Gbit/s, utilisée à 70 %, transporte environ 7,5 téraoctets par jour. Cent téraoctets demandent donc à peu près deux semaines, si rien d'autre n'utilise la liaison.

Les fournisseurs ont proposé des boîtiers à expédier par transporteur, remplis de disques chiffrés. Ils en réduisent aujourd'hui l'offre, car les liaisons progressent. On vérifie donc la disponibilité de ces services avant de les inscrire dans un plan.

> **À retenir.** Une migration réussie se mesure à ce que l'on a éteint, et non à ce que l'on a allumé.
