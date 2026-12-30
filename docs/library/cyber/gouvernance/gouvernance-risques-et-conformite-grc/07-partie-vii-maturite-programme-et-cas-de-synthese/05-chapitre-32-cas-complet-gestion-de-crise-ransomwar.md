---
title: 'Chapitre 32 — Cas complet : gestion de crise ransomware dans une ETI'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

*Une ETI industrielle de 800 salariés, deux sites, un ERP dans le cloud et une production connectée, qui fabrique des machines. Son secteur et sa taille en font une entité importante au sens de NIS 2.*

## 32.1 Vendredi, 22 h 10 : les premières minutes

Un chef d'équipe appelle l'astreinte : les écrans de la ligne 2 affichent une demande de rançon. Dix minutes plus tard, les serveurs de fichiers sont inaccessibles. La somme réclamée est de 2 M€.

L'ingénieur d'astreinte applique la fiche réflexe : il ne redémarre rien, isole le réseau des sites, coupe les accès distants et appelle le RSSI. Celui-ci qualifie l'incident en P1 à 22 h 40 et déclenche la cellule de crise. La main courante commence par cette ligne, qui fixe le point de départ de tous les délais.

La coupure générale coûte une nuit de production. Le directeur général l'avait autorisée par avance, à la suite de l'exercice de l'année précédente. Sans cet accord, la discussion aurait pris une heure, et le site 2 aurait été chiffré à son tour.

## 32.2 La première nuit : décider

La cellule stratégique se réunit par téléphone à 23 h 30. Trois décisions sont prises. **On ne paie pas**, conformément à la position arrêtée à froid et à la recommandation de l'ANSSI. **On appelle le prestataire de réponse à incident**, dont le contrat est déjà signé, ainsi que l'assureur. **On prévient le personnel** du samedi par SMS, à partir d'une liste imprimée.

L'équipe technique vérifie une seule chose avant d'aller dormir : la copie immuable des sauvegardes est intacte. Toute la suite en dépend.

## 32.3 Les notifications

| Échéance | Action | Responsable |
|---|---|---|
| Samedi, 9 h | Notification initiale à l'ANSSI (limite : samedi, 22 h 40) | RSSI |
| Samedi, 11 h | Information des dix clients dont les livraisons sont touchées | Direction commerciale |
| Samedi, 16 h | Dépôt de plainte, avec les premiers éléments techniques | Juridique |
| Dimanche | Notification à la CNIL : données de salariés chiffrées, exfiltration non exclue | DPO |
| Lundi, avant 22 h 40 | Notification intermédiaire à l'ANSSI | RSSI |
| Mardi | Information des salariés sur les risques d'usurpation | RH et DPO |
| Un mois plus tard | Rapport final à l'ANSSI | RSSI |

Le DPO notifie sans attendre d'être certain du vol. Trois jours plus tard, les enquêteurs constatent qu'un volume important est sorti de l'entreprise le mercredi précédent. La notification est complétée, et ce qui aurait été un retard devient une mise à jour.

## 32.4 Reconstruire

L'objectif du PRA était de 48 heures pour les services essentiels, avec quatre heures de données perdues. La réalité est plus lente. L'enquête montre que l'attaquant disposait d'un compte d'administration de l'annuaire depuis dix-neuf jours. Restaurer la sauvegarde de la veille l'aurait réinstallé avec le reste.

L'équipe reconstruit donc l'annuaire à part, renouvelle les secrets, puis remet les services un à un, dans l'ordre de l'analyse d'impact : production, expéditions, paie, bureautique. La ligne 2 redémarre le lundi soir, l'ERP le mercredi, l'ensemble en douze jours. Le délai de 48 heures avait été calculé pour une panne, pas pour une intrusion.

## 32.5 Le retour d'expérience

Trois mesures manquaient : la gestion des comptes à privilèges, la séparation entre bureautique et production, la surveillance en dehors des heures ouvrées. Elles entrent dans le plan de traitement avec un budget. Une leçon plus discrète ressort des entretiens : une opératrice avait signalé une lenteur anormale le mercredi, et son message était resté dans une boîte que personne ne lisait le soir.

Ce qui a sauvé l'entreprise tient en quatre points, tous décidés avant : une sauvegarde hors d'atteinte, une autorisation de couper, un contrat déjà signé et un exercice qui avait mal tourné.

---
