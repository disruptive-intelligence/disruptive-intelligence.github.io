---
title: Chapitre 44 — Menaces et modes opératoires de captation
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome III, Protéger et conquérir.md
note: Intelligence économique — Tome III, Protéger et conquérir
up:
- - Intelligence économique — Tome III, Protéger et conquérir
  - ../index.md
- - 'Partie VII — Protéger : garder ce qui a de la valeur'
  - index.md
---

Il faut comprendre comment un patrimoine se capte pour détecter la manœuvre et s'en protéger. L'image de l'espion qui photographie des plans la nuit est trompeuse. L'essentiel passe par des voies ordinaires : un recrutement, un contrat, une prise de participation.

## 44.1 Ce que disent les chiffres

**Dans l'économie civile**, plus de la moitié des quelque 800 alertes traitées par le SISSE en 2025 concernaient un rachat ou une prise de participation, et un tiers une captation de savoir-faire.[^ie-alertes]

**Dans la défense**, la DRSD relève 500 à 550 atteintes par an. Plus d'un tiers sont **humaines**, et un tiers touchent l'aéronautique et le spatial.[^ie-drsd]

**La leçon** vaut pour toutes les entreprises. L'attaque informatique attire l'attention, et les budgets, mais le carnet de chèques et la conversation font une grande part du travail. Un dispositif de protection qui se limite au système d'information laisse donc ouvertes les portes les plus empruntées.

## 44.2 Les sept voies

On peut ranger les modes opératoires en sept voies. Chacune a sa méthode, et chacune laisse un signal qu'il est possible d'apprendre à voir.

| Voie | Comment | Signal d'alerte |
|---|---|---|
| **Cyber** | Intrusion chez la cible, ou chez son sous-traitant | Accès inhabituels aux données de R&D |
| **Humaine** | Approche d'un salarié, conférence payée, stagiaire orienté | Curiosité hors périmètre, contacts non déclarés |
| **Physique** | Visite, vol ciblé, écoute, photo | Seul l'ordinateur de la R&D a été volé |
| **Débauchage** | Offres groupées sur une même compétence | Deux seniors contactés la même semaine |
| **Partenariat** | Coentreprise, codéveloppement, sous-traitance | Le partenaire demande plus que le contrat |
| **Capital** | Participation, rachat, créances, activisme | Investisseur pressé, bénéficiaire flou |
| **Droit** | Audit, contentieux, enquête étrangère (Ch.67) | Demande de documents sans rapport avec l'objet |

**L'espionnage industriel** recouvre les trois premières. Sa forme **cyber** est l'intrusion : des groupes comme APT10, APT40 ou APT41 visent la recherche et l'industrie, souvent en passant par un prestataire moins bien défendu que sa cible. Les cours CTI et APT leur sont consacrés. Sa forme **humaine** passe par l'approche d'employés clés par un service étranger, les programmes de recrutement de talents, les collaborations académiques instrumentalisées, les stagiaires positionnés ou les visiteurs trop intéressés. Sa forme **physique** existe toujours : écoute de réunions, vol de documents, photos d'installations, intrusion dans les locaux.

La menace peut aussi venir de l'**intérieur**. Dans l'affaire du motoriste français (Ch.10), un salarié du site chinois est accusé d'avoir branché lui-même le maliciel, et le responsable informatique local d'avoir protégé l'opération. La confiance accordée à une filiale fait partie du périmètre à défendre.

**Le débauchage ciblé** est le recrutement coordonné d'experts clés par un concurrent ou par un État. Recruter chez un concurrent n'est pas illégal en soi, puisque la liberté du travail est un principe fondamental. Le débauchage devient fautif s'il est **massif ou déloyal** et désorganise l'entreprise, ou s'il sert à récupérer un secret. La DGSI a décrit le cas d'une entreprise française qui, après avoir refusé **deux offres de rachat** d'un concurrent étranger, a subi une campagne de débauchage par cabinets interposés.[^ie-debauchage] Ce qui ne s'achète pas en bloc s'achète par morceaux.

**La captation par les partenariats** est plus lente et plus difficile à reconnaître, parce qu'elle commence par une bonne nouvelle. Dans une coentreprise, le partenaire apprend, puis reproduit. Dans un codéveloppement, les résultats sont communs, mais l'un des deux les exploite plus vite et plus agressivement. Le sous-traitant réutilise le savoir-faire pour un concurrent. La publication commune d'une collaboration de recherche divulgue ce qui aurait dû être breveté. L'acquisition, enfin, permet de racheter l'entreprise, de transférer la technologie, puis de fermer le site.

**Le capital** est la voie la plus fréquente. L'OPA hostile en est la forme visible, et la plus rare (Ch.75). D'autres sont plus discrètes : une participation minoritaire avec un siège au conseil, un prêt convertible, le rachat de la **dette**, l'entrée chez un fournisseur unique. Le siège au conseil mérite une attention particulière, car il donne accès à toute la stratégie sans donner le contrôle, donc sans alerter.

