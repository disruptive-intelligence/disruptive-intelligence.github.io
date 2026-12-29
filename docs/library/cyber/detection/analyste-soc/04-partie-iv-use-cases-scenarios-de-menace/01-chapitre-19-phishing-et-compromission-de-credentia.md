---
title: Chapitre 19 — Phishing et compromission de credentials
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IV — Use cases : scénarios de menace'
  - index.md
---

Le phishing reste l'une des portes d'entrée les plus courantes, et l'une des alertes que l'analyste traitera le plus souvent. Le scénario complet va de l'e-mail malveillant à l'exploitation du compte, et chaque étape laisse une trace dans une source différente. Celui qui connaît cette suite sait, à partir de n'importe quel point, ce qu'il faut chercher avant et après.

## 19.1 Le déroulé, et ce que chaque source en voit

Tout commence par un e-mail. La passerelle de messagerie peut le repérer à ses liens suspects, à sa pièce jointe, à un échec de SPF, DKIM ou DMARC, ou à un domaine qui imite celui de l'entreprise. Un message envoyé depuis le vrai compte d'un partenaire compromis passera en revanche tous ces contrôles, et c'est exactement ce qui s'est produit dans le fil rouge.

L'utilisateur clique. Le proxy voit alors l'accès à une adresse catégorisée « phishing », ou plus souvent à un domaine enregistré il y a quelques jours, que personne d'autre dans l'entreprise n'a jamais visité. S'il saisit ses identifiants, le proxy enregistre une requête `POST` vers ce domaine : c'est le signe qu'un formulaire est parti.

L'attaquant se connecte ensuite avec les identifiants volés. Entra ID montre une adresse ou une localisation nouvelle, sans l'appareil habituel. Puis il s'installe et exploite le compte : une règle de messagerie pour détourner ou cacher les réponses, des téléchargements en nombre dans SharePoint ou OneDrive, et enfin des messages internes, envoyés depuis un compte auquel les collègues font confiance.

| Étape | Ce que fait l'attaquant | Où cela se voit |
|---|---|---|
| **1** | Envoie l'e-mail | Passerelle de messagerie : domaine jeune, SPF, DKIM, DMARC, lien réécrit |
| **2** | L'utilisateur clique | Proxy, DNS : premier accès au domaine |
| **3** | Il saisit son mot de passe | Proxy : requête `POST` vers ce domaine |
| **4** | L'attaquant se connecte | Entra ID : adresse, appareil ou navigateur nouveau |
| **5** | Il s'installe | Audit : règle de messagerie, moyen MFA, application autorisée |
| **6** | Il exploite | Lecture d'e-mails, téléchargements, envois internes |

La gravité dépend de **l'étape atteinte**. Un message reçu et non ouvert se règle en quelques minutes ; un compte exploité depuis trois jours demande une véritable enquête. La première question est donc toujours : où cela s'est-il arrêté ?

## 19.2 Quand la MFA ne suffit pas

Beaucoup d'organisations pensent être protégées parce qu'elles ont activé la MFA. Elle arrête en effet la plupart des tentatives simples. Mais un faux portail **relais** (*Adversary-in-the-Middle*, AitM : Evilginx et services équivalents) se place entre la victime et le vrai site. Il transmet la vraie page, la victime saisit son mot de passe, valide sa MFA sur son téléphone, et tout fonctionne normalement. Au passage, l'attaquant a récupéré le **cookie de session**, c'est-à-dire la preuve que la connexion est déjà validée.

La conséquence pour l'analyste est importante : le journal montre une MFA **réussie**, et il ne faut pas s'en contenter. La détection ne porte plus sur l'absence de MFA, mais sur ce qui change **après** : une nouvelle adresse, un autre navigateur, un appareil non enregistré, un comportement différent.

La parade durable est une MFA qui résiste à l'hameçonnage, comme une clé de sécurité ou une *passkey*. Elle vérifie l'adresse du site avant de répondre, et refuse tout simplement de fonctionner sur un faux portail.

## 19.3 Détecter la règle de messagerie

La création d'une règle de messagerie est l'un des signes les plus parlants d'un compte détourné. La règle Sigma suivante la repère :

