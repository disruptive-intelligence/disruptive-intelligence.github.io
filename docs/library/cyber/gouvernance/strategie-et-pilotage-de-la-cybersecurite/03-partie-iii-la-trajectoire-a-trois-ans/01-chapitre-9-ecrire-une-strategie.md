---
title: Chapitre 9 — Écrire une stratégie
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie III — La trajectoire à trois ans
  - index.md
---

## 9.1 Ce qui n'est pas une stratégie

Le professeur américain Richard Rumelt a passé une partie de sa carrière à lire des documents intitulés « stratégie ». Il en tire un constat sévère : beaucoup ne contiennent que des objectifs, des ambitions et du vocabulaire à la mode[^c9-rumelt]. « Devenir un leader de la confiance numérique » est un souhait. « Réduire de 50 % nos vulnérabilités » est un objectif. Aucun des deux ne dit comment on s'y prendra, ni pourquoi cette manière marcherait.

Rumelt décrit le noyau d'une bonne stratégie en trois morceaux. Un **diagnostic** qui explique la situation et désigne l'obstacle principal. Une **ligne directrice**, la manière générale de franchir cet obstacle. Des **actions cohérentes**, qui se renforcent au lieu de se disputer les moyens.

![Du diagnostic aux actions, avec l'exemple d'Ardelane](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-09-noyau-strategie.svg)

*Les trois morceaux d'une stratégie. On doit pouvoir lire la colonne de droite et comprendre pourquoi chaque action s'y trouve.*

## 9.2 L'exemple d'Ardelane

**Diagnostic.** Six sites construits par rachats partagent un seul annuaire et un réseau sans cloisons. Une intrusion n'importe où devient un arrêt partout. La reprise prend douze jours, l'entreprise en supporte trois.

**Ligne directrice.** Faire en sorte qu'un incident reste local et que l'activité vitale redémarre en deux jours. Les moyens vont d'abord à ce qui limite la propagation et accélère la reprise, avant ce qui empêche l'entrée.

**Actions cohérentes.** Protéger l'annuaire et les comptes d'administration. Isoler et éprouver les sauvegardes. Séparer les six sites et les ateliers. Faire surveiller la nuit et le week-end par un prestataire.

Cette ligne directrice contient un vrai choix. Une autre entreprise, dont la valeur tient à des secrets, aurait mis l'accent sur la détection des copies et le contrôle des données. Si l'on peut remplacer le nom de l'entreprise par un autre sans rien changer, la stratégie n'en est pas une.

## 9.3 La faire tenir sur une page

Le document complet peut compter quinze pages. La version qui circule en compte une, car c'est la seule qui sera lue, citée et opposée à quelqu'un pendant un arbitrage. L'annexe B en donne un modèle. Elle contient l'obstacle, la ligne directrice, quatre à six actions, trois résultats vérifiables avec leur date, et les renoncements.

On la relit à voix haute devant une personne extérieure au métier. Chaque mot qu'elle demande d'expliquer doit disparaître ou être remplacé.

## 9.4 L'accrocher à la stratégie de l'entreprise

La sécurité sert un projet qui n'est pas le sien. Ardelane prévoit d'ouvrir un service de maintenance à distance de ses machines chez les clients, qui doit rapporter 30 M€ par an. Ce service est impossible sans accès sécurisés et sans surveillance. Sofia Renard place donc une partie de ses actions sous ce projet, avec l'accord du directeur commercial. Elle obtient un allié, un financement et une échéance que personne n'osera repousser.

L'inverse est un signal d'alarme. Si aucune action ne se rattache à un projet de l'entreprise, soit la stratégie de sécurité a été écrite seule dans un bureau, soit personne n'a communiqué la stratégie de l'entreprise à la sécurité.

[^c9-rumelt]: Richard Rumelt, [The perils of bad strategy](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/the-perils-of-bad-strategy), *McKinsey Quarterly*, juin 2011 ; idées développées dans son livre *Good Strategy Bad Strategy* (2011).

---
