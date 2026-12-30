---
title: Chapitre 18 — Ne pas se tromper
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie IV — Raisonner et conclure
  - index.md
---

## 18.1 L'esprit va plus vite que les faits

Un enquêteur qui a trouvé une bonne histoire cesse de chercher. C'est humain, et c'est dangereux. Une fois convaincu que Léa a cliqué sur un message piégé, on lit chaque trace comme une confirmation, et l'on écarte sans y penser ce qui ne colle pas. On appelle cela le biais de confirmation, et la seule parade est une méthode qui oblige à regarder ailleurs.[^c18-biais]

## 18.2 Formuler plusieurs hypothèses

Avant de conclure, on écrit au moins trois explications possibles, y compris une qui innocente et une qui dérange. Pour notre affaire :

- **A.** Léa a été trompée et a lancé le programme ; un attaquant extérieur a fait la suite.
- **B.** Léa a organisé elle-même la fuite et a mis en scène une attaque.
- **C.** Une autre personne a utilisé la session ouverte de Léa.

On prend ensuite chaque trace importante et l'on se demande si elle est compatible avec chacune.

| Trace | A | B | C |
|---|---|---|---|
| Téléchargement par le navigateur, session de Léa | Compatible | Compatible | Compatible |
| Lancement par double-clic, deux fois en une minute | Compatible, réaction d'une personne qui croit que rien ne s'est passé | Compatible | Compatible |
| Reconnaissance avec `whoami` | Compatible | Peu utile à quelqu'un qui connaît son compte | Compatible |
| Commandes tapées dans une console **sur le poste** | À expliquer | Compatible | Compatible |
| Envoi vers une adresse extérieure | Compatible | Compatible | Compatible |

La quatrième ligne est intéressante. Dans notre laboratoire, les commandes ont été tapées localement, puisque nous étions à la fois l'attaquant et la victime. Un enquêteur attentif le remarquerait : l'historique interactif de PowerShell est rempli, et aucune connexion à distance n'est visible. L'hypothèse A s'en trouve affaiblie. C'est exactement ce que doit faire une analyse honnête : montrer où l'histoire évidente accroche.

Une trace compatible avec toutes les hypothèses n'aide pas à choisir. On cherche celles qui en **éliminent** une.

## 18.3 Dire son degré de confiance

Toutes les conclusions n'ont pas la même force, et le lecteur a le droit de le savoir. Trois niveaux suffisent.

- **Établi** : plusieurs sources indépendantes concordent et aucune ne contredit.
- **Probable** : une source solide, ou plusieurs indices, avec une autre explication peu vraisemblable.
- **Possible** : compatible avec les traces, sans élément pour trancher.

Appliquer ces niveaux à notre cas donne ceci. Le lancement du programme est établi. L'envoi des contrats est probable : une archive a été créée, lue par le programme, et des octets sont partis, mais on ne possède pas l'archive. L'identité de la personne au clavier est seulement possible.

## 18.4 Les dix confusions les plus fréquentes

| On lit | On croit | En réalité |
|---|---|---|
| Une ligne ShimCache avec une date | Lancé à cette date | Date de modification du fichier |
| Une entrée Amcache | Lancé | Présent et recensé |
| Création après modification | Dates truquées | Fichier copié, tout simplement |
| 1149 | Session Bureau à distance ouverte | Connexion reçue |
| 4624 type 3 puis 10 | Deux connexions | Une seule, avec authentification préalable |
| Beaucoup de 4672 | Attaque en cours | Fonctionnement normal du compte système |
| Signature valide | Programme sûr | Fichier non modifié depuis sa signature |
| Aucune détection antivirus | Rien de malveillant | Rien de connu |
| Une adresse dans un pays | L'attaquant est dans ce pays | Un relais y est loué |
| Le compte de Léa | Léa | Un compte |

## 18.5 Reconnaître ses propres traces

Une part des traces relevées vient de l'enquête elle-même. Le Prefetch contient `KAPE.EXE`, le journal PowerShell contient le script de relevé, une clé USB inconnue apparaît : c'est le disque de collecte. Reprendre le journal d'enquête et marquer ces lignes dans la chronologie. Sans cette étape, on finit par poursuivre son propre passage.

## 18.6 Faire relire

Un collègue qui n'a pas participé lit la chronologie et pose des questions naïves : comment le sais-tu, et si c'était autre chose, pourquoi cette heure ? S'il ne peut pas retrouver une conclusion à partir des pièces, c'est que le texte en dit plus que les traces. Dans un cours où l'on travaille seul, laisser passer deux jours et se relire à voix haute rend un service comparable.

## 18.7 À retenir

- Trois hypothèses au moins, dont une qui dérange.
- On cherche ce qui élimine, pas ce qui confirme.
- Chaque conclusion porte son degré de confiance.
- L'enquêteur laisse aussi des traces.

[^c18-biais]: Richards J. Heuer, [Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/), CIA, 1999 : la méthode des hypothèses concurrentes.

---
