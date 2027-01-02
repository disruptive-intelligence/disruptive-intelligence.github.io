---
title: Chapitre 53 — Mesures 8.13 à 8.24
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

sauvegarder, surveiller, cloisonner, chiffrer

Ces douze mesures forment le socle de toute exploitation sérieuse. Ce sont aussi celles que l'on croit en place, jusqu'au jour où l'on en a besoin.

## 53.1 Ne pas perdre, ne pas s'arrêter : 8.13 et 8.14

**8.13 Sauvegarde.** Le but est de retrouver ses données après une panne, une erreur ou un attaquant. On définit quoi, quand, où, combien de temps, et l'on protège une copie contre toute modification. *Preuve :* un procès-verbal de restauration complète, avec la durée. *Erreur fréquente :* relier la sauvegarde au même annuaire que le reste. L'attaquant qui prend l'annuaire prend les sauvegardes.

**8.14 Redondance.** Le but est de supporter la perte d'un élément sans interruption. Double alimentation, grappe de serveurs, second site. *Preuve :* une bascule réellement provoquée. *Erreur fréquente :* deux serveurs identiques, dans la même baie, avec le même défaut logiciel. La redondance ne remplace pas la sauvegarde, puisqu'elle recopie aussi les erreurs.

## 53.2 Voir ce qui se passe : 8.15 à 8.17

**8.15 Journalisation.** Le but est de garder la trace de ce qui compte : connexions, échecs, actions d'administration, accès aux données sensibles. Les journaux sont centralisés, protégés de ceux qu'ils surveillent, et conservés selon une durée choisie. *Preuve :* la réponse à une question simple, posée à l'improviste : « Qui a consulté ce dossier mardi ? » *Erreur fréquente :* tout collecter, sauf le contrôleur de domaine.

**8.16 Surveillance.** Le but est de repérer l'anormal et d'agir. Il faut avoir défini ce qui est normal, choisi des alertes, et désigné quelqu'un pour y répondre, y compris la nuit si l'enjeu l'exige. *Preuve :* trois alertes avec leur analyse, dont une fausse. *Erreur fréquente :* un écran géant que personne ne regarde. La mesure 8.15 garde la trace, la 8.16 exige un regard. Beaucoup d'entreprises ont la première et croient avoir la seconde.

**8.17 Synchronisation des horloges.** Le but est que tous les systèmes donnent la même heure. Sans cela, reconstituer une attaque devient impossible. *Preuve :* l'écart mesuré sur quelques machines, dont le contrôle d'accès physique. *Erreur fréquente :* oublier les caméras et les automates, souvent décalés de plusieurs minutes, voire d'une heure depuis le dernier changement d'heure.

## 53.3 Maîtriser ce qui s'exécute : 8.18 et 8.19

**8.18 Programmes utilitaires à privilèges.** Le but est de limiter les outils capables de contourner les protections : éditeurs de bases, outils de prise en main à distance, utilitaires de dépannage. *Preuve :* la liste autorisée et l'alerte quand un autre apparaît. *Erreur fréquente :* ignorer que les attaquants apprécient ces outils légitimes, justement parce qu'ils ne déclenchent rien.

**8.19 Installation de logiciels en production.** Le but est que rien ne s'installe sans contrôle. Source vérifiée, essai préalable, retour arrière possible. *Preuve :* l'absence de droits d'installation pour les utilisateurs et une installation tracée. *Erreur fréquente :* ne pas penser aux extensions de navigateur. Elles lisent tout ce qui s'affiche.

## 53.4 Le réseau : 8.20 à 8.23

**8.20 Sécurité des réseaux.** Le but est de protéger le réseau et ses équipements. Schéma à jour, accès d'administration séparé, équipements corrigés. *Preuve :* un schéma daté de moins d'un an et vérifié sur un point. *Erreur fréquente :* des équipements de bordure jamais mis à jour, car « on ne peut pas couper ». Ils figurent parmi les premières portes d'entrée des attaquants.

**8.21 Sécurité des services réseau.** Le but est de savoir ce que l'on attend des services achetés ou fournis : niveau de service, chiffrement, surveillance. *Preuve :* les exigences inscrites au contrat de l'opérateur et suivies. *Erreur fréquente :* supposer que l'opérateur chiffre la liaison.

**8.22 Cloisonnement.** Le but est qu'une intrusion reste locale. On sépare postes, serveurs, administration, invités, production industrielle, sauvegardes, et l'on n'autorise que les flux nécessaires. *Preuve :* un essai de connexion depuis un poste vers un serveur qu'il ne devrait pas atteindre. *Erreur fréquente :* dix zones bien dessinées, et une règle « tout autoriser » ajoutée un soir de dépannage.

**8.23 Filtrage du web.** Le but est de réduire l'exposition aux sites dangereux. On bloque les catégories malveillantes et les domaines très récents, on explique, on prévoit une demande d'ouverture rapide. *Preuve :* la règle et le délai de traitement d'une demande. *Erreur fréquente :* en faire un outil de discipline. La mesure vise la sécurité, pas le temps passé sur les sites de recettes.

## 53.5 La cryptographie : 8.24

**8.24 Utilisation de la cryptographie.** Le but est de protéger la confidentialité, l'intégrité et l'authenticité avec des mécanismes solides et des clés bien gérées. On fixe les algorithmes permis, les durées, et surtout la vie des clés : création, stockage, rotation, révocation, destruction. *Preuve :* l'inventaire des certificats et des clés, avec leurs dates d'expiration. *Erreur fréquente :* chiffrer la base et ranger la clé à côté.

Un chantier de long terme s'ajoute : la migration vers des algorithmes capables de résister à un ordinateur quantique. La première étape ne demande aucune technologie nouvelle. Il s'agit de savoir où l'on utilise de la cryptographie. Les cours de cryptographie et de certificats de la bibliothèque détaillent ce passage.
