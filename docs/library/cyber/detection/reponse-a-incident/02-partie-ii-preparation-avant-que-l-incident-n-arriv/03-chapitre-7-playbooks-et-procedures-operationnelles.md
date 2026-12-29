---
title: Chapitre 7 — Playbooks et procédures opérationnelles
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 7.1 Qu'est-ce qu'un playbook IR

- Le **plan de réponse** fixe le cadre général. Le **playbook** donne les gestes pour un cas précis.
- Il se lit à 3 h du matin par une personne fatiguée : actions numérotées, responsables, seuils de décision, commandes.
- La première action doit pouvoir être faite dans les cinq minutes.

## 7.2 Playbooks essentiels

| Playbook | Déclencheur | Premier geste | Détail |
|---|---|---|---|
| **Phishing** | Signalement, e-mail détecté | Retrouver tous les destinataires et ceux qui ont cliqué | [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md) |
| **Rançongiciel** | Fichiers renommés, note de rançon, alerte EDR | Couper Internet, protéger les sauvegardes | Chapitre 47 |
| **Compte compromis, fraude au virement** | Connexion anormale, règle de transfert | Bloquer le compte, révoquer les sessions | Chapitre 48 |
| **Active Directory compromis** | DCSync, compte administrateur inconnu | Préserver un contrôleur de domaine, préparer l'éviction | Chapitre 49 |
| **Équipement de bordure** | Avis de sécurité, alerte du CERT-FR | Isoler, exporter l'état avant le correctif | Chapitre 50 |
| **Vol de données** | Volume sortant, revendication | Trouver le canal, le couper, mesurer | Chapitre 51 |
| **Serveur web compromis** | Webshell, défiguration | Isoler, copier les journaux et le site | Chapitre 52 |
| **Malware sur un poste** | Alerte EDR ou antivirus | Isoler, vérifier l'exécution, chercher ailleurs | [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md) |
| **Compromission cloud** | Alerte Entra ID, CloudTrail | Révoquer les sessions, revoir les applications autorisées | Chapitre 48 |

## 7.3 Concevoir un bon playbook

| Bloc | Contenu |
|---|---|
| **En-tête** | Nom, version, date, auteur, déclencheur |
| **0 à 15 minutes** | Gestes autorisés sans validation, avec un responsable |
| **15 minutes à 4 heures** | Questions à trancher, requêtes et commandes prêtes |
| **Confinement** | Critères pour isoler, couper ou observer ; effet sur le métier |
| **Escalade** | Seuils et destinataires |
| **Communication** | Qui informer, avec quel message |
| **Clôture** | Vérifications, documents à produire, date du RETEX |

Test simple : le donner à une personne qui ne l'a pas écrit et la regarder dérouler les dix premières minutes.

## 7.4 Maintenir les playbooks vivants

Réviser un playbook :

- après chaque utilisation réelle ;
- après chaque exercice ;
- quand un outil ou l'architecture change ;
- une fois par an dans tous les cas.

## 7.5 Fil rouge — BLACKTIDE : le playbook ransomware insuffisant

> **🔍 BLACKTIDE — Épisode 7**
>
> Arvantis a un playbook ransomware — incomplet. Il décrit les actions de confinement réseau (isolation VLAN, coupure Internet) mais ne couvre pas le cas d'un AD compromis en profondeur (pas de procédure de double reset krbtgt, pas de procédure de reconstruction DC). Il ne mentionne pas l'articulation avec l'ANSSI en cas d'OIV impacté. Il ne traite pas le cas spécifique de l'environnement OT (comment confiner le réseau sans arrêter les automates SCADA ?). Et il n'a jamais été testé en exercice.
>
> Nadia l'utilise comme base mais doit improviser sur environ 40 % des actions. Elle note dans le journal : « Playbook ransomware utilisé — lacunes identifiées : pas de procédure AD compromis, pas de volet OT, pas de volet notification OIV. À mettre à jour en RETEX. »

---
