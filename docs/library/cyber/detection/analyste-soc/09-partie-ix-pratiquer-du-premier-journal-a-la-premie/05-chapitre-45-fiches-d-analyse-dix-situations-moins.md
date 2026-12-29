---
title: 'Chapitre 45 — Fiches d''analyse : dix situations moins courantes'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Les situations les plus fréquentes ont leur procédure détaillée dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md) : poste infecté, hameçonnage, compte détourné, rafale d'échecs, mouvement latéral. Voici dix autres cas, plus rares, que l'on rencontre pourtant tôt ou tard. Chaque fiche explique pourquoi l'attaquant fait cela, comment on le reconnaît, ce qui permet de trancher, et ce que l'on fait ensuite.*

## 45.1 Tunnel DNS

Le DNS sort presque toujours du réseau : sans lui, rien ne fonctionne. Un attaquant peut donc y cacher des données ou des ordres, en les découpant dans les noms qu'il demande. La requête `a8f3c1….exemple.net` ne cherche pas vraiment une adresse, elle transporte un morceau de fichier.

On le reconnaît à des sous-domaines longs et tous différents, sous un seul domaine parent, avec beaucoup de requêtes de type `TXT` ou `NULL`, à toute heure du jour et de la nuit.

Des logiciels parfaitement légitimes produisent la même forme, et trois vérifications permettent de trancher :

1. **Quel programme** fait la demande ? L'événement Sysmon 22 le dit.
2. **Combien de postes** sont concernés ? Un seul inquiète, tous rassurent.
3. **À qui est le domaine ?** Des antivirus, des réseaux de diffusion et des outils de supervision utilisent aussi de très longs noms.

Un domaine inconnu, contacté par un seul poste, depuis un programme inattendu : c'est une exfiltration jusqu'à preuve du contraire. On isole le poste, on bloque le domaine **parent** (bloquer un sous-domaine ne sert à rien, le suivant sera différent), et l'on estime le volume sorti en additionnant la longueur des requêtes.

## 45.2 Synchronisation de l'annuaire par un intrus (DCSync)

Les contrôleurs de domaine se recopient en permanence les uns les autres, mots de passe chiffrés compris. Dans une attaque DCSync, l'attaquant se fait passer pour l'un d'eux et demande poliment sa copie. Il n'a besoin d'aucune faille, seulement d'un compte qui possède ce droit.

La trace est un événement **4662** sur un contrôleur, avec le droit de réplication `1131f6ad-9c07-11d1-f79f-00c04fc2dcd2`[^s45-dc]. Tout se joue sur le **compte demandeur**. Un contrôleur (`DC01$`) ou le compte de synchronisation avec Entra ID : c'est normal. **Tout autre compte : non.**

```text
index=windows EventCode=4662 Properties="*1131f6ad-9c07-11d1-f79f-00c04fc2dcd2*" SubjectUserName!="*$"
| table _time host SubjectUserName SubjectDomainName Properties
```


Ce filtre cache les comptes de machine : vérifier à part que chaque compte en `$` est bien un contrôleur. Un attaquant qui a créé ou volé un compte de machine passerait sinon au travers. Le réseau apporte une seconde preuve : du trafic de réplication qui part d'une machine qui n'est pas un contrôleur n'a aucune raison d'exister.

Il n'y a pas de demi-mesure ici. L'escalade est immédiate, et le domaine entier est à considérer comme compromis, puisque l'attaquant détient potentiellement les secrets de tous les comptes.

## 45.3 Stratégie de groupe modifiée

Une stratégie de groupe s'applique d'un coup à des centaines de machines. C'est ce qui la rend si pratique pour les administrateurs, et si intéressante pour un attaquant : une seule modification suffit à distribuer un rançongiciel ou à désactiver l'antivirus partout.

On la repère par un événement **5136** sur un objet `groupPolicyContainer`, et par l'apparition de fichiers nouveaux dans le partage `SYSVOL`. Reste à savoir si c'est légitime. Qui a fait la modification, depuis quelle machine, et quelle demande de changement lui correspond ? Que contient la stratégie : un script, une tâche planifiée, une désactivation de l'antivirus ?

Si personne ne la revendique, le temps presse, car les machines vont l'appliquer d'elles-mêmes, en général dans les deux heures qui suivent. On demande à l'équipe annuaire de la **délier** tout de suite, ce qui arrête sa diffusion, et d'en garder une copie, qui servira à l'enquête.

## 45.4 Clé AWS utilisée d'ailleurs

Une clé d'accès AWS est un mot de passe qui n'expire pas tout seul, et que l'on retrouve régulièrement dans un dépôt de code. Les signes d'un vol sont une adresse ou un pays inconnus, un appel à `GetCallerIdentity` (« qui suis-je ? »), puis une série de refus : quelqu'un découvre ce que la clé permet.

On cherche à qui elle appartient, où elle a pu fuiter, et surtout ce qu'elle a **créé**, dans toutes les régions. Puis on la désactive, sans la supprimer, pour que l'enquête puisse encore s'y référer :

```bash
aws iam update-access-key --user-name NOM --access-key-id AKIAEXEMPLE --status Inactive
```


Ce geste ne suffit pas toujours. Des sessions temporaires, ouvertes avec cette clé avant sa désactivation, peuvent lui survivre plusieurs heures. Il faut aussi les révoquer sur le rôle concerné[^s45-aws].

## 45.5 Application autorisée par un utilisateur (OAuth)

