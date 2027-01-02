---
title: 'Chapitre 76 — DORA : la résilience numérique de la finance'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

Une société de gestion de 45 personnes pensait que DORA visait les grandes banques. Le règlement la concerne. Son informatique est entièrement confiée à un prestataire, et sa directrice des opérations demande : « Alors c'est lui qui doit être conforme ? » Non. On peut sous-traiter un service, pas sa responsabilité.

## 76.1 Qui, et jusqu'où

Le règlement couvre une vingtaine de catégories d'acteurs : banques, assureurs, sociétés de gestion, établissements de paiement, plateformes de crypto-actifs, infrastructures de marché. Il s'applique depuis le 17 janvier 2025. En France, l'ACPR et l'AMF se partagent la surveillance.

La **proportionnalité** joue. Les très petites entités et certaines structures bénéficient d'un cadre allégé. Il reste un minimum incompressible : connaître ses systèmes, gérer ses incidents, tenir la liste de ses prestataires, savoir repartir.

## 76.2 La notion qui commande tout : la fonction critique ou importante

Une fonction est **critique ou importante** si son arrêt nuirait gravement aux résultats, à la solidité ou à la continuité de l'établissement, ou l'empêcherait de respecter ses obligations. La moitié du règlement dépend de cette qualification. Elle décide des clauses, des tests, du niveau de surveillance et du plan de sortie.

On la mène avec les métiers, à partir de la question suivante : « Si ce service s'arrête trois jours, qui ne peut plus faire quoi, et qui l'apprend ? » Deux excès guettent. Tout classer critique rend la charge impossible. Classer presque rien attire l'attention du superviseur. On écrit les critères, on les applique à toutes les fonctions, on fait valider le résultat.

## 76.3 Le cadre de gestion du risque informatique

DORA décrit une boucle complète : identifier les fonctions et les actifs, protéger, détecter, répondre et rétablir, apprendre, communiquer. Une entreprise certifiée ISO 27001 y reconnaît ses habitudes. Quatre différences méritent l'attention.

**L'organe de direction est responsable en dernier ressort.** Il approuve la stratégie, fixe la tolérance au risque, alloue un budget et se forme. **Le contrôle est séparé** : une fonction indépendante surveille le risque informatique, selon le modèle des trois lignes. **Le détail est réglementaire** : un règlement délégué précise les politiques, la gestion des accès, le chiffrement ou les changements[^c76-rts]. On ne choisit pas librement ses mesures comme avec ISO. **La revue est annuelle**, et elle suit aussi tout incident majeur.

## 76.4 Classer un incident en quelques heures

L'incident doit d'abord toucher un service qui soutient une fonction critique ou importante. On examine ensuite plusieurs critères : clients et transactions touchés, réputation, durée et indisponibilité, étendue géographique, pertes de données, effet économique. Le règlement délégué fixe des seuils[^c76-class]. Un accès malveillant réussi, qui peut entraîner une perte de données, pèse à lui seul très lourd. Sinon, il faut atteindre au moins deux des autres seuils.

Faire ce calcul pour la première fois pendant une panne est irréaliste. On prépare une feuille avec les chiffres utiles : nombre de clients par service, transactions par heure, montant par jour, pays. Le jour venu, on ajuste au lieu de chercher.

| Étape | Délai |
|---|---|
| Notification initiale | 4 heures après le classement en incident majeur, et au plus tard 24 heures après la détection |
| Rapport intermédiaire | 72 heures après la notification initiale |
| Rapport final | Un mois après le rapport intermédiaire |

Une entité peut aussi signaler, de sa propre initiative, une **menace importante**. Peu le font. C'est pourtant apprécié, et cela aide les autres.

## 76.5 Ce que le superviseur regarde

Les premiers retours de contrôle convergent partout sur les mêmes faiblesses : un registre des prestataires incomplet, des fonctions critiques classées sans méthode, des plans de sortie théoriques, des tests limités à l'informatique, et un conseil d'administration qui reçoit des diapositives sans poser de question. Aucune de ces cinq faiblesses ne se corrige avec un outil.

[^c76-rts]: Règlement délégué (UE) 2024/1774 du 13 mars 2024, sur les outils, méthodes et politiques de gestion du risque lié aux TIC ; texte de base : [règlement (UE) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj?locale=fr).
[^c76-class]: [Règlement délégué (UE) 2024/1772](https://eur-lex.europa.eu/eli/reg_del/2024/1772/oj?locale=fr) du 13 mars 2024, sur la classification des incidents.
