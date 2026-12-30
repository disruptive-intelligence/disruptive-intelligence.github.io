---
title: Chapitre 4 — La sédimentation
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE I — Lire un système d'information
  - index.md
---

Ce chapitre explique pourquoi les systèmes d'information paraissent « bizarres ». Il évite beaucoup de jugements naïfs, et c'est pour cela qu'il arrive avant tout composant.

## 4.1 Aucune architecture n'a été construite d'un bloc

Le constat se vérifie sur à peu près n'importe quel système en service depuis plus de cinq ans. Ce que vous regardez n'est pas le résultat d'un plan. C'est un **empilement de décisions**, prises à des époques différentes, sous des contraintes différentes, par des personnes dont la plupart ne travaillent plus là.

Le débutant pense : *ils auraient dû refaire propre*. Le praticien sait qu'ils n'en avaient généralement pas la possibilité. Cinq raisons l'expliquent.

La première est le **coût** : reconstruire revient souvent beaucoup plus cher que maintenir. La deuxième est le **risque** : un système qui fonctionne mal fonctionne quand même, alors qu'une migration peut échouer. La troisième est la **dépendance** : un vieux composant porte parfois une intégration que plus personne ne sait refaire. La quatrième est l'**absence de fenêtre** : le service ne peut pas s'arrêter assez longtemps. La cinquième est la **perte de connaissance** : plus personne ne sait exactement ce que fait le composant.

Cette dernière raison est rarement avouée, et elle explique beaucoup de situations. Un système que l'on ne comprend plus ne se remplace pas : on l'entoure.

## 4.2 Les couches historiques, et comment on les reconnaît

On peut lire un système d'information comme un géologue lit une falaise. Quatre strates, au moins, s'y superposent.

```mermaid
flowchart TB
  S4["Strate 4, depuis 2010 environ<br/>cloud, conteneurs, services en ligne, interfaces applicatives"]
  S3["Strate 3, de 2005 à 2015 environ<br/>virtualisation, web interne, annuaire unifié, mobilité"]
  S2["Strate 2, de 1990 à 2005 environ<br/>client-serveur, bases relationnelles, réseau local"]
  S1["Strate 1, avant 1990<br/>applications centralisées, terminaux, traitements par lots"]
  S4 --- S3 --- S2 --- S1
```


Les dates sont indicatives et varient d'une organisation à l'autre. Dans les grandes structures anciennes, les quatre strates coexistent, et une cinquième se forme depuis 2023 avec les services d'intelligence artificielle, souvent branchés à la hâte sur les données existantes.

Certains signes trahissent l'âge d'un composant. Un traitement nocturne par lots vient des deux premières strates : il impose une fenêtre à respecter et un ordre à ne pas casser. Un serveur portant un nom de planète, de dieu grec ou de personne est antérieur aux conventions de nommage. Un logiciel client installé sur chaque poste rappelle l'époque client-serveur, et transforme la moindre migration de postes en projet applicatif. Une base de données dans une très vieille version est souvent le point de blocage d'une modernisation. Une machine virtuelle qui n'a pas redémarré depuis des années signale que personne n'ose. Un composant unique au milieu d'un ensemble redondé n'a pas été inclus dans la modernisation. Une interface applicative « v1 » toujours en service à côté d'une « v3 » indique que des clients n'ont pas migré.

Le signe le plus instructif est la passerelle entre deux zones qui ne devraient pas communiquer. C'est presque toujours l'empreinte d'une urgence ancienne. Quelqu'un avait besoin que deux choses se parlent, vite. La solution devait être provisoire. Elle a douze ans.

### À reconnaître — les architectures centralisées historiques

Il ne faut pas croire que tout système d'information se compose de machines virtuelles, de conteneurs et de services en ligne. Vous rencontrerez encore des architectures centralisées autour d'un **mainframe**, un ordinateur central conçu pour traiter d'énormes volumes de transactions. On en trouve surtout dans les secteurs où chaque opération compte : banque, assurance, transport, administration. Ces machines continuent d'ailleurs d'évoluer, avec de nouvelles générations matérielles mises régulièrement sur le marché.

