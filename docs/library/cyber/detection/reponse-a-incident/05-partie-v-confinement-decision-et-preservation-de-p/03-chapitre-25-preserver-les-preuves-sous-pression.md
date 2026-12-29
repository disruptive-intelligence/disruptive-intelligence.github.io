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

| Ordre | Élément | Durée de vie |
|---|---|---|
| 1 | Mémoire, processus, connexions | Jusqu'à l'extinction |
| 2 | Caches DNS et ARP, sessions ouvertes | Minutes à heures |
| 3 | Journaux qui tournent vite | Heures à jours |
| 4 | Fichiers temporaires, artefacts système | Jusqu'à écrasement |
| 5 | Journaux centralisés | Selon la conservation |
| 6 | Disques, sauvegardes | Longtemps, sauf chiffrement |

Collecter **avant ou pendant** le confinement. Exception : un chiffrement en cours, où l'on coupe d'abord.

## 25.2 Chaîne de custody

Pour chaque élément :

- identifiant unique, par exemple `BT-007` ;
- machine, type de collecte, outil et version ;
- date et heure UTC, personne responsable ;
- empreinte **SHA-256** calculée tout de suite ;
- lieu de stockage, puis chaque transfert et chaque accès.

Deux copies : un **original scellé** que personne n'ouvre, une copie de travail. Chiffrer les supports : une image de serveur contient des mots de passe et des données personnelles.

![Boîtier Tableau relié à une clé USB, écran affichant le nombre de secteurs](../../../../assets/reponse-a-incident-bloqueur-ecriture.webp)

*Un bloqueur d'écriture se place entre le disque et le poste d'analyse : il laisse lire et empêche toute modification. Photo : [Tony Webster](https://commons.wikimedia.org/w/index.php?curid=68497539), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

## 25.3 Les erreurs qui détruisent les preuves

| Erreur | Ce qui est perdu |
|---|---|
| Redémarrer | Mémoire, connexions, code sans fichier |
| Laisser l'antivirus nettoyer | L'échantillon |
| Réinstaller ou restaurer par-dessus | Tous les artefacts |
| Se connecter avec un compte d'administrateur du domaine | Traces brouillées, et **secret offert à l'attaquant** |
| Copier des outils sur le disque suspect | Espace libre écrasé, donc fichiers supprimés perdus |
| Ouvrir les fichiers « pour voir » | Dates modifiées |
| Ne rien noter | La capacité d'expliquer |

Ces gestes viennent presque toujours de bonnes intentions. Une fiche d'une page collée dans la salle serveur évite la plupart d'entre eux.

## 25.4 Fil rouge — BLACKTIDE : la preuve perdue

> **🔍 BLACKTIDE — Épisode 25**
>
> Deux serveurs de fichiers (FS01-Lyon et FS01-Fos) ont été redémarrés par David (admin astreinte) à 23h30, avant l'arrivée du PRIS. Nadia documente factuellement : « Serveurs redémarrés sans collecte préalable — cause : absence de procédure. Conséquence : perte de la RAM et des artefacts de session. » Elle note dans ses recommandations RETEX : « Former les admins d'astreinte au premier réflexe IR : NE PAS redémarrer, APPELER l'IR lead. »

---
