---
title: Chapitre 27 — Organiser la contre-ingérence dans une entreprise
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie VII — Les services, leurs moyens et leur contrôle
  - index.md
---

La contre-ingérence ne consiste pas à chercher des espions dans les couloirs. Elle consiste à savoir **ce qui mérite d'être protégé**, à rendre les approches plus difficiles et à faire en sorte que quelqu'un parle lorsqu'elles arrivent.

## 27.1 Commencer par la liste courte

Une entreprise qui veut tout protéger ne protège rien. On réunit les responsables techniques, commerciaux et juridiques autour d'une seule question : **qu'est-ce qu'un concurrent ou un État paierait cher pour savoir ?** On s'arrête à dix éléments. Une formule, une marge, un plan de charge, une vulnérabilité connue, la liste des personnes clés.

Pour chaque élément, on note où il se trouve, qui y accède, qui pourrait le vouloir et comment on verrait sa disparition. Cette dernière colonne reste presque toujours vide lors de la première réunion. La remplir constitue déjà un programme de travail.

## 27.2 Cinq portes d'entrée

| Porte | Situation courante | Mesure simple |
|---|---|---|
| Les personnes | Fausse offre d'emploi, faux collègue, étude rémunérée | Un contact connu de tous, une réponse type |
| Les visites | Délégation, audit, prestataire | Parcours prévu, accompagnement, téléphones selon les lieux |
| Les déplacements | Salon, douane, hôtel | Matériel dédié, données minimales, compte rendu au retour |
| Les partenaires | Coentreprise, thèse, sous-traitance | Vérification préalable, accès limité, clause de sortie |
| Le numérique | Hameçonnage, messagerie personnelle, assistant d'IA en ligne | Outils autorisés, authentification solide |

La DGSI a consacré un « flash » de décembre 2025 aux usages professionnels de l'intelligence artificielle. On y lit le cas de salariés qui faisaient traduire des documents confidentiels par un service grand public étranger, et celui d'une société qui confiait **entièrement** l'évaluation de ses partenaires à un outil d'IA, sans aucune vérification.[^t2-s3-f117] Le second récit concerne directement les lecteurs de ce manuel.

## 27.3 Recevoir une visite

On demande la liste des participants à l'avance. On vérifie l'existence de l'organisme et le motif. On prévoit un parcours qui évite les zones sensibles, au lieu d'interdire en permanence. On accompagne le groupe du début à la fin, avec deux personnes, car une question posée au bon moment suffit à retenir un guide unique. Au retour, on note les questions insistantes.

La courtoisie n'est pas l'ennemie de la sécurité. « Je ne peux pas répondre à cette question, mais je peux vous montrer notre atelier d'assemblage » ferme une porte en ouvrant une autre.

## 27.4 Partir en déplacement

Avant : on emporte le strict nécessaire, sur un appareil préparé, et l'on connaît le numéro à appeler. Pendant : l'appareil reste avec soi, une clé offerte n'est pas branchée, une panne inexpliquée se signale. Après : dix minutes d'échange suffisent. A-t-on été séparé de son matériel ? Quelqu'un a-t-il été particulièrement curieux ? Faut-il changer un mot de passe ?

Ces règles s'appliquent quel que soit le pays. Des vols de matériel surviennent dans un train à deux heures de chez soi.

## 27.5 Obtenir des signalements

Le succès d'un dispositif se mesure au nombre de choses **sans importance** que les gens osent signaler. Ils parlent si trois conditions sont réunies : ils savent à qui, ils ne craignent pas d'être ridicules et ils obtiennent une réponse. « Merci, il s'agissait bien d'une vraie cliente, et vous avez eu raison de demander » vaut dix affiches.

On évite deux excès. Une sensibilisation effrayante paralyse. Une désignation de nationalités suspectes stigmatise des collègues, détourne l'attention des autres menaces et viole la loi.

## 27.6 Exercice

**Mission.** Une entreprise de deux cents personnes accueille un chercheur invité pour quatre mois. On vous remet trois documents : la convention lui donne accès « aux moyens du laboratoire » ; la liste informatique lui attribue les droits d'un ingénieur permanent ; le programme de recherche ne concerne qu'un banc d'essai. Relevez l'incohérence, évaluez le risque et rédigez trois mesures.

**Corrigé.** Le programme est étroit, les droits sont larges : l'écart vient de l'organisation et non du chercheur. Le risque existerait avec n'importe qui, y compris si quelqu'un volait son compte. **Mesures :** un compte limité au dossier du banc, qui expire le jour du départ ; une convention qui nomme les moyens accessibles et règle la propriété des résultats ; un référent scientifique, avec un point chaque mois. On vérifie enfin si le laboratoire relève d'une zone à régime restrictif, car l'accès exigerait alors une autorisation préalable. **Le piège** consistait à proposer une enquête approfondie sur le chercheur. Réduire ses droits prend dix minutes et protège mieux.

[^t2-s3-f117]: DGSI, « flash ingérence » n° 117, *Risques associés à l'usage de l'intelligence artificielle dans le monde professionnel*, décembre 2025, disponible sur le [site de la DGSI](https://www.dgsi.interieur.gouv.fr/).