Le modèle diffère de ce que décrit le reste du cours : un système central très puissant, des traitements par lots, une fiabilité et une capacité de transaction difficiles à égaler, et des décennies de logiciels accumulés. Il ne faut surtout pas en conclure « c'est ancien, donc dépassé ». Ancien ne veut dire ni inutile, ni mauvais, ni secondaire. La migration a souvent été étudiée, puis écartée pour des raisons de coût, de risque ou de fenêtre. Quant à la perte des compétences, elle est parfois réelle, et c'est précisément un argument contre une migration précipitée.

![Un mainframe IBM z15 : une armoire noire haute comme une personne](../../../../assets/architecture-des-systemes-d-information-mainframe.webp)

*Un mainframe IBM z15, annoncé en 2019 : la technologie est ancienne, la machine ne l'est pas. Image : Agiorgio, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM_Z15_mainframe.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Sur un schéma, le mainframe apparaît comme une boîte à part, reliée au reste par quelques flux, souvent des échanges de fichiers nocturnes ou une passerelle applicative. Ce sont exactement les dépendances que le [§29.5](../05-partie-v-les-flux/01-chapitre-29-suivre-une-requete.md#295-ce-qui-casse-une-requete-par-etape) apprend à chercher. Quand vous entendez « ça vient du mainframe », demandez par quel flux, à quelle fréquence, et ce qui se passe si l'échange de la nuit échoue.

## 4.3 Les quatre événements qui sédimentent

Quatre événements ajoutent une couche au système. Une **acquisition** apporte un second annuaire, un second réseau, d'autres conventions, et souvent un lien direct « temporaire ». Une **migration inachevée** laisse deux systèmes qui font la même chose, dont un que l'on n'ose pas éteindre. Une **urgence** crée un contournement qui devient permanent. Un **départ** transforme un composant ordinaire en composant que plus personne ne comprend.

L'acquisition est le plus puissant des quatre. Elle ajoute d'un seul coup une architecture entière, conçue ailleurs, avec d'autres arbitrages, et la fusion est rarement menée à son terme.

### Trois tailles — la sédimentation

| | Atelier Martin | HELIOMED | Novaris |
|---|---|---|---|
| Âge du système | 12 ans | 24 ans | 40 ans, par accumulation |
| Strates présentes | 2 | 3 | 4 |
| Acquisitions absorbées | 0 | 1, en 2019 | 7 |
| Annuaires | 1 | 1, plus un hérité | 4 forêts |

Appliquons le principe de la contrainte. Novaris n'a pas quatre forêts d'annuaire parce qu'elle compte douze mille salariés. Elle en a quatre parce qu'elle a absorbé sept sociétés en quinze ans, et que trois fusions d'annuaire ont été jugées trop risquées. Une organisation de même taille née d'une croissance interne en aurait probablement une seule.

## 4.4 Comment on lit une architecture sédimentée

Trois questions suffisent :

1. **Qu'est-ce qui ne ressemble pas au reste ?** Un nommage différent, une technologie isolée, un emplacement étrange.
2. **Qu'est-ce qui devrait être là et n'y est pas ?** Par exemple une redondance absente au milieu d'un ensemble redondé.
3. **Qu'est-ce qui relie deux choses qui ne devraient pas l'être ?** Une passerelle, un flux transverse, un compte partagé.

Chacune de ces anomalies a une date. Retrouver cette date explique l'architecture mieux que la plupart des documents.

### L'erreur que cela évite

Vous arrivez dans une organisation. Le schéma montre une passerelle directe entre la bureautique et le réseau industriel, ce qui contredit toutes les bonnes pratiques. Que faites-vous ?

Vous demandez sa date et son motif avant de la critiquer. Bien souvent, elle répond à un besoin réel, comme l'envoi de données de production vers un outil de gestion, décidé un jour où il fallait aller vite. Si vous proposez sa suppression en réunion sans savoir ce qu'elle porte, on vous opposera un usage que vous ignoriez, et vous perdrez la crédibilité nécessaire pour obtenir la vraie correction. Or celle-ci consiste généralement à remplacer le flux, pas à le couper.

