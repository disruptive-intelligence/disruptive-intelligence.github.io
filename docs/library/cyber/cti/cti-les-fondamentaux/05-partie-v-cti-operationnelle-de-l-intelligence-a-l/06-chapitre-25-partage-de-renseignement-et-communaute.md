---
title: Chapitre 25 — Partage de renseignement et communautés
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie V — CTI opérationnelle : de l''intelligence à l''action'
  - index.md
---

Le partage est un multiplicateur de force : un renseignement partagé avec 10 pairs protège 11 organisations. Les ISACs sectoriels (EE-ISAC pour l'énergie en Europe,[^eeisac] FS-ISAC pour la finance, Health-ISAC pour la santé) sont les structures formelles de partage sectoriel. Les cercles de confiance (FIRST, TF-CSIRT, InterCERT France, groupes de travail ANSSI) permettent les échanges non publics entre pairs. Les plateformes techniques (instances MISP communautaires, feeds TAXII partagés) automatisent le partage d'IoC et de TTP.

Les **règles du partage** : le TLP encadre la diffusion, la Chatham House Rule protège les discussions orales (on peut rapporter le contenu mais pas identifier la source), et la réciprocité est le contrat social (qui prend sans donner finit par être exclu). Les **freins** au partage : la peur de révéler une compromission (paradoxe — partager protège les pairs, qui partageront à leur tour), les contraintes juridiques (RGPD sur les données personnelles dans les IoC, clauses de confidentialité des contrats clients), et la concurrence (entre entreprises du même secteur — les ISACs sont conçus pour surmonter ce frein via la confiance institutionnelle).

**Un premier partage réussi.** Beaucoup d'organisations rejoignent une communauté et n'osent rien publier, persuadées que leur contribution paraîtra modeste. Un message utile tient en six lignes : ce qui a été vu, quand, sur quel type d'équipement, l'indicateur et sa date, ce que l'on ignore, et l'étiquette de diffusion. « Tentative infructueuse le 4 décembre sur une passerelle VPN ; adresse source ci-jointe ; le compte visé appartenait à un prestataire ; nous ne savons pas d'où vient le mot de passe ; TLP:AMBER. » Rien de spectaculaire, et peut-être la pièce qui manquait au dossier d'un voisin.

**Avant d'envoyer, relisez comme un adversaire.** Une capture d'écran peut montrer un nom de machine, un domaine interne ou le visage d'un collègue dans l'angle. Un chemin de fichier contient souvent un nom d'utilisateur. Retirez ce qui identifie votre organisation, sauf si le destinataire en a besoin pour agir.

## 25.1 Fil rouge — MERIDIAN : le partage ISAC

> **🔎 MERIDIAN — Épisode 8**
>
> Élise partage les IoC et les TTP de UNC-VOLT avec l'EE-ISAC (European Energy ISAC) via MISP, en TLP:AMBER. En retour, elle reçoit des informations de 3 autres opérateurs d'énergie européens qui ont observé des activités similaires (mêmes patterns de beaconing, mêmes techniques de persistence, ciblage d'appliances Ivanti) dans les 6 derniers mois. L'un d'entre eux a identifié un IoC supplémentaire (un domaine C2 non découvert dans l'incident EDE) qui, analysé via passive DNS, révèle un cluster d'infrastructure plus large. Ce partage est le tournant de l'investigation : la victimologie passe de 1 victime (EDE) à 4 opérateurs d'énergie européens — un programme de ciblage systématique, cohérent avec un acteur étatique.

[^eeisac]: [EE-ISAC](https://www.ee-isac.eu/), centre européen d'échange d'informations du secteur de l'énergie.

---
