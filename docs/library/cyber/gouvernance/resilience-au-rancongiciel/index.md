---
title: Résilience au rançongiciel
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
format: cours
revue: '2026-12-31'
---

*Perdre son informatique et la retrouver : hyperviseurs, sauvegardes, annuaire, reprise*

**Cours complet — 36 chapitres • 8 parties • 8 annexes**

*Déni de reprise • Hyperviseurs • Sauvegarde immuable • Restauration de forêt • Environnement isolé • Mode dégradé • Exercices*

---

## Avant-propos

Une entreprise se réveille un dimanche matin et ses écrans ne répondent plus. Les serveurs sont éteints, les fichiers portent une extension inconnue, une note réclame de l'argent. Pendant les premières heures, tout le monde pose la même question : *comment sont-ils entrés ?* Elle compte, et un autre cours y répond. Celle qui décidera du sort de l'entreprise est différente : **combien de temps faudra-t-il pour repartir, et avec quoi ?**

Ce cours est consacré à cette seconde question. Il traite de la capacité à perdre son informatique et à la retrouver : ce qu'il faut protéger avant l'attaque pour que la reprise reste possible, dans quel ordre on reconstruit, comment l'activité continue pendant ce temps, et comment on vérifie tout cela sans attendre le jour où l'on en aura besoin.

Trois sujets techniques y occupent une place particulière, parce que les attaquants les ont choisis pour nous. L'**hyperviseur**, qui porte l'essentiel des serveurs et dont le chiffrement les emporte tous d'un coup. La **sauvegarde**, que les groupes criminels détruisent avant de se montrer. L'**annuaire**, sans lequel aucune machine restaurée ne reconnaît ses utilisateurs. Celui qui tient ces trois points a de bonnes chances de s'en sortir en quelques jours. Celui qui en perd un compte en semaines, et celui qui perd les trois compte en mois.

Le cours s'adresse à la personne qui administre des systèmes, à celle qui pilote leur sécurité, et à celle qui devra expliquer à une direction pourquoi une restauration de trois heures en prend quatre-vingt-dix. Il se lit dans l'ordre si l'on débute. Chaque partie peut aussi se consulter seule.

Il en complète d'autres, sans les répéter. La conduite de l'enquête et de la crise est dans [Réponse à incident](../../detection/reponse-a-incident/index.md), l'annuaire dans [Active Directory](../../../it/active-directory/active-directory/index.md), le fonctionnement des hyperviseurs dans [Virtualisation, conteneurs et automatisation](../../../it/conteneurs/virtualisation-conteneurs-et-automatisation/index.md). La fiche [Sauvegardes et reprise d'activité](../sauvegardes-et-reprise-d-activite/index.md) donne le vocabulaire de base : sauvegarde complète, incrémentielle, différentielle.

Le contenu est à jour de décembre 2026. Les commandes proviennent de la documentation des éditeurs. Celles qui touchent à un annuaire ou à un hyperviseur se jouent d'abord en laboratoire, et le cours indique lesquelles n'ont pas été rejouées pour sa rédaction.

---

## Fil rouge : Opération AUBE

La **Laiterie des Trois Rives** est une coopérative. Elle emploie 1 400 personnes sur quatre sites et collecte chaque jour le lait de 620 exploitations. Le lait ne se met pas en pause. Une vache doit être traite deux fois par jour, un tank de ferme contient deux ou trois jours de production, et un camion plein qui ne peut pas décharger devient un problème sanitaire en vingt-quatre heures. L'entreprise ne possède donc pas de bouton d'arrêt.

Son informatique ressemble à beaucoup d'autres. Deux salles machines, 14 serveurs physiques sous VMware ESXi, 310 machines virtuelles, un domaine Active Directory unique, Microsoft 365 pour la messagerie, un serveur de sauvegarde Veeam qui copie chaque nuit vers une baie de stockage, elle-même répliquée dans la seconde salle. Le plan de reprise fait onze pages. Il prévoit l'incendie d'une salle.

En mars, une coopérative voisine est attaquée. Elle ne collecte plus pendant neuf jours, et des éleveurs vident leurs tanks dans les fossés. Le conseil d'administration des Trois Rives demande à la directrice générale si la même chose pourrait leur arriver. Elle transmet la question à **Soline Darrieux**, responsable de l'infrastructure, avec une consigne : une réponse chiffrée, pas une assurance.

