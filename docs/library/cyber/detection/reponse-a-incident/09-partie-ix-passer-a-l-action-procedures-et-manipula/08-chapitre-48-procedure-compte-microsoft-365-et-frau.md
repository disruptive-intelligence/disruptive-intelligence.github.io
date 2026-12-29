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

Le vol d'un compte de messagerie est l'incident le plus fréquent, et l'un des plus sous-estimés. Il n'y a ni écran rouge ni fichier chiffré. Quelqu'un lit simplement les courriers, comprend qui paie qui, et attend la bonne facture.

## 48.1 Si de l'argent est parti, commencer par la banque

La première question à poser n'est donc pas technique : un virement est-il déjà parti ? Si oui, tout le reste attend.

1. Appeler **le numéro connu** de la banque, demander le rappel des fonds et le blocage.
2. Prévenir la banque destinataire par son intermédiaire.
3. Déposer plainte sans attendre.

On appelle un numéro que l'on connaissait déjà, trouvé sur un contrat ou une carte, jamais celui qui figure dans l'e-mail suspect.

Les premières heures décident souvent de la récupération. L'enquête technique vient en parallèle.

## 48.2 Reprendre le compte

Changer le mot de passe est le réflexe de tout le monde, et il ne suffit presque jamais. L'attaquant dispose peut-être d'une session ouverte, d'une application autorisée, d'une règle de transfert ou de sa propre méthode de double authentification. On ferme donc tous ces accès, et l'ordre a son importance[^c48-ms] :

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

Avant de retirer quoi que ce soit, il faut savoir ce qui a été ajouté. Ces commandes ne modifient rien, elles listent :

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

Le compte est repris. Reste à savoir ce que l'attaquant en a fait, et depuis quand. La date d'entrée est souvent antérieure de plusieurs semaines à la fraude, car il a pris le temps de lire.

| Question | Journal |
|---|---|
| Première connexion anormale ? | Connexions Entra ID : adresse, appareil, application, MFA |
| Quels messages envoyés ? | Suivi des messages, éléments envoyés **et supprimés** |
| Quels messages lus ? | Audit, opération `MailItemsAccessed` |
| Quels fichiers ouverts ? | Audit SharePoint et OneDrive |
| Autres victimes ? | Même adresse source, même page, mêmes destinataires |

`MailItemsAccessed` est l'opération la plus utile et la plus mal comprise. Elle indique quels messages ont été consultés ou synchronisés. Quand un logiciel de messagerie synchronise un dossier entier, il faut considérer que **tout** le dossier a été copié, même si personne n'a ouvert les messages un par un.

Chercher dans la boîte les **secrets** envoyés un jour par e-mail : mots de passe, pièces d'identité, RIB. Ils sont à considérer comme volés.

## 48.4 Prévenir

Le compte volé a servi à tromper d'autres personnes, et elles ne le savent pas encore. Les prévenir vite limite les dégâts, chez elles comme chez soi :

- les destinataires des faux messages, par un autre moyen que l'e-mail ;
- les partenaires dont une facture a circulé : confirmer le bon RIB **par téléphone** ;
- le DPO : une boîte aux lettres contient presque toujours des données personnelles.

Le message est court et sans gêne excessive : ce qui est arrivé, entre quelles dates, ce qu'il faut ignorer, et le numéro à appeler en cas de doute. Un partenaire pardonne facilement un compte piraté. Il pardonne moins de l'avoir appris par sa banque.

## 48.5 Si l'attaquant était administrateur

Si le compte volé avait un rôle d'administration, l'enquête change d'échelle. Le problème n'est plus un compte, c'est le **tenant**, c'est-à-dire tout l'environnement Microsoft 365 de l'organisation. L'attaquant a pu y créer des accès qui ne dépendent plus du compte de départ. Il faut vérifier en plus :

- [ ] rôles attribués récemment, comptes d'administration inconnus ;
- [ ] applications : nouveaux secrets, certificats ou propriétaires ;
- [ ] accès conditionnel : règles désactivées, exclusions ajoutées ;
- [ ] domaines fédérés ajoutés ou modifiés ;
- [ ] accès des partenaires et comptes invités ;
- [ ] audit désactivé ;
- [ ] comptes de secours intacts.

Les applications sont la porte dérobée la plus discrète. Un secret ajouté à une application existante donne un accès complet, sans utilisateur, sans mot de passe à changer et sans double authentification.

La fiche du CERT-FR sur le tenant Azure détaille l'ordre des actions[^c48-rfx].

[^c48-ms]: Microsoft, [Respond to a compromised cloud email account](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
[^c48-rfx]: CERT-FR, [Compromission d'un tenant Azure — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-004/), août 2025.

---
