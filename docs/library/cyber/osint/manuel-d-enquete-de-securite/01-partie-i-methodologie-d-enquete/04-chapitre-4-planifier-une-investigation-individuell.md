---
title: Chapitre 4 — Planifier une investigation individuelle
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie I — Méthodologie d'enquête
  - index.md
---

Un plan transforme six questions en une suite de gestes. Il indique dans quel ordre chercher, à quel moment s'arrêter, et ce que l'on fera d'un résultat inattendu.

## 4.1 De la question à la source

On part de la question, jamais de l'outil. Pour chacune, on écrit la source qui connaît la réponse **le plus directement**, puis une source de secours.

| Question d'investigation | Source privilégiée | Résultat attendu |
|---|---|---|
| Quelles fonctions déclare-t-il avoir exercées ? | Parcours remis, attestations | Chronologie déclarative |
| Ces fonctions sont-elles vérifiables ? | Certificats de travail, confirmations autorisées, publications | Corroboration ou écart |
| Quels mandats sociaux sont inscrits ? | Registre national des entreprises | Vérification juridique et dates |
| Reste-t-il un intérêt économique ? | Actes déposés, déclaration d'intérêts, pièces remises | Nature et durée de l'intérêt |
| Ces sociétés travaillent-elles avec Orvane ? | Fichier des fournisseurs d'Orvane, avis de marchés publics | Existence d'une relation |
| Que révèle son exposition professionnelle ? | Profil professionnel, actes de colloques | Liste d'éléments à réduire |

La cinquième ligne contient une idée souvent négligée. La meilleure source sur les relations d'Orvane est **Orvane**. Interroger son propre service des achats prend une heure et n'empiète sur la vie de personne.

## 4.2 Écrire ce que l'on s'attend à trouver

Avant de chercher, Salomé formule quatre hypothèses. Le parcours est exact, à des détails près. Le parcours contient une exagération significative. Un intérêt économique subsiste et concerne le poste. Aucune de ces situations ne crée de difficulté.

Elle note ensuite ce que chacune **prédit**. Si un intérêt subsiste, on trouvera une participation, un contrat ou un versement. S'il n'en subsiste aucun, l'acte de sortie doit être complet. Ces prédictions ont deux effets. Elles orientent la recherche vers ce qui départage. Elles empêchent de réinterpréter les résultats après coup pour les faire coïncider avec une impression.

## 4.3 L'ordre des gestes

```mermaid
flowchart TB
    A["Lire ce qui est remis"] --> B["Confirmer auprès de l'émetteur"]
    B --> C["Consulter les registres"]
    C --> D["Lire les publications professionnelles"]
    D --> E["Dresser la liste des écarts"]
    E --> F["Demander des explications<br/>à la personne"]
    F -->|"document nouveau"| B
    F --> G["Analyser et conclure"]
```


On va du plus **officiel** au plus **incertain**, et du moins intrusif au plus sensible. On ne contacte un ancien employeur qu'après avoir relu les documents remis. On ne lit le profil professionnel qu'après avoir construit la chronologie, pour éviter qu'une présentation flatteuse ne devienne le point de référence.

La flèche qui revient en arrière est essentielle. Une explication fournie en entretien se vérifie comme le reste. Cela ne signifie pas que l'on doute de la personne. Cela signifie que l'on pourra la défendre si quelqu'un d'autre en doute.

## 4.4 Prévoir le temps

| Étape | Temps prévu | Temps réel |
|---|---|---|
| Lecture des pièces, chronologie | 3 h | 4 h |
| Confirmations | 1 h, puis attente de 8 jours | 11 jours d'attente |
| Registres et annonces | 4 h | 5 h |
| Publications et exposition | 3 h | 2 h |
| Entretien, préparation comprise | 5 h | 5 h |
| Analyse et rapport | 8 h | 9 h |

Une vingtaine d'heures de travail suffisent pour un dossier ordinaire, réparties sur cinq semaines à cause des réponses attendues. Un analyste qui annonce un résultat complet pour le lendemain promet une impression, pas une enquête.

## 4.5 Prévoir l'imprévu

Le plan contient une page intitulée « si ». **Si l'on trouve un élément étranger au mandat**, on ne le copie pas, on note seulement qu'une question est apparue et l'on consulte le délégué à la protection des données. **Si l'on découvre une infraction grave**, on prévient le commanditaire et le juriste, sans poursuivre seul. **Si une source se contredit elle-même**, on demande à l'émetteur. **Si la personne retire sa candidature**, on arrête immédiatement et l'on détruit ce qui n'a plus de raison d'être.

## 4.6 Protéger la recherche

Un dossier individuel est lui-même une information sensible. On le conserve dans un espace dont l'accès est limité aux personnes désignées. On n'envoie pas de pièce par messagerie ordinaire. On ne dépose pas le nom du candidat dans un assistant en ligne grand public. On évite aussi d'annoncer la recherche : la visite d'un profil peut être signalée à son titulaire, et une recherche répétée sur un petit site apparaît dans ses statistiques.

La personne ayant été informée, il n'y a rien à cacher sur le principe. La discrétion protège le candidat vis-à-vis de son employeur actuel, qui ignore peut-être qu'il cherche un autre poste.

## 4.7 Exercice

**Mission.** On vous demande si une chercheuse invitée peut accéder pendant six mois à un banc d'essai. Elle déclare un doctorat, un poste dans une université étrangère et une bourse versée par une fondation. Construisez un plan de six lignes.

**Corrigé possible.** Le doctorat se vérifie dans le catalogue des thèses ou auprès de l'établissement. Le poste se confirme auprès de l'université par une adresse trouvée sur son site officiel, après information de l'intéressée. La fondation s'étudie à travers ses statuts, ses dirigeants et ses financements publics connus. Les publications permettent de vérifier le domaine de recherche. La convention d'accueil précise qui possède les résultats. Le responsable du banc indique quels accès sont réellement nécessaires.

**Ce qui distingue une très bonne réponse.** Elle ajoute que certains laboratoires sont soumis à un régime de protection particulier, dans lequel l'accès exige l'avis d'un ministre. Ce régime est décrit dans le tome II. Elle ne tire aucune conclusion de la nationalité.
