---
title: Chapitre 8 — Analyse de risques en pratique
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie II — Gestion des risques
  - index.md
---

walkthrough EBIOS RM complet

*Ce chapitre déroule la méthode sur le fil rouge, atelier par atelier, avec les résultats obtenus.*

## 8.1 Atelier 1 — Cadrage et socle de Néoforma

Marine réunit pendant deux demi-journées le DSI, le directeur R&D, la responsable du support client, le DPO et un médecin conseil. Le périmètre retenu est la plateforme SaaS de santé : application web, API, bases de données patients, infrastructure cloud Azure et datacenter de Nantes. La messagerie et la paie sont laissées de côté pour cette première étude, et cette exclusion est écrite.

Trois valeurs métier ressortent de la discussion. **V1, la disponibilité du service**, parce que 200 établissements s'appuient sur Néoforma pour la gestion quotidienne de leurs patients. **V2, la confidentialité des données de santé**, avec 3 millions de dossiers relevant de l'article 9 du RGPD. **V3, l'intégrité des prescriptions**, dont la modification non autorisée pourrait mettre un patient en danger. Cette dernière n'était pas dans la liste préparée par l'informatique : c'est le médecin qui l'a apportée.

Les événements redoutés en découlent, avec une gravité fixée par le groupe :

| Réf. | Événement redouté | Conséquences | Gravité |
|---|---|---|:---:|
| ER1 | Plateforme indisponible plus de quatre heures | Soins désorganisés, pénalités, départ de clients | 3 |
| ER2 | Fuite des données de patients | Atteinte aux personnes, notification, sanction, perte de confiance | 4 |
| ER3 | Modification non autorisée de données médicales | Mise en danger de patients, responsabilité pénale | 4 |

Le socle de sécurité est évalué à l'aide des CIS Controls IG1. Le résultat est de 40 % : le firewall et l'antivirus sont en place, les sauvegardes existent mais n'ont jamais été testées, et il manque l'authentification multifacteur, l'EDR et la segmentation. Avant même d'imaginer un attaquant, l'atelier 1 fournit donc une liste d'actions qui ne se discutent pas.

## 8.2 Atelier 2 — Sources de risque

Le groupe examine une dizaine de profils et en retient quatre.

| Réf. | Source de risque | Objectif visé | Motivation | Ressources | Retenu ? |
|---|---|---|---|---|:---:|
| SR1 | Affilié d'un groupe de rançongiciel visant la santé | Extorsion | Forte | Importantes | Oui |
| SR2 | Acteur étatique ou économique intéressé par les données de santé | Espionnage | Moyenne | Très importantes | Oui |
| SR3 | Collaborateur négligent | Aucun, erreur | — | Accès légitime | Oui, traité par le socle |
| SR4 | Attaquant passant par un prestataire | Rebond vers les clients | Forte | Variables | Oui |
| SR5 | Militant | Atteinte à l'image | Faible | Limitées | Non |

SR3 appelle une remarque de méthode. EBIOS RM réserve les scénarios aux sources intentionnelles ; l'erreur humaine et les pannes relèvent plutôt du socle de l'atelier 1. Marine la garde dans le tableau pour que la direction la voie, et la traite par des mesures d'hygiène au lieu de lui construire un scénario d'attaque.

## 8.3 Atelier 3 — Scénarios stratégiques

La cartographie de l'écosystème fait apparaître trois sous-traitants critiques. L'hébergeur de Nantes cumule une forte exposition, puisqu'il a un accès physique aux serveurs et aux sauvegardes, et une fiabilité faible, puisqu'il n'est pas certifié. Il devient la partie prenante la plus dangereuse de l'étude.

Trois scénarios sont construits :

