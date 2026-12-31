---
title: Chapitre 84 — Qui peut enquêter sur quelqu'un, et avec quels moyens
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVI — Enquêter sur une personne
  - index.md
---

Deux personnes cherchent la même adresse. La première est un commissaire de justice qui doit faire exécuter un jugement : l'administration est obligée de lui répondre. La seconde est un particulier en colère : la même administration refusera, et elle aura raison. La méthode compte moins que la **qualité** de celui qui cherche.

## 84.1 Huit enquêteurs, huit périmètres

| Enquêteur | Ce qu'il cherche | Ce que la loi lui ouvre | Ce qui lui reste fermé |
|---|---|---|---|
| Police judiciaire, gendarmerie | L'auteur d'une infraction, une personne disparue ou en fuite | Fichiers, réquisitions, auditions, surveillance, perquisition, téléphonie, selon le cadre et avec un magistrat | Ce que le cadre d'enquête n'autorise pas |
| Service de renseignement | Une menace | Techniques de renseignement autorisées une par une (chapitre 26) | L'usage pour un autre motif |
| Service enquêteur d'habilitation | Une vulnérabilité | Fichiers prévus par les textes, notice, entretiens | Les techniques de renseignement, si leur seul motif est l'habilitation |
| Administration fiscale, douane | Un impôt, une marchandise, une fraude | Droit de communication, fichiers bancaires, contrôles | Ce qui sort de sa mission |
| Commissaire de justice | Un débiteur, un bien à saisir | Réponse obligatoire des administrations pour l'adresse, l'employeur et les immeubles | Tout autre renseignement |
| Agent de recherches privées | Ce que son client a un intérêt légitime à savoir | Sources ouvertes, constatations loyales, témoignages volontaires | Fichiers, balises, écoutes, ruse déloyale |
| Employeur | L'aptitude à un poste, un fait précis | Ce que décrivent les tomes I et III | La vie privée |
| Journaliste, association, particulier | Une information d'intérêt général, un proche | Sources ouvertes, témoignages volontaires | Tout ce qui suppose un pouvoir de contrainte |

En lisant ce tableau de haut en bas, on voit les pouvoirs diminuer. En le lisant de droite à gauche, on voit que chaque enquêteur, même le plus puissant, a une colonne « fermé ».

## 84.2 L'échelle des moyens

Tous les services sérieux classent leurs méthodes de la moins à la plus intrusive. Le document public le plus clair sur ce point vient des États-Unis. Les directives de l'*Attorney General* au FBI fixent ce qu'un agent peut faire à chaque stade.[^t4-ag]

Au premier stade, l'**évaluation** (*assessment*), il n'existe pas encore de soupçon étayé. Seules neuf méthodes sont permises :

1. consulter les informations publiques ;
2. consulter les dossiers du FBI et du ministère de la Justice, et interroger leurs agents ;
3. demander des renseignements à d'autres administrations ;
4. utiliser des services et bases en ligne, gratuits ou payants ;
5. recourir à des informateurs, selon des règles propres ;
6. interroger des particuliers ou des entreprises, qui peuvent refuser ;
7. accepter ce qui est remis volontairement ;
8. observer, tant qu'aucune autorisation d'un juge n'est requise ;
9. demander à un grand jury l'identité du titulaire d'une ligne ou d'une messagerie.

Au deuxième stade, l'**enquête préliminaire**, il faut un élément qui justifie d'ouvrir. Presque toutes les méthodes légales deviennent possibles, sauf les plus graves. Au troisième, l'**enquête complète**, il faut une base factuelle que l'on sait exposer. Les écoutes et les fouilles s'ouvrent alors, avec leurs propres autorisations.

La leçon dépasse les États-Unis. **Le moyen suit le motif.** Plus on veut entrer loin dans une vie, plus il faut de faits pour le justifier, et plus la personne qui autorise doit être éloignée de celle qui enquête. Un analyste privé reste toujours au premier stade, sans les méthodes 2, 3, 5 et 9.

```mermaid
flowchart TB
    A["Informations publiques<br/>et documents remis"] --> B["Témoignages volontaires"]
    B --> C["Fichiers et réquisitions<br/>réservés aux services habilités"]
    C --> D["Surveillance physique,<br/>téléphonie, localisation"]
    D --> E["Écoutes, sonorisation,<br/>intrusion informatique"]
    A -.->|"un employeur ou un cabinet<br/>s'arrête ici"| B
```


## 84.3 Trois questions avant de commencer

Quel que soit l'enquêteur, trois réponses doivent tenir en une ligne chacune.

- **Au nom de quoi ?** Un texte, un mandat, un jugement, un contrat, une urgence vitale.
- **Pour établir quoi ?** Une question à laquelle on peut répondre par oui, par non ou par une date.
- **Et ensuite ?** Qui recevra le résultat, et que risque la personne si l'on se trompe ?

La troisième est la plus négligée. Une adresse remise à un créancier produit un courrier. La même adresse remise à un ancien conjoint violent peut produire un meurtre. Le chercheur est responsable de ce qu'il transmet.

## 84.4 Exercice

**Mission.** Quatre demandes arrivent le même matin dans un cabinet d'enquête fictif. Dites laquelle vous acceptez, sous quelle condition, et vers qui vous orientez les autres.

1. Une entreprise veut savoir si le dirigeant d'un futur fournisseur a déjà été en liquidation judiciaire.
2. Un homme veut l'adresse de son ex-compagne « pour lui rendre ses affaires ».
3. Une PME possède un jugement contre un ancien client qui a déménagé.
4. Une mère n'a plus de nouvelles de son fils majeur depuis dix jours. Il a laissé son téléphone et ses médicaments chez lui.

**Corrigé.** La première est acceptée : les procédures collectives sont publiées, et la question porte sur la fonction. La deuxième est refusée. Le motif affiché ne justifie pas de révéler une adresse que la personne n'a pas donnée ; on propose qu'un tiers reçoive les affaires, et l'on conserve une trace de la demande, qui peut être un signal de danger. La troisième relève d'un commissaire de justice, qui obtiendra l'adresse par une voie que le cabinet n'a pas. La quatrième ne doit pas attendre un devis : téléphone et traitement abandonnés sont deux signes d'une disparition inquiétante, et l'on appelle la police ou la gendarmerie **immédiatement**.

[^t4-ag]: Ministère de la Justice des États-Unis, [*The Attorney General's Guidelines for Domestic FBI Operations*](https://www.justice.gov/archive/opa/docs/guidelines.pdf), 2008, partie II. Des règles internes plus récentes les complètent ; seule leur version expurgée est publique.
