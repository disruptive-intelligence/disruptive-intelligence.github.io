---
title: Annexe B — Fiches composants
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - Annexes
  - index.md
---

Ce tableau dit, pour chaque composant, son rôle, ce qui s'arrête s'il disparaît, dans quel délai, et si la panne se comprend facilement.

| Composant | Rôle | S'il disparaît | Délai | Panne facile à comprendre ? |
|---|---|---|---|---|
| **Switch** | Relie les machines d'un segment | Un segment entier est coupé | Immédiat | Oui |
| **Routeur** | Relie les segments | Les échanges entre segments cessent | Immédiat | En partie |
| **Pare-feu** | Autorise ou refuse entre deux zones | Tout ce qui le traverse s'arrête | Immédiat | En partie |
| **Proxy** | Concentre l'accès des postes au web | Les postes perdent Internet | Immédiat | Difficile |
| **Reverse proxy** | Reçoit l'extérieur à la place des serveurs | Les accès externes seuls s'arrêtent | Immédiat | Difficile |
| **Load balancer** | Distribue vers plusieurs exemplaires | Tout le service s'arrête, malgré des serveurs sains | Immédiat | Difficile |
| **DNS (résolution de noms)** | Traduit les noms en adresses | Presque tout s'arrête | Différé par les caches | Difficile |
| **DHCP (attribution d'adresses)** | Donne une adresse aux machines | Les machines sont coupées une à une | Différé, en heures ou en jours | Difficile |
| **Passerelle d'interconnexion** | Contrôle les échanges avec Internet ou un tiers | Plus de navigation ni d'échanges, l'intérieur fonctionne | Immédiat | En partie |
| **Annuaire** | Détient les identités | Les authentifications échouent, puis le reste | Progressif | En partie |
| **PKI (infrastructure de clés)** | Émet les certificats | Un service s'arrête à chaque expiration | Différé, en semaines ou en mois | Difficile |
| **Serveur web** | Sert les pages et relaie | Rien, s'il est redondé | Immédiat | Oui |
| **Applicatif** | Exécute la logique métier | Le site s'affiche, rien ne marche | Immédiat | En partie |
| **Base de données** | Conserve les données structurées | Ce qui en dépend s'arrête, perte peut-être définitive | Immédiat | En partie |
| **Serveur de fichiers** | Partage les documents | Le travail s'arrête, pas toujours le service | Immédiat | Oui |
| **Messagerie** | Échange les courriels | Les courriels, puis les réinitialisations de mots de passe | Immédiat, puis différé | En partie |
| **Hôte de virtualisation** | Porte des machines virtuelles | Ses machines s'arrêtent ou redémarrent ailleurs | Immédiat | En partie |
| **Stockage partagé** | Porte les disques des machines | Toute la plateforme s'arrête | Immédiat | En partie |
| **Stockage objet** | Conserve des objets par adresse | Ce qui l'appelle échoue | Immédiat | En partie |
| **Plan de gestion** | Pilote la plateforme | Rien d'abord, mais on ne peut plus administrer | Immédiat | Difficile |

Les composants dont la panne est difficile à comprendre sont, pour la plupart, ceux que les schémas ne dessinent pas. Ce n'est pas un hasard : on ne pense pas à soupçonner ce que l'on ne voit pas.
