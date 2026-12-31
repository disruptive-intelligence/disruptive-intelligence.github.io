---
title: Chapitre 6 — Motivations, contraintes et rationalité de l'adversaire
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie II — Penser comme l'adversaire
  - index.md
---

## Synopsis

Le modèle RAG (Rational Actor + Goals) : l'adversaire est rationnel dans son propre cadre de référence, même quand ses actions semblent irrationnelles de notre point de vue.

Application aux quatre archétypes : acteur étatique (objectifs politiques, contraintes diplomatiques), groupe cybercriminel (objectifs financiers, rationalité économique), insider (objectifs personnels, rationalité émotionnelle), hacktiviste (objectifs idéologiques, rationalité de visibilité).

Le facteur **coût-bénéfice** : chaque action offensive a un coût (détection, consommation de capacités, temps, dépense d'une zero-day). Comprendre les arbitrages de l'adversaire permet d'anticiper ses choix.

Limites de l'analyse rationnelle : erreurs de l'adversaire, frictions organisationnelles internes (un APT n'est pas monolithique), décisions politiques qui contredisent la logique opérationnelle, « fog of war ».

## Rationnel ne veut pas dire raisonnable

Un groupe de rançonneurs qui attaque un hôpital semble irrationnel : il attire la police et choque tout le monde. Vu de l'intérieur, le calcul peut être différent. L'hôpital a peur, il doit reprendre vite, et l'affilié qui a trouvé l'accès sera payé au pourcentage. Celui qui décide de l'attaque ne supporte pas tous les risques qu'elle crée pour le groupe. On comprend mieux l'action en cherchant *qui* gagne quoi qu'en jugeant l'organisation entière.

Cette analyse n'excuse rien. Elle sert à prévoir. Pour chacun des quatre archétypes, demandez ce qu'il considère comme une réussite, ce qu'il craint et ce qu'il fera s'il échoue.

| Archétype | Réussir signifie | Il craint surtout | S'il est bloqué |
|---|---|---|---|
| Acteur étatique | Obtenir une information ou une position durable | L'exposition publique et la perte de ses outils | Il attend, ou passe par un tiers |
| Cybercriminel | Être payé rapidement | Les délais, l'arrestation, la concurrence | Il change de victime |
| Personne interne | Réparer une injustice ressentie, gagner de l'argent | Être reconnue par ses collègues | Elle renonce, ou agit de façon plus brutale |
| Hacktiviste | Être vu | L'indifférence | Il revendique quand même |

La dernière colonne a une valeur pratique immédiate. Une mesure qui rend l'attaque plus lente décourage souvent le criminel, alors qu'elle retarde seulement l'espion.

## Penser en coût, pas en possibilité

« L'attaquant pourrait utiliser une faille inconnue » est vrai et n'aide personne. Demandez combien cela lui coûterait, et s'il dispose d'une solution moins chère. Tant qu'un mot de passe réutilisé ouvre la porte, aucune faille rare ne sera dépensée. Cette logique donne une manière simple de classer les investissements : une défense est bonne lorsqu'elle retire à l'adversaire son option *la moins chère* et l'oblige à choisir une option plus chère, plus lente ou plus visible.

## Lorsque la raison ne suffit plus

L'adversaire n'est pas un joueur d'échecs parfait. Une équipe peut attaquer la mauvaise entreprise à cause d'un nom semblable. Un ver conçu pour un pays peut se répandre dans le monde entier. Un responsable politique peut ordonner une action que ses techniciens jugent stupide. Conservez donc une place dans vos scénarios pour l'accident. NotPetya a frappé très durement des entreprises qui n'étaient la cible de personne.

Le même effort s'applique au miroir. Notre propre rationalité semble étrange vue de l'extérieur : nous dépensons beaucoup pour les menaces dont parle la presse et très peu pour l'accès du prestataire. Un adversaire attentif le sait et en tient compte.

> **🪞 MIRRORGATE — Épisode 6 :** « Si vous étiez le service de renseignement qui nous a ciblés, quel serait votre prochain mouvement ? » Personne dans la salle ne mentionne la possibilité que l'attaquant soit encore dans le réseau via un accès non détecté.

---
