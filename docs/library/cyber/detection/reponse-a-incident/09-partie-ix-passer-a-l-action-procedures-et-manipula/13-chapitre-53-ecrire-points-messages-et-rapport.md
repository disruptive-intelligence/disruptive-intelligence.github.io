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

Une bonne enquête mal racontée ne sert à personne. Pendant l'incident, on écrit pour que d'autres décident ; après, pour que l'on puisse vérifier et apprendre. Les modèles de ce chapitre sont à adapter **avant** d'en avoir besoin, et à faire relire par le juridique un jour où rien ne presse.

## 53.1 Le point de situation : un exemple réussi

Le point de situation, ou SITREP, est lu par des personnes qui n'ont que deux minutes et qui n'ont pas suivi la nuit. Il ne raconte pas le travail accompli, il donne l'état de la situation à une heure précise :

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


Ce qui le rend utile tient à peu de choses : des heures, des noms, une demande avec une limite, et l'inconnu écrit noir sur blanc. La ligne « on ignore » demande un peu de courage la première fois. Elle est pourtant ce qui rend les autres lignes crédibles.

La structure ne change jamais d'un point à l'autre. Le lecteur sait où regarder, et la comparaison entre le n° 2 et le n° 3 montre immédiatement ce qui a bougé.

## 53.2 Messages prêts à adapter

Ces messages sont courts parce qu'ils seront lus sur un téléphone, par des gens inquiets. Ils donnent des faits, une consigne et un rendez-vous. Les passages entre crochets sont à remplir.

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

Avant l'envoi, une relecture pose deux questions. Tout ce qui est écrit est-il **vérifié** ? Et serait-on gêné de voir ce message publié tel quel dans la presse ? Il le sera peut-être.

## 53.3 Le rapport final

Le rapport final a plusieurs lecteurs, qui ne liront pas les mêmes pages. La direction s'arrêtera au résumé, le DPO cherchera les données touchées, l'équipe technique ira droit aux preuves. On l'organise donc pour que chacun trouve sa partie sans lire le reste :

| Partie | Pour qui | Longueur |
|---|---|---|
| **Résumé** : faits, conséquences, cause, trois décisions attendues | Direction | 1 page |
| **Chronologie** | Tous | 1 à 2 pages |
| **Périmètre et données touchées** | DPO, juridique | 1 page |
| **Analyse technique**, avec renvoi aux preuves | Technique | Selon le cas |
| **Limites** : ce qui n'a pas pu être établi, et pourquoi | Tous | Une demi-page |
| **Recommandations** : risque, action, responsable, date | Direction et technique | 1 à 2 pages |
| **Annexes** : indicateurs, preuves, techniques ATT&CK | Technique | |

La partie « limites » est la première que l'on est tenté de supprimer. Elle évite pourtant qu'un avocat ou un assureur découvre lui-même, un an plus tard, ce que le rapport ne disait pas. Dans le même esprit, chaque affirmation porte son niveau de solidité :

- **établi** : « le service a été installé à 21:52:02 UTC (événement 7045, preuve BT-011) » ;
- **probable** : « l'entrée est **probablement** le VPN : première trace à 19:47, aucune trace antérieure » ;
- **non établi** : « les journaux ne permettent pas de dire si le dossier RH a été copié ».

---
