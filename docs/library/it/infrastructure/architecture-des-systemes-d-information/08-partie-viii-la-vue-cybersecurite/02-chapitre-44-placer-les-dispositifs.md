---
title: Chapitre 44 — Placer les dispositifs
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VIII — La vue cybersécurité
  - index.md
---

## 44.1 Le principe

> **Le bon emplacement d'un dispositif dépend de l'architecture, pas du produit.**

Un même produit placé à deux endroits ne voit pas la même chose, ne protège pas les mêmes éléments et ne produit pas les mêmes traces.

## 44.2 Les emplacements, par dispositif

| Dispositif | Emplacement pertinent | Ce qu'il voit | Ce qu'il ne voit pas |
|---|---|---|---|
| **Pare-feu** | Entre deux zones | Ce qui traverse la frontière | Ce qui reste dans une zone |
| **Détection sur poste (EDR)** | Sur chaque poste et serveur | L'activité locale, les processus | Les machines qui n'en portent pas |
| **Sonde réseau (NDR, IDS)** | Sur un point de passage, en dérivation | Les flux qui y transitent | Le contenu chiffré, et ce qui passe ailleurs |
| **Scanner de vulnérabilités** | Au plus près des cibles | Ce qu'il peut joindre | Ce qui est filtré ou éteint |
| **Collecte de journaux** | Centralisée | Ce que les sources envoient | Ce qui n'est pas configuré pour émettre |
| **Point d'authentification** | Mandataire, applicatif, ou les deux | Les accès qui y passent | Les accès internes directs |

La dernière colonne définit la couverture réelle. Un dispositif ne protège que ce qu'il voit, et le schéma permet de dire précisément ce qu'il voit.

## 44.3 Le même dispositif, trois emplacements — l'exemple de la sonde

```mermaid
flowchart TB
  I((Internet)) --> SA{{"SONDE A<br/>au périmètre"}} --> F[Pare-feu] --> D[Zone démilitarisée] --> S
  P[Postes] --> SB{{"SONDE B<br/>entre postes et serveurs"}} --> S[Serveurs applicatifs]
  S --> SC{{"SONDE C<br/>devant la base"}} --> B[(Base)]
```


**Au périmètre**, la sonde voit ce qui entre et ce qui sort. Elle ne voit rien du trafic interne, entre les postes et les serveurs. Elle sert à repérer l'accès initial, les communications d'un poste compromis avec l'extérieur et une fuite de données vers Internet.

**Entre les postes et les serveurs**, elle voit la reconnaissance, les déplacements de l'attaquant et la collecte de données. Elle ne voit pas ce qui reste entre deux postes. Elle couvre la phase qui dure souvent le plus longtemps.

**Devant la base**, elle voit les requêtes vers les données, si elles ne sont pas chiffrées, mais pas qui les a demandées à l'origine. Sa couverture est étroite, sur l'élément le plus sensible.

Le premier placement est un réflexe répandu, et il est utile. Mais il ne voit rien de ce qui se passe à l'intérieur. Le deuxième exige un point de passage, donc une segmentation.

## 44.4 Les quatre emplacements impossibles, et ce qu'on fait alors

*Un agent sur un automate industriel.* Le constructeur ne le permet pas, les ressources manquent, la garantie serait perdue. On observe passivement le réseau et l'on segmente strictement.

*Un scan authentifié sur un système hérité.* Il n'y a pas de compte disponible, ou un risque d'indisponibilité. On tient un inventaire déclaratif, on écoute passivement, et l'on déclare le périmètre non couvert.

*Une sonde sur un flux chiffré de bout en bout.* Il n'y a pas de contenu à voir. On journalise aux deux extrémités et l'on exploite l'enveloppe du flux.

*Un contrôle dans l'infrastructure d'un service en ligne.* Elle n'est pas chez vous. On règle la configuration et l'on récupère les journaux que le fournisseur expose.

Ces quatre réponses ont un point commun. Quand une action est impossible à un endroit, on la *déplace*, on la *remplace*, ou l'on *déclare* la zone non couverte. On ne fait jamais semblant. Une zone sans contrôle est acceptable si elle est déclarée ; elle est dangereuse quand elle est ignorée. Le cours [Maintien en condition de sécurité (MCS)](../../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) applique la même règle aux correctifs.

## 44.5 L'erreur de placement la plus coûteuse

### L'erreur que cela évite

Vous placez une sonde sur le lien Internet pour détecter les intrusions. Quelle part de l'activité de votre organisation voyez-vous ? Seulement ce qui entre et ce qui sort. Vous ne voyez rien des échanges entre six cents postes et les serveurs internes, là où se déroule l'essentiel d'une compromission après l'accès initial. La mauvaise décision serait de concentrer les moyens au périmètre en croyant couvrir toute l'organisation.

### Scénario — le scanner ne voit pas ce qu'il devrait voir

Un scan hebdomadaire remonte 40 machines, alors que l'inventaire en compte 214. On croit qu'il est mal configuré. En réalité, il est placé dans un segment, et le filtrage le bloque vers les autres. Le schéma aurait dû dire d'où il opère et ce qu'il peut joindre. On peut installer un point de scan par zone, ou écrire des règles dédiées.

Mais donner au scanner le droit de joindre tout le parc en fait une cible de choix : s'il est compromis, il offre un accès que personne d'autre ne possède, souvent avec des comptes privilégiés. Il faut donc le protéger comme un outil d'administration.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On est couverts à 95 % » | Un agent est déployé sur 95 % des machines connues | Lesquelles manquent ? Et les machines inconnues ? |
| « La sonde ne voit rien » | Il y a peu d'alertes | Est-elle bien placée ? |
| « Le scan est passé » | Un balayage a eu lieu | Combien de machines vues, sur combien d'attendues ? |
| « On mettra un agent plus tard » | Un périmètre n'est pas couvert | Est-ce déclaré quelque part ? |
