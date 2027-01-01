---
title: Partie I — Comprendre ce que l'on cherche
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 1 — Défaut, faille, exploitation

### 1.1 Trois mots

Un **défaut** est une erreur dans le programme. Une **vulnérabilité** est un défaut qu'un adversaire peut atteindre et qui lui donne quelque chose : lire, écrire, exécuter, interrompre, usurper. Une **exploitation** est la démonstration que c'est possible.

La plupart des défauts ne sont pas des vulnérabilités. Un plantage dans un outil que l'on est seul à lancer, sur ses propres fichiers, n'a guère d'intérêt pour un attaquant. Le même plantage dans un service exposé interrompt une activité. La différence tient au **contexte**, et non au code.

### 1.2 Quatre questions

Devant chaque défaut, on se demande :

1. **Qui** peut l'atteindre ? Un inconnu sur Internet, un utilisateur connecté, un administrateur ?
2. **Que contrôle-t-il** ? Une longueur, un contenu, un moment ?
3. **Qu'obtient-il** qu'il n'avait pas déjà ?
4. **Qu'est-ce qui s'y oppose** ? Une protection, un réglage par défaut, une étape humaine ?

La troisième question élimine beaucoup de faux problèmes. Un rapport qui montre qu'un administrateur peut exécuter du code en modifiant la configuration ne révèle rien : il en avait déjà le droit.

### 1.3 La frontière de confiance

Une faille se trouve presque toujours sur une **frontière** : entre le réseau et le programme, entre un fichier et son lecteur, entre deux utilisateurs, entre un conteneur et sa machine. On commence donc toute recherche par un dessin. D'où viennent les données ? À quel endroit deviennent-elles fiables, et qui l'a décidé ? [Threat modeling](../../notions/threat-modeling.md) présente cette démarche.

---


## Chapitre 2 — Les grandes familles

### 2.1 Le classement de 2026

MITRE publie chaque année les types de faiblesses les plus courants et les plus graves. Voici le début de la liste de 2026, traduit.[^cwe]

| Rang | Faiblesse | Famille |
|---|---|---|
| 1 | Script injecté dans une page (XSS) | Injection |
| 2 | Injection de commandes système | Injection |
| 3 | Injection SQL | Injection |
| 4 | Fonction critique sans authentification | Contrôle d'accès |
| 5 | Contrôle d'accès incorrect | Contrôle d'accès |
| 6 | Injection de code | Injection |
| 7 | Traversée de répertoires | Injection |
| 8 | Désérialisation de données non sûres | Injection |
| 9 | Utilisation après libération | Mémoire |
| 10 | Autorisation manquante | Contrôle d'accès |
| 12 | Écriture hors limites | Mémoire |
| 13 | Requête forgée côté serveur (SSRF) | Injection |

### 2.2 Trois familles, trois façons de chercher

**Les injections.** Une donnée est prise pour une instruction. On les trouve en suivant le trajet des données, de l'entrée jusqu'à l'endroit où elles sont interprétées. Les outils d'analyse statique y excellent.

**La mémoire.** Le programme lit ou écrit là où il ne devrait pas. Cette famille concerne surtout C et C++. On la trouve par fuzzing, avec des outils qui rendent la faute visible.

**La logique et les droits.** Le programme fait exactement ce qu'on lui a demandé, et ce qu'on lui a demandé est faux : il oublie de vérifier que la facture appartient à celui qui la consulte. Aucun plantage, aucun motif suspect. C'est le domaine où la **compréhension** du métier est indispensable, et où les outils ont longtemps été les plus faibles.

[^cwe]: MITRE, [*2026 CWE Top 25*](https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html).

---


## Chapitre 3 — Choisir une cible, préparer un laboratoire

### 3.1 Où regarder

Le temps est limité. On le dépense là où plusieurs critères se cumulent :

- le code traite des données **venues de l'extérieur** ;
- il est **complexe** : formats de fichiers, protocoles, compression, langages ;
- il s'exécute avec des **droits** élevés ;
- il est **ancien**, peu testé, ou récemment **modifié** en profondeur ;
- il est **réutilisé** partout, souvent sans qu'on le sache.

`libmaree` les réunit tous, ce qui n'est pas un compliment.

### 3.2 Le laboratoire

Une machine virtuelle, coupée du réseau de l'entreprise, avec des instantanés. Le code source dans une version précise, notée. Le programme compilé **par soi**, avec les options de diagnostic. Des données d'exemple. Un cahier où l'on écrit ce que l'on a essayé, **y compris ce qui n'a rien donné** : dans trois semaines, on ne s'en souviendra plus.

### 3.3 Le droit

En France, accéder ou se maintenir sans droit dans un système est un délit, même sans dégât et même avec de bonnes intentions (article 323-1 du code pénal). La détention d'outils d'attaque sans motif légitime est également visée (article 323-3-1). À l'inverse, le code de la propriété intellectuelle autorise l'utilisateur légitime d'un logiciel à en observer, étudier et tester le fonctionnement ou la sécurité (article L. 122-6-1).

En pratique : son propre exemplaire, sur sa propre machine, oui. Le service en ligne d'autrui, seulement dans les limites d'un programme publié ou d'un contrat. Un programme de récompense a un **périmètre** ; en sortir, c'est ne plus être autorisé.

---