**Le droit**, enfin, sert aussi à obtenir des documents. Un audit, un contentieux ou une enquête étrangère obligent à communiquer ce qu'aucun concurrent n'aurait osé demander. Le chapitre 67 traite de ce *lawfare*.

## 44.3 Une manœuvre combine les voies

```mermaid
flowchart LR
    A["Repérer<br/>brevets, salons,<br/>LinkedIn"] --> B["Approcher<br/>conférence,<br/>partenariat"]
    B --> C["Fragiliser<br/>article, litige,<br/>débauchage"]
    C --> D["Entrer<br/>capital, dette,<br/>filiale"]
    D --> E["Transférer<br/>savoir-faire,<br/>équipes"]
```


Aucune de ces étapes n'est forcément illégale. C'est **l'enchaînement** qui fait la captation, et c'est pour cela qu'elle échappe à ceux qui regardent les événements un par un : le service juridique voit un litige, les ressources humaines voient deux départs, la direction financière voit un investisseur. Personne ne voit la manœuvre.

Plus on détecte à gauche du schéma, moins cela coûte. Une approche repérée sur un salon se règle par une conversation. À la dernière étape, il ne reste que le contentieux. La guerre informationnelle, qui sert souvent à fragiliser la cible avant l'entrée au capital, est traitée au chapitre 63.

## 44.4 Ce que la DGSI a raconté en 2026

Chaque « flash ingérence » de la DGSI décrit des affaires réelles, rendues anonymes. Les huit numéros de 2026 forment un bon tableau des méthodes du moment.[^ie-flash26]

| Thème | Ce qui s'est passé | La leçon |
|---|---|---|
| **Séjours à l'étranger** (février) | Chercheurs interrogés, téléphone manipulé à la douane | Voir 29.3 et 45.3 |
| **Applications étrangères** (avril) | Des outils du quotidien collectent plus qu'on ne le croit | Choisir les outils avant qu'ils s'imposent |
| **Audits étrangers** (mai) | Un pays fournisseur exige, pour une licence, le détail du procédé ; les livraisons s'arrêtent pendant l'audit | Décider **avant** ce que l'on refusera de montrer |
| **Recherche** (juin) | Un chercheur crée un centre concurrent à l'étranger sans le dire | Voir le chapitre 48 |
| **Modes opératoires** (août) | Une société française est rachetée, puis liquidée ; ses brevets passent à une autre filiale du groupe | Écrire le sort des brevets dans l'acte de vente |
| **Cadeaux** (septembre) | Des objets identiques n'ont pas le même poids ; deux clés USB sur cinq sont piégées | Tout cadeau passe par la sûreté |
| **Infrastructures critiques** (novembre) | Drones de nuit au-dessus d'un site, incendie suivi de deux inondations, composants sectionnés | Noter, conserver, porter plainte, signaler |
| **Outils de développement** (décembre) | Un dépôt de code rendu public par erreur est copié en quelques heures par une université étrangère | Réglages et départs à surveiller |

Trois enseignements se dégagent de l'ensemble.

**L'occasion compte autant que l'intention.** L'université étrangère n'a rien piraté. Elle surveillait le compte de l'institut et a pris ce qui s'est ouvert. Une bonne partie de la captation consiste à attendre une erreur.

**La générosité excessive est un signal.** Un fournisseur livre gratuitement plus du double de la commande, puis invite le responsable commercial à son siège. Le dirigeant a tout renvoyé. Il a bien fait : la dépendance commence souvent par un cadeau.

**Le départ d'un salarié est un moment critique.** Dans une start-up, un démissionnaire avait exporté le gestionnaire de mots de passe avant de rejoindre un concurrent étranger. Changer les mots de passe partagés le jour d'un départ prend une heure.

[^ie-alertes]: SISSE, [Présentation de la doctrine de sécurité économique](https://www.entreprises.gouv.fr/files/files/Publications/2026/autres-publications/202609-doctrine-securite-economique.pdf), septembre 2026.
[^ie-drsd]: Assemblée nationale, [rapport d'information n° 1757](https://questions.assemblee-nationale.fr/dyn/docs/RINFANR5L17B1757.raw), juillet 2025.
[^ie-debauchage]: LégiSocial, [La DGSI alerte sur les risques de débauchage](https://www.legisocial.fr/actualites-sociales/6470-dgsi-alerte-entreprises-francaises-risques-debauchage-societes-etrangeres.html), d'après un flash ingérence de la DGSI.
[^ie-flash26]: DGSI, [Conseils aux entreprises : flash ingérence](https://www.dgsi.interieur.gouv.fr/dgsi-a-vos-cotes/contre-espionnage/conseils-aux-entreprises-flash-ingerence), numéros 118 à 125, février à décembre 2026.
