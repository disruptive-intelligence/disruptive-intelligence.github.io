---
title: 'Chapitre 53 — Exercice guidé n° 3 : la boîte de la comptabilité'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Durée : 20 minutes. Matériel : PowerShell. Les données sont fictives.*

## 53.1 Les données

**Contexte.** Un fournisseur appelle : il a reçu un message étrange de L. Faure, avec un nouveau RIB. Enregistrer dans `cloud.csv` (heures UTC, comme dans la plupart des consoles cloud) :

```text
Heure,Source,Compte,Action,Adresse,Appareil,Detail
2026-11-17 07:48:02,Connexion,l.faure,Connexion reussie,198.51.100.10,PC-FIN-07 enregistre,MFA par application
2026-11-17 08:31:44,Messagerie,l.faure,Message recu,-,-,Objet : document partage a signer
2026-11-17 08:33:20,Connexion,l.faure,Connexion reussie,203.0.113.140,Inconnu,MFA par application
2026-11-17 08:35:07,Audit,l.faure,Moyen MFA ajoute,203.0.113.140,Inconnu,Nouvelle application d'authentification
2026-11-17 08:41:15,Audit,l.faure,New-InboxRule,203.0.113.140,Inconnu,Nom : . ; mot facture ; deplacer vers Flux RSS
2026-11-17 08:47:52,Audit,l.faure,MailItemsAccessed,203.0.113.140,Inconnu,212 messages
2026-11-17 09:02:10,Connexion,l.faure,Connexion reussie,198.51.100.10,PC-FIN-07 enregistre,Jeton existant
2026-11-17 09:15:33,Connexion,m.blanc,Connexion reussie,203.0.113.140,Inconnu,MFA par application
2026-11-17 09:20:18,Audit,l.faure,FileDownloaded,203.0.113.140,Inconnu,38 fichiers du site Finance
2026-11-17 10:05:41,Messagerie,l.faure,Send,203.0.113.140,Inconnu,Objet : nouveau RIB
```


## 53.2 Les questions

1. Combien d'adresses le compte `l.faure` utilise-t-il ?
2. La MFA est réussie à 08:33:20. Est-ce rassurant ?
3. Qu'a fait l'attaquant, dans l'ordre ?
4. Une autre personne est-elle touchée ?
5. Changer le mot de passe suffit-il ?

Une indication : relisez la deuxième question avant d'y répondre trop vite.

## 53.3 Le corrigé

**Question 1 — Combien d'adresses ?** On regroupe les connexions par compte et par adresse :

```powershell
$c = Import-Csv .\cloud.csv
$c | Where-Object Source -eq 'Connexion' | Group-Object Compte, Adresse | Select-Object Count, Name
```


```text
Count Name
----- ----
    2 l.faure, 198.51.100.10
    1 l.faure, 203.0.113.140
    1 m.blanc, 203.0.113.140
```


Le compte `l.faure` en utilise deux. La première correspond à un poste enregistré, avec lequel la personne travaille tous les jours. La seconde vient d'un appareil **inconnu**, et sert à **deux comptes**. Ce dernier détail est déjà une réponse à la question 4.

**Question 2 — La MFA réussie est-elle rassurante ?** Non. Le message piégé arrive à 08:31:44, et la connexion suspecte 96 secondes plus tard. La personne a bien validé sa MFA, de bonne foi, mais sur un **faux portail**, qui a transmis la demande au vrai service et gardé la session. La MFA a fonctionné, au profit de l'attaquant.

**Question 3 — Qu'a-t-il fait, dans l'ordre ?** On suit l'adresse plutôt que le compte :

```powershell
$c | Where-Object Adresse -eq '203.0.113.140' | Format-Table Heure, Compte, Action, Detail
```


| Heure | Action | But |
|---|---|---|
| 08:33 | Connexion | Entrer |
| 08:35 | Moyen MFA ajouté | **Pouvoir revenir** |
| 08:41 | Règle nommée `.` sur le mot « facture » | Cacher les réponses |
| 08:47 | 212 messages lus | Comprendre les paiements en cours |
| 09:20 | 38 fichiers téléchargés | Vol de données |
| 10:05 | Message « nouveau RIB » | Fraude |

Deux minutes après son entrée, il a déjà préparé son retour, en ajoutant son propre moyen MFA. La règle de messagerie s'appelle `.`, un point, pour passer inaperçue dans une liste. Puis il lit, longuement, avant d'écrire. Tout est pensé.

**Question 4.** Oui : `m.blanc`, à 09:15, depuis la même adresse. Personne ne l'avait signalé. C'est la question que l'on oublie le plus. Le collègue concerné ne sait probablement même pas qu'il a été piégé.

**Question 5 — Changer le mot de passe suffit-il ?** Non plus. Il resterait :

- la **session** déjà ouverte, à révoquer ;
- le **moyen MFA** ajouté, à retirer ;
- la **règle** de messagerie, à copier puis supprimer ;
- d'éventuelles **applications** autorisées, à vérifier.

Le nouveau mot de passe ne gênerait donc pas l'attaquant : il est déjà connecté, et peut revenir avec son propre téléphone.

**Et hors technique**, les gestes les plus urgents ne se font pas dans une console. On appelle la banque et le fournisseur tout de suite. On prévient le délégué à la protection des données pour les 38 fichiers. On retrouve enfin tous les destinataires du message de 08:31, parce que `l.faure` et `m.blanc` ne sont peut-être pas les seuls.

La procédure complète est au chapitre 37 de [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

---
