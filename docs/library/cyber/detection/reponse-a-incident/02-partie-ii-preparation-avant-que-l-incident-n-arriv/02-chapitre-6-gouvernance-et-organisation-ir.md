---
title: Chapitre 6 — Gouvernance et organisation IR
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 6.1 L'équipe IR : composition et rôles

| Rôle | Ce qu'il fait | Ce qu'il doit savoir faire |
|---|---|---|
| **IR lead** | Pilote, répartit, arbitre, trace les décisions | Prioriser, parler à la direction |
| **Analyste forensic** | Collecte et analyse les machines | Collecte à chaud, artefacts Windows et Linux, mémoire |
| **Analyste journaux et réseau** | Interroge le SIEM, le proxy, le pare-feu, le DNS ; construit la chronologie | Requêtes, protocoles, corrélation |
| **Analyste CTI** | Relie l'attaque à une menace connue, anticipe la suite | Techniques des groupes, enrichissement d'indicateurs |
| **Exploitation / infrastructure** | Connaît le système, exécute les coupures et les réinitialisations | Architecture, dépendances |
| **Rédacteur de la main courante** | Écrit tout, avec l'heure | Écouter et noter |
| **RSSI** | Fait le lien avec la direction | Traduire, faire valider |

Trois personnes peuvent tenir tous ces rôles dans une petite structure. Chaque rôle doit pourtant porter **un nom**.

> **Bonne pratique :** le rôle oublié est celui de rédacteur. Le confier dès la première heure à quelqu'un qui n'enquête pas.

## 6.2 CSIRT interne vs prestataire PRIS

Faire appel à un prestataire dès que l'un de ces points est vrai :

- [ ] annuaire, hyperviseur ou sauvegardes touchés ;
- [ ] pas de compétence interne en collecte ou en analyse ;
- [ ] équipe déjà épuisée, ou incident parti pour durer ;
- [ ] besoin d'un rapport indépendant (plainte, assurance, autorité) ;
- [ ] assureur qui impose sa liste.

Un prestataire **ne connaît pas votre système**. Il perd ses premières heures à le comprendre. Préparer pour lui :

- le schéma réseau et la liste des domaines Active Directory ;
- les outils de sécurité et la durée de conservation des journaux ;
- la liste des comptes d'administration et des prestataires connectés ;
- un accès dédié, avec MFA, activable en quelques minutes ;
- un interlocuteur technique disponible.

Les six activités du référentiel PRIS sont au chapitre 4. Pour une petite organisation, le portail [17Cyber](https://17cyber.gouv.fr/) oriente vers des prestataires de proximité.

## 6.3 Chaîne d'escalade et RACI

- **Trois niveaux au maximum** avant la personne qui décide.
- **Un suppléant** par rôle.
- **Un délai** : sans réponse en 15 minutes, on passe au suivant.
- **Une délégation écrite** : la personne d'astreinte peut isoler, et dans quels cas couper Internet, sans attendre.

Un RACI type est en Annexe G. L'erreur classique : deux personnes qui décident, ou aucune.

## 6.4 Modèle de permanence et astreinte

- L'incident commence souvent le vendredi soir ou la veille d'un jour férié. L'attaquant choisit l'heure.
- Prévoir l'astreinte, la suppléance et le **rappel** de toute l'équipe un dimanche matin.
- Travailler par **équipes de 8 à 12 heures**, avec un passage de relais écrit.
- Penser à la logistique : repas, transport, chambre d'hôtel, garde d'enfants. L'ANSSI en fait un chapitre de son guide de préparation.

**Le passage de relais en cinq lignes :**

1. ce qui a changé pendant la vacation ;
2. les machines et comptes ajoutés au périmètre ;
3. les actions en cours, avec leur responsable ;
4. ce qui est attendu, et à quelle heure ;
5. ce qu'il ne faut surtout pas toucher.

## 6.5 Fil rouge — BLACKTIDE : la mobilisation

> **🔍 BLACKTIDE — Épisode 6**
>
> Nadia (IR lead) est d'astreinte ce week-end — elle répond en 3 minutes. Marc (RSSI) est d'astreinte — il répond en 2 sonneries. Le prestataire PRIS CyberForce est mobilisé à 23h30 — le consultant senior forensic, Thomas Hartmann, et un consultant spécialiste AD, Léa Chen, seront sur site samedi à 08h15 (SLA contractuel : 12h le week-end).
>
> L'expert AD interne d'Arvantis, Youssef Benmoussa, est en congé en Tunisie. Il est injoignable par téléphone (pas de réseau dans la zone). Il sera briefé par visioconférence dimanche matin quand il retrouvera du réseau. En attendant, Léa Chen (PRIS) couvrira l'analyse AD.
>
> L'analyste SOC N2, Karim, est en poste depuis 14h (début de shift à 14h). À 02h, cela fait 12 heures qu'il travaille. Nadia lui demande de rester encore 2 heures pour le passage de relais au N2 suivant, puis de dormir. L'analyste suivant, Fatima Zeroual, prend le relais SOC à 04h.

---
