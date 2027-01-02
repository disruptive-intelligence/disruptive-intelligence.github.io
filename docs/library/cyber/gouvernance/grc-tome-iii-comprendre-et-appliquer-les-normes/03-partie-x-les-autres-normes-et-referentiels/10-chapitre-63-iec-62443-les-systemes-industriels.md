---
title: 'Chapitre 63 — IEC 62443 : les systèmes industriels'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Dans une usine d'embouteillage, le RSSI du siège demande d'installer l'antivirus et de redémarrer chaque mois. Le responsable de production répond : « Votre redémarrage coûte 40 000 euros, et l'automate date de 2009. » Ils ont raison tous les deux. IEC 62443 est le langage qui leur permet de s'entendre.

## 63.1 Pourquoi un monde à part

Les systèmes industriels pilotent des objets physiques : vannes, robots, chaudières. Leurs priorités diffèrent. La **sécurité des personnes** passe en premier, puis la disponibilité. La confidentialité vient loin derrière. Les équipements vivent vingt ans. Certains ne supportent pas une simple analyse réseau.

On parle d'**OT**, pour *operational technology*, par opposition à l'informatique de gestion. Appliquer ISO 27002 à l'identique y fait des dégâts. La série IEC 62443 reprend les mêmes buts avec d'autres moyens.

## 63.2 Une série, plusieurs lecteurs

Le plus difficile est de savoir quelle partie lire. Cela dépend de son rôle.

| Vous êtes | Vous lisez | Sujet |
|---|---|---|
| **Exploitant** de l'usine | 2-1 (édition 2024) | Programme de sécurité |
| **Prestataire** d'intégration ou de maintenance | 2-4 (édition 2023) | Ce que l'exploitant peut exiger de vous |
| **Concepteur** d'une installation | 3-2, puis 3-3 | Découpage et niveaux, exigences du système |
| **Fabricant** d'équipement | 4-1 et 4-2 | Développement sûr, exigences du composant |

Certaines parties ont été refondues récemment, d'autres attendent. La 3-3, sur les exigences du système, date toujours de 2013 ; sa révision a commencé en 2025[^c63-etat]. Elle reste la référence la plus citée dans les cahiers des charges.

## 63.3 Zones, conduits et niveaux

Deux idées suffisent à comprendre l'essentiel.

La première est le découpage. Une **zone** regroupe des équipements qui ont le même besoin de protection. Un **conduit** est le passage contrôlé entre deux zones. L'atelier d'embouteillage est une zone, le laboratoire qualité une autre, le réseau de bureau une troisième. On contrôle les conduits, puisque l'on ne peut pas toujours corriger les machines.

La seconde est le **niveau de sécurité**, de 1 à 4, selon l'adversaire à tenir en échec : l'erreur ou le hasard, l'attaquant avec des moyens simples, l'attaquant compétent avec des connaissances du domaine, l'attaquant avec des moyens étendus. On distingue le niveau **visé**, le niveau **atteint**, et le niveau **dont l'équipement est capable**. Un automate capable du niveau 2, installé avec son mot de passe d'usine, n'atteint pas le niveau 1.

```mermaid
flowchart LR
    B["Zone bureau<br/>messagerie, gestion"] -- "conduit :<br/>pare-feu, zone tampon" --> S["Zone supervision<br/>postes opérateurs"]
    S -- "conduit :<br/>flux autorisés" --> A["Zone automates<br/>ligne 1"]
    M["Mainteneur<br/>à distance"] -- "conduit :<br/>accès ouvert sur demande" --> S
```


## 63.4 Corriger quand on ne peut pas redémarrer

On ne renonce pas aux correctifs, on les planifie autrement. On évalue si la faille est atteignable, on la bloque au niveau du conduit, on attend l'arrêt technique, on teste avec le fournisseur. On surveille entre-temps. Chaque décision est écrite, avec une date de fin.

La maintenance à distance mérite un soin particulier. Un accès permanent, ouvert par un fabricant pour « rendre service », est l'un des chemins les plus dangereux. On l'ouvre sur demande, pour une durée, sous surveillance, et on le referme.

## 63.5 Par où commencer dans une usine

On marche. On dresse l'inventaire avec les équipes de maintenance, qui connaissent des machines que le réseau ne montre pas. On dessine les flux réels. On isole l'atelier du réseau de bureau. On sauvegarde les programmes des automates, hors ligne. On organise un exercice où l'usine fonctionne sans supervision.

Le premier dialogue utile n'est pas technique. On demande au responsable de production : « Qu'est-ce qui vous empêche de dormir ? » Il parlera d'arrêt de ligne, de qualité, d'accident. La sécurité commence là. L'ANSSI propose d'ailleurs des guides dédiés aux systèmes industriels, avec une démarche de classification plus accessible pour débuter.

[^c63-etat]: IPCS et HSD, [Korte beschrijving van de delen van de IEC 62443](https://securitydelta.nl/media/com_hsd/report/818/document/IPCS-HSD-Korte-beschrijving-delen-van-de-IEC62443-2026-Def.pdf), février 2026 ; IEC, [62443-2-1:2024](https://webstore.iec.ch/en/publication/62883).
