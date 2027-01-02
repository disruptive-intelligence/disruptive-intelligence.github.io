---
title: 'Chapitre 39 — Clauses 4 et 5 : le contexte et la direction'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

Les deux premières clauses ne parlent ni de pare-feu ni de mots de passe. Elles posent des questions que beaucoup d'équipes techniques trouvent bavardes : qui êtes-vous, qui attend quelque chose de vous, et votre patron est-il d'accord ? C'est pourtant là que se jouent les projets. Un périmètre mal choisi coûte six mois. Une direction absente coûte le certificat.

## 39.1 Comprendre l'organisation (4.1)

La norme demande de déterminer les **enjeux** internes et externes qui influencent la sécurité. Un enjeu n'est pas un risque. C'est un fait du décor, qui rendra certains risques plus ou moins importants.

Une page suffit. Les enjeux externes de Néoforma tiennent en cinq lignes : les hôpitaux sont une cible habituelle des rançongiciels, la réglementation de la santé se durcit, les CHU exigent des certificats, le marché du recrutement est tendu à Nantes, et un concurrent vient d'être racheté. Les enjeux internes aussi : une croissance de 20 % par an, un centre de données vieillissant, une culture de développeurs attachés à leur autonomie, un seul administrateur de base de données.

Depuis l'amendement de 2024, il faut également se demander si le changement climatique compte. La réponse peut être non, à condition de l'avoir examinée. Pour une salle serveur nantaise proche de la Loire, c'est oui : l'inondation et les étés très chauds entrent dans l'analyse.

L'erreur classique est de remplir une matrice générique, avec des forces et des faiblesses qui vaudraient pour n'importe qui. Un bon test consiste à retirer le nom de l'entreprise. Si l'on ne devine plus de qui il s'agit, la page est à refaire.

## 39.2 Qui attend quoi (4.2)

Une **partie intéressée** est une personne ou une organisation qui a des attentes envers vous, ou que vos décisions touchent. La norme demande de les identifier, de dire ce qu'elles exigent, et de préciser quelles exigences seront traitées par le SMSI.

| Partie intéressée | Ce qu'elle attend | Où c'est écrit |
|---|---|---|
| CHU clients | Certificat ISO 27001, disponibilité de 99,9 % | Contrats, annexe sécurité |
| Patients | Secret, accès à leur dossier | RGPD, code de la santé publique |
| CNIL, ANSSI | Notification, mesures adaptées | RGPD, NIS 2 |
| Salariés | Règles claires, respect de leur vie privée | Code du travail, charte |
| Assureur | MFA, sauvegardes testées | Questionnaire, conditions particulières |
| Actionnaire | Absence de mauvaise surprise | Pacte, comité stratégique |
| Hébergeur | Coopération en cas d'incident | Contrat |

La troisième colonne est la plus utile. Une attente sans texte est une impression. Une attente qui s'appuie sur un contrat ou une loi devient une exigence, et alimentera la mesure A.5.31 sur les obligations légales et contractuelles.

## 39.3 Dessiner le périmètre (4.3)

Le **périmètre** dit ce que le système couvre, et donc ce que dira le certificat. Trop étroit, il ne convainc aucun client. Trop large, il engloutit le projet.

Prenons trois rédactions possibles pour Néoforma.

- « L'ensemble des activités de Néoforma. » Cela inclut l'agence de Lille, le laboratoire d'essais et la cantine. Le projet durera trois ans.
- « Le centre de données de Nantes. » C'est simple, mais un CHU voudra savoir qui développe et qui exploite. Le certificat ne répondra pas à sa question.
- « La conception, l'exploitation et le support de la plateforme de dossiers patients, depuis les sites de Nantes et de Rennes. » Un client comprend ce qui est couvert. C'est la bonne formule.

Un périmètre a des **interfaces** : la paie est externalisée, l'annuaire est partagé avec toute l'entreprise, la plateforme tourne en partie sur Azure. On n'a pas besoin de certifier ces éléments, mais il faut dire comment on maîtrise le lien. Une interface oubliée est presque toujours le premier sujet de l'auditeur. L'annuaire, par exemple, sert à tout le monde : il sera examiné même si le reste du siège est hors du périmètre.

On ne peut pas non plus exclure ce qui dérange. Si le support technique accède aux dossiers des patients, il est dedans, même s'il est désorganisé. Surtout s'il l'est.

## 39.4 Un système qui tourne (4.4)

La clause 4.4 tient en une phrase : mettre en place le système, le tenir à jour, l'améliorer, avec les processus nécessaires et leurs liens. En pratique, on dessine une page avec une dizaine de processus : gérer les risques, les actifs, les accès, les fournisseurs, les incidents, les changements, les compétences, les documents, auditer, revoir, corriger. Chacun a un responsable, une entrée, une sortie.

## 39.5 L'engagement de la direction (5.1)

La norme ne demande pas au directeur général de savoir configurer un pare-feu. Elle lui demande de s'assurer que la sécurité sert la stratégie, qu'elle a des moyens, qu'elle s'intègre aux processus de l'entreprise, et que les responsables rendent des comptes.

Lors de l'audit de certification, l'auditeur rencontre un dirigeant, seul si possible, pendant trente à quarante-cinq minutes. Il ne pose pas de piège. Il demande quels sont les trois principaux risques, quelle décision de sécurité a été prise cette année, pourquoi l'entreprise veut ce certificat, et ce qui se passerait si un objectif n'était pas atteint. Un dirigeant qui répond « voyez avec Marine » vient de créer une non-conformité.

La préparation ne consiste pas à lui faire apprendre un texte. Elle consiste à l'avoir fait décider toute l'année. Le directeur général de Néoforma se souvient d'avoir arbitré entre la segmentation du réseau et un recrutement commercial. Il raconte la discussion, les montants, le doute. Aucune fiche de révision ne produit cela.

## 39.6 La politique (5.2)

La **politique de sécurité** exigée par la norme est courte. Elle doit convenir à l'organisation, fixer un cadre pour les objectifs, engager à respecter les exigences et à s'améliorer. Elle est écrite, diffusée, et disponible pour les parties intéressées quand c'est utile.

Deux pages signées valent mieux que quarante. Le détail va dans les politiques thématiques (chapitres 9 et 10). Beaucoup d'entreprises publient d'ailleurs la première sur leur site, et gardent les secondes pour elles.

## 39.7 Les rôles (5.3)

Il faut attribuer deux responsabilités au minimum : veiller à la conformité du système, et rendre compte de ses résultats à la direction. En général, c'est le ou la RSSI. La norme ne cite aucun titre, et n'impose pas de créer un poste.

Ce qui est vérifié, c'est que les personnes savent qu'elles sont responsables. L'auditeur prend le tableau des rôles, appelle le « propriétaire » de l'application de facturation, et lui demande ce que cela implique. Une réponse hésitante montre un tableau rempli en l'absence des intéressés.

> **📋 COMPLIANCE — le périmètre se discute**
>
> Le directeur commercial veut « toute l'entreprise », parce que c'est plus vendeur. Le directeur technique veut « le datacenter », parce que c'est plus rapide. Marine fait lire les trois derniers appels d'offres perdus. Tous demandent la même chose : un certificat couvrant le développement et l'exploitation du dossier patient. Le périmètre est écrit en vingt minutes. Personne n'a eu besoin d'avoir raison.
