---
title: Chapitre 31 — Les agents d'IA ont-ils une identité ?
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VII — Les identités qui ne sont personne
  - index.md
---

Un assistant qui rédige un texte n'a pas besoin de droits. Un **agent** qui lit la messagerie, ouvre un ticket, commande une pièce et modifie un dossier en a besoin de beaucoup. En 2026, la question est passée de la prospective au quotidien. Dans l'enquête du SANS, 73 % des organisations emploient des agents ou des automatisations qui nécessitent des identifiants, mais aucune mesure de gouvernance n'est appliquée par plus de 40 % d'entre elles.[^sans-itdr-3]

## 31.1 Trois façons de lui donner des droits

La pire consiste à lui confier **le compte d'un humain**. L'agent hérite de tout ce que cette personne peut faire, et les journaux attribuent ses actes à quelqu'un qui dormait.

La deuxième lui donne **sa propre identité**, avec ses droits. On sait que c'est lui. Le risque est qu'il devienne plus puissant que celui qui l'interroge : une stagiaire demande un résumé et obtient des données qu'elle n'aurait pas pu lire elle-même. On parle de *délégué confus*, un intermédiaire de bonne foi qui met ses pouvoirs au service de quelqu'un qui ne les a pas.

La troisième est la **délégation explicite**. L'agent agit *pour le compte de* quelqu'un, avec un jeton qui mentionne les deux identités et ne contient que l'intersection de leurs droits, pour une durée courte. OAuth prévoit cet échange de jetons depuis 2020.[^rfc8693] C'est la direction dans laquelle vont les travaux en cours à l'IETF et au NIST, encore à l'état de brouillons fin 2026.[^aims] [^nist-agents]

## 31.2 Pourquoi l'autorisation ne suffit pas

Un agent possède une particularité qu'aucun programme classique ne partage : **on peut le convaincre**. Un courriel qu'il lit peut contenir des instructions, et il risque de les suivre. L'identité est exacte, le jeton valide, l'action autorisée, et le résultat contraire à ce que voulait l'utilisateur. Le chapitre consacré à l'injection dans [IA et sécurité](../../../ia/ia-et-securite/index.md) explique ce mécanisme.

La conséquence, pour l'IAM, est qu'on doit raisonner en **dégâts maximaux** plutôt qu'en intention. On ne donne à un agent que des droits dont on accepterait le détournement. On sépare les agents qui lisent des contenus extérieurs de ceux qui peuvent agir. On demande une confirmation humaine, sur un canal que l'agent ne contrôle pas, pour ce qui est irréversible.

## 31.3 Une fiche d'état civil

Les grandes plateformes proposent désormais une identité dédiée. Dans celle de Microsoft, un agent se rattache à un modèle, possède un **parrain** humain, et cette responsabilité est transférée au supérieur du parrain quand celui-ci quitte l'entreprise.[^entra-agent] L'idée est bonne quelle que soit la technologie, et tient en une fiche.

|Question|Exemple de réponse|
|--------|------------------|
|Qui en répond ?|La responsable du service clients, avec un suppléant|
|À quoi sert-il ?|Préparer les réponses aux réclamations de livraison|
|Que lit-il ?|Les commandes et les réclamations, pas les données de paiement|
|Que peut-il faire ?|Rédiger un brouillon, proposer un remboursement|
|Qu'est-ce qui exige un humain ?|L'envoi, et tout remboursement|
|Agit-il en son nom ou pour quelqu'un ?|Pour le conseiller connecté|
|Jusqu'à quand ?|Revue dans six mois, arrêt sinon|
|Comment l'arrête-t-on ?|Désactivation de son identité, testée le 3 du mois|

## 31.4 Les connecteurs

Les agents atteignent les outils par des connecteurs, souvent au moyen du protocole **MCP**. Sa spécification s'appuie sur OAuth 2.1 et oblige le jeton à désigner le serveur auquel il est destiné, ce qui évite qu'un connecteur réutilise ailleurs ce qu'on lui a confié.[^mcp-auth] Beaucoup de connecteurs installés sur des postes de développeurs se contentent pourtant d'une clé permanente inscrite dans un fichier. Ils relèvent des règles du chapitre 28 : inventaire, coffre, durée de vie.

> **Fil rouge, épisode 6**
> Le service commercial a mis en place, sans prévenir, un agent qui répond aux demandes de devis. Il utilise le compte d'un directeur des ventes, dont il partage la messagerie, les contrats et l'accès aux salaires de l'équipe. Inès ne l'interdit pas. Elle lui crée une identité, limite sa lecture au catalogue et aux demandes, garde l'envoi pour un humain, et inscrit la responsable commerciale comme répondante. Le service garde son outil, et le directeur récupère son compte.

[^sans-itdr-3]: SANS Institute, [*2026 State of Identity Threat Detection and Response*](https://www.sans.org/research/identity-threat-detection-response-report), mars 2026. Enquête déclarative, répondants surtout américains.
[^rfc8693]: IETF, RFC 8693, [*OAuth 2.0 Token Exchange*](https://www.rfc-editor.org/rfc/rfc8693.html), janvier 2020.
[^aims]: [IETF](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-aims-01), groupe WIMSE, document de travail sur l'identité des agents, novembre 2026.
[^nist-agents]: NIST, [*AI Agent Standards Initiative*](https://www.nist.gov/caisi/ai-agent-standards-initiative).
[^entra-agent]: [Microsoft Learn](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview), gouvernance des identités d'agents dans Entra.
[^mcp-auth]: [Model Context Protocol](https://modelcontextprotocol.io/specification/latest/basic/authorization), spécification de l'autorisation.

---
