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

- [ ] pilote désigné, à voix haute ;
- [ ] cellule technique nommée, avec un rédacteur ;
- [ ] main courante ouverte **hors du système compromis** ;
- [ ] canal de secours actif : application chiffrée ou téléphone, participants vérifiés un par un ;
- [ ] nom de code attribué, sans rapport avec la victime ni l'attaquant ;
- [ ] heure du prochain point fixée.

**L'appel d'ouverture, en trente secondes :**

> « Ici Karim, SOC. J'ouvre un incident P2 à 22 h 45. Outil d'administration à distance lancé sur le contrôleur de domaine DC01 à 22 h 17, avec un compte de service, sans opération prévue. Rien n'a été coupé ni redémarré. J'ai besoin de toi pour piloter. Je t'envoie les éléments sur le canal de secours. »

Six informations : qui, quel niveau, quoi, quand, ce qui a été fait, ce qu'on attend.

> **Piège fréquent :** discuter de la réponse sur la messagerie ou la visioconférence de l'entreprise. L'attaquant lit parfois la conversation, et se connecte même à la réunion.

## 15.2 Première SitRep

Une page, dans les 2 à 4 premières heures, pour le RSSI et la direction. Cinq rubriques : ce qu'on sait, ce qu'on ne sait pas, ce qu'on fait, ce qu'on envisage, ce dont on a besoin. Le modèle est en Annexe C.

## 15.3 Notifications urgentes

| À prévenir | Pourquoi si vite |
|---|---|
| **Prestataire de réponse** | Son délai d'arrivée court à partir de l'appel |
| **Assureur** | Délai contractuel, accord préalable sur les frais |
| **ANSSI** | 24 h pour les entités NIS 2 et le futur régime des opérateurs vitaux |
| **Direction générale** | Elle décide des arrêts et des communications |
| **DPO** | Le compteur de 72 h peut déjà tourner |

La plainte et la notification à la CNIL se préparent dès maintenant.

## 15.4 Fil rouge — BLACKTIDE : le déclenchement

> **🔍 BLACKTIDE — Épisode 15**
>
> 01h00 — Opération BLACKTIDE est officiellement ouverte. Nadia est IR lead. Canal Signal « IR-BLACKTIDE » activé avec 8 participants (Nadia, Karim, Marc/RSSI, David/admin astreinte, Fatima/SOC N2 relève, et 3 autres analystes mobilisables). Faute de poste de secours, le journal d'incident est ouvert sur l'ordinateur personnel de Nadia, hors du domaine. C'est un dépannage, pas un modèle : le journal passe le matin même sur un poste dédié fourni par le PRIS, et l'achat de postes de secours entre dans le RETEX.
>
> ANSSI notifiée à 08h00 le samedi (obligation OIV — site de Fos-sur-Mer impacté). Le CERT-FR accuse réception et propose un appui spécialisé OT pour le lundi. Prestataire PRIS CyberForce arrivé à 08h15 (Thomas Hartmann, consultant senior forensic, et Léa Chen, spécialiste AD). Assureur cyber AXA XL notifié à 10h00 le samedi (dans le délai contractuel de 48h).

---
