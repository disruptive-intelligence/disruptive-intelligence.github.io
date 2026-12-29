---
title: Chapitre 2 — L'Incident Response comme discipline d'orchestration
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie I — Fondations : comprendre la réponse à incident'
  - index.md
---

## 2.1 Ce qui distingue l'IR du SOC

| | SOC | Réponse à incident (IR) |
|---|---|---|
| **Rythme** | Permanent | Activée quand un incident est confirmé, fermée à la clôture |
| **Question** | Cette alerte est-elle réelle ? | Jusqu'où est allé l'attaquant, et comment le sortir ? |
| **Livrable** | Alerte qualifiée, ticket | Périmètre, chronologie, plan d'éviction, rapport |
| **Décisions** | Isoler un poste, bloquer un compte | Couper un site, réinitialiser un annuaire |

- Dans une petite structure, les mêmes personnes portent les deux casquettes. Il faut alors dire à voix haute : « on passe en réponse à incident ».
- Le travail sur une alerte isolée est traité dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

## 2.2 Ce qui distingue l'IR du forensic

- Le **forensic** cherche une reconstitution complète et démontrable, parfois devant un juge.
- L'**IR** cherche une réponse suffisante pour décider : « ce serveur est-il compromis ? Je dois choisir de l'isoler dans 30 minutes. »
- Les deux avancent en parallèle : l'IR guide les gestes immédiats, un analyste dédié ou un prestataire approfondit.

Les artefacts et leur lecture sont détaillés dans [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md).

## 2.3 Ce qui distingue l'IR de la gestion de crise

- La **gestion de crise** réunit direction, communication, juridique et métiers. Elle traite la stratégie, l'image, le droit et l'argent.
- L'**IR** en est le volet technique.
- Un analyste qui commente des événements Windows devant la direction perd du temps. Un dirigeant qui choisit seul les serveurs à couper prend un risque qu'il ne mesure pas.
- L'articulation se fait par une seule personne, en général le RSSI (chapitre 3).

## 2.4 Le rôle d'orchestration de l'IR lead

La personne qui pilote n'est pas la meilleure en analyse. Elle :

- garde la **vue d'ensemble** et la main courante à jour ;
- confie à chaque analyste **une question précise** et une échéance ;
- **arbitre** quand tout est urgent ;
- **traduit** : « le compte krbtgt est compromis » devient « l'attaquant peut se faire passer pour n'importe qui dans le domaine » ;
- **trace** les décisions et leurs raisons.

> **Bonne pratique :** la personne qui pilote ne touche pas au clavier. Dès qu'elle analyse un journal, plus personne ne pilote.

## 2.5 La logique fondamentale

temps court, forte incertitude, conséquences élevées

| En temps normal | En incident |
|---|---|
| Des semaines d'étude | Des heures, parfois des minutes |
| Tests en préproduction | Action directe en production |
| Information complète | Information partielle et changeante |
| Erreur rattrapable | Erreur parfois définitive |

Quatre fautes coûtent cher : isoler sans prévenir le métier, redémarrer avant d'avoir collecté, communiquer trop tôt, contenir trop tard. Le chapitre 26 donne une méthode pour décider malgré le doute.

## 2.6 Fil rouge — BLACKTIDE : l'organisation de la réponse

> **🔍 BLACKTIDE — Épisode 2**
>
> 22h45. Karim appelle Nadia Moreau, IR lead d'Arvantis. Elle décroche immédiatement — elle était d'astreinte ce week-end.
>
> Nadia pose les questions de cadrage en 5 minutes : « Qu'est-ce qu'on voit ? » (PsExec + GPO Defender sur DC01). « Depuis quand ? » (l'alerte EDR date de 22h17, mais on ne sait pas depuis quand l'attaquant est dans le réseau). « Combien de systèmes ? » (DC01 confirmé, à vérifier sur les autres DC). « L'attaquant est-il toujours actif ? » (probablement — l'exécution est récente). « Est-ce qu'on a touché à quelque chose ? » (non, Karim n'a fait qu'observer).
>
> Nadia active le protocole de réponse :
> - Ouverture du canal Signal « IR-BLACKTIDE » (canal pré-configuré, hors SI d'entreprise — le SI interne n'est plus de confiance).
> - Appel au RSSI, Marc Delaunay (réveillé, répond en 2 sonneries — il était en astreinte).
> - Appel au prestataire PRIS sous contrat, CyberForce (SLA : intervention dans les 12h le week-end — arrivée estimée samedi 8h).
> - Message aux analystes SOC N2 disponibles : « surveillance renforcée immédiate sur tous les DC, recherche de PsExec et de modifications GPO sur le parc. »
>
> Première tension : le responsable astreinte IT, David Lemaire, est réveillé par les alertes et propose de « patcher et redémarrer DC01 pour stopper l'attaque ». Nadia l'arrête fermement : « Pas de redémarrage. Pas de modification. On ne touche à rien tant qu'on n'a pas compris ce qui se passe et collecté les preuves. La mémoire de DC01 contient peut-être les clés de l'investigation. » David accepte, mais avec réticence — il sent que « quelque chose de grave est en train de se passer » et son réflexe d'admin est de « réparer ».

---
