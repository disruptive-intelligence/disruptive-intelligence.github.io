---
title: Atelier 10 — Quatre demandes, un seul plan
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

*Temps conseillé : 1 h 30. Livrable : un tableau commun et un plan de neuf mois.*

**La situation.** Vexia (fictive) fabrique des capteurs pour véhicules et machines. 260 personnes, deux sites, 48 M€ de chiffre d'affaires. Elle est certifiée ISO 9001 depuis dix ans. En un mois, elle reçoit quatre demandes.

1. Un constructeur automobile exige un label TISAX dans dix mois.
2. Un client industriel demande que ses capteurs « respectent IEC 62443 ».
3. Son assureur réclame la double authentification, des sauvegardes hors ligne testées et un plan de réponse aux incidents sous trois mois.
4. Le directeur commercial veut ISO 27001, « pour le marché allemand ».

L'équipe sécurité compte une personne. La responsable qualité propose son aide.

**Votre travail.** Dites ce que chaque demande vise vraiment. Repérez le socle commun. Construisez un plan. Décidez ce que vous ne ferez pas cette année.

??? success "Corrigé commenté"
    **Ce que chaque demande vise.** TISAX juge la sécurité de l'information sur un site, selon un label à faire préciser par écrit. La demande du client industriel est mal formulée : « 62443 » est une série. Pour un fabricant, il s'agit probablement de la 4-1 (développement) et de la 4-2 (composant). Il faut poser la question. L'assureur demande trois mesures concrètes avec une date courte. ISO 27001 est un souhait, sans client identifié.

    **Le socle commun.** Politique, rôles, inventaire, accès, sauvegarde, incidents, fournisseurs, sensibilisation : ces sujets répondent aux demandes 1, 3 et 4. La qualité apporte déjà la maîtrise des documents, l'audit interne, la revue de direction et le traitement des écarts.

    **Le plan.** Mois 1 à 3 : les trois mesures de l'assureur, qui réduisent aussi le risque réel ; précisions écrites demandées aux deux clients. Mois 2 à 6 : analyse d'écart sur le catalogue ISA2027, qui s'applique aux évaluations commandées en 2027, et traitement du socle. Mois 6 : audit interne par la responsable qualité, formée. Mois 7 à 9 : évaluation TISAX. En parallèle, un développeur et un chef de projet produit font un état des lieux de la 4-1 sur **un** capteur.

    **Ce que l'on ne fait pas.** Le certificat ISO 27001. Le travail réalisé pour TISAX y mène, et l'on réévaluera quand un client le demandera par écrit. On ne promet pas non plus la « conformité 62443 » de toute la gamme.

    **Le point le plus manqué** : le produit. Un capteur vendu dans l'Union relève aussi du *Cyber Resilience Act* (chapitre 79). La demande du client et la loi convergent, et c'est un bien meilleur argument pour obtenir des moyens.

    **Critères d'évaluation** (sur 20) : les demandes floues sont clarifiées avant d'agir (5) ; la date de l'assureur passe en premier (3) ; l'existant qualité est réutilisé (4) ; un renoncement est assumé (4) ; le lien avec le produit est vu (4).
