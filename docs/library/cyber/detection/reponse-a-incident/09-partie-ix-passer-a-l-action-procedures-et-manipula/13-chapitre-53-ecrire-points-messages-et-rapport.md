---
title: 'Chapitre 53 — Écrire : points, messages et rapport'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 53.1 Le point de situation : un exemple réussi

```text
SITREP n° 3 - BLACKTIDE - 14/03/2026 11:00 UTC          TLP:AMBER+STRICT
Gravité : P1, crise ouverte

ON SAIT      3 contrôleurs de domaine compromis. 3 serveurs de fichiers chiffrés
             (Fos, Lyon, Cologne). Sites coupés depuis 00:30 UTC, coupure vérifiée.
             Sauvegardes sur bandes intactes, dernière : 7 mars.
ON IGNORE    Si d'autres sites sont touchés. Réponse attendue à 18:00 UTC.
ON FAIT      Analyse de DC01 (Thomas, 14:00). Recherche sur les 12 autres sites
             (Karim, 18:00). Test d'une bande hors réseau (David, 20:00).
ON ENVISAGE  Éviction mercredi soir, avec réinstallation des 3 contrôleurs.
IL FAUT      Accord pour acheter 6 serveurs. Accord avant 16:00 UTC.
ÉCHÉANCES    ANSSI fait. Assureur fait. CNIL et plainte avant le 17/03.
PROCHAIN     15:00 UTC
```


Ce qui le rend utile : des heures, des noms, une demande avec une limite, et l'inconnu écrit noir sur blanc.

## 53.2 Messages prêts à adapter

**Aux salariés, premier message :**

> Un incident informatique est en cours. Nos équipes et des spécialistes y travaillent.
> **Merci de :** ne pas allumer ou brancher votre ordinateur professionnel ; ne pas utiliser la clé USB d'un collègue ; signaler tout message étrange au [numéro].
> **Pour travailler aujourd'hui :** [consigne par service].
> Si un journaliste ou un client vous interroge, transmettez au [contact].
> Prochain message à [heure], par SMS.

**Aux clients et partenaires :**

> Le [date], nous avons détecté un incident de sécurité sur une partie de nos systèmes. Nous avons isolé les systèmes concernés et mobilisé des spécialistes.
> À ce stade, [service] est interrompu. [Service] fonctionne.
> Par précaution, nous vous conseillons de [bloquer nos connexions distantes / vérifier par téléphone toute demande de virement].
> Nos analyses se poursuivent. Nous vous écrirons au plus tard le [date].
> Contact : [nom, téléphone].

**À la presse :**

> [Organisation] a été victime d'une cyberattaque le [date]. Les systèmes touchés ont été isolés et une enquête est en cours. Les autorités compétentes ont été informées. Nous communiquerons de nouveau lorsque des éléments vérifiés seront disponibles.

**Aux personnes dont les données sont touchées :**

> Le [date], une personne non autorisée a accédé à des fichiers contenant **votre nom, votre adresse et votre RIB**.
> **Ce que cela peut entraîner :** de faux messages ou appels à votre nom, ou une tentative de prélèvement.
> **Ce que nous vous conseillons :** surveillez votre compte, contestez tout prélèvement inconnu auprès de votre banque, ne donnez aucun code par téléphone.
> **Ce que nous avons fait :** [mesures]. La CNIL a été informée.
> Une question : [numéro, horaires, e-mail du DPO].

## 53.3 Le rapport final

| Partie | Pour qui | Longueur |
|---|---|---|
| **Résumé** : faits, conséquences, cause, trois décisions attendues | Direction | 1 page |
| **Chronologie** | Tous | 1 à 2 pages |
| **Périmètre et données touchées** | DPO, juridique | 1 page |
| **Analyse technique**, avec renvoi aux preuves | Technique | Selon le cas |
| **Limites** : ce qui n'a pas pu être établi, et pourquoi | Tous | Une demi-page |
| **Recommandations** : risque, action, responsable, date | Direction et technique | 1 à 2 pages |
| **Annexes** : indicateurs, preuves, techniques ATT&CK | Technique | |

Chaque affirmation porte son niveau de solidité :

- **établi** : « le service a été installé à 21:52:02 UTC (événement 7045, preuve BT-011) » ;
- **probable** : « l'entrée est **probablement** le VPN : première trace à 19:47, aucune trace antérieure » ;
- **non établi** : « les journaux ne permettent pas de dire si le dossier RH a été copié ».

---
