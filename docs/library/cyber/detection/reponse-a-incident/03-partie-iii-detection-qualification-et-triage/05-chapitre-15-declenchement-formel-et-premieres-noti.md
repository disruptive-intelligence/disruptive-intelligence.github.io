---
title: Chapitre 15 — Déclenchement formel et premières notifications
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 15.1 Ouverture formelle de l'incident

L'ouverture formelle marque le passage du mode « investigation exploratoire » au mode « réponse structurée ». Elle comprend la désignation du pilote (IR lead), la constitution de la cellule technique, l'ouverture du journal d'incident (chronologique, chaque action horodatée et signée — le document le plus important de l'incident, car il reconstitue la séquence des décisions et protège les décideurs), l'activation du canal de communication sécurisé (hors SI — application chiffrée validée à l'avance, ou téléphone — le SI interne est potentiellement compromis et ne peut plus être utilisé pour des communications sensibles), et l'attribution d'un nom de code (pour la communication interne et la traçabilité des documents).

Le nom de code ne doit évoquer ni la victime ni l'attaquant supposé : il circulera dans des courriers, des factures et des réservations de salle. Les participants au canal de secours se vérifient un par un, de vive voix.

> **Piège fréquent :** discuter de la réponse sur la messagerie ou la visioconférence de l'entreprise. L'attaquant lit parfois la conversation, et se connecte même à la réunion.

L'appel qui déclenche tout cela tient en trente secondes. Voici à quoi il ressemble quand il est réussi :

> « Ici Karim, SOC. J'ouvre un incident P2 à 22 h 45. Outil d'administration à distance lancé sur le contrôleur de domaine DC01 à 22 h 17, avec un compte de service, sans opération prévue. Rien n'a été coupé ni redémarré. J'ai besoin de toi pour piloter. Je t'envoie les éléments sur le canal de secours. »

Six informations y sont, et rien de plus : qui appelle, quel niveau, ce qui s'est passé, quand, ce qui a déjà été fait, et ce que l'on attend de la personne. La phrase « rien n'a été coupé ni redémarré » est celle que l'on oublie le plus souvent, alors qu'elle conditionne toute la collecte.

Avant de raccrocher, on vérifie que le minimum est en place :

- [ ] pilote désigné, à voix haute ;
- [ ] cellule technique nommée, avec un rédacteur ;
- [ ] main courante ouverte **hors du système compromis** ;
- [ ] canal de secours actif : application chiffrée ou téléphone, participants vérifiés un par un ;
- [ ] nom de code attribué, sans rapport avec la victime ni l'attaquant ;
- [ ] heure du prochain point fixée.

## 15.2 Première SitRep

Le premier SitRep est produit dans les 2 à 4 premières heures, à destination du RSSI et de la direction. Il suit une structure standardisée : ce qu'on sait (faits confirmés, cotés), ce qu'on ne sait pas (inconnues explicites), ce qu'on fait (actions en cours), ce qu'on envisage (prochaines étapes, options de confinement), et ce dont on a besoin (ressources, décisions, autorisations). Format : une page maximum, factuel, sans jargon technique excessif.

L'heure du **prochain** point est une information à part entière. Une direction qui sait qu'elle aura des nouvelles à 6 h ne rappelle pas toutes les vingt minutes. Le modèle est en Annexe C, et un exemple rédigé se trouve au chapitre 53.

## 15.3 Notifications urgentes

Les notifications qui ne peuvent pas attendre : ANSSI/CERT-FR pour les opérateurs d'importance vitale et les entités soumises à NIS 2 (24 heures pour la notification initiale), prestataire PRIS (si non encore mobilisé), assureur cyber (dans les conditions du contrat — souvent 24 à 48h), direction générale (information de la bascule en crise si applicable), et DPO, parce que le délai de 72 heures de la CNIL a peut-être déjà commencé à courir. Les notifications complètes (CNIL 72h, dépôt de plainte) viendront dans les jours suivants mais doivent être préparées dès maintenant.

Pour chacun, la raison de l'urgence n'est pas la même :

| À prévenir | Pourquoi si vite |
|---|---|
| **Prestataire de réponse** | Son délai d'arrivée court à partir de l'appel |
| **Assureur** | Délai contractuel, accord préalable sur les frais |
| **ANSSI** | 24 h pour les entités NIS 2 et le futur régime des opérateurs vitaux |
| **Direction générale** | Elle décide des arrêts et des communications |
| **DPO** | Le compteur de 72 h peut déjà tourner |

## 15.4 Fil rouge — BLACKTIDE : le déclenchement

> **🔍 BLACKTIDE — Épisode 15**
>
> 01h00 — Opération BLACKTIDE est officiellement ouverte. Nadia est IR lead. Canal Signal « IR-BLACKTIDE » activé avec 8 participants (Nadia, Karim, Marc/RSSI, David/admin astreinte, Fatima/SOC N2 relève, et 3 autres analystes mobilisables). Faute de poste de secours, le journal d'incident est ouvert sur l'ordinateur personnel de Nadia, hors du domaine. C'est un dépannage, pas un modèle : le journal passe le matin même sur un poste dédié fourni par le PRIS, et l'achat de postes de secours entre dans le RETEX.
>
> ANSSI notifiée à 08h00 le samedi (obligation OIV — site de Fos-sur-Mer impacté). Le CERT-FR accuse réception et propose un appui spécialisé OT pour le lundi. Prestataire PRIS CyberForce arrivé à 08h15 (Thomas Hartmann, consultant senior forensic, et Léa Chen, spécialiste AD). Assureur cyber AXA XL notifié à 10h00 le samedi (dans le délai contractuel de 48h).

---
