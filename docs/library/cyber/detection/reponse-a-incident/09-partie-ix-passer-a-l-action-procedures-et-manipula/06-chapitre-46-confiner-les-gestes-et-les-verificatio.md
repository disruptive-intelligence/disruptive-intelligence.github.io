---
title: 'Chapitre 46 — Confiner : les gestes et les vérifications'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 46.1 Isoler une machine

Isoler une machine consiste à la couper du reste sans l'éteindre, pour garder sa mémoire et la possibilité de l'examiner. Il existe plusieurs façons de le faire, et chacune a sa manière propre d'échouer en silence. La dernière colonne compte donc autant que les autres :

| Moyen | Comment | Vérifier |
|---|---|---|
| **EDR** | Fonction d'isolation : seul le lien avec la console reste | L'état affiché est « isolé », pas « en attente » |
| **Commutateur** | Désactiver le port ou passer en VLAN de quarantaine | La machine ne répond plus |
| **Hyperviseur** | Débrancher la carte réseau virtuelle, ou mettre en pause | La machine n'a plus de lien |
| **À la main** | Débrancher le câble **et** couper le Wi-Fi | Une station d'accueil a parfois son propre réseau |

Le pare-feu local de Windows est un dernier recours : un attaquant administrateur peut le modifier.

## 46.2 Couper Internet proprement

Couper Internet pour toute l'organisation est une décision lourde, mais le geste technique est simple. Ce qui l'est moins, c'est de n'oublier aucune sortie. L'attaquant se contente d'une seule :

1. Prévenir la cellule de crise : e-mail, téléphonie IP et services en ligne peuvent tomber.
2. Garder une connexion mobile **séparée** pour l'équipe.
3. Bloquer **entrant et sortant**, sans oublier : accès VPN, liens de secours 4G ou 5G, réseau invité, lignes des prestataires, IPv6.
4. Laisser seulement les flux nécessaires à la réponse, comme la console EDR, en liste explicite.
5. Vérifier depuis un poste interne et depuis l'extérieur.
6. Noter l'heure et la liste des exceptions.

On vérifie dans les **deux sens**, parce qu'une règle peut bloquer les connexions entrantes tout en laissant un canal de commande sortir tranquillement. La liste des exceptions servira aussi à la réouverture : ce seront les premiers flux à contrôler.

## 46.3 Bloquer un compte Active Directory

Désactiver un compte prend une seconde. Ces quelques lignes ajoutent ce que l'on regrette de ne pas avoir fait : garder l'état du compte avant modification, puis vérifier le résultat.

```powershell
Import-Module ActiveDirectory
$c = 'svc_deploy'

# Garder l'état d'avant
Get-ADUser $c -Properties * | Export-Clixml ".\avant_$c.xml"

Disable-ADAccount -Identity $c
Set-ADAccountPassword -Identity $c -Reset -NewPassword (Read-Host -AsSecureString 'Nouveau mot de passe')

# Vérifier
Get-ADUser $c -Properties Enabled, PasswordLastSet, MemberOf
```


Il faut surtout savoir ce que cette commande **ne fait pas**, car c'est là que naît la fausse assurance :

- les sessions ouvertes et les tickets déjà émis restent valables, jusqu'à dix heures par défaut. Fermer les sessions ou redémarrer les machines concernées, **après** collecte ;
- un certificat délivré à ce compte fonctionne encore : le révoquer ;
- si krbtgt est compromis, l'attaquant se passe du compte ;
- un compte de service désactivé arrête son application : demander avant à qui il sert.

Le dernier point mérite un appel avant d'agir. Un compte de service désactivé à minuit peut arrêter la paie ou la téléphonie, et la correction faite dans la panique consiste généralement à le réactiver.

## 46.4 Bloquer un compte Entra ID

Dans le cloud, le mot de passe n'est qu'une partie du problème : une session déjà ouverte continue de vivre avec son jeton. Il faut donc désactiver le compte **et** révoquer les sessions :

```powershell
Connect-MgGraph -Scopes 'User.ReadWrite.All','User.RevokeSessions.All'
$u = 'compte@exemple.fr'

Update-MgUser -UserId $u -AccountEnabled:$false
Revoke-MgUserSignInSession -UserId $u
```


Deux limites sont à connaître avant d'annoncer que le compte est bloqué :

- Un jeton d'accès déjà délivré vit jusqu'à son expiration, une heure environ[^c46-rev].
- Si le compte est synchronisé, le désactiver **aussi** dans Active Directory. Sinon la synchronisation le réactive.

## 46.5 Couper un prestataire

Quand la porte d'entrée est un prestataire, on pense à son compte VPN et on oublie le reste. Or une relation de maintenance de dix ans a accumulé des accès que personne n'a listés :

- [ ] compte VPN et comptes nominatifs désactivés ;
- [ ] outil de télémaintenance désinstallé ou bloqué ;
- [ ] tunnel entre sites coupé ;
- [ ] clés d'API et comptes de service changés ;
- [ ] contact téléphonique avec sa direction, pas avec le compte compromis ;
- [ ] conditions de réouverture écrites.

L'appel téléphonique se fait à un numéro déjà connu, vers une personne de sa direction. Écrire au compte de messagerie du technicien reviendrait peut-être à prévenir l'attaquant. Le ton compte également : le prestataire est lui aussi une victime, et il détient souvent les journaux qui expliquent le début de l'histoire.

## 46.6 Vérifier que le confinement tient

Un confinement n'est pas un état, c'est une hypothèse : on suppose avoir coupé tout ce que l'attaquant utilisait. Elle se teste une heure après, puis à chaque point de situation.

- [ ] nouvelles connexions vers les destinations connues ?
- [ ] nouvelles machines qui montrent les mêmes signes ?
- [ ] comptes bloqués réutilisés ? (4625, 4768 en échec)
- [ ] agents EDR devenus muets ?
- [ ] nouvelles créations de comptes, tâches, services ?

Un « oui » signifie que le périmètre était trop petit. Il faut l'élargir, pas attendre.

[^c46-rev]: Microsoft, [Revoke user access in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)

---
