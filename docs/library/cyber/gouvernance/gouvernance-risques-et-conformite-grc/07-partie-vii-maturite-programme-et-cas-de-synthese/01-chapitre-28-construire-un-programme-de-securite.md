---
title: Chapitre 28 — Construire un programme de sécurité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

## 28.1 Par où commencer

Un nouveau RSSI est attendu sur des résultats rapides et sur une vision. Les deux se préparent ensemble. Le premier mois sert à écouter : rencontrer les directions, comprendre ce qui fait vivre l'organisation, relire les derniers audits, demander ce qui empêche les équipes de dormir. L'évaluation initiale de maturité vient ensuite, avec les CIS Controls IG1 comme repère rapide, ou les six fonctions du NIST CSF 2.0 pour le positionnement général.

L'erreur classique est de commencer par écrire. Un RSSI qui passe ses six premiers mois sur une PSSI de quatre-vingts pages n'a rien protégé et a déjà perdu l'attention de la direction. L'inverse existe aussi : empiler des outils sans cadre, puis découvrir que personne ne regarde les alertes.

## 28.2 Les dix premières mesures

1. **L'inventaire des actifs**, même imparfait, car tout le reste en dépend.
2. **L'authentification multifacteur** sur les accès d'administration et les accès distants.
3. **Les correctifs**, automatisés là où c'est possible, avec une priorité pour ce qui est exposé.
4. **Les sauvegardes** 3-2-1 avec une copie immuable, et un test de restauration.
5. **L'EDR** sur tous les postes et serveurs, avec quelqu'un pour traiter les alertes.
6. **Les journaux centralisés** des systèmes essentiels : annuaire, VPN, messagerie, administration.
7. **La politique de mots de passe** et le gestionnaire qui la rend applicable.
8. **La sensibilisation continue**, avec un moyen simple de signaler.
9. **Le plan d'incident** et les contacts d'urgence, imprimés.
10. **La segmentation** du réseau, en commençant par isoler l'administration et les sauvegardes.

Les cinq premières couvrent une grande part du risque courant. Les réussir crédibilise le RSSI et débloque la suite du budget. L'annexe D en donne une version plus complète.

## 28.3 La feuille de route

La feuille de route tient en deux horizons : un plan détaillé à un an, avec des jalons, un budget et des responsables, et une trajectoire à trois ans, plus large. Chaque chantier répond à trois questions : quel risque réduit-il, qui le porte, comment saura-t-on qu'il est terminé ?

On limite volontairement le nombre de chantiers simultanés. Cinq projets menés à bien changent la situation, alors que quinze projets à 40 % l'aggravent, parce que chacun croit être protégé. On garde aussi une marge pour l'imprévu, car il y aura un incident, un audit ou une nouvelle loi. L'annexe J propose un plan de 90 jours et un calendrier annuel.

## 28.4 Le budget

Le budget se défend dans la langue de celui qui le signe. Quatre arguments portent : le coût d'un incident plausible comparé au coût de la prévention, l'obligation réglementaire, l'exigence des clients et les prérequis des assureurs. Le repère souvent cité de 5 à 15 % du budget informatique donne un ordre de grandeur, pas une justification. Une entreprise qui a négligé le sujet pendant dix ans devra faire davantage pendant deux ans.

Trois présentations valent mieux qu'une. L'**option minimale** couvre les obligations et dit clairement quels risques restent. L'**option recommandée** ramène les risques critiques à un niveau acceptable. L'**option ambitieuse** va plus loin. La direction choisit, et accepte par la même occasion ce qu'elle ne finance pas. On n'oublie ni les coûts récurrents ni les ressources humaines : un outil sans personne pour l'exploiter est une dépense, pas une protection.

## 28.5 L'organisation : interne, partagée ou externalisée

| Modèle | Atout | Limite | Pour qui |
|---|---|---|---|
| SOC interne | Connaît le contexte, maîtrise complète | Une surveillance permanente demande au moins huit à dix personnes | Grandes organisations, secteurs sensibles |
| SOC externalisé (MSSP, MDR) | Couverture continue, mise en route rapide | Connaît mal le métier, dépendance | ETI, organisations sans équipe de nuit |
| Modèle hybride | Garde la décision en interne | Coordination à soigner | La plupart des ETI |
| RSSI à temps partagé | Expérience accessible à une petite structure | Peu de présence, autorité limitée | PME, petites collectivités |

On externalise une activité, jamais la responsabilité. Il faut donc garder en interne au moins une personne capable de comprendre ce que dit le prestataire, de le contredire et de décider. Le chapitre 38 traite du contrat et du suivi.

---