```yaml
title: Règle de messagerie qui transfère ou cache des e-mails
status: experimental
logsource:
    product: m365
    service: audit
detection:
    selection_operation:
        Operation:
            - 'New-InboxRule'
            - 'Set-InboxRule'
    selection_effet:
        Parameters|contains:
            - 'ForwardTo'
            - 'RedirectTo'
            - 'ForwardAsAttachmentTo'
            - 'DeleteMessage'
            - 'MoveToFolder'
    condition: all of selection_*
falsepositives:
    - Rangement ordinaire de la boîte. Regarder l'adresse, le dossier et le nom de la règle.
level: medium
tags:
    - attack.t1564.008
    - attack.t1114.003
```


Elle demande deux précautions. Le nom des champs dépend du connecteur utilisé, et il faut regarder un événement réel avant de la mettre en service. Ensuite, `MoveToFolder` la rend bavarde, parce que beaucoup de gens rangent leur courrier : on la réserve alors à la chasse, ou on la croise avec une connexion inhabituelle du même compte. Une règle créée depuis l'adresse habituelle un mardi matin n'a pas le même sens que la même règle créée depuis un hébergeur étranger, dix minutes après une nouvelle connexion.

## 19.4 Réflexes

Le traitement suit un ordre logique. On mesure d'abord l'**étendue** : d'autres personnes ont-elles reçu le même message, qui a cliqué, qui a saisi quelque chose ? Le signalement d'une seule personne cache souvent une campagne entière.

On traite ensuite le **compte**, si la compromission est confirmée. Réinitialiser le mot de passe ne suffit pas : il faut aussi révoquer les sessions et les jetons de rafraîchissement, faute de quoi l'attaquant reste connecté, puis retirer les règles, les applications et les moyens MFA qu'il a ajoutés.

Vient le **blocage** du domaine et de l'adresse, sur la messagerie **et** sur le proxy, parce que le prochain message arrivera peut-être par un autre canal. Reste la **personne** : on la prévient, on lui explique ce qui s'est passé, et on la remercie d'avoir signalé. C'est elle qui préviendra la prochaine fois. Celle que l'on a grondée ne dira plus rien.

La procédure détaillée est aux chapitres 31, 32 et 37 de [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

## 19.5 Qui a reçu, qui a cliqué ?

Dans Microsoft Defender, deux tables permettent de répondre : l'une contient les messages, l'autre les clics. On part de l'expéditeur, puis on suit l'identifiant du message de l'une à l'autre :

```text
let suspects = EmailEvents
    | where Timestamp > ago(7d)
    | where SenderFromAddress =~ "contact@domaine-suspect.example"
    | project NetworkMessageId, RecipientEmailAddress, Subject, DeliveryLocation;
suspects
| join kind=leftouter (
    UrlClickEvents
    | where Timestamp > ago(7d)
    | project NetworkMessageId, AccountUpn, HeureClic=Timestamp, ActionType, Url
  ) on NetworkMessageId
| project RecipientEmailAddress, DeliveryLocation, HeureClic, ActionType, Url
```


La jointure est de type `leftouter` pour une bonne raison : on veut garder **tous** les destinataires, y compris ceux qui n'ont pas cliqué. Le résultat se lit ainsi :

| Colonne | Lecture |
|---|---|
| `DeliveryLocation` | `Inbox/Folder` : la personne a pu le voir. `Quarantine` : non |
| `ActionType` | `ClickAllowed` : elle a atteint la page |
| `HeureClic` vide | Pas de clic **vu**. Un clic depuis un téléphone personnel peut échapper |

Reste à savoir si le formulaire a été envoyé. Dans le proxy, on cherche une requête `POST` vers le domaine, dans les minutes qui suivent le clic :

```text
index=proxy dest="*domaine-suspect.example" earliest=-7d
| stats values(http_method) as methodes sum(bytes_out) as envoyes min(_time) as premiere by user src_ip
| convert ctime(premiere)
```


Une méthode `POST` signifie qu'un formulaire est parti. Par prudence, traiter le mot de passe comme volé.

Beaucoup de personnes affirment de bonne foi n'avoir rien saisi, parce qu'elles sont gênées, ou parce que la page a affiché une erreur et qu'elles pensent que rien n'est parti. On ne discute pas : on change le mot de passe, c'est l'affaire de deux minutes.

---
