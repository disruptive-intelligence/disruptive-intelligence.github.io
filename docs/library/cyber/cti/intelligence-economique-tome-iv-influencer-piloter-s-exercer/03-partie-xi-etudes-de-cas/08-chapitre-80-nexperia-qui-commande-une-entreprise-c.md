---
title: 'Chapitre 80 — Nexperia : qui commande une entreprise coupée en deux ?'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome IV, Influencer, piloter, s'exercer.md
note: Intelligence économique — Tome IV, Influencer, piloter, s'exercer
up:
- - Intelligence économique — Tome IV, Influencer, piloter, s'exercer
  - ../index.md
- - Partie XI — Études de cas
  - index.md
---

Nexperia fabrique des composants électroniques simples, à quelques centimes pièce. On en trouve des centaines dans une voiture. En octobre 2025, ils manquent, et des constructeurs européens préparent l'arrêt de leurs chaînes. L'affaire montre qu'un État peut tenir le siège d'une entreprise, et un autre ses usines.

## 80.1 Les acteurs

- **Nexperia**, à Nimègue, aux Pays-Bas. Ancienne activité de Philips, puis de NXP.
- **Wingtech**, groupe chinois coté, propriétaire depuis 2019. Inscrit fin 2024 sur la liste des entités soumises aux restrictions américaines.
- **Dongguan**, en Chine, où une grande partie des puces fabriquées en Europe est découpée, testée et mise en boîtier.
- **Trois États** : Pays-Bas, Chine, États-Unis.

## 80.2 La chronologie

| Date | Fait |
|---|---|
| **Fin septembre 2025** | Washington étend ses restrictions aux filiales détenues à 50 % ou plus par des sociétés listées |
| **30 septembre** | Le gouvernement néerlandais invoque une loi de 1952, jamais utilisée ainsi, pour pouvoir bloquer les décisions de Nexperia |
| **Octobre** | La Chambre des entreprises d'Amsterdam suspend le dirigeant chinois et confie les actions à un administrateur |
| **Octobre** | Pékin bloque les exportations depuis les usines chinoises de Nexperia. La pénurie menace l'automobile |
| **Novembre** | Après des discussions entre États, la Chine assouplit, et La Haye suspend son ordre |
| **11 février 2026** | La Chambre ordonne une enquête sur la gestion et maintient les mesures |
| **2 novembre 2026** | Un tribunal de Dongguan rend une décision favorable à Wingtech |
| **11 novembre 2026** | La Chambre d'Amsterdam ordonne à Wingtech de ne pas gêner l'entreprise et confirme que ses administrateurs peuvent chercher de **nouveaux investisseurs** |

*Sources : enquête de février,[^ie-nexenq] suspension de l'ordre,[^ie-nexsus] décisions de novembre 2026.[^ie-nexnov] Wingtech conteste ces mesures. Au 2 janvier 2027, l'affaire n'est pas terminée.*

## 80.3 L'erreur de calcul

La Haye voyait un problème de **gouvernance** : un propriétaire soupçonné de déplacer de la technologie et de l'argent hors d'Europe. Son droit lui permettait d'agir, et il a agi.

Pékin a répondu sur un autre terrain, la **chaîne de production**. Une plaquette gravée à Hambourg ne sert à rien tant qu'elle n'a pas été découpée et mise en boîtier. Or cette étape, la moins noble et la moins rentable, était en Chine.

```mermaid
flowchart LR
    A[Siège<br/>Nimègue] --> B[Gravure<br/>Hambourg,<br/>Manchester]
    B --> C[Découpe, test,<br/>mise en boîtier<br/>surtout Dongguan]
    C --> D[Équipementier<br/>automobile]
    D --> E[Constructeur]
    P[Pays-Bas<br/>contrôlent le droit] -.-> A
    Q[Chine<br/>contrôle le passage] -.-> C
```


*L'État néerlandais tenait le haut de la chaîne, la Chine son milieu. La voiture, elle, a besoin de toute la chaîne.*

On peut avoir raison en droit et perdre le rapport de force. On peut aussi agir correctement et oublier d'appeler, la veille, les clients qui vont en souffrir.

## 80.4 Les constructeurs, victimes et responsables

Beaucoup ignoraient leur dépendance. Ils achètent un boîtier électronique à un équipementier, qui achète une carte, sur laquelle se trouvent des diodes à deux centimes. Personne n'avait noté le nom du fabricant.

Remplacer la diode n'est pas difficile. La **faire accepter** l'est : dans l'automobile, changer un composant exige des essais pendant des mois. C'est l'exemple parfait du produit bon marché, non stratégique, et indispensable (chapitre 18).

## 80.5 Lire l'affaire avec prudence

Deux récits s'opposent. Pour l'un, l'Europe a enfin protégé une technologie. Pour l'autre, elle a cédé à une demande américaine et saisi le bien d'autrui. Les documents judiciaires montrent que Washington avait évoqué le changement de dirigeant avec La Haye. Ils montrent aussi des reproches précis sur la gestion. Une pression étrangère et une raison propre peuvent coexister.

L'analyste évite d'écrire « nationalisation » : l'État n'est pas devenu propriétaire. Il évite « simple litige d'actionnaires » : trois gouvernements s'en sont mêlés.

## 80.6 Ce qu'une entreprise en retient

1. Faire la carte **jusqu'aux pièces à deux centimes**, pour les vingt produits qui rapportent le plus.
2. Regarder où se fait l'étape la moins prestigieuse.
3. Chercher le nom du propriétaire du fournisseur de son fournisseur.
4. Faire homologuer un deuxième composant avant la crise.
5. Écrire, pour les fournisseurs à actionnaire sensible, le scénario « son État et le nôtre se fâchent ».

[^ie-nexenq]: Caixin Global, [Dutch Court Orders Probe Into Nexperia](https://www.caixinglobal.com/2026-02-12/dutch-court-orders-probe-into-nexperia-keeps-wingtech-frozen-out-102413989.html), 12 février 2026.
[^ie-nexsus]: Tom's Hardware, [Netherlands suspends Nexperia takeover order as China eases export curbs](https://www.tomshardware.com/tech-industry/semiconductors/netherlands-suspends-nexperia-takeover-order-as-china-eases-export-curbs), novembre 2025 ; The Register, [mesures d'octobre 2025](https://theregister.com/2025/10/13/nexperia_special_measures/).
[^ie-nexnov]: Nexperia, [communiqué du 12 novembre 2026](https://www.nexperia.com/about/news-events/press-releases/Statement-from-Nexperia-12-11-26) ; Techzine, [Wingtech appeals ruling in Nexperia dispute](https://www.techzine.eu/news/infrastructure/145833/wingtech-appeals-ruling-in-nexperia-dispute/).