## 4.5 📌 Ce que la sédimentation n'excuse pas

Il ne faudrait pas tomber dans l'excès inverse : tout expliquer par l'histoire et ne plus rien remettre en cause.

L'histoire explique qu'un composant ancien existe ; elle n'excuse pas que l'on ignore ce qu'il fait. Elle explique qu'une passerelle ait été créée en urgence ; pas qu'elle ne soit toujours pas documentée douze ans après. Elle explique qu'une migration soit inachevée ; pas qu'aucune décision n'ait été prise sur son achèvement. Elle explique qu'un annuaire hérité subsiste ; pas que l'on ignore qui y possède des droits.

La sédimentation rend compte de *l'existence* d'un état. Elle ne justifie jamais *l'absence de décision* à son sujet. Le cours [Maintien en condition de sécurité (MCS)](../../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) fait la même distinction entre un écart connu et assumé, et un écart ignoré.

## 4.6 🔴 FIL ROUGE — décembre 2025 : pourquoi c'est « bizarre »

En regardant le schéma 1.1 et les listes de machines, Amélie a relevé trois éléments qui la gênent. Elle interroge Malik, et les trois réponses comportent une date.

*Trois serveurs web, mais un seul applicatif.* Elle trouvait cela incohérent. En 2021, le passage à deux exemplaires a été chiffré : l'éditeur du progiciel facturait une seconde licence au prix de la première. L'arbitrage a été assumé, écrit, et il est révisé chaque année. Ce n'est pas une incohérence, c'est un compromis documenté entre coût et disponibilité.

*Une machine nommée `HERMES` au milieu de noms normalisés.* Elle pensait à un oubli. C'est un serveur de 2011 qui portait l'ancien outil de gestion de production. Personne ne sait exactement ce qu'il fait encore, mais il reçoit un flux quotidien de l'usine. Ce n'est pas un problème de nom, c'est un composant que l'organisation n'a pas su remplacer.

*Un lien direct entre la bureautique et le site industriel.* Elle estimait qu'il ne devrait pas exister. Il a été créé en 2018 pour envoyer des données de production au contrôle de gestion, et devait durer « le temps du projet ». Ce n'est pas une négligence, c'est une urgence devenue permanente.

Amélie écrit : *aucune des trois choses que je trouvais bizarres n'est une erreur pure et simple. L'une est un arbitrage, les deux autres sont des dettes. Mais je ne pouvais pas faire la différence en regardant le schéma.* Malik ajoute une phrase qu'elle recopie :

> « Il n'y a jamais eu un moment où on a dessiné tout ça. On a ajouté des morceaux pendant vingt ans, chaque fois pour une bonne raison. Le résultat n'a été décidé par personne. »

À partir de ce jour, Amélie cesse de chercher les erreurs et commence à chercher les dates.

## Synthèse mentale du chapitre 4

Une architecture est un empilement de décisions prises à des époques différentes, par des gens dont beaucoup sont partis. On refait rarement propre, pour des raisons de coût, de risque, de dépendance, de fenêtre et de connaissance perdue. Quatre événements ajoutent des couches : l'acquisition, la migration inachevée, l'urgence et le départ.

Pour lire ces couches, on cherche ce qui ne ressemble pas au reste, ce qui manque, et ce qui relie deux choses qui ne devraient pas l'être. Chaque anomalie a une date. L'histoire explique l'existence d'un état, mais n'excuse jamais l'absence de décision à son sujet.

**Questions de vérification**

1. Un schéma comporte une passerelle qui contredit les bonnes pratiques. Quelle est votre première question, et pourquoi n'est-ce pas une critique ?
2. Pourquoi « ils auraient dû refaire propre » est-il souvent un jugement naïf ?
3. Quelle est la différence entre ce que la sédimentation explique et ce qu'elle n'excuse pas ?
