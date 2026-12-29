---
title: Chapitre 41 — Les premières heures, étape par étape
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 41.1 De 0 à 1 heure : arrêter l'hémorragie

La première heure ne sert pas à comprendre. Elle sert à empêcher que la situation empire, et à garder une trace de ce que l'on fait. La personne d'astreinte se retrouve souvent seule à ce moment-là, au téléphone, avec des informations contradictoires. Le tableau suivant lui donne un ordre, pour qu'elle n'ait pas à le réinventer.

| Minute | Geste | Qui |
|---|---|---|
| 0-5 | Noter l'heure, confirmer que c'est réel, donner une gravité | Personne d'astreinte |
| 5-10 | **Chiffrement ou vol en cours ?** Couper Internet, sauvegardes hors d'atteinte | Astreinte, délégation écrite |
| 10-20 | Appeler l'IR lead, le RSSI, le prestataire | Astreinte |
| 20-30 | Ouvrir la main courante et le canal de secours | Rédacteur |
| 30-45 | Lister machines, comptes, heure de la première trace connue | SOC |
| 45-60 | Exporter les journaux qui tournent vite : contrôleurs, VPN, pare-feu | Exploitation |

L'ordre se discute sur un point : pourquoi couper avant d'avoir prévenu tout le monde ? Parce qu'un chiffrement traite plusieurs milliers de fichiers par minute, et qu'un responsable joint à 23 h met souvent un quart d'heure à se connecter. C'est précisément pour cela que la délégation doit être **écrite** avant l'incident. Sans elle, la personne d'astreinte hésite, et personne ne peut le lui reprocher.

Si aucun chiffrement ni vol n'est en cours, on ne coupe pas par réflexe. On passe directement aux appels, et la décision se prend à plusieurs.

**À la fin de l'heure**, trois phrases doivent être possibles : ce qui se passe, ce qu'on a coupé, quand on se reparle.

## 41.2 De 1 à 4 heures : comprendre assez pour décider

L'urgence immédiate est passée, et la tentation est grande d'ouvrir vingt pistes à la fois. Il vaut mieux répartir : une personne, une question, une échéance. L'objectif de cette période n'est pas d'avoir toute l'histoire, mais d'en savoir **assez pour choisir** un confinement.

- [ ] répartir les questions : une personne, une question, une échéance ;
- [ ] collecter les machines clés (chapitres 43 et 44) ;
- [ ] pivoter : mêmes comptes, mêmes fichiers, mêmes destinations ailleurs ;
- [ ] vérifier les trois consoles qui donnent tout le parc : **annuaire, hyperviseur, télédéploiement** ;
- [ ] vérifier que l'EDR lui-même est sain : comptes d'administration, exclusions récentes, agents muets ;
- [ ] proposer deux ou trois options de confinement ;
- [ ] envoyer le premier point de situation.

La vérification des trois consoles mérite d'être faite tôt, même si rien ne les désigne. L'annuaire, l'hyperviseur et l'outil de télédéploiement ont en commun de pouvoir agir sur toutes les machines en une seule commande. Si l'attaquant en tient une, le périmètre n'est plus « trois serveurs », c'est l'ensemble du parc, et la décision à proposer change complètement.

Il faut aussi se demander si l'on peut croire ce que l'on regarde. Un EDR dont les exclusions ont été modifiées la veille affiche un parc parfaitement calme.

## 41.3 De 4 à 24 heures : reprendre l'initiative

Le confinement est en place, et l'organisation commence à souffrir de l'arrêt. C'est la période où les questions affluent, où les premières échéances légales approchent, et où l'équipe est fatiguée. La priorité devient de reprendre la main sur le calendrier au lieu de le subir.

- [ ] confinement en place **et vérifié** ;
- [ ] porte d'entrée probable identifiée, puis fermée ;
- [ ] un contrôleur de domaine préservé, si l'annuaire est concerné ;
- [ ] déclaration à l'ANSSI si l'organisation y est soumise (24 h) ;
- [ ] assureur prévenu, plainte préparée ;
- [ ] consignes aux salariés ;
- [ ] relèves organisées : personne ne dépasse douze heures.

« Confinement vérifié » signifie que quelqu'un a contrôlé, depuis un autre endroit, que les connexions ne passent plus. Une règle ajoutée dans une console n'est pas une vérification. Quant aux relèves, elles paraissent superflues le premier jour ; à la trentième heure sans sommeil, une personne compétente efface un disque qu'il fallait garder.

## 41.4 Jours 1 à 3 : enquêter et préparer la suite

Deux travaux avancent maintenant en parallèle. L'enquête cherche à savoir jusqu'où l'attaquant est allé, et une autre partie de l'équipe prépare déjà la suite, sans attendre que l'enquête soit terminée.

- [ ] chronologie complète, trous compris ;
- [ ] liste des persistances, tenue par une seule personne ;
- [ ] sauvegardes testées hors du réseau ;
- [ ] notification à la CNIL et plainte (72 h) ;
- [ ] plan d'éviction écrit, avec un scénario de reprise choisi par la direction ;
- [ ] réseau neuf et postes d'administration neufs.

La liste des persistances est tenue par une seule personne, parce qu'elle deviendra la feuille de route de l'éviction. Un compte oublié sur un tableau blanc effacé, et tout est à recommencer. La chronologie, elle, doit montrer ses **trous** : une plage de six heures sans journal est une information, et c'est souvent là que se trouve ce que l'on cherche.

## 41.5 Première semaine : évincer et rouvrir

La dernière étape de cette première semaine est la plus visible, et la moins improvisée si les jours précédents ont servi à la préparer.

- [ ] éviction en une seule fenêtre ;
- [ ] reconstruction du cœur, puis des services vitaux ;
- [ ] réouverture d'Internet en liste blanche ;
- [ ] surveillance renforcée ;
- [ ] mesures provisoires listées, avec une date de fin.

Le dernier point est celui que tout le monde oublie dans le soulagement de la reprise. Pendant la crise, on a ouvert des accès temporaires, donné des droits d'administration à un prestataire, désactivé une règle gênante. Sans liste ni date de fin, ces exceptions deviennent permanentes, et l'incident laisse derrière lui un réseau plus fragile qu'avant.

Ce calendrier est un repère, pas une promesse. Un compte de messagerie volé se règle en un jour ; un annuaire compromis demande souvent plusieurs semaines avant un retour complet à la normale.

## 41.6 Quand on est seul

Beaucoup d'organisations n'ont ni SOC ni équipe dédiée : une mairie, un cabinet, une petite entreprise dont l'informatique est tenue par une personne, ou par un prestataire qui répond aux heures de bureau. Les pages précédentes supposent des moyens qu'elles n'ont pas. Cinq gestes comptent alors plus que tous les autres :

1. **débrancher** Internet (la box ou le pare-feu) ;
2. **débrancher** le support de sauvegarde ;
3. **ne rien effacer**, photographier les écrans ;
4. **appeler** : prestataire, [17Cyber](https://17cyber.gouv.fr/), CSIRT régional, assureur ;
5. **écrire** l'heure de chaque geste, sur papier.

Aucun ne demande de compétence particulière. Débrancher un câble suffit à arrêter la fuite, et un disque de sauvegarde rangé dans un tiroir ne peut plus être chiffré. Le troisième est le plus difficile à tenir, parce que l'envie de « nettoyer » est forte : or un fichier effacé ou une machine réinstallée trop vite prive le prestataire de ce qui lui aurait permis de comprendre.

---
