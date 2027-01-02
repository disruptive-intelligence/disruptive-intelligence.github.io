---
title: Chapitre 90 — Sécurité contractuelle et juridique
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIV — Numérique, droit pénal et étranger
  - index.md
---

*Ce chapitre traite de la dimension juridique et contractuelle de la sécurité : les clauses, les responsabilités, les accords de confidentialité. L'évaluation et la surveillance des tiers sont au Ch.98.*

## 90.1 Les clauses qui comptent

Un contrat signé sans exigence de sécurité ne se rattrape pas : après la signature, chaque demande devient un avenant payant. Les clauses se négocient donc pendant la consultation, quand le fournisseur a encore envie de plaire.

| Clause | Ce qu'elle doit préciser | Formulation à éviter |
|---|---|---|
| Plan d'assurance sécurité (PAS) | Les mesures techniques et organisationnelles, annexées et opposables | « Le prestataire respecte les règles de l'art » |
| Notification d'incident | Un délai en heures, un canal, un contenu minimal, y compris en cas de simple suspicion | « Dans les meilleurs délais » |
| Correctifs | Un délai par niveau de gravité, et ce qui se passe s'il est dépassé | « Mises à jour régulières » |
| Droit d'audit | La fréquence, le préavis, la prise en charge, l'accès aux rapports existants | Audit « sous réserve d'accord » |
| Sous-traitance en cascade | L'autorisation préalable, la liste tenue à jour, les mêmes obligations | Silence du contrat |
| Accès au système du client | Comptes nominatifs, MFA, journalisation, coupure en fin de mission | « Accès selon les besoins » |
| Localisation et droit applicable | Pays de stockage, de support et d'administration | « En Europe » sans autre précision |
| Réversibilité | Format, délai, coût, assistance, destruction attestée | « Restitution des données » |
| Article 28 du RGPD | Objet, durée, nature des données, instructions, assistance, sort des données | Renvoi à une politique en ligne modifiable |

Le délai de notification se calcule à partir de ses propres obligations. Si l'organisation doit prévenir l'ANSSI en 24 heures, un prestataire qui l'informe en 72 heures la met en faute. Un contrat raisonnable demande une première alerte sous 12 ou 24 heures, même incomplète.

Le **plan d'assurance sécurité** mérite un soin particulier. Il répond, point par point, aux exigences du client et devient une annexe du contrat. Un bon PAS dit qui fait quoi, nomme un correspondant, décrit les comptes d'accès et prévoit une réunion de suivi. Un PAS qui recopie une plaquette commerciale ne protège personne.

## 90.2 La responsabilité en cas d'incident

La **responsabilité contractuelle** joue entre les parties : si le prestataire n'a pas respecté le PAS et que ce manquement a causé un dommage, il peut devoir des dommages et intérêts, dans la limite des plafonds prévus. On lit donc ces plafonds avant de signer. Un plafond égal à trois mois d'abonnement ne couvrira jamais une fuite massive ; on peut négocier un plafond plus élevé pour les atteintes aux données.

La **responsabilité délictuelle** joue à l'égard des tiers qui n'ont pas de contrat avec l'organisation, sur le terrain de la faute ou de la négligence. S'y ajoutent la **responsabilité administrative**, avec les sanctions de la CNIL et des autorités, et parfois la **responsabilité pénale**.

Une distinction aide à comprendre ce que l'on risque. En matière de sécurité, l'obligation est en général **de moyens** : personne ne peut promettre qu'il n'y aura pas d'attaque, mais il faut pouvoir montrer que l'on a pris les mesures appropriées. D'autres obligations sont **de résultat** : notifier dans les 72 heures, tenir un registre, disposer d'un contrat de sous-traitance. Les secondes ne laissent aucune place à l'appréciation, et leur manquement se constate en un coup d'œil.

La PSSI, les comptes rendus de comité, les plans d'action et les audits deviennent alors des preuves de diligence. Un juge ou une autorité cherche à savoir ce que l'organisation savait, ce qu'elle a décidé et ce qu'elle a fait. Une PSSI non appliquée se retourne contre son auteur : elle prouve qu'il connaissait la règle. En matière de préjudice, la personne qui se plaint d'un manquement au RGPD doit, elle, démontrer le dommage subi : la Cour de cassation l'a rappelé dans un arrêt du 24 juin 2026 (chambre sociale, n° 24-22.792).

## 90.3 Les accords de confidentialité

Un accord de confidentialité (NDA) se signe **avant** toute discussion qui conduit à révéler des informations sensibles : partenariat, appel d'offres, audit, rachat. Il définit les informations concernées, la durée, les exceptions (ce qui est déjà public ou connu), les personnes autorisées, le sort des documents à la fin et les conséquences d'une violation.

Deux faiblesses reviennent souvent. La définition est si large (« toute information échangée ») qu'elle devient difficile à faire respecter. Ou bien l'accord existe, mais les documents transmis ne portent aucune mention, et l'on ne sait plus lesquels étaient couverts. Marquer un document prend trois secondes et change la suite. Cette discipline rejoint le secret des affaires, qui n'est protégé par la loi que si son détenteur a pris des « mesures de protection raisonnables » (cours Intelligence économique).

## 90.4 La propriété intellectuelle dans les contrats de développement

Beaucoup de clients croient posséder le logiciel qu'ils ont payé. En droit français, c'est faux par défaut. L'auteur, donc en général le prestataire, garde ses droits tant qu'une **cession écrite** ne les transfère pas, en précisant les droits cédés, leur étendue, le territoire, la durée et la destination. Payer une prestation ne vaut pas cession.

Il existe une exception importante : les logiciels créés par des salariés dans l'exercice de leurs fonctions appartiennent à l'employeur, sauf accord contraire. Les stagiaires n'étaient pas couverts par cette règle ; depuis la fin de 2021, elle s'étend sous conditions aux personnes accueillies par une structure de recherche. Dans le doute, on signe une cession.

Pour la sécurité, le contrat prévoit aussi l'accès au code source ou son dépôt chez un tiers de confiance, la liste des composants réutilisés avec leurs licences, la correction des vulnérabilités après la livraison et sa durée. Un logiciel dont personne ne peut corriger les défauts est une dette, même quand il fonctionne.

## 90.5 Négocier quand on n'est pas en position de force

Une PME ne fera pas modifier les conditions générales d'un grand fournisseur de cloud. Elle garde pourtant des moyens d'action. Elle peut **choisir l'offre** : beaucoup d'éditeurs réservent la journalisation, la localisation ou un avenant de protection des données à une formule professionnelle dont le surcoût est modeste. Elle peut **lire ce qui existe déjà**, car l'engagement recherché figure souvent dans un document annexe que personne n'a demandé. Elle peut **réduire ce qu'elle confie**, en chiffrant avant l'envoi ou en excluant les données sensibles. Elle peut enfin **écrire le risque résiduel** et le faire accepter.

Le rapport de force s'inverse avec un prestataire local de taille comparable. On lui demande alors peu de choses, mais vérifiables : un délai d'alerte, des comptes nominatifs, un test de restauration, une liste de sous-traitants, une aide chiffrée au départ. Cinq engagements tenus protègent davantage qu'un contrat de soixante pages que le prestataire a signé sans le lire.

Une clause sans conséquence reste un souhait. Une **pénalité** modérée et automatique, par exemple un pourcentage de la facture mensuelle au-delà du délai, s'applique réellement. Une pénalité énorme et laissée à l'appréciation des juristes ne s'applique jamais.
