---
title: Chapitre 1 — Pourquoi l'identité est devenue le premier périmètre
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie I — Comprendre l'identité numérique
  - index.md
---

Pendant longtemps, la sécurité d'une entreprise a ressemblé à celle d'un château. Un mur séparait l'intérieur, digne de confiance, de l'extérieur. Celui qui se trouvait dans les locaux, branché sur le réseau, pouvait beaucoup. Le contrôle portait sur l'entrée.

![Portillons d'accès à l'entrée d'un bâtiment](../../../../assets/gestion-des-identites-et-des-acces-iam-portillons.webp)

*Des portillons d'accès. Le modèle ancien concentrait la vérification à l'entrée ; une fois franchis, on circulait librement. Photo : Fabtron, [CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Q-Lane_Turnstiles.jpg).*

Ce modèle a cédé sans bruit. Le courrier électronique est parti dans le cloud, puis les fichiers, puis la gestion commerciale. Les salariés travaillent depuis chez eux, les prestataires depuis leur propre société. Il n'y a plus d'endroit unique où poser le mur. Ce qui relie encore une personne à une ressource, où que soient l'une et l'autre, c'est un compte et la preuve qu'on en est le titulaire. Voilà pourquoi on répète que l'identité est le nouveau périmètre. La formule est usée, mais elle décrit bien une réalité : **le contrôle ne se fait plus à la porte du bâtiment, il se fait à chaque demande d'accès.**

## 1.1 Ce que disent les chiffres, et comment les lire

Les études annuelles ne racontent pas toutes la même histoire, et c'est instructif. Dans son édition 2026, le rapport de Verizon sur les violations de données place pour la première fois l'exploitation de failles en tête des portes d'entrée, avec 31 % des cas, tandis que l'usage d'identifiants volés tombe à 13 %. On pourrait en conclure que le sujet s'éloigne. Ce serait une erreur de lecture : une partie de la baisse vient d'un changement de classement, la manipulation d'un interlocuteur étant désormais comptée à part, et les identifiants volés apparaissent encore **à un moment ou à un autre dans 39 % des violations**.[^dbir26] L'attaquant entre parfois par une faille. Il avance ensuite avec des comptes.

L'enquête du SANS Institute publiée en mars 2026 éclaire l'autre côté. Parmi les organisations interrogées, 85 % ont des outils dédiés à la détection d'attaques sur les identités, et **55 % ont pourtant subi une compromission de ce type dans l'année**. Elles sont 68 % à détecter dans les vingt-quatre heures, mais 55 % seulement à contenir dans le même délai.[^sans-itdr] L'alarme sonne, et personne n'a répété le geste qui suit.

Du côté du marché criminel, la société SpyCloud dit avoir récupéré en un an 8,6 milliards de cookies de session volés, 18,1 millions de clés d'API et les journaux de 13,2 millions d'infections par des voleurs d'informations.[^spycloud26] C'est un éditeur, qui vend une protection contre ce risque, et ses volumes mélangent du récent et de l'ancien. L'ordre de grandeur suffit : on n'achète plus seulement des mots de passe, on achète **des accès déjà ouverts**.

## 1.2 Trois glissements qui changent le métier

Le premier glissement va du mot de passe à la **session**. Tant que l'authentification à deux facteurs était rare, voler un mot de passe suffisait. Elle s'est répandue, alors les attaquants volent ce qui vient après, c'est-à-dire le jeton que le navigateur conserve une fois l'utilisateur connecté. Un contrôle parfait à l'entrée ne protège plus rien si le bracelet donné à l'intérieur peut être arraché.

Le deuxième va de la technique à la **procédure**. Les intrusions les plus spectaculaires des dernières années ont commencé par un coup de téléphone. Une plainte fédérale américaine rendue publique en juillet 2026 décrit ainsi l'attaque d'une enseigne de luxe : deux appels au support, trois comptes réinitialisés en deux à trois heures, dont deux d'administrateurs, puis 77 gigaoctets de données emportés en trois jours.[^fbi-spider] Les faits restent à juger, mais les journaux cités sont précis. Aucune faille, aucun programme malveillant : une procédure de réinitialisation qui faisait confiance à une voix.

Le troisième va des humains aux **machines**. Pour chaque salarié, une entreprise moderne compte des dizaines de comptes techniques : services, scripts, connecteurs, clés d'API, chaînes de déploiement. Dans l'enquête du SANS, trois organisations sur quatre voient cette population augmenter, et 8 % seulement renouvellent la plupart de ces secrets tous les quatre-vingt-dix jours.[^sans-itdr] Les agents d'IA accélèrent encore le mouvement.

## 1.3 L'IAM n'est pas qu'une affaire de sécurité

Il serait réducteur de présenter ce domaine comme un rempart. Bien conduite, la gestion des identités fait gagner du temps à tout le monde. Un nouveau salarié qui dispose de tous ses accès le premier matin, au lieu de les réclamer un par un pendant trois semaines, travaille quinze jours plus tôt. Un seul portail de connexion supprime des centaines d'appels au support pour mot de passe oublié. Une fusion d'entreprises se passe mieux quand on sait qui est qui.

Elle sert aussi la conformité. Un commissaire aux comptes demande toujours qui peut saisir et valider un paiement. Un auditeur demande la preuve qu'un départ a été suivi d'une suppression. Et la protection des données personnelles exige que chacun n'accède qu'à ce dont il a besoin.

Ces trois bénéfices, protéger, faciliter et prouver, tirent parfois dans des directions différentes. Une revue des droits trop lourde ralentit les équipes et finit validée les yeux fermés. Un accès trop simple expose. Le métier consiste à tenir l'équilibre, et ce cours reviendra souvent sur cet arbitrage.

[^dbir26]: Verizon, [*2026 Data Breach Investigations Report*](https://helpnetsecurity.com/2026/05/20/verizon-2026-dbir-findings), résumé par Help Net Security, 20 mai 2026.
[^sans-itdr]: SANS Institute, [*2026 State of Identity Threat Detection and Response*](https://www.sans.org/research/identity-threat-detection-response-report), mars 2026. Enquête déclarative, répondants surtout américains.
[^spycloud26]: SpyCloud, [*Annual Identity Exposure Report 2026*](https://spycloud.com/newsroom/annual-identity-exposure-report-2026). Chiffres déclarés par l'éditeur.
[^fbi-spider]: [Vectra AI](https://www.vectra.ai/blog/the-fbi-wrote-down-the-scattered-spider-playbook-and-it-starts-with-a-phone-call), lecture de la plainte rendue publique dans le district nord de l'Illinois en juillet 2026. Les faits sont allégués et non jugés.

---
