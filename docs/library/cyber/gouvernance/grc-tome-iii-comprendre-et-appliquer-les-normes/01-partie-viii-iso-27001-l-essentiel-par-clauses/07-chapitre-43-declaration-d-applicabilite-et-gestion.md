---
title: Chapitre 43 — Déclaration d'applicabilité et gestion des exceptions
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

## 43.1 La DdA / SoA

La déclaration d'applicabilité (*Statement of Applicability*) est un document obligatoire d'ISO 27001. Elle fait le pont entre l'analyse de risques et les mesures. Pour chacune des 93 mesures de l'annexe A, elle dit si elle est retenue et pourquoi, puis si elle est mise en œuvre. Quand une mesure est écartée, elle le justifie.

| Mesure | Retenue ? | Justification | État |
|---|:---:|---|---|
| A.5.7 Renseignement sur la menace | Oui | Risque SS1, secteur ciblé | En place |
| A.8.8 Gestion des vulnérabilités techniques | Oui | Risques SS1 et SS2 | En place |
| A.8.13 Sauvegarde des informations | Oui | Risque SS1, exigence client | En place |
| A.8.22 Cloisonnement des réseaux | Oui | Risque SS1 | Partiel, échéance M18 |
| A.8.30 Développement externalisé | Non | Tout le développement est interne | Sans objet |

C'est souvent le document que l'auditeur lit en premier, parce qu'il révèle la qualité du raisonnement. Deux défauts sautent aux yeux. Une déclaration où tout est applicable et tout est en place trahit un remplissage mécanique. Une justification comme « non pertinent » n'en est pas une : on doit pouvoir la relier à un fait.

## 43.2 La gestion des exceptions (waivers)

Certaines mesures ne peuvent pas être mises en œuvre immédiatement, pour une raison technique, de coût ou de délai. La gestion des exceptions donne un cadre à ces dérogations, qui existeront de toute façon. Mieux vaut qu'elles soient connues.

Une exception valable est :

- **temporaire**, avec une date de début et une date de fin : une exception sans échéance est un abandon ;
- **documentée** : la mesure concernée, la justification, le risque qui en résulte, les mesures de compensation ;
- **signée** par le propriétaire du risque, qui est un responsable métier ou un membre de la direction, et non le RSSI ;
- **revue** chaque trimestre, l'échéance dépassée conduisant à un renouvellement argumenté ou à la mise en œuvre.

Le suivi des renouvellements est instructif. Une exception renouvelée quatre fois n'est plus une exception, c'est une décision que personne n'ose écrire. Le comité de sécurité doit alors choisir : financer la mise en conformité, ou accepter officiellement le risque dans la durée.

Les **mesures compensatoires** visent le même objectif par un autre moyen. Une application ancienne ne permet pas de chiffrer sa base de données. On peut renforcer la segmentation, restreindre strictement les accès, surveiller spécifiquement le serveur et chiffrer le disque. Avant de valider une compensation, on se demande contre quel scénario elle agit. Le chiffrement du disque protège du vol du serveur, mais pas de l'attaquant déjà connecté à l'application. Une compensation qui ne couvre pas le scénario visé rassure sans protéger.