Soline mettra quatre mois à répondre, et sa réponse sera non. Le projet qui suit s'appelle AUBE. On le retrouvera à la fin des chapitres clés.

---

## Sommaire

- [Partie I — Comprendre ce qui arrive](01-partie-i-comprendre-ce-qui-arrive/index.md)
    - [Chapitre 1 — Ce qu'un rançongiciel détruit vraiment](01-partie-i-comprendre-ce-qui-arrive/01-chapitre-1-ce-qu-un-rancongiciel-detruit-vraiment.md)
    - [Chapitre 2 — Anatomie d'une attaque, jour par jour](01-partie-i-comprendre-ce-qui-arrive/02-chapitre-2-anatomie-d-une-attaque-jour-par-jour.md)
    - [Chapitre 3 — Le déni de reprise](01-partie-i-comprendre-ce-qui-arrive/03-chapitre-3-le-deni-de-reprise.md)
    - [Chapitre 4 — Six histoires vraies](01-partie-i-comprendre-ce-qui-arrive/04-chapitre-4-six-histoires-vraies.md)
- [Partie II — Décider ce qu'IL faut sauver](02-partie-ii-decider-ce-qu-il-faut-sauver/index.md)
    - [Chapitre 5 — Les mots de la reprise](02-partie-ii-decider-ce-qu-il-faut-sauver/01-chapitre-5-les-mots-de-la-reprise.md)
    - [Chapitre 6 — Les activités vitales et leurs dépendances](02-partie-ii-decider-ce-qu-il-faut-sauver/02-chapitre-6-les-activites-vitales-et-leurs-dependan.md)
    - [Chapitre 7 — Combien de temps, vraiment ?](02-partie-ii-decider-ce-qu-il-faut-sauver/03-chapitre-7-combien-de-temps-vraiment.md)
    - [Chapitre 8 — L'ordre de reprise](02-partie-ii-decider-ce-qu-il-faut-sauver/04-chapitre-8-l-ordre-de-reprise.md)
- [Partie III — Protéger les hyperviseurs](03-partie-iii-proteger-les-hyperviseurs/index.md)
    - [Chapitre 9 — Pourquoi l'hyperviseur](03-partie-iii-proteger-les-hyperviseurs/01-chapitre-9-pourquoi-l-hyperviseur.md)
    - [Chapitre 10 — Couper le lien entre l'annuaire et les hôtes](03-partie-iii-proteger-les-hyperviseurs/02-chapitre-10-couper-le-lien-entre-l-annuaire-et-les.md)
    - [Chapitre 11 — Durcir ESXi et vCenter](03-partie-iii-proteger-les-hyperviseurs/03-chapitre-11-durcir-esxi-et-vcenter.md)
    - [Chapitre 12 — Hyper-V, Proxmox, Nutanix et les autres](03-partie-iii-proteger-les-hyperviseurs/04-chapitre-12-hyper-v-proxmox-nutanix-et-les-autres.md)
    - [Chapitre 13 — Voir venir](03-partie-iii-proteger-les-hyperviseurs/05-chapitre-13-voir-venir.md)
- [Partie IV — Des sauvegardes qui survivent](04-partie-iv-des-sauvegardes-qui-survivent/index.md)
    - [Chapitre 14 — La sauvegarde vue par l'attaquant](04-partie-iv-des-sauvegardes-qui-survivent/01-chapitre-14-la-sauvegarde-vue-par-l-attaquant.md)
    - [Chapitre 15 — Une architecture qui tient](04-partie-iv-des-sauvegardes-qui-survivent/02-chapitre-15-une-architecture-qui-tient.md)
    - [Chapitre 16 — Immuable, hors ligne : ce que les mots garantissent](04-partie-iv-des-sauvegardes-qui-survivent/03-chapitre-16-immuable-hors-ligne-ce-que-les-mots-ga.md)
    - [Chapitre 17 — Sauvegarder ce qu'on oublie](04-partie-iv-des-sauvegardes-qui-survivent/04-chapitre-17-sauvegarder-ce-qu-on-oublie.md)
    - [Chapitre 18 — Tester, ou croire](04-partie-iv-des-sauvegardes-qui-survivent/05-chapitre-18-tester-ou-croire.md)
- [Partie V — Reconstruire l'identité](05-partie-v-reconstruire-l-identite/index.md)
    - [Chapitre 19 — L'annuaire avant tout](05-partie-v-reconstruire-l-identite/01-chapitre-19-l-annuaire-avant-tout.md)
    - [Chapitre 20 — Sauvegarder l'annuaire pour de bon](05-partie-v-reconstruire-l-identite/02-chapitre-20-sauvegarder-l-annuaire-pour-de-bon.md)
    - [Chapitre 21 — Restaurer une forêt, pas à pas](05-partie-v-reconstruire-l-identite/03-chapitre-21-restaurer-une-foret-pas-a-pas.md)
    - [Chapitre 22 — Reprendre un annuaire compromis](05-partie-v-reconstruire-l-identite/04-chapitre-22-reprendre-un-annuaire-compromis.md)
    - [Chapitre 23 — Identité hybride et comptes de secours](05-partie-v-reconstruire-l-identite/05-chapitre-23-identite-hybride-et-comptes-de-secours.md)
- [Partie VI — L'endroit et la méthode](06-partie-vi-l-endroit-et-la-methode/index.md)
    - [Chapitre 24 — Un endroit propre pour reconstruire](06-partie-vi-l-endroit-et-la-methode/01-chapitre-24-un-endroit-propre-pour-reconstruire.md)
    - [Chapitre 25 — Quelle date restaurer ?](06-partie-vi-l-endroit-et-la-methode/02-chapitre-25-quelle-date-restaurer.md)
    - [Chapitre 26 — Reconstruire en série](06-partie-vi-l-endroit-et-la-methode/03-chapitre-26-reconstruire-en-serie.md)
    - [Chapitre 27 — Vérifier et rouvrir](06-partie-vi-l-endroit-et-la-methode/04-chapitre-27-verifier-et-rouvrir.md)
- [Partie VII — Tenir pendant la crise](07-partie-vii-tenir-pendant-la-crise.md)
    - [Chapitre 28 — Travailler sans informatique](07-partie-vii-tenir-pendant-la-crise.md#chapitre-28-travailler-sans-informatique)
    - [Chapitre 29 — Les quarante-huit premières heures, côté reprise](07-partie-vii-tenir-pendant-la-crise.md#chapitre-29-les-quarante-huit-premieres-heures-cote-reprise)
    - [Chapitre 30 — Payer ou ne pas payer](07-partie-vii-tenir-pendant-la-crise.md#chapitre-30-payer-ou-ne-pas-payer)
    - [Chapitre 31 — Droit, assurance, partenaires](07-partie-vii-tenir-pendant-la-crise.md#chapitre-31-droit-assurance-partenaires)
    - [Chapitre 32 — Les personnes](07-partie-vii-tenir-pendant-la-crise.md#chapitre-32-les-personnes)
- [Partie VIII — Bâtir et entretenir la résilience](08-partie-viii-batir-et-entretenir-la-resilience.md)
    - [Chapitre 33 — S'exercer](08-partie-viii-batir-et-entretenir-la-resilience.md#chapitre-33-sexercer)
    - [Chapitre 34 — Mesurer](08-partie-viii-batir-et-entretenir-la-resilience.md#chapitre-34-mesurer)
    - [Chapitre 35 — Une feuille de route sur douze mois](08-partie-viii-batir-et-entretenir-la-resilience.md#chapitre-35-une-feuille-de-route-sur-douze-mois)
    - [Chapitre 36 — Quand on est petit](08-partie-viii-batir-et-entretenir-la-resilience.md#chapitre-36-quand-on-est-petit)
- [Annexes](09-annexes.md)
    - [Annexe A — Auto-évaluation en vingt questions](09-annexes.md#annexe-a-auto-evaluation-en-vingt-questions)
    - [Annexe B — Fiche de reprise d'un service](09-annexes.md#annexe-b-fiche-de-reprise-dun-service)
    - [Annexe C — Fiche réflexe de la première heure](09-annexes.md#annexe-c-fiche-reflexe-de-la-premiere-heure)
    - [Annexe D — Atelier : restaurer une forêt en laboratoire](09-annexes.md#annexe-d-atelier-restaurer-une-foret-en-laboratoire)
    - [Annexe E — Atelier : jusqu'où tient l'immuabilité ?](09-annexes.md#annexe-e-atelier-jusquou-tient-limmuabilite)
    - [Annexe F — Exercices et corrigés](09-annexes.md#annexe-f-exercices-et-corriges)
    - [Annexe G — Glossaire](09-annexes.md#annexe-g-glossaire)
    - [Annexe H — Pour aller plus loin](09-annexes.md#annexe-h-pour-aller-plus-loin)