- **SS1.** Un affilié de rançongiciel piège un administrateur par phishing, chiffre les bases de données de patients et demande 500 K€. Le service s'arrête pour 200 établissements, et les données volées servent de second moyen de pression.
- **SS2.** Un attaquant exploite une vulnérabilité du portail web, accède aux dossiers et les exfiltre. Il faut notifier la CNIL et informer 3 millions de personnes.
- **SS3.** L'hébergeur est compromis. Les sauvegardes, qui ne sont pas chiffrées, sont accessibles, et les données quittent l'entreprise sans qu'aucune alerte ne se déclenche chez Néoforma.

## 8.4 Atelier 4 — Scénarios opérationnels

SS1 est décliné avec l'équipe d'exploitation, étape par étape. À chaque ligne, on pose deux questions : qu'est-ce qui l'empêche aujourd'hui, et qu'est-ce qui la détecterait ?

| Étape | Action de l'attaquant | Protection actuelle | Trace exploitable |
|---|---|---|---|
| Entrer | Courriel piégé visant un administrateur | Filtrage de base | Passerelle de messagerie, proxy |
| Entrer | Réutilisation du mot de passe sur le VPN | Aucune, pas de MFA | Journaux du VPN et de l'annuaire |
| Trouver | Élévation de privilèges par un compte administrateur partagé | Aucune | Journaux de l'annuaire, Sysmon |
| Trouver | Déplacement vers les serveurs de bases de données | Aucune, réseau à plat | Flux réseau, EDR absent |
| Exploiter | Copie massive vers un stockage externe | Aucune | Volume sortant, proxy |
| Exploiter | Destruction des sauvegardes puis chiffrement | Sauvegardes sur le même réseau | Journaux du serveur de sauvegarde |

Six étapes, et aucune n'est sérieusement gênée. La vraisemblance est évaluée au maximum. La lecture du tableau est plus parlante que n'importe quelle note : l'antivirus, seule défense présente, n'intervient à aucun moment décisif. Dans la réalité, les étapes varieraient ; l'intérêt de l'exercice est de voir où une seule mesure en bloque plusieurs. L'authentification multifacteur coupe la deuxième ligne, dont toutes les suivantes dépendent.

## 8.5 Atelier 5 — Traitement

Pour SS1, le plan est le suivant :

| Mesure | Priorité | Échéance | Coût |
|---|:---:|:---:|---:|
| MFA sur tous les accès administrateur et distants | P0 | M1 | 15 K€ |
| Sauvegardes immuables, isolées et testées | P0 | M2 | 20 K€/an |
| EDR sur tous les postes et serveurs | P0 | M2 | 40 K€/an |
| Plan de réponse à incident | P0 | M3 | 10 K€ |
| Segmentation du réseau | P1 | M6 | 30 K€ |
| Gestion des comptes à privilèges (PAM) | P1 | M6 | 25 K€ |

Le risque résiduel après traitement passe de critique à modéré. Il ne disparaît pas : un attaquant patient peut encore contourner l'authentification d'un utilisateur ou exploiter une vulnérabilité inconnue. En revanche, l'attaque devient plus longue, plus visible et surtout réversible, puisque les sauvegardes lui échappent.

Deux points méritent attention. Le plan distingue l'investissement et le récurrent, car une direction qui signe 140 K€ doit savoir que 60 K€ reviendront chaque année. Et les mesures choisies servent aussi pour SS2 et SS3 : l'EDR, la segmentation et les sauvegardes immuables couvrent plusieurs scénarios à la fois, ce qui justifie leur rang.

> **📊 COMPLIANCE — Épisode 3**
>
> Marine présente l'étude au COMEX. La matrice montre trois risques critiques (SS1, SS2, SS3), deux élevés et quatre modérés. Le plan de traitement complet indique que 160 K€ d'investissement immédiat ramènent les trois risques critiques à un niveau modéré.
>
> Le directeur financier demande ce qui se passe si l'on ne finance que la moitié. Marine a préparé la réponse : les quatre mesures P0 suffisent à rendre SS1 réversible, mais SS3 reste critique tant que l'hébergeur n'est pas remplacé. Le directeur général signe le plan, puis l'acceptation formelle des risques résiduels.

---
