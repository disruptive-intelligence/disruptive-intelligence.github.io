---
title: Chapitre 25 — Préserver les preuves sous pression
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

## 25.1 L'ordre de volatilité

La collecte de preuves doit suivre l'ordre de volatilité — du plus éphémère au plus durable. La **mémoire vive** s'efface à l'extinction (collecte en 10 à 20 minutes). L'**état des processus et connexions réseau** est dynamique (capture via EDR ou ligne de commande). Les **fichiers temporaires et artefacts système** persistent jusqu'à écrasement. Les **logs** persistent jusqu'à rotation (jours à mois). Les **disques** persistent indéfiniment (sauf chiffrement par le ransomware).

Le principe fondamental : collecter AVANT ou PENDANT le confinement, pas après. Le confinement peut impliquer l'extinction de machines (perte de RAM), la modification de configurations réseau (perte de l'état réseau), ou la restauration de systèmes (écrasement des artefacts).

Une seule exception, déjà rencontrée : un chiffrement en cours. Dans ce cas on coupe d'abord et l'on collecte ensuite, sur ce qui reste.

Entre la mémoire et les journaux se trouve une zone que l'on oublie, celle des éléments qui durent de quelques minutes à quelques jours :

| Ordre | Élément | Durée de vie |
|---|---|---|
| 1 | Mémoire, processus, connexions | Jusqu'à l'extinction |
| 2 | Caches DNS et ARP, sessions ouvertes | Minutes à heures |
| 3 | Journaux qui tournent vite | Heures à jours |
| 4 | Fichiers temporaires, artefacts système | Jusqu'à écrasement |
| 5 | Journaux centralisés | Selon la conservation |
| 6 | Disques, sauvegardes | Longtemps, sauf chiffrement |

## 25.2 Chaîne de custody

Chaque acquisition est documentée avec un formulaire de chaîne de custody (template en Annexe C) : identifiant unique de la preuve, description (machine, type d'acquisition), analyste responsable, date et heure de l'acquisition, outil et version utilisés, hash SHA256 de l'image ou du fichier, lieu de stockage, et journal des accès ultérieurs.

L'empreinte se calcule **tout de suite**, pas le lendemain : c'est elle qui permettra d'affirmer que le fichier analysé en juin est bien celui qui a été copié en mars. On conserve deux exemplaires, un **original scellé** que personne n'ouvre et une copie de travail. Les supports sont chiffrés, car une image de serveur contient des mots de passe et des données personnelles : la perdre dans un train serait un second incident.

![Boîtier Tableau relié à une clé USB, écran affichant le nombre de secteurs](../../../../assets/reponse-a-incident-bloqueur-ecriture.webp)

*Un bloqueur d'écriture se place entre le disque et le poste d'analyse : il laisse lire et empêche toute modification. Photo : [Tony Webster](https://commons.wikimedia.org/w/index.php?curid=68497539), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

## 25.3 Les erreurs qui détruisent les preuves

Redémarrer un serveur compromis sans collecte mémoire préalable (RAM perdue — irréversible). Lancer un scan antivirus qui supprime ou met en quarantaine le malware (sample perdu — le hash est peut-être préservé dans les logs, mais le binaire est détruit). Restaurer un système depuis une sauvegarde avant acquisition forensic (tous les artefacts écrasés). Modifier des configurations réseau avant capture de l'état (connexions actives perdues). Ne pas documenter les actions prises (impossible de reconstituer la séquence pour le retex ou la procédure judiciaire).

Deux autres erreurs sont moins connues et tout aussi coûteuses. La première est de **se connecter à la machine compromise avec un compte d'administrateur du domaine** « pour voir ce qui se passe » : en plus de brouiller les traces, on dépose ses identifiants dans la mémoire d'un système que l'attaquant contrôle. La seconde est de copier ses outils sur le disque suspect : ils écrasent l'espace libre, c'est-à-dire précisément l'endroit où se trouvent les fichiers supprimés que l'on espérait retrouver.

Chacune de ces erreurs est commise régulièrement par des administrateurs IT qui agissent de bonne foi mais sans formation IR. La formation des IT à « ne pas toucher avant le forensic » est un investissement de préparation critique (Ch.5).

Une fiche d'une page, affichée dans la salle serveur, évite la plupart de ces gestes. Elle n'a besoin de dire que trois choses : ne redémarre pas, débranche le réseau, appelle ce numéro.

## 25.4 Fil rouge — BLACKTIDE : la preuve perdue

> **🔍 BLACKTIDE — Épisode 25**
>
> Deux serveurs de fichiers (FS01-Lyon et FS01-Fos) ont été redémarrés par David (admin astreinte) à 23h30, avant l'arrivée du PRIS. Nadia documente factuellement : « Serveurs redémarrés sans collecte préalable — cause : absence de procédure. Conséquence : perte de la RAM et des artefacts de session. » Elle note dans ses recommandations RETEX : « Former les admins d'astreinte au premier réflexe IR : NE PAS redémarrer, APPELER l'IR lead. »

---
