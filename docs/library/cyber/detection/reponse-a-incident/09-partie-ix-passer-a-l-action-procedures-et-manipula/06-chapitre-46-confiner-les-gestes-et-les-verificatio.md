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

| Moyen | Comment | Vérifier |
|---|---|---|
| **EDR** | Fonction d'isolation : seul le lien avec la console reste | L'état affiché est « isolé », pas « en attente » |
| **Commutateur** | Désactiver le port ou passer en VLAN de quarantaine | La machine ne répond plus |
| **Hyperviseur** | Débrancher la carte réseau virtuelle, ou mettre en pause | La machine n'a plus de lien |
| **À la main** | Débrancher le câble **et** couper le Wi-Fi | Une station d'accueil a parfois son propre réseau |

Le pare-feu local de Windows est un dernier recours : un attaquant administrateur peut le modifier.

## 46.2 Couper Internet proprement

1. Prévenir la cellule de crise : e-mail, téléphonie IP et services en ligne peuvent tomber.
2. Garder une connexion mobile **séparée** pour l'équipe.
3. Bloquer **entrant et sortant**, sans oublier : accès VPN, liens de secours 4G ou 5G, réseau invité, lignes des prestataires, IPv6.
4. Laisser seulement les flux nécessaires à la réponse, comme la console EDR, en liste explicite.
5. Vérifier depuis un poste interne et depuis l'extérieur.
6. Noter l'heure et la liste des exceptions.

## 46.3 Bloquer un compte Active Directory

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


Ce que cela **ne fait pas** :

- les sessions ouvertes et les tickets déjà émis restent valables, jusqu'à dix heures par défaut. Fermer les sessions ou redémarrer les machines concernées, **après** collecte ;
- un certificat délivré à ce compte fonctionne encore : le révoquer ;
- si krbtgt est compromis, l'attaquant se passe du compte ;
- un compte de service désactivé arrête son application : demander avant à qui il sert.

## 46.4 Bloquer un compte Entra ID

```powershell
Connect-MgGraph -Scopes 'User.ReadWrite.All','User.RevokeSessions.All'
$u = 'compte@exemple.fr'

Update-MgUser -UserId $u -AccountEnabled:$false
Revoke-MgUserSignInSession -UserId $u
```


- Un jeton d'accès déjà délivré vit jusqu'à son expiration, une heure environ[^c46-rev].
- Si le compte est synchronisé, le désactiver **aussi** dans Active Directory. Sinon la synchronisation le réactive.

## 46.5 Couper un prestataire

- [ ] compte VPN et comptes nominatifs désactivés ;
- [ ] outil de télémaintenance désinstallé ou bloqué ;
- [ ] tunnel entre sites coupé ;
- [ ] clés d'API et comptes de service changés ;
- [ ] contact téléphonique avec sa direction, pas avec le compte compromis ;
- [ ] conditions de réouverture écrites.

## 46.6 Vérifier que le confinement tient

Une heure après, puis à chaque point :

- [ ] nouvelles connexions vers les destinations connues ?
- [ ] nouvelles machines qui montrent les mêmes signes ?
- [ ] comptes bloqués réutilisés ? (4625, 4768 en échec)
- [ ] agents EDR devenus muets ?
- [ ] nouvelles créations de comptes, tâches, services ?

Un « oui » signifie que le périmètre était trop petit. Il faut l'élargir, pas attendre.

[^c46-rev]: Microsoft, [Revoke user access in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)

---
