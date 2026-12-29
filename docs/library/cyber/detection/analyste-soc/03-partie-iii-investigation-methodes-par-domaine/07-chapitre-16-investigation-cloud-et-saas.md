---
title: Chapitre 16 — Investigation cloud et SaaS
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

Ce chapitre développe l'investigation dans les environnements Microsoft 365, Entra ID et AWS, avec des requêtes concrètes. Le réflexe y est différent. Il n'y a pas de disque à copier ni de machine à isoler : on ne dispose que des journaux du fournisseur, avec leurs délais et leur durée de conservation. La première action consiste donc souvent à les **exporter**, avant qu'ils n'expirent.

## 16.1 Compte Microsoft 365 détourné

Le scénario le plus courant se déroule presque toujours de la même façon. Un salarié reçoit un e-mail et saisit son mot de passe sur un faux portail, qui vole sa session au passage (*AitM*). L'attaquant la rejoue, crée une règle de messagerie pour cacher les réponses, lit les documents partagés, puis demande un virement ou envoie le même piège aux collègues. L'enquête remonte cette histoire étape par étape, ici dans Sentinel.

**Étape 1 — D'où le compte se connecte-t-il ?**

```text
union isfuzzy=true SigninLogs, AADNonInteractiveUserSignInLogs
| where TimeGenerated > ago(14d)
| where UserPrincipalName =~ "compta@client.example"
| summarize Premiere=min(TimeGenerated), Derniere=max(TimeGenerated), Nb=count()
    by IPAddress, AppDisplayName, UserAgent
| order by Premiere asc
```


On cherche l'adresse **nouvelle**, celle qui n'apparaissait pas les semaines précédentes, et l'on note l'heure de sa première apparition : elle marque le début de l'incident. La requête interroge volontairement deux tables, car un jeton rejoué apparaît surtout dans les connexions **non interactives**.

**Étape 2 — Qu'a fait cette adresse ?**

```text
OfficeActivity
| where TimeGenerated > ago(14d)
| where ClientIP has "203.0.113.50"
| summarize Nb=count(), Premiere=min(TimeGenerated) by Operation, OfficeWorkload
| order by Premiere asc
```


La liste des opérations raconte à elle seule ce que l'attaquant était venu faire. Des lectures de messages, puis des téléchargements : il cherchait de l'information. Des lectures dans la boîte de la comptabilité, puis une règle : il prépare une fraude au virement.

**Étape 3 — Une règle de messagerie a-t-elle été créée ?**

```text
OfficeActivity
| where Operation in ("New-InboxRule", "Set-InboxRule", "Set-Mailbox")
| where UserId =~ "compta@client.example"
| project TimeGenerated, UserId, ClientIP, Operation, Parameters
```


Une règle qui déplace vers un dossier oublié tout message contenant « facture » ou « RIB » ne laisse guère de doute sur les intentions.

**Étape 4 — Une application ou un moyen MFA a-t-il été ajouté ?**

```text
AuditLogs
| where TimeGenerated > ago(14d)
| where OperationName has_any ("Consent to application", "User registered security info",
    "Add app role assignment", "Register device")
| project TimeGenerated, OperationName, InitiatedBy, TargetResources
```


C'est ici que l'on évite la rechute. Une application autorisée ou un second téléphone enregistré par l'attaquant survivent au changement de mot de passe.

**Étape 5 — D'autres comptes ont-ils la même adresse ?**

```text
SigninLogs
| where TimeGenerated > ago(14d) and IPAddress == "203.0.113.50"
| summarize Nb=count() by UserPrincipalName, ResultType
```


C'est l'étape la plus oubliée, et celle qui révèle les autres victimes. Le salarié qui a signalé l'incident est rarement le seul à avoir cliqué ; il est seulement le seul à l'avoir dit.

## 16.2 Clé AWS volée

Une clé d'accès AWS se retrouve publiée par erreur dans un dépôt de code, ou volée sur le poste d'un développeur. Des robots cherchent ces clés en permanence, et la première utilisation peut suivre la fuite de quelques minutes. Les questions s'enchaînent dans cet ordre :

1. **À qui appartient la clé ?** Chercher `userIdentity.accessKeyId` dans CloudTrail.
2. **Depuis quelles adresses** a-t-elle servi, et depuis quand ?
3. **Quels appels ?** Un `GetCallerIdentity`, puis une série d'`AccessDenied` : quelqu'un découvre ses droits.
4. **Qu'a-t-elle créé ?** Utilisateurs, clés, rôles, machines, dans **toutes les régions**.
5. **Désactiver** la clé, sans la supprimer : elle sert de repère à l'enquête.

Le quatrième point mérite une insistance particulière. La console AWS n'affiche qu'une région à la fois, et un attaquant qui lance des machines pour miner de la cryptomonnaie choisit volontiers une région que personne ne regarde. La requête suivante, écrite pour CloudWatch Logs Insights, liste tout ce que la clé a fait, région comprise :

```text
fields eventTime, eventName, sourceIPAddress, awsRegion, errorCode
| filter userIdentity.accessKeyId = "AKIAEXEMPLE"
| sort eventTime asc
| limit 1000
```


## 16.3 Relier le cloud et le réseau interne

Le plus difficile, dans une organisation mixte, est de suivre l'attaquant quand il passe d'un monde à l'autre. Les journaux ne se parlent pas, les noms diffèrent, et deux équipes différentes s'en occupent souvent.

Le fil le plus solide est le **compte** : le même existe en général des deux côtés, et l'on cherche son nom dans les deux mondes. L'adresse, elle, trompe facilement. Celle que voit le cloud est l'adresse de **sortie** du site, commune à tous les salariés, et non celle du poste ; il faut le proxy ou le pare-feu pour retrouver la machine.

Le passage se fait dans les deux sens. Un poste compromis donne accès aux sessions cloud ouvertes dans son navigateur. À l'inverse, un compte cloud compromis peut ouvrir le VPN, et donc le réseau interne. Chaque fois qu'une enquête trouve une victime d'un côté, elle doit poser la question de l'autre.

## 16.4 Lire les codes d'échec Entra ID

Quand une connexion à Entra ID échoue, le numéro inscrit dans `ResultType` dit **où** elle s'est arrêtée[^s16-err]. C'est une information précieuse, parce que tous les échecs ne se valent pas :

| Code | Sens | Lecture au SOC |
|---|---|---|
| `0` | Réussie | Regarder l'appareil et l'adresse |
| `50126` | Identifiant ou mot de passe faux | En rafale sur plusieurs comptes : pulvérisation |
| `50053` | Trop d'essais, ou adresse bloquée | Attaque en cours |
| `50057` | Compte désactivé | Ancien compte visé |
| `50074`, `50076` | MFA demandée | **Le mot de passe est juste** |
| `500121` | MFA refusée ou expirée | **Mot de passe connu de l'attaquant** |
| `53003` | Bloquée par l'accès conditionnel | Mot de passe souvent juste, la règle a protégé |

Les dernières lignes sont les plus importantes. La connexion a échoué, et l'on serait tenté de clore l'alerte puisque la protection a fonctionné. Mais pour arriver jusqu'à la demande de MFA, il fallait connaître le bon mot de passe : il est donc **probablement volé**, et il faut le changer. Sinon, l'attaquant réessaiera demain, sur un service où la MFA n'est pas demandée.

[^s16-err]: Microsoft, [Microsoft Entra authentication and authorization error codes](https://learn.microsoft.com/en-us/entra/identity-platform/reference-error-codes).

---
