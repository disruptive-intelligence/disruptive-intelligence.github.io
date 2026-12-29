---
title: Annexe E — Playbooks types détaillés
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

Chaque playbook court renvoie à la procédure détaillée. Les commandes sont à adapter à vos outils.

## Playbook Ransomware — Éléments clés

- **Déclencheur** : fichiers renommés ou chiffrés, note de rançon, alerte EDR, suppression des copies de volume.
- **0 à 15 minutes** : couper Internet, mettre les sauvegardes hors d'atteinte, isoler les machines (pause, veille prolongée ou débranchement), alerter l'IR lead.
- **15 minutes à 4 heures** : préserver un contrôleur de domaine, trouver le moyen de déploiement, bloquer les comptes, garder la note et des fichiers chiffrés.
- **Escalade** : P1 d'office si un contrôleur de domaine, un hyperviseur ou les sauvegardes sont touchés.
- **Procédure** : chapitre 47.

## Playbook Compromission de compte — Éléments clés

- **Déclencheur** : connexion impossible géographiquement, MFA non demandée, règle de transfert, signalement.
- **0 à 15 minutes** : désactiver, changer le mot de passe, révoquer les sessions.
- **15 minutes à 4 heures** : méthodes MFA et appareils ajoutés, règles, délégations, applications, e-mails envoyés, autres comptes touchés.
- **Escalade** : compte à privilèges, direction, finance, ou plusieurs comptes.
- **Procédure** : chapitre 48.

## Playbook Exfiltration — Éléments clés

- **Déclencheur** : volume sortant anormal, outil de synchronisation inconnu, données trouvées à l'extérieur.
- **0 à 15 minutes** : identifier le canal, le couper, conserver les journaux de flux.
- **15 minutes à 4 heures** : machine source, compte, outil, données lues, volume minimal prouvé.
- **Escalade** : données personnelles, secrets d'affaires ou données de clients.
- **Procédure** : chapitre 51.

## Playbook Annuaire compromis — Éléments clés

- **Déclencheur** : DCSync, copie de `ntds.dit`, compte administrateur inconnu, stratégie de groupe modifiée.
- **0 à 15 minutes** : appeler l'IR lead, ne pas se connecter aux contrôleurs avec un compte habituel, exporter les journaux.
- **15 minutes à 4 heures** : préserver un contrôleur, mesurer la profondeur, préparer l'éviction.
- **Escalade** : P1 d'office, prestataire.
- **Procédure** : chapitre 49.

## Playbook Équipement de bordure — Éléments clés

- **Déclencheur** : faille exploitée annoncée par le CERT-FR ou l'éditeur, compte inconnu, fichier inattendu sur l'équipement.
- **0 à 15 minutes** : isoler par un autre équipement, exporter l'état et les journaux.
- **15 minutes à 4 heures** : corriger, changer les secrets, chercher les connexions vers l'intérieur.
- **Escalade** : compte de service d'annuaire configuré sur l'équipement, ou trace d'accès interne.
- **Procédure** : chapitre 50.

---
