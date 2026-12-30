---
title: Chapitre 29 — Suivre une requête
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

## 29.1 Les douze étapes d'une requête ordinaire

Un client tape une adresse dans son navigateur. Voici ce qui se passe réellement, dans l'architecture du schéma 1.1. Les traits pointillés désignent les flux que le schéma ne montre pas.

```mermaid
flowchart TB
  P["Poste"] -. "1-2. traduire le nom en adresse" .-> R["Résolution de noms"]
  P -- "3-4. ouvrir la connexion" --> F["Pare-feu"]
  F --> M["Mandataire inverse"]
  P -. "5. vérifier le certificat" .-> C["Certificat présenté"]
  M -. "7. authentifier" .-> A["Annuaire"]
  M -- "6 et 8. nouvelle connexion" --> L["Répartiteur"]
  L -- "8. choisir un serveur" --> W["Serveur web"]
  W -- "9. transmettre" --> S["Applicatif"]
  S -- "10. vérifier les droits, interroger" --> B[("Base")]
  M -.-> J["12. Collecte des journaux"]
  W -.-> J
  S -.-> J
```


1. Le poste demande à la résolution de noms de traduire le nom en adresse.
2. Il reçoit une adresse.
3. Il ouvre une connexion vers cette adresse.
4. Le pare-feu examine la connexion, et peut la refuser.
5. Le chiffrement se négocie, et le poste vérifie le certificat.
6. Le mandataire inverse termine la connexion et en ouvrira une autre vers l'intérieur.
7. S'il en est chargé, il fait authentifier l'utilisateur.
8. Le répartiteur choisit un serveur web.
9. Le serveur web transmet la demande à l'applicatif.
10. L'applicatif vérifie les droits et interroge la base.
11. La réponse suit le chemin inverse.
12. Chaque composant traversé écrit un journal.

L'étape 11 demande une précision. Le retour par le même chemin est vrai *dans cette architecture*, où chaque composant termine la connexion et en ouvre une autre. Ce n'est pas une règle générale. Un routage asymétrique, un réseau de diffusion de contenu ou un cache intermédiaire produisent d'autres chemins de retour, et c'est ce qui rend certains diagnostics difficiles.

## 29.2 Ce que le schéma d'architecture montre de tout cela

Reprenez le schéma 1.1 et cherchez ces étapes. On y retrouve la traversée du pare-feu, le mandataire inverse, le répartiteur, puis la chaîne web, applicatif et base. On n'y trouve ni la résolution de noms, ni le certificat, ni l'authentification, ni la journalisation.

Parmi ces absents, trois peuvent faire échouer la requête sans qu'aucun composant dessiné ne soit en panne : la résolution, le certificat et l'annuaire. Voilà pourquoi le diagnostic par le schéma est un piège. Un lecteur qui ne connaît que le dessin cherche parmi les boîtes. Un lecteur exercé examine les douze étapes, et commence souvent par celles qui ne sont pas dessinées, parce que leur panne est la moins visible.

## 29.3 Le même service, quatre chemins différents

Cette section change la lecture d'un schéma. Un même service peut être atteint par quatre chemins, avec des contrôles très différents.

```mermaid
flowchart TB
  E["1. Client externe"] --> F[Pare-feu] --> M[Mandataire inverse] --> W[Web]
  I["2. Utilisateur interne"] --> W
  N["3. Utilisateur nomade"] -- par le tunnel --> W
  N -- par Internet --> F
  W --> A[Applicatif]
  X["4. Autre application"] --> A
```


L'**utilisateur externe** passe par tous les contrôles : il est filtré, éventuellement authentifié en amont, et journalisé à plusieurs endroits. L'**utilisateur interne** ne passe souvent pas par le mandataire, parce que la résolution interne lui donne directement l'adresse du serveur ; aucun des contrôles du mandataire ne s'applique alors. L'**utilisateur nomade** a deux chemins possibles, par le tunnel ou par Internet, et bien souvent personne ne sait lequel est emprunté. L'**appel entre serveurs** n'a ni utilisateur ni mandataire ; il s'authentifie par un certificat ou un secret, et c'est fréquemment le chemin le moins contrôlé de tous.

Un schéma dessine en général le premier chemin. C'est le mieux contrôlé, et dans beaucoup d'organisations ce n'est pas celui qui porte le plus de trafic.

### L'erreur que cela évite

Vous placez un dispositif de contrôle sur le mandataire inverse. Tous les accès au service sont-ils contrôlés ? Non, seulement ceux qui le traversent. La mauvaise décision serait de croire qu'un contrôle placé sur un chemin couvre tous les chemins, et de découvrir pendant un incident que l'attaque est passée par l'intérieur. Le [chapitre 44](../08-partie-viii-la-vue-cybersecurite/02-chapitre-44-placer-les-dispositifs.md) en tirera une méthode.

## 29.4 Reconstituer un chemin quand on n'a pas le schéma

Quatre questions suffisent, et elles s'utilisent en réunion, sans document :

1. **D'où part la demande ?** D'un poste interne, d'Internet ou d'un autre serveur.
2. **Quel nom est demandé ?** Et quelle vue de la résolution s'applique à cet endroit ?
3. **Que répond ce nom, depuis cet endroit ?** L'adresse du mandataire, ou celle du serveur ?
4. **Que traverse-t-on entre les deux ?** Chaque frontière est un point de contrôle et de journalisation possible.

La troisième question est la plus révélatrice. Deux personnes qui demandent le même nom depuis deux endroits peuvent obtenir deux adresses, et suivre donc deux chemins avec deux niveaux de contrôle. Un schéma classique ne sait pas l'exprimer. Une commande suffit pourtant à le vérifier : `nslookup` ou `Resolve-DnsName`, lancée depuis chacun des deux endroits.

## 29.5 Ce qui casse une requête, par étape

| Étape | Ce qui peut échouer | Symptôme caractéristique |
|---|---|---|
| 1-2 | Résolution indisponible, ou mauvaise réponse | « Ce site est inaccessible », panne par vagues |
| 3-4 | Règle de pare-feu, ou flux jamais ouvert | Une longue attente, sans message |
| 5 | Certificat expiré, chaîne non reconnue | Avertissement de sécurité, panne à une heure précise, sans intervention |
| 6 | Mandataire arrêté ou saturé | Erreur immédiate, seulement depuis l'extérieur |
| 7 | Annuaire indisponible | Authentification refusée, panne progressive |
| 8 | Tous les serveurs retirés par le contrôle de santé | Le service tombe alors que les serveurs vont bien |
| 9-10 | Applicatif ou base indisponible | La page s'affiche, les actions échouent |

Ce tableau est un outil de diagnostic à lui seul. Le symptôme oriente vers une étape, et l'étape désigne un composant, même quand il n'est pas dessiné. Il donne une première hypothèse, à vérifier ensuite.
