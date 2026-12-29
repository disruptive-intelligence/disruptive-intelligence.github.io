---
title: Chapitre 38 — Clôture de l'incident et retour d'expérience (RETEX)
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VIII — Post-incident, maturité et capitalisation
  - index.md
---

## 38.1 Quand considérer l'incident clos

- **Technique** : éradication validée, surveillance terminée sans alerte, provisoire retiré.
- **Métier** : activité normale, retard rattrapé.
- **Administratif** : notifications complètes, plainte déposée, rapport remis, preuves archivées avec une durée de conservation.

La clôture s'écrit : date, personne qui décide, risques restants, actions ouvertes avec un nom et une échéance.

## 38.2 Le RETEX structuré

Deux à quatre semaines après la clôture. Deux heures suffisent, avec un ordre du jour :

| Temps | Sujet |
|---|---|
| 20 min | **Chronologie**, sans jugement : « redémarré à 23 h 30, sans collecte » |
| 20 min | **Ce qui a marché**, à conserver |
| 30 min | **Ce qui a coincé** |
| 30 min | **Causes** : cinq pourquoi sur les trois points les plus graves |
| 20 min | **Actions** : cinq au maximum pour les 30 prochains jours |

**Exemple de cinq pourquoi :**

1. Pourquoi les sauvegardes quotidiennes ont-elles été chiffrées ? Le NAS était joignable depuis les serveurs.
2. Pourquoi joignable ? Même segment réseau.
3. Pourquoi le même segment ? Le NAS a été installé en urgence il y a trois ans.
4. Pourquoi cela n'a-t-il pas été corrigé ? Personne ne suit les écarts d'architecture.
5. Pourquoi personne ? Aucun responsable désigné.

L'action utile n'est pas « déplacer le NAS », mais « désigner un responsable et revoir les écarts chaque trimestre ». Il faut faire les deux.

**Bonne ou mauvaise recommandation :**

| À éviter | Préférer |
|---|---|
| « Sensibiliser les utilisateurs » | « MFA résistante au phishing pour les 40 comptes à privilèges, avant le 30 juin, responsable : équipe identité » |
| « Améliorer la supervision » | « Alerte sur toute création de compte administrateur, testée une fois par mois » |

## 38.3 Culture du RETEX sans blâme

- On cherche **ce qui a rendu l'erreur possible**, pas qui l'a commise.
- Une personne sanctionnée pour avoir parlé, et la suivante se taira.
- La règle s'annonce en début de réunion, par la direction.

## 38.4 Fil rouge — BLACKTIDE : le RETEX final

> **🔍 BLACKTIDE — Épisode 38 (conclusion du fil rouge)**
>
> Réunion RETEX le jeudi 30 avril 2026, 3 semaines après la clôture. Présents : Nadia (IR lead), Marc (RSSI), Thomas et Léa (PRIS CyberForce), Karim et Fatima (SOC), David (admin), le DPO, et un représentant de la direction générale.
>
> **15 recommandations validées :**
>
> | # | Recommandation | Priorité | Budget | Échéance |
> |---|---------------|----------|--------|----------|
> | 1 | Segmentation IT/OT physique (pare-feu dédié) | Critique | 150 K€ | J+30 |
> | 2 | Sauvegardes immuables (cloud WORM) | Critique | 80 K€/an | J+21 |
> | 3 | MFA sur tous les accès externes y compris prestataires | Critique | 30 K€ | J+14 |
> | 4 | Déploiement EDR 100 % du parc | Critique | 60 K€ | J+30 |
> | 5 | Exercice de crise annuel avec la direction | Haute | 25 K€/an | J+90 |
> | 6 | Upgrade M365 E5 (rétention logs étendue) | Haute | 200 K€/an | J+60 |
> | 7 | NDR déployé sur les segments critiques | Haute | 180 K€ | J+120 |
> | 8 | Tiering model AD (Tier 0/1/2 + PAW) | Haute | 250 K€ | J+180 |
> | 9 | Formation IR pour les admins d'astreinte | Haute | 15 K€ | J+45 |
> | 10 | Révision des comptes de service (suppression droits DA inutiles) | Haute | Interne | J+30 |
> | 11 | Sysmon déployé sur tout le parc | Moyenne | 40 K€ | J+90 |
> | 12 | Clause MFA obligatoire dans les contrats prestataires | Moyenne | Interne | J+60 |
> | 13 | DLP sur les partages de fichiers sensibles | Moyenne | 120 K€ | J+180 |
> | 14 | Playbooks IR mis à jour (AD compromis, OT, notification OIV) | Haute | Interne | J+30 |
> | 15 | Comptes break glass créés et sécurisés | Haute | 5 K€ | J+7 |
>
> Le conseil d'administration approuve un budget exceptionnel de 1,2 M€ pour le plan de durcissement, étalé sur 18 mois.

---
