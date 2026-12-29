---
title: 'Chapitre 48 — Procédure : compte Microsoft 365 et fraude au virement'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 48.1 Si de l'argent est parti, commencer par la banque

1. Appeler **le numéro connu** de la banque, demander le rappel des fonds et le blocage.
2. Prévenir la banque destinataire par son intermédiaire.
3. Déposer plainte sans attendre.

Les premières heures décident souvent de la récupération. L'enquête technique vient en parallèle.

## 48.2 Reprendre le compte

L'ordre a son importance[^c48-ms] :

| N° | Geste | Pourquoi |
|---|---|---|
| 1 | Désactiver le compte | Arrête les nouvelles connexions |
| 2 | Changer le mot de passe, transmis par téléphone | L'attaquant lit peut-être encore la boîte |
| 3 | Révoquer les sessions | Le mot de passe seul ne les coupe pas |
| 4 | Retirer les méthodes MFA et les appareils inconnus | Sinon il revient avec sa propre MFA |
| 5 | Retirer les applications autorisées | Elles gardent l'accès sans mot de passe |
| 6 | Supprimer règles, transferts et délégations | Elles continuent de travailler pour lui |
| 7 | Retirer les rôles ajoutés | |
| 8 | Contrôler le poste | Un infostealer revolerait la session |

```powershell
$u = 'compte@exemple.fr'

# Règles, y compris masquées, et transferts
Get-InboxRule -Mailbox $u -IncludeHidden |
  Select-Object Name, Enabled, From, SubjectContainsWords, ForwardTo, RedirectTo, MoveToFolder, DeleteMessage
Get-Mailbox $u | Select-Object ForwardingAddress, ForwardingSmtpAddress, DeliverToMailboxAndForward

# Délégations
Get-MailboxPermission $u | Where-Object { $_.User -notlike 'NT AUTHORITY*' }
Get-RecipientPermission $u

# Règles de transport de toute l'organisation
Get-TransportRule | Select-Object Name, State, WhenChanged, RedirectMessageTo, BlindCopyTo

# Méthodes MFA et applications autorisées (Microsoft Graph)
Get-MgUserAuthenticationMethod -UserId $u
Get-MgUserOauth2PermissionGrant -UserId $u
```


**Exporter avant de supprimer** : le contenu d'une règle montre ce que l'attaquant cherchait (« facture », « virement », le nom de la banque).

## 48.3 Mesurer

| Question | Journal |
|---|---|
| Première connexion anormale ? | Connexions Entra ID : adresse, appareil, application, MFA |
| Quels messages envoyés ? | Suivi des messages, éléments envoyés **et supprimés** |
| Quels messages lus ? | Audit, opération `MailItemsAccessed` |
| Quels fichiers ouverts ? | Audit SharePoint et OneDrive |
| Autres victimes ? | Même adresse source, même page, mêmes destinataires |

Chercher dans la boîte les **secrets** envoyés un jour par e-mail : mots de passe, pièces d'identité, RIB. Ils sont à considérer comme volés.

## 48.4 Prévenir

- les destinataires des faux messages, par un autre moyen que l'e-mail ;
- les partenaires dont une facture a circulé : confirmer le bon RIB **par téléphone** ;
- le DPO : une boîte aux lettres contient presque toujours des données personnelles.

## 48.5 Si l'attaquant était administrateur

Le problème n'est plus un compte, c'est le **tenant**. Vérifier en plus :

- [ ] rôles attribués récemment, comptes d'administration inconnus ;
- [ ] applications : nouveaux secrets, certificats ou propriétaires ;
- [ ] accès conditionnel : règles désactivées, exclusions ajoutées ;
- [ ] domaines fédérés ajoutés ou modifiés ;
- [ ] accès des partenaires et comptes invités ;
- [ ] audit désactivé ;
- [ ] comptes de secours intacts.

La fiche du CERT-FR sur le tenant Azure détaille l'ordre des actions[^c48-rfx].

[^c48-ms]: Microsoft, [Respond to a compromised cloud email account](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
[^c48-rfx]: CERT-FR, [Compromission d'un tenant Azure — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-004/), août 2025.

---
