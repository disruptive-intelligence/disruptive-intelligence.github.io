---
title: Chapitre 70 — Registre, bases légales et durées de conservation
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XI — Les données personnelles
  - index.md
---

Un auditeur demande à la directrice marketing combien de temps elle garde les contacts. « On ne supprime jamais, ça peut servir. » La base compte 410 000 personnes. Les deux tiers n'ont rien acheté depuis six ans. Le jour de la fuite, il faudra leur écrire à toutes.

## 70.1 Construire le registre en trois entretiens

On ne remplit pas un registre en envoyant un tableau à tout le monde. On va voir un service, et on lui demande de raconter sa semaine. « Que faites-vous avec des informations sur des personnes ? » La paie, le recrutement, les badges, la newsletter, les réclamations apparaissent d'eux-mêmes.

Pour chaque **finalité**, on note alors qui, quoi, pourquoi, pour qui, combien de temps, avec quels prestataires et quelles protections. Trois signes montrent un mauvais registre : toutes les durées valent cinq ans, toutes les mesures disent « sécurité informatique », et aucune ligne n'a changé depuis sa création.

L'obligation connaît un allègement pour les organisations de moins de 250 salariés, mais il ne couvre ni les traitements réguliers, ni les données sensibles. Autant dire qu'une petite entreprise tient un registre pour sa paie et ses clients.

## 70.2 Choisir la base légale, une seule fois

Chaque finalité repose sur **une** base légale. La choisir après coup, selon ce qui arrange, est une erreur classique.

| Base | Exemple qui tient | Exemple qui ne tient pas |
|---|---|---|
| **Consentement** | S'abonner à une lettre d'information | Un salarié qui « accepte » d'être géolocalisé. Il ne peut pas vraiment refuser |
| **Contrat** | L'adresse, pour livrer la commande | Le profil d'achat, au motif qu'un contrat existe |
| **Obligation légale** | Conserver les factures | « La loi nous y oblige », sans pouvoir citer l'article |
| **Mission d'intérêt public** | Un hôpital public qui soigne | Une société privée qui s'estime utile |
| **Intérêt légitime** | Journaliser les accès pour détecter une fraude | Revendre un fichier, parce que c'est rentable |
| **Intérêts vitaux** | Prévenir les secours pour une personne inconsciente | Un usage courant |

L'intérêt légitime n'est pas une case de secours. On écrit la balance : notre intérêt, l'effet sur les personnes, ce qu'elles peuvent raisonnablement attendre, ce que l'on met en place pour les protéger. Une page suffit. Sans elle, la base ne tient pas.

Pour les **données sensibles**, comme la santé, l'opinion ou la biométrie, il faut en plus une exception prévue par l'article 9. Beaucoup de projets biométriques s'arrêtent ici. Pour pointer l'arrivée au travail, une empreinte digitale n'est pas admise : un badge fait la même chose.

## 70.3 Décider des durées

Le RGPD ne donne pas de chiffres. Il exige que la durée soit liée au but. On raisonne en trois temps.

**L'usage courant.** Tant que l'on a besoin de la donnée pour le but annoncé. **L'archivage intermédiaire.** Le but est atteint, mais une loi ou un litige possible justifie de garder certaines données. On les sort de l'application courante et l'on réduit les accès. **La fin.** On supprime, on anonymise, ou l'on verse aux archives publiques quand la loi le prévoit.

Quelques repères courants en France : les pièces comptables se gardent dix ans. Les images de vidéosurveillance, un mois au plus sauf procédure. Un dossier de candidat non retenu, deux ans au plus après le dernier contact, sauf accord pour plus longtemps. Un prospect inactif, trois ans après le dernier contact. La CNIL publie des référentiels par domaine. Ils donnent un point de départ à citer[^c70-durees].

## 70.4 Faire disparaître pour de vrai

Une durée écrite ne supprime rien. On décide qui lance la purge, à quelle fréquence, et qui vérifie. On traite ensuite les copies : exports, entrepôts d'analyse, boîtes de messagerie, prestataires.

Les sauvegardes posent une vraie question. Effacer une personne dans une bande est souvent impossible. La pratique admise consiste à supprimer dans la base active, à garder la liste des suppressions et à la rejouer après toute restauration, puis à laisser expirer les sauvegardes selon leur cycle. Encore faut-il que ce cycle soit court, et écrit.

Marine compte ce que cela rapporte. La purge des prospects inactifs retire 260 000 personnes. Le jour d'un incident, c'est autant de lettres que l'on n'enverra pas.

## 70.5 Informer sans endormir

Les personnes doivent savoir qui utilise leurs données, pourquoi, sur quelle base, combien de temps, et comment exercer leurs droits. Une notice de onze pages respecte la lettre et trahit l'esprit. On procède par niveaux : trois phrases au moment de la collecte, le détail ensuite. Un bon essai consiste à la faire lire à un proche et à lui demander ce qu'il a retenu.

[^c70-durees]: CNIL, [Les durées de conservation des données](https://www.cnil.fr/fr/les-durees-de-conservation-des-donnees) et ses référentiels sectoriels.
