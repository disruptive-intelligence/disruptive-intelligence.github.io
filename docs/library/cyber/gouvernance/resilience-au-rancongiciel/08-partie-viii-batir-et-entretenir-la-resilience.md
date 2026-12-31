---
title: Partie VIII — Bâtir et entretenir la résilience
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - index.md
---

## Chapitre 33 — S'exercer

### 33.1 Trois formats

L'**exercice sur table** réunit la direction et les métiers autour d'un scénario raconté heure par heure. Il dure deux heures, ne touche à aucune machine et fait apparaître les décisions que personne ne sait qui doit prendre. L'**exercice technique** remonte un service sur un réseau isolé. L'**exercice complet** combine les deux : les techniciens reconstruisent pendant que les métiers travaillent en mode dégradé.

Une organisation qui débute commence par le premier, qui ne coûte rien et ouvre le budget du deuxième.

### 33.2 Un scénario qui sert

Un bon scénario retire des ressources. On annonce à 9 heures que la personne qui connaît la sauvegarde est injoignable. À 9 h 20, que le partage contenant le plan est chiffré. À 10 heures, qu'un journaliste appelle. À 10 h 30, que l'assureur demande de ne toucher à rien. On observe ce que font les participants, sans les aider.

Le but n'est pas de réussir. Un exercice parfait n'a rien appris à personne, sinon que le scénario était trop facile.

### 33.3 Après

Dans les cinq jours, on écrit trois listes : ce qui a manqué, ce qui a bien marché, ce que l'on change. Chaque changement reçoit un nom et une date. On vérifie ces corrections au début de l'exercice suivant. Sans cette boucle, on refait chaque année le même exercice et les mêmes constats.

---


## Chapitre 34 — Mesurer

Un tableau de bord utile tient sur une page et peut contenir de mauvaises nouvelles. On évite les indicateurs qui montent toujours, comme le nombre de sauvegardes réussies.

| Indicateur | Question posée | Cible raisonnable |
|---|---|---|
| **Durée réelle de reprise du palier vital** | Mesurée en exercice, pas estimée | En baisse à chaque essai |
| **Part du palier vital testée dans l'année** | Combien de chaînes complètes ont été remontées ? | 100 % |
| **Âge de la dernière copie inatteignable** | Si tout disparaissait ce soir, on repartirait de quand ? | Sept jours au plus |
| **Âge de la dernière sauvegarde d'annuaire restaurée en essai** | Sait-on encore le faire ? | Six mois au plus |
| **Chemins de suppression** | Combien de comptes peuvent détruire toutes les copies ? | Zéro seul, deux ensemble |
| **Délai du bouton rouge** | Entre l'alerte et l'isolement de la sauvegarde | Moins de dix minutes, la nuit aussi |
| **Boucles de dépendance ouvertes** | Combien en reste-t-il sans coupure ? | Zéro |

Le cinquième indicateur se démontre. On demande à un collègue, ou à un auditeur, de tenter la suppression avec un compte d'administrateur du domaine, dans un cadre convenu. S'il échoue, l'indicateur est au vert. S'il réussit, on a appris pour le prix d'une journée ce que d'autres ont payé en semaines d'arrêt.

---


## Chapitre 35 — Une feuille de route sur douze mois

On ne fait pas tout en même temps. L'ordre ci-dessous privilégie ce qui change l'issue d'une attaque pour l'effort le plus faible.

### 35.1 Les trente premiers jours : empêcher le pire

- [ ] sortir le serveur de sauvegarde du domaine, changer ses comptes ;
- [ ] faire une copie débranchée, même imparfaite, dès cette semaine ;
- [ ] imprimer la clé de chiffrement des sauvegardes et la ranger dans deux lieux ;
- [ ] vérifier le groupe « ESX Admins » et détacher les hôtes du domaine ;
- [ ] sauvegarder l'état du système de deux contrôleurs, essayer le mot de passe DSRM ;
- [ ] imprimer les numéros de téléphone.

Ces six points demandent peu d'argent. Ils transforment une catastrophe en une très mauvaise semaine.

### 35.2 Du deuxième au quatrième mois : savoir

Entretiens avec les métiers, palier vital arbitré, dépendances écrites, boucles repérées. Premier essai de restauration d'une chaîne complète, chronométré. Exercice sur table avec la direction, dont le compte rendu lance la suite.

### 35.3 Du cinquième au huitième mois : construire

Îlot de sauvegarde avec stockage immuable. Réseau d'administration. Durcissement des hyperviseurs et envoi de leurs journaux. Règles d'alerte et bouton rouge. Modes dégradés des activités vitales, avec extraction quotidienne. Contrat de matériel ou environnement chez un hébergeur.

### 35.4 Du neuvième au douzième mois : prouver

Exercice de reconstruction de l'annuaire. Exercice complet, une journée entière. Mesure, corrections, présentation au conseil d'administration. Puis on recommence, car l'entreprise a changé entre-temps.

### 35.5 Convaincre

Le calcul du retour sur investissement convainc rarement, parce qu'il repose sur une probabilité que personne ne connaît. Deux arguments portent mieux. Le premier est le **coût d'une journée d'arrêt**, que la direction financière sait établir. Le second est l'écart entre la durée annoncée et la durée **mesurée** : vingt-quatre heures sur le papier, dix-sept jours dans la réalité. Aucun dirigeant n'aime découvrir ce genre d'écart, et tous préfèrent le découvrir un mardi en réunion.

---


## Chapitre 36 — Quand on est petit

Un cabinet de douze personnes, une mairie de village ou un atelier de menuiserie n'ont ni grappe d'hyperviseurs, ni équipe. Ils sont attaqués autant que les autres, et l'essentiel de ce cours leur tient en une page.

**Une copie débranchée.** Deux disques externes chiffrés, utilisés une semaine sur deux, dont l'un reste au domicile du dirigeant ou au coffre. Le lundi, on échange.

**Une copie chez quelqu'un d'autre.** Un service de sauvegarde en ligne, avec un compte distinct, un mot de passe distinct, un second facteur et un historique d'au moins trente jours.

**Le courrier et les documents chez un fournisseur sérieux**, avec un second facteur pour tout le monde. On perd l'illusion du contrôle et on gagne une équipe de sécurité que l'on ne pourrait jamais s'offrir.

**Une feuille de papier** avec le numéro du prestataire, celui de l'assureur, la référence du contrat, celui de la gendarmerie, et l'adresse du service d'assistance aux victimes, [17Cyber](https://17cyber.gouv.fr).

**Un essai par trimestre.** On débranche l'ordinateur principal pendant deux heures et l'on tente de travailler avec un autre. C'est tout le plan de reprise, et il vaut mieux que bien des classeurs.

Si un prestataire gère l'informatique, trois questions suffisent à juger la situation. *Si votre société était attaquée, le seriez-vous avec moi ?* *Où est ma copie que vous ne pouvez pas effacer ?* *Quand avez-vous restauré l'un de mes serveurs pour la dernière fois ?* Un bon prestataire répond en dix minutes. Les autres changent de sujet.

> **Fil rouge, épilogue**
>
> En janvier, la coopérative voisine, celle qui n'avait plus collecté pendant neuf jours, demande à visiter les Trois Rives. Soline montre l'îlot de sauvegarde, les deux serveurs de l'annuaire, le commutateur et sa prise commandée. Son homologue s'arrête devant le classeur, un modèle ordinaire, rouge, à quatre anneaux.
>
> « C'est tout ? »
>
> « Non. Il y a aussi les gens qui l'ont déjà ouvert. »

---