Une application demande l'autorisation de lire les e-mails, l'utilisateur clique sur « Accepter », et l'attaquant n'a jamais eu besoin de son mot de passe. Pire encore, l'application garde son accès **après** un changement de mot de passe.

Le journal d'audit d'Entra ID enregistre l'opération sous le nom `Consent to application`. Un éditeur non vérifié et des droits étendus, comme `Mail.Read`, `Files.ReadWrite.All` ou `offline_access`, sont les principaux signaux. Ce dernier droit est discret mais essentiel : il permet à l'application de continuer à travailler quand la personne est déconnectée.

On regarde combien de personnes l'ont autorisée, depuis quand, et ce qu'elle a lu. Puis on retire l'autorisation, on désactive l'application et on révoque les sessions. La correction durable consiste à interdire aux utilisateurs d'autoriser librement des applications, et à faire passer ces demandes par une validation.

## 45.6 Équipement VPN ou pare-feu suspect

Un équipement de bordure cumule tous les défauts aux yeux d'un défenseur : il est exposé à Internet, il ne porte pas d'EDR et il écrit peu de journaux. C'est précisément pour cela que les attaquants l'apprécient.

Les signes sont souvent indirects : un redémarrage inexpliqué, un compte local nouveau, une configuration exportée, ou une connexion partie **de** l'équipement **vers** l'intérieur du réseau. Ce dernier point est le plus parlant, car un VPN relaie les connexions des utilisateurs, il n'en ouvre pas de sa propre initiative vers un serveur de fichiers.

On vérifie la version et les avis de sécurité de l'éditeur, puis les journaux **envoyés au SIEM**, parce que ceux qui restent sur l'équipement peuvent avoir été effacés. On cherche enfin toutes les connexions internes parties de son adresse.

L'erreur à ne pas commettre est de redémarrer, ou d'installer le correctif et de considérer l'affaire comme réglée. Le redémarrage efface des preuves. Quant au correctif, il ferme la porte, mais **ne chasse pas** l'intrus. On copie l'état, puis on suit la procédure de l'éditeur. Voir [Réponse à incident](../../reponse-a-incident/index.md).

## 45.7 Conteneur ou serveur qui mine de la cryptomonnaie

Un processeur à 100 % sans raison, une connexion durable vers un groupement de mineurs, un processus nommé `xmrig` ou un nom au hasard dans `/tmp` : la machine travaille pour quelqu'un d'autre.

La tentation est de tuer le processus et de passer à autre chose, puisque le dommage semble limité à la facture d'électricité. C'est une erreur de raisonnement. Le mineur est la **conséquence** ; la question est de savoir comment il est entré. Une interface d'administration ouverte, une application vulnérable ou un mot de passe faible ont servi à un mineur de cryptomonnaie cette fois-ci, et serviront à un groupe de rançongiciel la fois suivante.

On garde une copie de la machine ou du conteneur, on reconstruit depuis une image saine, et l'on corrige la porte d'entrée.

## 45.8 Départ ou comportement interne

Une copie massive quelques jours avant un départ, un accès à des dossiers sans rapport avec le poste occupé, un envoi vers une boîte personnelle : ces signaux existent, et ils sont délicats à traiter.

Ici, ce n'est pas une adresse qui est en jeu, c'est une **personne**, qui a peut-être une excellente explication. L'analyste reste donc strictement **factuel**, sans écrire d'interprétation sur ses intentions, et n'en parle qu'aux personnes prévues par la procédure. Il ne prévient pas l'intéressé, et ne fouille pas au-delà du nécessaire : lire ses messages privés « pour vérifier » serait une faute, quelle que soit la suite.

La décision n'appartient pas au SOC. Elle revient au RSSI, aux ressources humaines et au service juridique, à qui l'on transmet des faits datés.

## 45.9 Source devenue muette

Une source qui se tait peut être en panne. Elle peut aussi avoir été coupée par quelqu'un qui préfère travailler sans témoin.

On commence par mesurer : une seule machine, ou toutes ? Si toutes se taisent en même temps, c'est presque sûrement la collecte. Si c'est une seule, on vérifie qu'elle répond encore, puis si le service de l'agent est arrêté, et **par qui** ; l'événement 7036 et le journal de l'EDR peuvent le dire.

Le contexte fait la différence. Un poste de réunion muet le week-end n'inquiète personne. Une machine sensible qui se tait juste après une alerte doit être traitée comme une alerte haute, tant que la cause est inconnue.

## 45.10 Alerte « activité vers un pays inhabituel »

C'est l'une des alertes les plus fréquentes, et l'une des plus mal interprétées. La localisation d'une adresse est **approximative** : elle repose sur des bases déclaratives, et un VPN, un téléphone en itinérance ou un service cloud suffisent à la fausser.

Le pays ne prouve donc rien, dans un sens comme dans l'autre. Une connexion depuis l'étranger peut être un salarié en vacances. Une connexion depuis la France peut être un attaquant, qui loue une adresse française pour quelques euros, justement pour éviter cette alerte.

On regarde plutôt à qui appartient l'adresse (un opérateur mobile, ou un hébergeur ?), si l'appareil est connu, comment la MFA a été satisfaite, et ce qui a été fait ensuite. Un appareil inconnu **et** une action sensible dans la foulée : l'alerte est à prendre au sérieux, quel que soit le drapeau affiché.

[^s45-dc]: Microsoft, [DS-Replication-Get-Changes-All](https://learn.microsoft.com/en-us/windows/win32/adschema/r-ds-replication-get-changes-all).
[^s45-aws]: AWS, [Revoke IAM role temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html).

---
