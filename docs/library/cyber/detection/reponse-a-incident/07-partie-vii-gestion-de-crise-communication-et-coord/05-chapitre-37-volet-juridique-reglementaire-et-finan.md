---
title: Chapitre 37 — Volet juridique, réglementaire et financier
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VII — Gestion de crise, communication et coordination
  - index.md
---

## 37.1 Le dépôt de plainte en détail

La plainte se dépose au commissariat, à la brigade de gendarmerie, ou par courrier au procureur de la République, par le représentant légal ou une personne munie d'un pouvoir écrit. On distingue la plainte simple (le parquet décide de poursuivre ou non) et la plainte avec constitution de partie civile (l'organisation se constitue partie civile et peut accéder au dossier d'instruction, ce dont un avocat évalue l'intérêt). Le dossier de plainte technique comprend la chronologie des faits, les indicateurs de compromission, les dommages constatés (chiffrement, exfiltration, arrêt de production), et l'estimation des préjudices (directs et indirects).

Le pouvoir écrit est le détail qui bloque un samedi matin : la personne d'astreinte se présente avec un excellent dossier, mais rien ne prouve qu'elle peut agir au nom de l'entreprise. Il se prépare à l'avance et se range dans la pochette de crise. À la sortie, on garde précieusement le récépissé : l'assureur le demandera.

Si une assurance doit jouer, la plainte est déposée dans les 72 heures (chapitre 9), avec les éléments disponibles, et complétée ensuite.

## 37.2 Le volet RGPD

La notification CNIL sous 72h comprend la nature de la violation (type de données, nombre de personnes, catégories de personnes concernées), les conséquences probables (risque d'usurpation d'identité, risque financier, risque de discrimination), et les mesures prises (confinement, éradication, notification aux personnes). La notification aux personnes concernées est obligatoire quand le risque est élevé (article 34 RGPD) — elle doit être claire, compréhensible, et inclure des recommandations concrètes (changer ses mots de passe, surveiller ses comptes bancaires, signaler toute activité suspecte).

Le message aux personnes mérite autant de soin que la notification à l'autorité. Il dit, en mots simples :

1. ce qui s'est passé et quand ;
2. quelles données **les** concernent ;
3. ce qu'elles risquent : hameçonnage, usurpation, fraude ;
4. ce qu'elles peuvent faire ;
5. qui contacter.

La deuxième information est celle que l'on escamote le plus souvent. Un courrier qui annonce que « certaines données ont pu être concernées » n'aide personne ; il faut dire à cette personne-là si son numéro de sécurité sociale ou ses coordonnées bancaires en font partie.

Une organisation sous-traitante prévient ses clients sans attendre : c'est à eux de notifier la CNIL.

## 37.3 Coût total de l'incident

L'estimation du coût total est un exercice nécessaire pour le retex, pour l'assureur, et pour le conseil d'administration. Les mesures de durcissement durables se présentent à part : elles ne sont pas un coût de l'incident, mais un investissement que l'incident a rendu évident. Les catégories de coûts incluent les coûts directs (prestataire PRIS, reconstruction IT, outils d'urgence, heures supplémentaires), la perte d'exploitation (production arrêtée × jours × marge), les coûts juridiques (avocat, procédure, notification CNIL, notification personnes), les coûts de communication (agence de communication de crise, communiqués, notifications individuelles), les coûts de durcissement (mesures post-incident, plan structurel), et les coûts indirects (perte de clients, atteinte à la réputation, impact sur le cours de bourse, attrition des talents).

Ce compte se tient **dès le premier jour**, avec les justificatifs. Reconstituer trois mois plus tard les heures passées par quinze personnes pendant douze nuits est presque impossible, et c'est pourtant exactement ce que l'assureur demandera.

| Poste | Exemples |
|---|---|
| **Réponse** | Prestataire, heures supplémentaires, matériel d'urgence |
| **Reconstruction** | Serveurs, licences, intégration |
| **Activité perdue** | Production, pénalités, retards |
| **Juridique** | Avocats, notifications, contentieux |
| **Communication** | Agence, courriers, assistance téléphonique |
| **Durcissement** | Mesures durables : à présenter à part |
| **Indirect** | Clients perdus, réputation, départs |

## 37.4 Fil rouge — BLACKTIDE : le bilan financier

> **🔍 BLACKTIDE — Épisode 37**
>
> Coût total estimé : **8,5 M€**.
> - Prestataire PRIS CyberForce : 350 K€ (2 consultants le premier jour, jusqu'à 8 pendant l'éviction, trois semaines au total).
> - Reconstruction et remédiation IT : 1,2 M€ (reconstruction DC, serveurs de fichiers, sauvegardes immuables, déploiement EDR 100 %).
> - Perte de production (3 sites × 12 jours, stocks déduits) : 3 M€.
> - Plan de durcissement structurel 18 mois : 1,5 M€, dont 1,2 M€ de budget exceptionnel (NDR, PAW, tiering, M365 E5, Sysmon, exercices).
> - Frais juridiques et communication : 500 K€ (avocat, communication de crise, notifications CNIL + personnes).
> - Impact commercial et réputationnel estimé : 1,8 M€ (perte de contrats, dépréciation de marque).
> - Heures supplémentaires et assistance aux utilisateurs : 200 K€.
>
> Couverture assurance AXA XL : 3,2 M€ (frais IR + perte d'exploitation, dans la limite du plafond de 5 M€ après franchise).
> Reste à charge pour Arvantis : environ 5,3 M€.

---
