---
title: Chapitre 5 — Pourquoi la préparation détermine tout
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 5.1 Le constat récurrent des retex

Les mêmes défauts reviennent, et presque aucun n'est technique :

| Constat le jour J | Ce qui manquait avant |
|---|---|
| Personne ne sait où est le plan | Il n'a jamais été testé |
| Le numéro du RSSI n'est plus le bon | Une vérification tous les six mois |
| Impossible de suivre l'attaquant dans PowerShell | La journalisation des scripts |
| Les sauvegardes sont chiffrées avec le reste | Une copie hors ligne |
| Plus de messagerie, donc plus de contact | Un canal de secours |

Tous ces points se corrigent avant l'incident, pour un coût faible.

## 5.2 Les trois dimensions de la préparation

- **Technique** : outils, journaux, sauvegardes, isolation réseau, accès d'urgence.
- **Organisation** : plan de réponse, playbooks, escalade, contrats, contacts.
- **Humaine** : formation, réflexes, capacité à tenir sous pression.

Négliger une dimension annule les deux autres. Un SIEM parfait ne sert à rien si personne ne lit ses alertes.

L'ANSSI consacre un guide entier à cette étape. Il distingue, pour chaque sujet, ce qui se fait **en anticipation** et ce qui se fait **en réaction**[^c5-prep].

## 5.3 Le plan de réponse à incident (IRP)

**Ce qu'il contient :**

- [ ] périmètre : sites, systèmes, activités couverts ;
- [ ] taxonomie et niveaux de gravité, avec des exemples ;
- [ ] critères de bascule en incident majeur et en crise ;
- [ ] rôles, suppléants et coordonnées à jour ;
- [ ] procédure d'escalade : qui appelle qui, dans quel ordre ;
- [ ] playbooks, ou l'endroit où les trouver ;
- [ ] modèles de messages : salariés, direction, ANSSI, CNIL, clients ;
- [ ] décisions déjà tranchées : qui peut couper Internet la nuit, sans autre accord ?

**Ses qualités :**

- 10 à 20 pages, pas 85 ;
- une version **papier** et une copie **hors du système d'information** : poste hors domaine, clé chiffrée, espace de secours validé par l'organisation ;
- une relecture tous les six mois et après chaque incident ;
- un test au moins une fois par an.

> **Piège fréquent :** le plan « vitrine », long, validé par la direction, et que personne n'a lu.

**La pochette de crise**, à garder imprimée au même endroit :

- [ ] annuaire de crise (y compris prestataires, assureur, opérateur, hébergeur) ;
- [ ] schéma réseau et liste des systèmes critiques, dans l'ordre de redémarrage ;
- [ ] emplacement des sauvegardes et procédure de restauration ;
- [ ] procédure pour couper Internet et les liens entre sites ;
- [ ] numéros de contrat : assurance, prestataire, support des éditeurs ;
- [ ] clés de récupération BitLocker et comptes « bris de glace », sous enveloppe scellée ;
- [ ] fiches réflexes du CERT-FR et main courante vierge.

## 5.4 Fil rouge — BLACKTIDE : l'état de préparation d'Arvantis

> **🔍 BLACKTIDE — Épisode 5**
>
> L'IRP d'Arvantis existe — un document de 85 pages rédigé 2 ans plus tôt par un consultant externe, validé par la direction, stocké sur SharePoint. Il n'a jamais été testé en conditions réelles. Le numéro du prestataire PRIS est à jour. Celui de l'ANSSI aussi. Le numéro personnel du DPO a changé il y a 3 mois — l'IRP n'a pas été mis à jour. Nadia l'a dans son téléphone — elle le retrouve. Par chance.
>
> L'IRP couvre les grandes lignes (escalade, classification, notification) mais ne contient pas de playbook ransomware détaillé. Il ne mentionne pas la procédure de double reset du krbtgt. Il ne traite pas l'articulation IT/OT. Et surtout : il est stocké sur SharePoint, qui est hébergé sur l'infrastructure Microsoft 365 d'Arvantis — si l'attaquant avait bloqué le tenant M365, l'IRP aurait été inaccessible.

[^c5-prep]: ANSSI, [Cyberattaques et remédiation : préparer la remédiation](https://messervices.cyber.gouv.fr/documents-guides/preparation_remediation_fr-web.pdf)

---
