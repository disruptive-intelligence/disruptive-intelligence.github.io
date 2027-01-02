---
title: Chapitre 58 — Les guides ISO par sujet
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

incidents, fournisseurs, cloud, reprise

ISO 27002 consacre deux pages à un sujet. Certains méritent un livre. C'est le rôle des guides spécialisés. Aucun ne se certifie. On les ouvre quand un chantier démarre, et on en tire une méthode.

## 58.1 ISO 27035, gérer les incidents

Cette série décrit la gestion des incidents en cinq temps : se préparer, détecter et rapporter, évaluer et décider, répondre, apprendre. Les deux premières parties ont été rééditées en 2023. Une quatrième, sur la coordination entre plusieurs organisations, date de 2024.

Son apport le plus utile est la séparation entre **événement** et **incident**, avec un point de décision entre les deux. Beaucoup d'équipes sautent ce point. Elles traitent tout comme un incident et s'épuisent, ou rien, et passent à côté.

## 58.2 ISO 27036, les relations avec les fournisseurs

La série compte plusieurs parties : présentation, exigences, chaîne d'approvisionnement matérielle et logicielle, cloud. Elle suit la vie de la relation, de l'idée d'externaliser jusqu'à la fin du contrat. Elle rappelle une évidence rarement appliquée : on prépare la sortie avant d'entrer.

La partie consacrée à la chaîne d'approvisionnement aide à poser les bonnes questions sur les composants, l'intégrité des livraisons et les mises à jour. Elle complète utilement ce que demandent NIS 2 et le *Cyber Resilience Act*.

## 58.3 ISO 27017 et 27018, le cloud

**ISO/IEC 27017** ajoute des conseils pour les services en nuage, côté fournisseur et côté client. La deuxième édition, de juillet 2026, s'aligne enfin sur ISO 27002:2022 et clarifie la répartition des responsabilités, y compris avec les partenaires qui revendent ou administrent le service[^c58-17]. Une attestation fondée sur l'édition de 2015 reste un document honnête, mais elle décrit un autre âge du cloud.

**ISO/IEC 27018** vise les fournisseurs de cloud public qui traitent des données personnelles pour leurs clients. Elle a été rééditée en août 2025. Elle leur demande notamment de ne pas utiliser les données pour leur publicité, de dire où elles se trouvent et de signaler les demandes des autorités.

Un fournisseur n'est pas « certifié ISO 27018 » au sens strict, puisque le texte donne des conseils. Ce que l'on voit sur les sites commerciaux est en général un certificat ISO 27001 dont la déclaration d'applicabilité intègre ces mesures, accompagné d'une attestation. On demande donc cette déclaration.

## 58.4 ISO 27031, préparer l'informatique à la continuité

Refondue en 2025 après quatorze ans, cette norme relie la continuité de l'entreprise et la reprise informatique. Elle traduit les délais voulus par les métiers en exigences techniques, puis en essais. C'est le mode d'emploi de la mesure 5.30.

## 58.5 Choisir ses lectures

| Le besoin | Le guide | Le chapitre de ce cours |
|---|---|---|
| Mon équipe ne sait pas quand ouvrir un incident | 27035-1 | 102 |
| Je confie une activité importante à l'extérieur | 27036 | 98 à 100 |
| Je compare des fournisseurs de cloud | 27017, 27018 | 101 |
| Mes délais de reprise sont décidés au hasard | 27031 | 103 et 104 |
| Je dois choisir une méthode de risque | 27005 | 26 |

Il existe aussi des guides gratuits et souvent plus directs, publiés par l'ANSSI, l'ENISA ou le NIST. Une petite équipe peut très bien s'en contenter. L'intérêt des guides ISO tient au vocabulaire commun avec les clients étrangers et les auditeurs.

[^c58-17]: BSI, [ISO/IEC 27017:2026 et 27018:2025](https://www.bsigroup.com/zh-TW/insights-and-media/insights/blogs/iso-27017-2026-iso-27018-2025-cloud-security-personal-data-protection/) ; IEC, [fiche de la 2e édition](https://webstore.iec.ch/en/publication/115400).
