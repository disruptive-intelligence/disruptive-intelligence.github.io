---
title: 'Chapitre 41 — Clauses 7 et 8 : les moyens et l''exécution'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

Après avoir décidé, il faut des gens, du temps et des papiers à jour. Puis il faut faire ce qui était prévu. Ces deux clauses sont les moins commentées de la norme. Elles produisent pourtant beaucoup d'écarts, parce qu'elles se vérifient facilement.

## 41.1 Les ressources (7.1)

La direction fournit les moyens nécessaires. L'auditeur ne juge pas le montant. Il regarde la cohérence entre le plan et ce qui a été accordé. Un plan de traitement de trente actions confié à une personne à mi-temps se remarque en une minute.

## 41.2 Les compétences (7.2)

Il faut déterminer les compétences nécessaires, s'assurer que les personnes les ont, combler les manques, et garder une preuve. Le mot important est « nécessaires ». On part du rôle, pas du catalogue de formations.

Pour l'administratrice des sauvegardes de Néoforma, on a besoin qu'elle sache restaurer la plateforme complète, chiffrer les copies et détecter un échec silencieux. Sa preuve de compétence peut être un certificat. Ce peut être aussi le procès-verbal d'une restauration qu'elle a menée seule. Le second convainc davantage.

On pense souvent au RSSI et aux techniciens. On oublie les auditeurs internes, qui doivent savoir auditer, et les propriétaires de risques, qui doivent comprendre ce qu'ils signent.

## 41.3 La sensibilisation (7.3)

Toute personne travaillant sous le contrôle de l'organisation doit connaître la politique, savoir comment elle contribue, et comprendre les conséquences d'un manquement. « Sous le contrôle » inclut les intérimaires et les prestataires installés dans les bureaux.

L'auditeur interroge des gens dans les couloirs. Il demande : « Que faites-vous si vous recevez un message douteux ? Où trouvez-vous les règles ? » Il ne cherche pas une récitation. Il veut savoir si le message est arrivé. Le chapitre 13 explique comment construire un programme qui change les habitudes.

## 41.4 La communication (7.4)

On définit ce que l'on communique, quand, à qui, et comment. Une seule page réunit les cas courants : le bulletin interne, le rapport à la direction, l'alerte aux clients, la notification à une autorité, la réponse à un journaliste. La dernière ligne évite bien des ennuis. Elle dit qui a le droit de parler, et rappelle que tous les autres transmettent.

## 41.5 Les documents (7.5)

La norme emploie l'expression **informations documentées**. Elle recouvre deux familles. Les **documents** disent ce que l'on doit faire : politique, procédure, mode opératoire. Ils se révisent. Les **enregistrements** prouvent ce que l'on a fait : compte rendu, ticket, journal. Ils ne se modifient plus.

Chaque document porte un titre, un auteur, une date, une version, et une trace d'approbation. Il est disponible là où l'on en a besoin et protégé contre les modifications abusives. Une version périmée accrochée au mur de la salle serveur est un écart typique.

Voici ce que la norme demande explicitement de documenter, réuni en un tableau.

| Clause | Information documentée attendue |
|---|---|
| 4.3 | Périmètre |
| 5.2 | Politique de sécurité |
| 6.1.2, 6.1.3 | Méthode d'appréciation et de traitement des risques, déclaration d'applicabilité |
| 6.2 | Objectifs |
| 7.2 | Preuves de compétence |
| 7.5 | Ce que l'organisation juge nécessaire en plus |
| 8.1 | De quoi être sûr que les processus se sont déroulés comme prévu |
| 8.2, 8.3 | Résultats de l'appréciation et du traitement des risques |
| 9.1 | Résultats de la surveillance et des mesures |
| 9.2 | Programme et résultats des audits internes |
| 9.3 | Résultats des revues de direction |
| 10.2 | Non-conformités, actions et résultats |

La liste est courte. Un SMSI de 200 documents est un choix, pas une obligation. Il faut simplement ajouter les documents que certaines mesures retenues demandent, comme l'inventaire des actifs ou les règles d'usage.

## 41.6 Exécuter (8.1)

La clause 8.1 demande de planifier et de maîtriser les processus, d'établir des critères, et de garder des preuves. Elle vise aussi ce que fournissent les **prestataires**. Externaliser une activité ne la sort pas du système. Si un infogérant gère vos serveurs, vous devez montrer comment vous le surveillez.

La norme demande encore de maîtriser les changements prévus et d'examiner les conséquences des changements imprévus. Une panne qui conduit à ouvrir un accès en urgence est un changement imprévu. On doit pouvoir montrer que quelqu'un a pensé à le refermer.

## 41.7 Refaire l'analyse au bon moment (8.2 et 8.3)

L'appréciation des risques est refaite à intervalles planifiés, et quand un changement important survient. « Une fois par an » répond à la première condition. La seconde est plus exigeante. Un nouveau produit, une fusion, un incident grave, un fournisseur qui change de pays : chacun justifie une révision, au moins partielle.

Chez Néoforma, le lancement de la télémédecine date de mars et l'analyse de risques de janvier. L'auditeur compare les deux dates. C'est un écart. L'équipe connaissait les risques de la vidéo, elle en avait discuté pendant des semaines. Il manquait une demi-page.
