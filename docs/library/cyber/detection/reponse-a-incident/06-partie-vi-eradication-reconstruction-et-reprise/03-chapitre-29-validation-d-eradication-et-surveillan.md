---
title: Chapitre 29 — Validation d'éradication et surveillance post-nettoyage
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 29.1 Comment savoir qu'on a vraiment éradiqué

On ne le sait jamais avec certitude. La confiance vient de trois choses :

- l'entrée est connue et fermée ;
- les contrôles passent sur **tout** le parc, pas sur un échantillon ;
- rien ne réapparaît sous surveillance.

## 29.2 Checklist de validation technique

- [ ] agent EDR présent et actif sur chaque machine, exceptions listées ;
- [ ] indicateurs de l'attaque recherchés partout : hash, noms, domaines, adresses ;
- [ ] tâches, services et clés de démarrage comparés à une référence ;
- [ ] membres des groupes privilégiés justifiés un par un ;
- [ ] stratégies de groupe et droits de l'annuaire relus ;
- [ ] règles de messagerie et applications cloud revues ;
- [ ] aucun flux vers les destinations de l'attaquant ;
- [ ] équipements de bordure à jour, secrets changés ;
- [ ] audit d'annuaire refait (PingCastle, Purple Knight) et comparé au précédent ;
- [ ] exclusions antivirus vérifiées.

## 29.3 Hunts post-nettoyage

Pendant **quatre semaines** au moins, chercher ce que **cet** attaquant referait :

| Il a utilisé | On cherche |
|---|---|
| Des tâches planifiées | Toute tâche créée depuis le jour J (4698) |
| `rclone` | L'outil, même renommé, et tout volume sortant inhabituel |
| Un Golden Ticket | 4769 sans 4768 correspondante, comptes privilégiés depuis une machine inattendue |
| Le VPN d'un prestataire | Toute connexion depuis un nouvel appareil ou un nouveau pays |
| Des comptes au nom crédible | Toute création de compte (4720), tout ajout à un groupe (4728, 4732, 4756) |

Une trace trouvée relance le cycle : enquête, retrait, nouvelle validation. La méthode est dans [Threat hunting — introduction et méthodes](../../threat-hunting-introduction-et-methodes/index.md).

## 29.4 Seuil de confiance

Après trois à quatre semaines sans réapparition, déclarer :

- le **niveau de confiance** ;
- le **risque restant**, par exemple « 14 machines hors service non contrôlées » ;
- la **surveillance conservée**, et sa durée ;
- la personne qui accepte ce risque, et la date.

## 29.5 Fil rouge — BLACKTIDE : la validation

> **🔍 BLACKTIDE — Épisode 29**
>
> 3 semaines de surveillance renforcée post-éradication. Hunting quotidien sur les IoC PhantomCrypt (hash, domaines C2, patterns de beaconing). Monitoring continu des flux réseau vers les IP/domaines identifiés. Audit AD hebdomadaire via PingCastle (score passé de D à B après le durcissement). Scan EDR approfondi de tout le parc (100 % — y compris les 8 % auparavant non couverts, sur lesquels l'EDR a été déployé en urgence pendant l'incident).
>
> Résultat : aucun indicateur de réapparition après 3 semaines. Marc (RSSI) déclare l'éradication réussie avec un niveau de confiance « élevé ».

---
