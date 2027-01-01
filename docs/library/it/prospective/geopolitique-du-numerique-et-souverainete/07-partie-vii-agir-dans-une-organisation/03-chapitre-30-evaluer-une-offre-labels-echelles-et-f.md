---
title: 'Chapitre 30 — Évaluer une offre : labels, échelles et façades'
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 30.1 La souveraineté de façade

L'expression anglaise *sovereignty washing* désigne une offre repeinte en souveraine sans que rien d'important ait changé. Elle fonctionne parce qu'elle répond à une question différente de celle qu'on posait.

| L'argument entendu | Ce qu'il dit vraiment | La question à poser |
|---|---|---|
| « Vos données restent en France » | Le lieu de stockage | Qui peut y accéder, et à quelle loi obéit-il ? |
| « Nous sommes une société française » | Le siège de la filiale | Qui détient le capital, en remontant jusqu'au bout ? |
| « Tout est chiffré » | Une mesure technique | Qui possède les clés ? |
| « Conforme au RGPD » | Une obligation pour tout le monde | Qu'est-ce que cela change face à une injonction étrangère ? |
| « Certifié ISO 27001 » | Une gestion organisée de la sécurité | Sur quel périmètre ? Rien sur le droit applicable |
| « Basé sur de l'open source » | Une partie du code est libre | Puis-je exporter et redémarrer ailleurs, sans vous ? |

Le vendeur ment rarement. Il laisse l'acheteur compléter.

## 30.2 SecNumCloud : ce que garantit la qualification française

**SecNumCloud** est un référentiel de l'ANSSI, créé en 2014 et actuellement en version 3.2. Un évaluateur indépendant vérifie environ 1 200 points. Trois familles d'exigences se complètent : la sécurité technique, l'organisation, et la protection juridique contre les lois étrangères, avec un siège européen et des limites sur la part de capital détenue par des actionnaires non européens.

Trois précautions de lecture.

**La qualification porte sur une offre précise.** Une entreprise peut avoir une offre qualifiée et dix qui ne le sont pas. Il faut vérifier le nom exact dans la liste publiée par l'ANSSI.

**Elle protège de l'accès et de la coupure sur ordre.** Le directeur général de l'agence l'a rappelé en janvier 2026 : le prestataire européen n'est pas tenu de donner suite à une injonction étrangère.

**Elle ne supprime pas la dépendance technologique.** Le même texte précise qu'aucune offre ne maîtrise en Europe la totalité de ses composants et de ses logiciels, et qu'une offre « hybride », bâtie sur la technologie d'un géant américain, y est sans doute plus exposée[^c30-bdt-label]. C'est dit par le responsable du label lui-même : on peut lui faire confiance sur ce qu'il garantit comme sur ce qu'il ne garantit pas.

## 30.3 L'échelle de la Commission et le projet CADA

Pour ses propres achats, la Commission note les offres selon huit familles de critères, de la stratégie à l'environnement, et attribue un niveau d'assurance nommé **SEAL**, de 0 (aucune souveraineté) à 4 (souveraineté complète). Le niveau 2 correspond à la maîtrise des données, le niveau 3 à une autonomie technologique large[^c30-ec-seal].

Le projet CADA reprend l'idée et l'ouvre à tous, avec quatre niveaux légaux. Voici l'esprit de chacun dans la proposition de juin 2026[^c30-cada-annex].

| Niveau | En une phrase | Vérifié par |
|---|---|---|
| **1** | Fournisseur établi dans l'Union, données et infrastructures dans l'Union | Déclaration du fournisseur |
| **2** | En plus : personnel dans l'Union, sécurité certifiée ; s'il est sous contrôle étranger, il doit prouver qu'il peut refuser un accès et éviter une coupure | Auditeur |
| **3** | En plus : pas de contrôle par un pays tiers, sauf pays reconnu par la Commission ; personnel citoyen de l'Union | Auditeur |
| **4** | En plus : aucun contrôle effectif d'un pays tiers sur les composants logiciels | Auditeur |

![L'échelle de souveraineté du cloud proposée par la Commission](../../../../assets/geopolitique-du-numerique-et-souverainete-niveaux-cada.svg){ width="820" }

Le matériel reste hors du champ à tous les niveaux. Les auteurs du texte ont préféré cette franchise à une exigence que personne ne pourrait remplir.

## 30.4 L'indice de résilience numérique

Lancé à Bercy le 26 janvier 2026, l'**indice de résilience numérique** (IRN) regarde l'autre côté : l'organisation qui achète, au lieu du fournisseur. Il couvre huit dimensions (stratégie, économie et droit, données et IA, opérations, chaîne d'approvisionnement, technologie, sécurité, environnement) et s'applique système par système. La note récompense la preuve : rien sans élément, un peu pour une démarche documentée, davantage pour des moyens déployés, le maximum pour un résultat démontré[^c30-bdt-irn].

Son intérêt est de donner une langue commune aux achats, au juridique et à l'informatique. Sa limite est celle de toute autoévaluation. Un bilan publié en juin 2026 relevait qu'aucune donnée publique ne permettait encore d'affirmer qu'il ait modifié les choix des entreprises[^c30-ti-irn].

## 30.5 Choisir le bon outil

| Vous voulez… | Regardez… |
|---|---|
| Héberger des données sensibles de l'État | La qualification SecNumCloud, obligatoire dans certains cas |
| Comparer des offres de cloud | Les huit familles de critères de la Commission |
| Mesurer votre propre dépendance | L'IRN, ou la grille du chapitre 29 |
| Vérifier la sécurité de base d'un prestataire | ISO 27001, avec son périmètre |
| Savoir si vous pourrez partir | Aucun label : faites l'essai (chapitre 33) |

> **À retenir.** Un argument de vente répond souvent à une autre question que la vôtre. SecNumCloud protège des lois étrangères et de la coupure sur ordre, sans effacer la dépendance technologique. L'échelle CADA est une proposition à quatre niveaux. Aucun label ne garantit que vous saurez partir.

[^c30-bdt-label]: [Banque des Territoires, « L'Anssi défend la solidité du label SecNumCloud », 13 janvier 2026](https://www.banquedesterritoires.fr/souverainete-numerique-lanssi-defend-la-solidite-du-label-secnumcloud).
[^c30-ec-seal]: [Commission européenne, « Sovereign Cloud Framework explained », 1er juin 2026](https://commission.europa.eu/news-and-media/news/sovereign-cloud-framework-explained-2026-06-01_en).
[^c30-cada-annex]: [Commission européenne, annexes de la proposition de Cloud and AI Development Act, ST 10104/2026 ADD 1](https://data.consilium.europa.eu/doc/document/ST-10104-2026-ADD-1/en/pdf).
[^c30-bdt-irn]: [Banque des Territoires, sur l'indice de résilience numérique, janvier 2026](https://www.banquedesterritoires.fr/souverainete-numerique-mesurer-les-dependances-pour-inciter-passer-laction).
[^c30-ti-irn]: [Techniques de l'ingénieur, « Un référentiel pour cartographier les dépendances numériques critiques », 19 juin 2026](https://www.techniques-ingenieur.fr/actualite/articles/un-referentiel-pour-cartographier-les-dependances-numeriques-critiques-160104/).

---
