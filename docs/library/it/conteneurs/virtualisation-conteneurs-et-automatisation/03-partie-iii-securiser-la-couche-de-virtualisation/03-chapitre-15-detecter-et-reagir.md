---
title: Chapitre 15 — Détecter et réagir
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie III — Sécuriser la couche de virtualisation
  - index.md
---

## 15.1 Les événements qui comptent

Les journaux d'une plateforme de virtualisation sont peu exploités, alors qu'ils parlent clairement. Une dizaine d'événements suffit pour commencer :

- la connexion d'un administrateur depuis une adresse inhabituelle, ou en pleine nuit ;
- l'activation de SSH sur un hôte ;
- le changement du mot de passe d'un compte local ;
- le clonage ou l'export d'une VM sensible ;
- le montage du disque d'une VM sur une *autre* VM ;
- l'arrêt de nombreuses machines en peu de temps ;
- la suppression d'instantanés ou de sauvegardes ;
- la création d'une VM hors des procédures habituelles ;
- une VM en marche sur un hôte, mais absente de l'inventaire ;
- l'arrêt de l'envoi des journaux.

Le clonage d'une machine sensible mérite une alerte immédiate. Aucune raison légitime ne justifie qu'un contrôleur de domaine soit cloné un dimanche.

## 15.2 Quand l'attaque est en cours

Les premières minutes décident de l'ampleur des dégâts. On commence par couper l'accès au réseau d'administration, *avant* d'éteindre quoi que ce soit. On bloque les comptes concernés. On isole la sauvegarde.

Éteindre un hôte en catastrophe est rarement une bonne idée. Sa mémoire contient parfois la clé de chiffrement et les traces de l'intrus. Débrancher son réseau suffit souvent à arrêter la progression, tout en gardant l'essentiel pour l'enquête.

L'hyperviseur devient alors un allié : un instantané *avec la mémoire* fournit en quelques secondes une copie complète d'une machine compromise. C'est un moyen de collecte précieux, dont le cours [Investigation numérique (forensic)](../../../../cyber/forensic/investigation-numerique-forensic/index.md) détaille l'emploi.

## 15.3 Reconstruire

On ne nettoie pas un hyperviseur compromis. On le réinstalle, depuis un support vérifié, avec de nouveaux mots de passe et de nouveaux certificats. Les VM sont restaurées depuis une copie antérieure à l'intrusion, ce qui suppose d'en connaître la date.

L'ordre est toujours le même : d'abord le réseau d'administration, puis les hôtes, la sauvegarde, l'annuaire, et enfin les applications, selon la priorité fixée par la direction *avant* la crise.

**Scénario.** Un vendredi soir, un compte de prestataire sert à ouvrir la console de HELIOMED. SSH est activé sur les trois hôtes en deux minutes. L'alerte part, mais personne ne la lit avant le samedi matin. Quatre-vingt-dix machines sont chiffrées. La copie immuable est intacte : l'entreprise redémarre en quatre jours, sans payer. Dans son bilan, elle retient deux leçons. L'alerte existait, sans personne pour la recevoir. Et le compte du prestataire, ouvert pour une mission de trois semaines, avait quatorze mois.
