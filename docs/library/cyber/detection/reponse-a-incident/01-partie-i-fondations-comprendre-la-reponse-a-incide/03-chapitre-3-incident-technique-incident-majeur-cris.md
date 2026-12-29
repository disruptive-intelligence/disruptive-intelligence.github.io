---
title: 'Chapitre 3 — Incident technique, incident majeur, crise cyber : les seuils de bascule'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie I — Fondations : comprendre la réponse à incident'
  - index.md
---

## 3.1 Pourquoi cette distinction est critique

| Erreur | Ce qui se passe | Conséquence |
|---|---|---|
| **Sous-escalade** | L'informatique « gère en interne » 200 serveurs chiffrés | Délais légaux dépassés, direction informée par la presse |
| **Sur-escalade** | Cellule de crise pour un phishing bloqué | Panique, crédibilité usée, ressources gaspillées |

La décision doit reposer sur des critères écrits à l'avance, pas sur l'intuition de la personne d'astreinte.

## 3.2 Critères de bascule en incident majeur

**Un seul** de ces critères suffit :

- [ ] contrôleur de domaine, compte krbtgt ou compte d'administration du domaine compromis ;
- [ ] hyperviseur ou console d'administration centrale compromis (EDR, télédéploiement, sauvegarde) ;
- [ ] chiffrement ou destruction au-delà de quelques postes ;
- [ ] vol confirmé de données sensibles ;
- [ ] système industriel (OT) ou site d'importance vitale touché ;
- [ ] sauvegardes atteintes ;
- [ ] service critique pour le métier indisponible.

Effets immédiats : prestataire appelé, RSSI mobilisé, points de situation réguliers avec la direction informatique.

## 3.3 Critères de bascule en crise cyber

- [ ] activité arrêtée ou clients touchés ;
- [ ] exposition publique : revendication, article, réseaux sociaux ;
- [ ] notification obligatoire à une autorité ;
- [ ] demande d'extorsion ;
- [ ] risque pour la sécurité des personnes ;
- [ ] équipe technique dépassée.

```mermaid
flowchart LR
    A["Alerte"] --> B{"Atteinte confirmée<br/>ou très probable ?"}
    B -- "Non" --> C["Traitement courant"]
    B -- "Oui" --> D["Incident"]
    D --> E{"Un critère<br/>du § 3.2 ?"}
    E -- "Non" --> F["Équipe technique"]
    E -- "Oui" --> G["Incident majeur<br/>RSSI, prestataire"]
    G --> H{"Un critère<br/>du § 3.3 ?"}
    H -- "Non" --> I["Points réguliers<br/>avec la DSI"]
    H -- "Oui" --> J["Crise<br/>direction générale"]
```


## 3.4 Gouvernance technique vs gouvernance exécutive

| | Cellule technique | Cellule de crise |
|---|---|---|
| **Pilote** | IR lead | Direction générale ou personne mandatée |
| **Membres** | Analystes, administrateurs, prestataire, renseignement sur la menace | RSSI, DSI, juridique, communication, RH, DPO, métiers |
| **Décide** | Comment investiguer, contenir, évincer | Arrêter la production, payer ou non, communiquer, notifier |
| **Unité de temps** | Minutes et heures | Demi-journées et jours |

Le **RSSI fait la charnière**. Le lien passe par des points de situation (SitRep) : toutes les 4 à 6 heures en phase aiguë, une à deux fois par jour ensuite.

## 3.5 Temporalités divergentes et objectifs parfois contradictoires

- La technique veut **comprendre avant d'agir**.
- Le métier veut **redémarrer avant de comprendre**.
- L'arbitrage revient à la direction. L'IR lead lui apporte des options et leurs risques, pas une décision toute faite (chapitre 26).

> **Bonne pratique :** quand les objectifs divergent, poser la question « quelle décision serait la plus difficile à défendre si elle tournait mal ? » Redémarrer trop vite et être réinfecté se défend moins bien que deux jours d'arrêt de plus.

## 3.6 Fil rouge — BLACKTIDE : la bascule en crise

> **🔍 BLACKTIDE — Épisode 3**
>
> Samedi 14 mars, 01h00. L'investigation initiale progresse. En moins de 3 heures, l'équipe a établi :
> - DC01, DC02 et DC03 montrent des traces de PsExec et de modification GPO.
> - Le ransomware PhantomCrypt est en cours de déploiement via GPO — les serveurs de fichiers de 3 sites commencent à chiffrer.
> - Le trafic sortant vers le domaine C2 `update-srv-infra[.]xyz` est identifié (le même que dans [Cartographie des écosystèmes cybercriminels](../../../cti/cartographie-des-ecosystemes-cybercriminels/index.md)).
> - Le volume d'exfiltration est inconnu mais des flux suspects vers AWS S3 sont repérés dans les logs proxy.
>
> Nadia évalue : ce n'est plus un incident P2. C'est un incident P1 avec probable bascule en crise. Elle appelle Marc (RSSI) à 01h10 :
>
> « Marc, on a une compromission des 3 DC, un ransomware en cours de déploiement sur les serveurs de fichiers de Fos, Lyon et Cologne, et une exfiltration probable vers un serveur externe. Le site OIV est touché. Je recommande la bascule en crise. »
>
> Marc active la cellule de crise exécutive pour 06h00 le samedi matin. Les deux gouvernances — technique et exécutive — sont désormais actives en parallèle.
>
> À 01h20, Nadia produit le premier SitRep :
>
> **SITREP #1 — BLACKTIDE — 14/03/2026 01h20 (heure de Paris)**
> - **Ce qu'on sait :** 3 DC compromis, ransomware en cours de déploiement (3 sites touchés dont OIV Fos), trafic C2 identifié.
> - **Ce qu'on ne sait pas :** Étendue complète de la compromission. Volume de données exfiltrées. Identité de l'attaquant. Durée de présence dans le réseau.
> - **Ce qu'on fait :** Investigation en cours. Surveillance renforcée. Préparation des options de confinement.
> - **Ce qu'on envisage :** Confinement réseau des 3 sites impactés. Mobilisation PRIS. Notification ANSSI.
> - **Ce dont on a besoin :** Décision de confinement (impact production). Autorisation de notification ANSSI. Confirmation de la mobilisation du prestataire PRIS.

---
