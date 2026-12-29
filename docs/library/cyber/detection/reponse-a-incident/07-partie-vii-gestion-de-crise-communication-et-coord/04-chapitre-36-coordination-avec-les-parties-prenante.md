---
title: Chapitre 36 — Coordination avec les parties prenantes externes
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VII — Gestion de crise, communication et coordination
  - index.md
---

## 36.1 ANSSI et CERT-FR

L'ANSSI est notifiée dès la confirmation de l'incident sur un OIV (obligation légale). Le CERT-FR peut fournir un appui technique (analyse de malware, partage d'IoC, déploiement d'équipes spécialisées — notamment en environnement OT). La relation est de coopération, pas de contrôle : l'ANSSI aide, elle n'inspecte pas (dans le cadre de la réponse à incident — les inspections sont un processus séparé).

La déclaration se fait dans les délais du chapitre 9, puis on tient l'agence informée. Pour que l'échange soit utile, il faut fournir ce qui est touché, une chronologie, des indicateurs, et un contact réellement joignable jour et nuit. On peut demander en retour les indicateurs connus sur cette menace et des conseils de remédiation.

L'appui direct va en priorité aux opérateurs les plus critiques. Les autres organisations passent par leur CSIRT régional ou sectoriel, ou par [17Cyber](https://17cyber.gouv.fr/). Les documents reçus portent un marquage **TLP** (*Traffic Light Protocol*), qui précise à qui ils peuvent être transmis. Le respecter n'est pas une politesse : un indicateur publié trop tôt prévient l'attaquant, et tarit la source.

## 36.2 Forces de l'ordre

Le dépôt de plainte est recommandé même s'il n'est pas juridiquement obligatoire (sauf pour l'assurance : la loi LOPMI de 2023 conditionne le remboursement du sinistre cyber au dépôt de plainte dans les 72 heures suivant la connaissance de l'atteinte). Le dossier de plainte comprend un rapport technique (chronologie, IoC, dommages), une estimation des préjudices, et les preuves collectées (avec chaîne de custody). L'enquête judiciaire peut apporter des éléments utiles à l'IR (identification de l'attaquant, saisie d'infrastructure, restitution de données), mais elle est longue (mois à années) et son calendrier n'est pas synchronisé avec celui de la réponse technique.

Les enquêteurs peuvent demander une copie des preuves, parfois avant la reconstruction. Il faut donc leur en parler **avant** d'effacer une machine importante. Cela ne retarde pas la reprise si l'on s'y prend tôt : une copie faite le samedi permet de réinstaller le dimanche.

Avant d'appeler ou de se déplacer, préparer :

- [ ] identité de l'organisation et pouvoir de la personne qui dépose plainte ;
- [ ] chronologie d'une page ;
- [ ] note de rançon, adresses, portefeuilles, échantillon ;
- [ ] journaux conservés, avec leurs empreintes ;
- [ ] première estimation du préjudice ;
- [ ] contact technique.

## 36.3 Prestataire PRIS et assureur

Le PRIS est intégré à la cellule technique, sous la coordination de l'IR lead interne. L'assureur est activé dans les conditions du contrat. L'assureur mandatera souvent ses propres experts (forensic, juridique, communication de crise) — il est important de clarifier l'articulation entre les experts de l'assureur et l'équipe IR de l'organisation pour éviter les redondances et les conflits d'intérêts.

Une règle simple évite beaucoup de tensions : un **seul circuit** pour les demandes techniques. Sans cela, le prestataire, l'expert de l'assureur et l'intégrateur habituel demandent la même extraction aux trois mêmes administrateurs, le même après-midi. Dès le premier jour, on écrit aussi qui reçoit le rapport et à qui il appartient, question anodine tant que personne ne conteste l'indemnisation.

La fin de mission se prépare également : remise des preuves, des indicateurs et des scripts, puis suppression de tous les accès ouverts pour l'occasion.

---
