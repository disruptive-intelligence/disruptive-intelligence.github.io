---
title: 'Chapitre 25 — Confinement : actions de premier niveau'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie V — Réponse opérationnelle
  - index.md
---

Les actions que l'analyste SOC peut exécuter (selon les droits définis dans la politique de réponse du client/de l'organisation).

La règle générale est simple : chaque geste suppose un **droit écrit**. En cas de doute sur ce droit, on appelle l'astreinte plutôt que de tenter sa chance.

**Isolation endpoint via EDR :** CrowdStrike Falcon (Network Containment — l'endpoint est coupé du réseau mais reste joignable par le cloud CrowdStrike pour la collecte et les commandes), SentinelOne (Disconnect from Network), MDE (Isolate Device). L'isolation est l'action de confinement la plus efficace et la plus rapide — elle coupe immédiatement les communications de l'attaquant.

**Blocage d'IoC :** ajout de domaines C2, d'IP, et de hash aux listes de blocage du proxy, du firewall, et de l'EDR. Procédure : vérifier que l'IoC est confirmé (ne pas bloquer une adresse de Google parce qu'elle apparaît dans une alerte de battement ; une adresse partagée d'un grand hébergeur peut porter des dizaines de services légitimes), documenter le blocage (qui, quand, pourquoi, IoC exact), et vérifier l'effet (le trafic vers l'IoC est-il effectivement bloqué ?).

**Réinitialisation des identifiants :** changement du mot de passe dans l'annuaire, puis révocation des sessions dans le cloud. L'ancien module AzureAD que l'on trouve encore dans de nombreux guides est abandonné ; la commande actuelle, qui **modifie** le compte, est la suivante :

```powershell
Connect-MgGraph -Scopes "User.RevokeSessions.All"
Revoke-MgUserSignInSession -UserId "compta@client.example"
```


Il faut connaître les limites de ce geste. Un jeton d'accès déjà émis reste valable jusqu'à une heure environ, et un ticket Kerberos déjà délivré reste valable quelques heures, même après le changement de mot de passe. L'attaquant n'est donc pas dehors à la seconde où l'on clique.

**Désactivation de compte :** en cas de compromission confirmée — le compte est désactivé dans l'AD et les sessions sont révoquées immédiatement.

| Geste | Effet | Limite | Vérifier ensuite |
|---|---|---|---|
| **Isoler par l'EDR** | La machine ne parle plus qu'à la console | Agent requis ; service coupé | Statut « isolé », plus de trafic au pare-feu |
| **Bloquer un indicateur** | La destination devient inaccessible | L'attaquant en a d'autres | Une requête de test est bien refusée |
| **Désactiver un compte** | Plus de nouvelle connexion | Sessions en cours parfois valides | Aucune connexion réussie après l'heure du geste |
| **Révoquer les sessions cloud** | Jetons de rafraîchissement annulés | Un jeton d'accès vit encore jusqu'à une heure environ | Nouvelle authentification demandée |
| **Changer le mot de passe** | L'ancien ne sert plus | Tickets Kerberos déjà émis valides quelques heures | — |

Pour un compte volé, l'ordre des gestes a son importance :

1. bloquer la connexion ;
2. révoquer les sessions ;
3. retirer ce que l'attaquant a ajouté : MFA, règles, applications ;
4. changer le mot de passe ;
5. rouvrir, puis surveiller une semaine.

Changer le mot de passe **en premier** laisse l'attaquant connecté, et prévenu.

**Ce qui n'est pas du ressort de l'analyste.** Certaines actions touchent toute l'organisation et se décident avec le responsable de la réponse : changer deux fois le mot de passe du compte `krbtgt` pour invalider d'éventuels *Golden Tickets*, isoler un contrôleur de domaine, couper un site entier. Voir [Réponse à incident](../../reponse-a-incident/index.md).

**Avant chaque geste, trois questions.** Elles prennent dix secondes, et évitent la plupart des regrets :

1. **Qui sera coupé ?** Une personne, un service, un site ?
2. **Que vais-je perdre ?** Mémoire vive, session de l'attaquant, traces ?
3. **Comment revenir en arrière ?** Et qui sait le faire à 3 h du matin ?

**Tracer chaque geste** : heure, auteur, machine, effet vérifié. Sans cela, l'équipe suivante confondra l'action du SOC avec celle de l'attaquant.

---
