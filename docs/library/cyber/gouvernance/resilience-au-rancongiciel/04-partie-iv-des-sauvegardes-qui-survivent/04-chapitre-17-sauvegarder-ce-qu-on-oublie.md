---
title: Chapitre 17 — Sauvegarder ce qu'on oublie
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie IV — Des sauvegardes qui survivent
  - index.md
---

Toutes les organisations sauvegardent leurs bases de données. Lors d'une reprise, ce sont rarement elles qui manquent. Il manque un fichier de configuration, un numéro de licence, un mot de passe.

## 17.1 De quoi réinstaller

Le guide de l'ANSSI recommande de sauvegarder les **supports d'installation** et la configuration des applications métier, ainsi que ce qui permet de reconstruire la sauvegarde elle-même : programmes, procédures, catalogue, clés, liste du matériel.[^bp17] On rassemble le tout dans un « kit de reprise », sur un disque débranché et vérifié chaque trimestre.

Il contient les images officielles des systèmes d'exploitation avec leurs empreintes, l'installateur du logiciel de sauvegarde dans la version utilisée, les pilotes des serveurs, les clés de licence, les configurations exportées et les fiches de reprise. S'y ajoutent les éléments que l'éditeur ne pourra plus fournir. Une application métier dont l'installateur a disparu ne se restaure pas, comme la British Library en a fait l'expérience.

## 17.2 Les configurations silencieuses

- **Équipements réseau.** Pare-feu, commutateurs, bornes. Leur configuration s'exporte en un fichier de quelques kilo-octets, que personne n'a fait depuis l'installation.
- **Hyperviseurs et console.** Réseaux virtuels, règles, rôles. vCenter possède sa propre sauvegarde, à configurer vers l'îlot.
- **Stratégies de groupe, scripts, tâches planifiées.** Ils portent une bonne partie de la connaissance de l'entreprise.
- **Automates et supervision industrielle.** Les programmes des automates vivent souvent sur l'ordinateur portable d'un intégrateur.
- **Certificats et clés privées**, avec leurs dates.

## 17.3 Les services hébergés

« C'est dans le cloud, donc c'est sauvegardé. » Le fournisseur protège son service contre ses propres pannes. Il ne vous protège pas de vous-même, ni de quelqu'un qui se sert de votre compte. Une boîte aux lettres vidée par un administrateur compromis est, du point de vue du service, une boîte correctement vidée.

Les services de Microsoft, de Google ou de Salesforce proposent une corbeille et des règles de rétention. Elles couvrent l'erreur récente, pas l'attaque préparée. On évalue donc, service par service, la nécessité d'une copie tenue par un tiers, dans un autre compte. La configuration compte autant que les données. Un locataire Microsoft 365 contient des centaines de réglages, règles d'accès, applications autorisées, groupes, que nul ne saurait refaire de mémoire.

## 17.4 La documentation

Le meilleur plan de reprise du monde ne sert à rien sur un partage chiffré. Le plan, l'annuaire téléphonique, les schémas et les fiches existent en trois formes : en ligne pour l'usage courant, dans le kit débranché, et **sur papier** dans un classeur. On date les pages. Deux fois par an, quelqu'un remplace l'ancien classeur et détruit le précédent, car ces documents feraient aussi le bonheur d'un intrus.

![Un classeur à trois anneaux, ouvert](../../../../assets/resilience-au-rancongiciel-classeur.webp)

*Le support de reprise le plus robuste qui soit : il ne dépend ni du réseau, ni de l'annuaire, ni d'une licence. Photo : Gordeonbleu, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:3_ring_binder.jpg), domaine public.*

> **Fil rouge, épisode 8**
>
> Le programme de l'automate qui pilote les cuves de Saint-Alban n'existe qu'à deux endroits : dans l'automate et sur l'ordinateur d'un technicien indépendant, qui prend sa retraite en septembre. Soline le fait venir pour une journée et le paie pour deux. Il laisse derrière lui onze fichiers, quatre mots de passe et un schéma dessiné à la main, le plus clair de tout le dossier.

[^bp17]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), recommandations R25 et R26.

---
