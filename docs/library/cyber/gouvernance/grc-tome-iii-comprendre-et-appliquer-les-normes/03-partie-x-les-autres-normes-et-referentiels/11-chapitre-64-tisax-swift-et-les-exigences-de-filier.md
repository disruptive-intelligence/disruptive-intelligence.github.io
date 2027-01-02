---
title: Chapitre 64 — TISAX, SWIFT et les exigences de filière
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Certaines filières en ont eu assez d'attendre la loi. Elles ont écrit leurs propres règles, et elles les imposent à leurs fournisseurs. On ne les choisit pas. Elles arrivent avec le client.

## 64.1 TISAX, le passeport de l'automobile

**TISAX** permet aux acteurs de l'automobile de partager les résultats d'une évaluation de sécurité, au lieu d'auditer chacun de leurs fournisseurs séparément. Il est géré par l'association **ENX**. Le contenu vient du catalogue **ISA**, proche d'ISO 27001, avec des questions propres au métier, comme la protection des prototypes.

Trois niveaux d'évaluation existent. Le premier est une simple auto-évaluation, sans valeur pour les partenaires. Le deuxième repose sur un contrôle de plausibilité, en général à distance. Le troisième comprend une vérification approfondie sur site. Le client indique le ou les **labels** qu'il attend. On en obtient un pour trois ans au plus.

Le catalogue vient de changer de rythme. Depuis le 1er janvier 2027, les évaluations nouvellement commandées utilisent **ISA2027**. Chaque année, une édition paraîtra en été et s'appliquera au 1er janvier suivant. Les labels déjà obtenus gardent leur durée de validité[^c64-enx]. Plus de 21 000 sites ont été évalués depuis 2016.

Pour un fournisseur déjà certifié ISO 27001, l'écart est modéré. Il faut surtout traiter les thèmes automobiles, et accepter une logique de **maturité** : on juge la façon dont le processus est conduit, pas seulement son existence.

## 64.2 SWIFT, la sécurité des virements

Le réseau **SWIFT** transporte les ordres de virement entre banques. En février 2016, des attaquants ont utilisé l'accès de la banque centrale du Bangladesh pour tenter de détourner près d'un milliard de dollars. 81 millions ont disparu aux Philippines. Le réseau central n'avait pas été percé. Le maillon faible était chez le client.

SWIFT a donc imposé à ses utilisateurs un cadre de contrôles et une **attestation annuelle**, appuyée sur une évaluation indépendante. L'édition 2027 comporte 32 contrôles, dont 26 obligatoires, et s'applique aux attestations du second semestre 2027[^c64-swift]. Elle insiste sur les coffres de secrets et de clés, désormais compris dans le périmètre de la plupart des contrôles obligatoires.

Une grande entreprise non bancaire peut être concernée, si elle se connecte directement pour gérer sa trésorerie. Beaucoup de RSSI l'apprennent par le trésorier, en décembre.

## 64.3 D'autres filières

Le spatial, l'aéronautique, la pharmacie, le jeu en ligne et l'énergie ont aussi leurs référentiels ou leurs questionnaires communs. En pharmacie, par exemple, les **bonnes pratiques de fabrication** exigent l'intégrité des données : pouvoir démontrer qu'un résultat d'analyse n'a pas été modifié. La sécurité y est au service de la qualité du médicament.

## 64.4 La bonne façon de répondre

Une entreprise qui reçoit six référentiels est tentée d'ouvrir six projets. Elle s'épuise. La méthode tient en quatre gestes.

Lire d'abord le contrat : quel niveau, quel périmètre, quelle date ? Comparer ensuite avec ce que l'on fait déjà, à l'aide d'une matrice unique (chapitre 91). Traiter seulement l'écart. Et négocier le reste. Un client exige parfois un niveau élevé par habitude, alors que vous ne touchez aucune donnée sensible. Une question polie, appuyée sur des faits, fait souvent baisser l'exigence.

[^c64-enx]: ENX, [10 Years of TISAX – VDA ISA2027 Released](https://enx.com/news/ISA2027), 1er juillet 2026.
[^c64-swift]: usd AG, [SWIFT CSCF v2027: the most important changes](https://www.usd.de/en/swift-cscfv2027-the-most-important-changes/) ; Swift, [Understand the controls](https://www.swift.com/myswift/customer-security-programme/understand-controls?tl=en).
