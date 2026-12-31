---
title: Chapitre 32 — Suivre une donnée
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

Le sixième principe du cours rappelle qu'un système d'information n'existe que pour traiter de la donnée. Ce chapitre suit un enregistrement de sa création à sa destruction.

## 32.1 Le cycle complet

```mermaid
flowchart TB
  A["1. Saisie<br/>sur un poste"] --> B["2. Transit<br/>reverse proxy, web, applicatif"]
  B --> C[("3. Stockage<br/>base de données")]
  C --> D["4. Réplication<br/>base secondaire, autre site"]
  C --> E["5. Sauvegarde"]
  C --> F["6. Copie<br/>export, rapport, recette"]
  F --> G["7. Diffusion<br/>courriel, partage, service en ligne"]
  C --> H["8. Archivage"]
  C --> I["9. Suppression<br/>de la base seulement"]
```


La dernière étape ne supprime que ce qui se trouve dans la base. Une donnée effacée subsiste dans les sauvegardes, les copies répliquées pendant un temps, les exports, les courriels et les environnements de test. C'est le principal écart entre la suppression *déclarée* et la suppression *réelle*.

## 32.2 Les copies qu'on ne voit jamais

L'**environnement de recette** est souvent une copie de la production : il contient de vraies données, avec des protections moindres. L'**export vers un tableur** part sur un poste, un partage ou un courriel. La **sauvegarde** est souvent conservée bien au-delà du besoin. Le **cache** est temporaire et invisible, mais réel. Le **rapport** d'un outil décisionnel constitue une seconde base, avec ses propres droits. Le **journal applicatif** peut contenir la donnée elle-même. La **messagerie** garde un fichier envoyé une seule fois, chez l'expéditeur comme chez le destinataire. Une dernière copie est apparue plus récemment : le contenu collé dans un **assistant d'intelligence artificielle** en ligne, qui quitte l'organisation sans laisser de trace sur aucun schéma.

L'environnement de recette est le cas le plus significatif. Il contient les données de production, moins bien protégées, et il se trouve presque toujours hors du périmètre des schémas et des inventaires. La bonne pratique est d'y placer des données fictives ou anonymisées ; à défaut, de lui appliquer les protections de la production.

Le journal applicatif mérite aussi l'attention. Une application qui enregistre le contenu de ses requêtes pour faciliter le diagnostic duplique la donnée dans un système dont la conservation et les droits sont différents. Personne n'a décidé cette copie.

## 32.3 Ce qui multiplie les copies sans qu'on le décide

Le calcul est instructif. Prenons une base unique. On la réplique : une copie de plus. On la sauvegarde chaque jour, avec trente jours de conservation : trente copies de plus. On rafraîchit la recette chaque mois : une de plus. On alimente un outil décisionnel : encore une. Cette base « unique » existe donc en *trente-quatre exemplaires*, dont trente-trois ne figurent sur aucun schéma. Et l'export mensuel envoyé par courriel en ajoute un nouveau chaque mois, sans limite de durée.

## 32.4 Le chemin de la sauvegarde, et pourquoi il compte

La sauvegarde est un flux d'exploitation que l'on ne voit nulle part, et sans doute le plus transverse de toute l'architecture.

![Un serveur de sauvegarde qui va chercher les données dans toutes les zones](../../../../assets/architecture-des-systemes-d-information-ch32-chemin-de-la-sauvegarde.svg){ width="688" }

*Le serveur de sauvegarde atteint toutes les zones.*

Trois questions s'imposent. *Qui initie ?* Presque toujours le serveur de sauvegarde, d'où le sens des flèches. *Avec quel compte ?* Ce compte atteint tout, donc il peut tout lire ; il mérite la même protection qu'un compte d'administration. *Le support est-il atteignable depuis le réseau ?*

La troisième question décide de la gravité d'un rançongiciel. Une sauvegarde modifiable depuis un compte compromis est chiffrée ou effacée avec le reste. C'est ce qui sépare un incident d'une catastrophe, comme on l'a vu au [§21.4](../03-partie-iii-les-serveurs-et-l-execution/04-chapitre-21-le-serveur-de-fichiers.md#214-sil-disparait).

### Scénario — la donnée effacée réapparaît

Une donnée supprimée à la demande d'une personne réapparaît trois mois plus tard. On croit à une erreur de manipulation. En réalité, une restauration partielle a été faite depuis une sauvegarde antérieure à la suppression. Il faut traiter l'effacement comme un *processus sur toutes les copies*. En pratique, on tient une liste des suppressions à rejouer après toute restauration.

### L'erreur que cela évite

On vous demande d'évaluer l'impact d'une compromission de la base de production. Ne cherchez pas seulement dans la base. Parcourez les neuf étapes : répliques, sauvegardes, recette, exports, rapports, journaux. La mauvaise décision serait de déclarer un périmètre qui ne couvre qu'une fraction des copies, puis de devoir le corriger publiquement quelques jours plus tard.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « La donnée a été supprimée » | Elle est effacée de la base | Et dans les sauvegardes, la recette, les exports ? |
| « La recette est une copie de prod » | De vraies données se trouvent hors production | Avec quelles protections ? Qui y a accès ? |
| « On sauvegarde tout » | Un dispositif existe | Le support est-il atteignable depuis le réseau ? |
| « On a extrait un fichier » | Un export a été fait | Où se trouve-t-il maintenant ? |
