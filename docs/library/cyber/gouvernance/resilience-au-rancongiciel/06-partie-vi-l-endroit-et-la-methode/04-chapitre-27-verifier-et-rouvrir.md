---
title: Chapitre 27 — Vérifier et rouvrir
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie VI — L'endroit et la méthode
  - index.md
---

La pression pour rouvrir augmente chaque jour. Elle est légitime, puisque l'entreprise perd de l'argent, et dangereuse, car une rechute coûte plus que l'attente. La seule façon de tenir est d'avoir écrit les conditions avant.

## 27.1 Les conditions du feu vert

- [ ] la porte d'entrée est connue, ou toutes les portes plausibles sont fermées ;
- [ ] les secrets sont renouvelés, comptes de service compris ;
- [ ] l'annuaire est assaini et ses contrôleurs sont neufs ;
- [ ] la détection couvre toutes les machines remises en service, et quelqu'un lit les alertes ;
- [ ] une nouvelle sauvegarde, immuable, a été faite et vérifiée ;
- [ ] l'administration se fait depuis des postes neufs ;
- [ ] le responsable du métier a testé une opération réelle et l'a confirmé par écrit.

Pour chaque application, une personne de l'informatique et une personne du métier signent. Cette signature évite les remises en route « discrètes » du soir, que l'on découvre trois jours plus tard.

## 27.2 Rouvrir par petites portes

On ne rétablit pas tous les flux d'un coup. On part d'une liste vide et on ajoute les échanges nécessaires, un par un. Les accès distants reviennent les derniers, avec un second facteur obligatoire. Les partenaires sont rebranchés après un échange direct, chacun ayant intérêt à savoir dans quel état se trouve l'autre.

## 27.3 Les semaines d'après

La surveillance reste renforcée pendant plusieurs semaines. On cherche activement les indices connus de l'attaque et l'on traite chaque alerte comme si l'intrus était revenu. La fin de crise se décide, elle ne se constate pas : une date, une réunion, un relevé de ce qui reste en mode dégradé, avec un responsable et une échéance pour chaque ligne.

> **Fil rouge, épisode 11**
>
> Le 14 novembre à 2 h 10, l'exercice devient réel. Le compte d'un prestataire de maintenance a servi à entrer trente-six jours plus tôt. Les machines virtuelles de la grande grappe s'éteignent les unes après les autres.
>
> L'alerte « extinction en série » réveille l'astreinte à 2 h 13. À 2 h 21, l'agent de sécurité coupe la prise. Les deux serveurs physiques qui portent l'annuaire, l'îlot de sauvegarde et la supervision des cuves n'étaient ni sur la même grappe, ni dans le même domaine d'administration. Ils sont intacts.
>
> À 6 heures, les premiers chauffeurs partent avec une tournée imprimée la veille, comme chaque soir depuis septembre.

---
