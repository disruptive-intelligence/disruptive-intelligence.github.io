---
title: Chapitre 20 — Les fonctions à couvrir
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie V — L'équipe
  - index.md
---

## 20.1 Partir des fonctions, pas des postes

Une petite équipe ne peut pas avoir un spécialiste par sujet. Elle doit pourtant couvrir tous les sujets. On liste donc d'abord les **fonctions**, puis on décide qui les assure : une personne de l'équipe, quelqu'un d'une autre équipe, un prestataire, ou personne, en le sachant.

| Fonction | Ce qu'elle fait | Chez Ardelane |
|---|---|---|
| Pilotage | Stratégie, budget, relation avec la direction | Sofia Renard |
| Risques et conformité | Analyses, politiques, preuves, clients, fournisseurs | Poste créé en année 2 |
| Architecture et projets | Avis sur les projets, choix techniques | Ingénieur sécurité |
| Exploitation des protections | Réglage des outils, accès, chiffrement | Ingénieur, avec l'exploitation informatique |
| Vulnérabilités | Trier, faire corriger, vérifier | Analyste, avec les administrateurs |
| Surveillance et détection | Lire les alertes, enquêter | Prestataire, analyste comme correspondante |
| Réponse à incident | Contenir, comprendre, rétablir | Prestataire sous contrat, pilotage interne |
| Sécurité industrielle | Ateliers, automates, fabricants de machines | Poste créé en année 1, rattaché à la production |
| Sensibilisation | Former, recueillir les signalements | Analyste, avec les ressources humaines |

L'ANSSI a publié un panorama des métiers de la cybersécurité, et l'agence européenne ENISA un cadre de douze profils appelé ECSF[^c20-metiers]. Ils donnent un vocabulaire commun pour rédiger une fiche de poste ou comparer deux candidatures.

## 20.2 Les trous

Une fonction sans personne se voit rarement, sauf lorsqu'on la cherche. Trois manquent très souvent. La **sécurité des ateliers**, que l'informatique croit gérée par la production et réciproquement. La **gestion des identités**, partagée entre les ressources humaines qui connaissent les départs et l'informatique qui ferme les comptes. Et la **relève** : si la directrice ou l'ingénieur s'absente trois mois, que se passe-t-il ?

## 20.3 Séparer certaines tâches

La personne qui exploite une protection ne devrait pas être la seule à dire si elle fonctionne. Dans une équipe de quatre, la séparation complète est impossible. On s'en approche avec des moyens simples : un contrôle croisé entre deux collègues, un audit externe annuel, et l'envoi des journaux d'administration vers un endroit que les administrateurs ne peuvent pas modifier.

[^c20-metiers]: ANSSI, [Panorama des métiers de la cybersécurité](https://cyber.gouv.fr/publications/panorama-des-metiers-de-la-cybersecurite) ; ENISA, [European Cybersecurity Skills Framework](https://www.enisa.europa.eu/topics/skills-and-competences/skills-development/european-cybersecurity-skills-framework-ecsf).

---
