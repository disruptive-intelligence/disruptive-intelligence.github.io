---
title: Chapitre 13 — Voir venir
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie III — Protéger les hyperviseurs
  - index.md
---

Entre l'arrivée de l'attaquant sur la virtualisation et le chiffrement, il s'écoule généralement quelques heures. C'est la dernière occasion d'éviter la reprise. Elle se manque presque toujours pour la même raison : les événements existaient, dans un journal que personne ne lisait.

## 13.1 Six signaux qui ne trompent guère

La virtualisation est un monde calme. Les mêmes personnes y font les mêmes gestes, aux mêmes heures. Quelques événements y sont si rares qu'ils justifient un appel téléphonique, même la nuit.

| Signal | Pourquoi il compte |
|---|---|
| Un membre ajouté à un groupe d'administration de la virtualisation ou de la sauvegarde | Prise de contrôle par l'annuaire |
| SSH démarré sur un ou plusieurs hôtes | Préparation du dépôt du programme |
| `execInstalledOnly` désactivé, exception ajoutée au mode de verrouillage | Levée des protections |
| Le disque d'un contrôleur de domaine rattaché à une autre machine | Vol de l'annuaire |
| Extinction de nombreuses machines virtuelles en quelques minutes | Le chiffrement commence |
| Suppression massive d'instantanés ou de travaux de sauvegarde | Déni de reprise en cours |

## 13.2 Faire sortir les journaux

Un journal conservé sur l'hôte disparaît avec lui. On configure chaque hôte et la console pour envoyer leurs événements vers un collecteur situé ailleurs, en `syslog`. L'opération prend une demi-heure et conditionne tout le reste, y compris l'enquête.

Côté annuaire, l'ajout d'un membre à un groupe produit l'événement 4728 pour un groupe global, 4732 pour un groupe local et 4756 pour un groupe universel. La règle suivante, au format Sigma, couvre les groupes sensibles. On remplace les noms par ceux de son organisation.

```yaml
title: Ajout à un groupe d'administration de la virtualisation ou de la sauvegarde
status: experimental
description: Un compte rejoint un groupe qui permet de détruire serveurs ou sauvegardes.
logsource:
  product: windows
  service: security
detection:
  selection:
    EventID:
      - 4728
      - 4732
      - 4756
    TargetUserName:
      - 'ESX Admins'
      - 'vSphere Admins'
      - 'Veeam Administrators'
  condition: selection
falsepositives:
  - Changement prévu, à rapprocher d'un ticket
level: high
```


Pour les hôtes, on cherche dans les journaux reçus les commandes caractéristiques : `execInstalledOnly`, `vim-cmd vmsvc/power.off`, `esxcli vm process kill`, `chmod` suivi d'une exécution depuis `/tmp`.

## 13.3 Décider avant

Une alerte à trois heures du matin ne vaut que par ce que la personne d'astreinte a le droit de faire. On écrit donc la décision à l'avance : sur tel signal, **isoler la sauvegarde** sans demander l'avis de quiconque. L'ANSSI recommande de prévoir ce geste sous la forme d'un « bouton rouge », par exemple un script ou la coupure d'un commutateur.[^bp13] Une sauvegarde isolée à tort coûte une nuit de copie. L'inverse coûte l'entreprise.

> **Fil rouge, épisode 6**
>
> Le bouton rouge des Trois Rives est une vraie prise. Le serveur et le stockage de sauvegarde passent par un petit commutateur à part, branché sur une prise commandée. L'agent de sécurité du site, présent toutes les nuits, a une consigne plastifiée : sur appel de l'astreinte et mot convenu, il coupe.
>
> Au premier essai, il lui faut quatre minutes. Au deuxième, une minute vingt.

[^bp13]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), recommandation R24.

---
