---
title: Chapitre 24 — Gestion de crise cyber
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie V — Résilience et continuité
  - index.md
---

*La gestion de crise commence là où la gestion d'incident s'arrête. Un incident P1 qui dépasse la capacité de gestion normale (SOC débordé, impact majeur, médias, clients touchés) bascule en crise. La bascule est le moment clé, et elle doit être formalisée : un seuil défini, pas de débat le jour J.*

## 24.1 L'organisation de crise

La **cellule de crise** est constituée à l'avance. Il est utile d'en distinguer deux, qui n'ont ni le même rythme ni le même langage :

```mermaid
flowchart TB
    D["Cellule stratégique<br/>direction, communication, juridique,<br/>métiers, ressources humaines"]
    O["Cellule opérationnelle<br/>RSSI, DSI, SOC, réponse à incident,<br/>prestataires"]
    D -- "décisions, priorités, moyens" --> O
    O -- "point de situation,<br/>options chiffrées" --> D
    D --> E["Clients, autorités,<br/>médias, personnel"]
```


La direction générale prend les décisions stratégiques : arrêter une activité, communiquer, engager des dépenses. Le RSSI relie les deux cellules et traduit dans les deux sens. La communication prépare les messages. Le juridique et le DPO gèrent les notifications et la plainte. L'équipe technique enquête, confine et reconstruit, à l'abri des sollicitations.

Quatre détails font tenir l'organisation dans la durée. Un **secrétaire de crise** tient la main courante, avec l'heure, la décision et son auteur. Un **rythme de points** est fixé, par exemple toutes les trois heures, pour que l'équipe technique ne soit pas interrompue toutes les dix minutes. Des **relèves** sont prévues dès le premier soir, car une crise cyber dure des semaines et les erreurs graves se commettent à trois heures du matin. Des **moyens hors du système d'information** sont prêts : numéros de téléphone sur papier, messagerie et visioconférence externes, ordinateurs sains. Si l'attaquant lit la messagerie, il assiste à la réunion.

## 24.2 Les décisions de la première journée

Certaines décisions reviennent dans toutes les crises et peuvent être préparées à froid :

- **Couper ou non.** Qui peut décider d'isoler l'entreprise d'Internet, y compris un dimanche ? L'autorisation est donnée à l'avance, avec un nom.
- **Payer ou non.** L'ANSSI recommande de ne jamais payer. Le paiement ne garantit ni la clé, ni l'effacement des données, finance la suite et désigne une victime solvable. Il peut aussi exposer à des sanctions si le groupe figure sur une liste. La direction prend position avant la crise, et non devant un compte à rebours.
- **Reconstruire dans quel ordre.** La liste vient de l'analyse d'impact, pas de celui qui crie le plus fort.
- **Porter plainte.** On le fait, vite, et avec des éléments conservés.
- **Faire appel à qui.** Le contrat avec un prestataire de réponse à incident, si possible qualifié PRIS, est déjà signé.

## 24.3 La communication de crise

Quatre publics attendent des messages différents. Les **collaborateurs** ont besoin de consignes : « ne redémarrez pas vos postes, n'utilisez pas la messagerie, appelez ce numéro ». Les **clients et partenaires** veulent connaître l'effet sur leur service, les mesures prises et le prochain point d'information. Les **autorités** reçoivent des notifications formelles dans les délais du Ch.22. Les **médias** reçoivent un communiqué factuel.

Les principes sont simples à énoncer et difficiles à tenir : ne pas mentir, ne pas spéculer, dire ce que l'on sait, ce que l'on ignore et ce que l'on fait. La phrase la plus dangereuse est « aucune donnée n'a été volée », prononcée le premier jour. Il est plus sûr de dire : « à ce stade, nos investigations se poursuivent pour déterminer si des données ont été consultées ». Des messages types sont préparés, validés par le juridique et adaptés le jour venu.

## 24.4 L'exercice de crise

Un bon exercice dure deux à trois heures et réunit la direction et les équipes clés. Le scénario est réaliste : un rançongiciel un vendredi soir, une fuite publiée sur un forum, un fournisseur critique compromis. L'animateur injecte un événement toutes les quinze à trente minutes :

| Heure | Événement injecté | Ce que l'on observe |
|---|---|---|
| T0 | Trois services signalent des fichiers illisibles | Qui prévient qui, au bout de combien de temps |
| T+20 min | Une demande de rançon s'affiche | Qui déclenche la cellule de crise |
| T+45 min | Un client demande si ses données sont touchées | Le message, et qui le valide |
| T+1 h 10 | Un journaliste appelle le standard | La consigne donnée à l'accueil |
| T+1 h 30 | Les sauvegardes de la semaine sont chiffrées | L'arbitrage entre délai et perte |
| T+2 h | L'attaquant publie un extrait de données | Les notifications, l'heure de départ des délais |

On n'évalue pas les personnes, mais l'organisation. Le retour d'expérience se fait à chaud, puis à froid, avec des actions datées. Le premier exercice est presque toujours inconfortable, et c'est bien ce qu'on lui demande. L'ANSSI publie une méthode complète pour les préparer, ainsi que des guides sur la gestion et la communication de crise[^c24-exo].

[^c24-exo]: ANSSI, [Organiser un exercice de gestion de crise cyber](https://messervices.cyber.gouv.fr/guides/organiser-un-exercice-de-gestion-de-crise-cyber), [Crise cyber : les clés d'une gestion opérationnelle et stratégique](https://messervices.cyber.gouv.fr/guides/crise-cyber-les-cles-dune-gestion-operationnelle-et-strategique) et [Anticiper et gérer sa communication de crise cyber](https://messervices.cyber.gouv.fr/guides/anticiper-et-gerer-sa-communication-de-crise-cyber).

---
