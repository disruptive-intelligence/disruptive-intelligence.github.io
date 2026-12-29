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

| Minute | Geste | Qui |
|---|---|---|
| 0-5 | Noter l'heure, confirmer que c'est réel, donner une gravité | Personne d'astreinte |
| 5-10 | **Chiffrement ou vol en cours ?** Couper Internet, sauvegardes hors d'atteinte | Astreinte, délégation écrite |
| 10-20 | Appeler l'IR lead, le RSSI, le prestataire | Astreinte |
| 20-30 | Ouvrir la main courante et le canal de secours | Rédacteur |
| 30-45 | Lister machines, comptes, heure de la première trace connue | SOC |
| 45-60 | Exporter les journaux qui tournent vite : contrôleurs, VPN, pare-feu | Exploitation |

**À la fin de l'heure**, trois phrases doivent être possibles : ce qui se passe, ce qu'on a coupé, quand on se reparle.

## 41.2 De 1 à 4 heures : comprendre assez pour décider

- [ ] répartir les questions : une personne, une question, une échéance ;
- [ ] collecter les machines clés (chapitres 43 et 44) ;
- [ ] pivoter : mêmes comptes, mêmes fichiers, mêmes destinations ailleurs ;
- [ ] vérifier les trois consoles qui donnent tout le parc : **annuaire, hyperviseur, télédéploiement** ;
- [ ] vérifier que l'EDR lui-même est sain : comptes d'administration, exclusions récentes, agents muets ;
- [ ] proposer deux ou trois options de confinement ;
- [ ] envoyer le premier point de situation.

## 41.3 De 4 à 24 heures : reprendre l'initiative

- [ ] confinement en place **et vérifié** ;
- [ ] porte d'entrée probable identifiée, puis fermée ;
- [ ] un contrôleur de domaine préservé, si l'annuaire est concerné ;
- [ ] déclaration à l'ANSSI si l'organisation y est soumise (24 h) ;
- [ ] assureur prévenu, plainte préparée ;
- [ ] consignes aux salariés ;
- [ ] relèves organisées : personne ne dépasse douze heures.

## 41.4 Jours 1 à 3 : enquêter et préparer la suite

- [ ] chronologie complète, trous compris ;
- [ ] liste des persistances, tenue par une seule personne ;
- [ ] sauvegardes testées hors du réseau ;
- [ ] notification à la CNIL et plainte (72 h) ;
- [ ] plan d'éviction écrit, avec un scénario de reprise choisi par la direction ;
- [ ] réseau neuf et postes d'administration neufs.

## 41.5 Première semaine : évincer et rouvrir

- [ ] éviction en une seule fenêtre ;
- [ ] reconstruction du cœur, puis des services vitaux ;
- [ ] réouverture d'Internet en liste blanche ;
- [ ] surveillance renforcée ;
- [ ] mesures provisoires listées, avec une date de fin.

## 41.6 Quand on est seul

Beaucoup d'organisations n'ont ni SOC ni équipe. Cinq gestes comptent plus que les autres :

1. **débrancher** Internet (la box ou le pare-feu) ;
2. **débrancher** le support de sauvegarde ;
3. **ne rien effacer**, photographier les écrans ;
4. **appeler** : prestataire, [17Cyber](https://17cyber.gouv.fr/), CSIRT régional, assureur ;
5. **écrire** l'heure de chaque geste, sur papier.

---
