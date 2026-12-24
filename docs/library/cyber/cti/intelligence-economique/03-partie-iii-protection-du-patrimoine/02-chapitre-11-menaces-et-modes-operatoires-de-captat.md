---
title: Chapitre 11 — Menaces et modes opératoires de captation
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique.md
note: Intelligence économique
up:
- - Intelligence économique
  - ../index.md
- - Partie III — Protection du patrimoine
  - index.md
---

Comprendre comment on capte un patrimoine, pour le détecter et s'en protéger.

## 11.1 Ce que disent les chiffres

- **Dans l'économie civile** : en 2025, plus de la moitié des quelque 800 alertes traitées par le SISSE concernaient un rachat ou une prise de participation, un tiers une captation de savoir-faire.[^ie-alertes]
- **Dans la défense** : 500 à 550 atteintes par an relevées par la DRSD ; plus d'un tiers sont **humaines**, un tiers touchent l'aéronautique et le spatial.[^ie-drsd]
- **La leçon** : l'attaque informatique attire l'attention, mais le carnet de chèques et la conversation font une grande part du travail.

## 11.2 Les sept voies

| Voie | Comment | Signal d'alerte |
|---|---|---|
| **Cyber** | Intrusion chez la cible, ou chez son sous-traitant | Accès inhabituels aux données de R&D |
| **Humaine** | Approche d'un salarié, conférence payée, stagiaire orienté | Curiosité hors périmètre, contacts non déclarés |
| **Physique** | Visite, vol ciblé, écoute, photo | Seul l'ordinateur de la R&D a été volé |
| **Débauchage** | Offres groupées sur une même compétence | Deux seniors contactés la même semaine |
| **Partenariat** | Coentreprise, codéveloppement, sous-traitance | Le partenaire demande plus que le contrat |
| **Capital** | Participation, rachat, créances, activisme | Investisseur pressé, bénéficiaire flou |
| **Droit** | Audit, contentieux, enquête étrangère (Ch.22) | Demande de documents sans rapport avec l'objet |

**Espionnage industriel**

- **Cyber** : des groupes comme APT10, APT40 ou APT41 visent la recherche et l'industrie, souvent en passant par un prestataire. Voir les cours CTI et APT.
- **Humain** : approche par un service étranger, programmes de recrutement de talents, collaborations académiques instrumentalisées, stagiaires positionnés, visiteurs trop intéressés.
- **Physique** : écoute de réunions, vol de documents, photos d'installations, intrusion.
- **Interne** : dans l'affaire du motoriste français (2.4), un salarié du site chinois est accusé d'avoir branché lui-même le maliciel, et le responsable informatique local d'avoir protégé l'opération. La confiance accordée à une filiale fait partie du périmètre à défendre.

**Débauchage ciblé**

- Recruter chez un concurrent est licite : la liberté du travail est un principe fondamental.
- Le débauchage devient fautif s'il est **massif ou déloyal** et désorganise l'entreprise, ou s'il sert à récupérer un secret.
- La DGSI a décrit le cas d'une entreprise française qui, après avoir refusé **deux offres de rachat** d'un concurrent étranger, a subi une campagne de débauchage par cabinets interposés.[^ie-debauchage] Ce qui ne s'achète pas en bloc s'achète par morceaux.

**Captation par les partenariats**

- **Coentreprise** : le partenaire apprend, puis reproduit.
- **Codéveloppement** : les résultats sont communs, l'un les exploite plus vite.
- **Sous-traitance** : le savoir-faire est réutilisé pour un concurrent.
- **Acquisition** : on rachète l'entreprise, puis on transfère la technologie et on ferme le site.
- **Collaboration de recherche** : la publication commune divulgue ce qui aurait dû être breveté.

**Capital**

- L'OPA hostile est la forme visible, et la plus rare (Ch.29).
- Plus discrets : une participation minoritaire avec un siège au conseil, un prêt convertible, le rachat de la **dette**, l'entrée chez un fournisseur unique.

## 11.3 Une manœuvre combine les voies

```mermaid
flowchart LR
    A["Repérer<br/>brevets, salons,<br/>LinkedIn"] --> B["Approcher<br/>conférence,<br/>partenariat"]
    B --> C["Fragiliser<br/>article, litige,<br/>débauchage"]
    C --> D["Entrer<br/>capital, dette,<br/>filiale"]
    D --> E["Transférer<br/>savoir-faire,<br/>équipes"]
```


- Aucune étape n'est forcément illégale. C'est **l'enchaînement** qui fait la captation.
- Plus on détecte à gauche, moins cela coûte. À la dernière étape, il ne reste que le contentieux.
- **Guerre informationnelle** : la déstabilisation de la réputation est traitée au Ch.21.

[^ie-alertes]: SISSE, [Présentation de la doctrine de sécurité économique](https://www.entreprises.gouv.fr/files/files/Publications/2026/autres-publications/202609-doctrine-securite-economique.pdf), septembre 2026.
[^ie-drsd]: Assemblée nationale, [rapport d'information n° 1757](https://questions.assemblee-nationale.fr/dyn/docs/RINFANR5L17B1757.raw), juillet 2025.
[^ie-debauchage]: LégiSocial, [La DGSI alerte sur les risques de débauchage](https://www.legisocial.fr/actualites-sociales/6470-dgsi-alerte-entreprises-francaises-risques-debauchage-societes-etrangeres.html), d'après un flash ingérence de la DGSI.

---
