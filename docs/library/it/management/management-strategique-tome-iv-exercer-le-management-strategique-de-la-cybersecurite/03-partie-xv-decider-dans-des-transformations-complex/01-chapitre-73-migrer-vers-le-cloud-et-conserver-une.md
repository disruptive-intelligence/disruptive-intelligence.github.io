---
title: Chapitre 73 — Migrer vers le cloud et conserver une possibilité de sortie
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XV — Décider dans des transformations complexes
  - index.md
---

## 73.1 La lettre de Numeria

M38. Numeria héberge quatorze applications d'HELIOMED depuis neuf ans. Son contrat expire dans huit mois. Il annonce une hausse de 22 % et la fin de certains services. Sonia Weber veut partir vers un grand fournisseur de cloud. Karim Lebrun demande si ce sera moins cher. Un administrateur demande si l'on restera « souverains ».

On vous tend trois présentations. Aucune ne dit comment on repartira.

## 73.2 Ce que l'on achète vraiment

Le **cloud** désigne des ressources informatiques fournies à la demande et payées à l'usage. On n'achète pas des serveurs moins chers. On achète de la **rapidité** (un environnement en dix minutes), des **services prêts** (base de données, sauvegarde, chiffrement), une **variation possible** de la quantité, et l'on cède en échange une part de connaissance et de maîtrise.

Il en découle un partage des responsabilités. Le fournisseur protège son infrastructure. Vous restez responsable de vos identités, de vos réglages, de vos données. Beaucoup d'incidents naissent de la croyance inverse. En mars 2021, un incendie a détruit un centre de données à Strasbourg. Dans une affaire jugée en 2023 par le tribunal de commerce de Lille, un client avait payé une option de sauvegarde, et les copies se trouvaient dans le même bâtiment[^c73-ovh]. Le tribunal lui a donné raison. Il avait tout de même perdu ses données.

## 73.3 Comparer des coûts comparables

Quatre scénarios, sur cinq ans. L'entreprise connecte 6 400 pompes, et prévoit 9 % de plus chaque année.

| k€ | Au départ | An 1 | An 2 | An 3 | An 4 | An 5 | Coût actualisé à 8 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| **A.** Rester chez Numeria, nouveau prix | 0 | 420 | 433 | 446 | 459 | 473 | **1 773** |
| **B.** Grand fournisseur mondial | 190 | 330 | 360 | 392 | 428 | 466 | **1 747** |
| **C.** Fournisseur européen | 210 | 384 | 419 | 456 | 497 | 542 | **2 021** |
| **D.** Revenir dans ses propres murs | 760 | 350 | 361 | 371 | 382 | 394 | **2 237** |

*Lecture :* B et C sont facturés au nombre de pompes, 4,30 € et 5 € par pompe et par mois. D comprend du matériel et une personne et demie de plus.

**B n'est pas vraiment moins cher.** Vingt-six k€ d'écart avec A sur cinq ans, c'est du bruit. Si ses prix augmentaient de 10 % par an, il coûterait 2 095 k€ et deviendrait plus cher que C. L'argument du cloud, ici, n'est donc pas l'économie. C'est ce que Sonia pourrait faire du temps gagné.

Le **coût unitaire** (par pompe connectée) aide davantage que le total. Une facture qui augmente avec l'activité n'est pas un problème. Une facture par pompe qui augmente en est un. Suivez ce nombre chaque mois, avec un nom en face : quelqu'un doit éteindre ce qui ne sert pas.

Et D ? L'éditeur 37signals a raconté avoir quitté le cloud et prévu plus de dix millions de dollars d'économies en cinq ans[^c73-37]. L'histoire est vraie et difficile à transposer : ses besoins sont stables, son équipe savait déjà exploiter des serveurs, et le calcul vient de lui. HELIOMED n'a pas ces compétences.

## 73.4 Dépendance et souveraineté

Ces deux mots sont souvent confondus.

La **dépendance** mesure ce qu'il en coûte de partir. Elle vient moins du contrat que de la technique : plus une application utilise des services propres à un fournisseur, plus il faudra la réécrire.

La **souveraineté** demande qui peut, en droit ou en fait, accéder à vos données, interrompre le service ou en changer les règles. Elle se pose même avec un prix excellent et une sortie facile. Un fournisseur soumis au droit d'un autre pays peut recevoir une injonction. Le [Géopolitique du numérique et souveraineté](../../../prospective/geopolitique-du-numerique-et-souverainete/index.md) développe cette question.

Entre les deux positions habituelles, *« le cloud étranger est un abandon »* et *« la souveraineté est un slogan »*, on avance en classant les données et les services.

| Ensemble | Question décisive | Choix |
|---|---|---|
| Mesures des pompes, liées à des patients | Exigences sur l'hébergement de données de santé ; confiance des hôpitaux | **C**, avec la certification exigée |
| Applications internes ordinaires | Rapidité, compétences | **B** |
| Commande de la ligne de production | Peut-elle fonctionner sans connexion ? | **Sur place** |
| Secrets de conception | Qui peut les lire ? | C, chiffrés avec des clés gardées par HELIOMED |

Répartir coûte plus cher que tout mettre au même endroit : deux environnements à connaître, deux factures, deux façons de se tromper. Ne multipliez pas les fournisseurs par principe. Deux suffisent ici.

## 73.5 Chiffrer la sortie avant d'entrer

Une sortie possible n'est pas une clause. C'est un travail estimé, et au moins une fois essayé.

Pour chaque application, quatre questions. *Quelles données, dans quel format, en combien de temps ? Quels services propres au fournisseur, et par quoi les remplacer ? Qui saurait le faire ? Comment l'activité continue-t-elle pendant ce temps ?*

Pour les quatorze applications : 38 téraoctets ; trois services propres, à réécrire en 95 jours de travail ; une reprise complète en **sept mois**. Trop long si le fournisseur disparaît, acceptable si l'on décide de partir. On ramène ce délai à quatre mois en évitant un des trois services, ce qui coûte 20 k€ au départ.

Le droit aide un peu. Le règlement européen sur les données (*Data Act*) encadre le changement de fournisseur et interdit, à partir du 12 janvier 2027, de facturer des frais de changement, y compris la sortie des données. Les pénalités d'un contrat à durée fixe rompu trop tôt restent possibles[^c73-dataact]. Il ne réécrira pas vos 95 jours de code.

Et l'on **essaie**. Une fois par an, une application choisie au hasard est redémarrée ailleurs, à partir de ses sauvegardes, par une personne qui ne l'a jamais exploitée. Coût : environ 45 k€ par an, essai et entretien compris. Le coût actualisé de B passe de 1 747 à 1 927 k€. Ces 180 k€ sont une **assurance**. On les montre, sinon la première revue de budget les supprimera.

```mermaid
flowchart TD
    A["Une application"] --> B{"Faut-il encore l'avoir ?"}
    B -- non --> X["L'arrêter"]
    B -- oui --> C{"Données ou commande<br/>trop sensibles pour ce lieu ?"}
    C -- oui --> D["Autre fournisseur, ou sur place"]
    C -- non --> E{"Services propres<br/>au fournisseur ?"}
    E -- "aucun, ou remplaçables" --> F["Migrer"]
    E -- "difficiles à remplacer" --> G["Le gain vaut-il<br/>le coût de sortie ? L'écrire"]
    G --> F
    D --> F
    F --> H["Essayer une sortie par an"]
```


*La première question est la plus rentable : trois des quatorze applications ne servaient plus.*

## 73.6 Une méthode : la migration réversible

1. **Trier** : arrêter, déplacer telle quelle, adapter, garder.
2. **Commencer par une application ni vitale ni insignifiante**, pour apprendre.
3. **Poser le socle** avant d'accueillir le reste : identités, journaux, budget avec alerte, sauvegarde chez un tiers.
4. **Migrer par lots**, avec un retour possible pendant trente jours.
5. **Éteindre l'ancien** à une date fixée (chapitre 40).
6. **Former** deux personnes en interne. Une migration réalisée par un prestataire qui repart laisse une entreprise locataire de ce qu'elle ne comprend pas.

**Là où la méthode se retourne.** À force de préparer la sortie, on peut renoncer à tout ce qui faisait l'intérêt du cloud. Acceptez une dépendance quand elle rapporte clairement plus que son coût, et écrivez-le. Une architecture de secours chez un second fournisseur, jamais essayée, est un décor coûteux. À Rivemont, l'achat public impose des étapes, et une remise en concurrence peut à elle seule organiser la sortie. Chez Atelier Martin, tout est dans le cloud d'un seul éditeur, et c'est raisonnable. Le patron a fait exporter ses clients, ses devis et ses factures. Il a ouvert le fichier sur un autre ordinateur. Il manquait les pièces jointes. Il l'a su avant d'en avoir besoin.

## 73.7 Exercice : la promesse d'économie

Une entreprise paie 300 k€ par an pour ses serveurs. Un fournisseur promet −40 %. Après étude : 180 k€ la première année, 20 % de croissance d'usage par an, migration de 150 k€, double fonctionnement de six mois, une personne à former (25 k€). Les serveurs actuels tiennent encore trois ans. Taux : 0 %, pour simplifier.

**À produire :** le coût sur trois ans des deux solutions, et la bonne question.

??? success "Corrigé"

    *Rester :* 3 × 300 = **900 k€**.
    *Partir :* 180 + 216 + 259 = 655 k€ ; plus 150, plus 25, plus le double fonctionnement (six mois à 300 k€ par an, soit 150 k€). Total : **980 k€**.

    Sur trois ans, partir coûte 80 k€ de plus, et le coût annuel de la troisième année (259) approche celui d'aujourd'hui. Les « 40 % » ne portaient que sur la première facture.

    *La bonne question.* Dans trois ans, il faudra renouveler les serveurs. Combien cela coûtera-t-il ? Et que ferions-nous de plus, ou plus vite, dans le cloud ? Si la réponse est « rien », on peut attendre. Si l'entreprise perd des clients parce qu'elle met quatre mois à ouvrir un service, 80 k€ ne sont pas un obstacle.

    La croissance de 20 % mérite aussi un examen : croissance de l'activité, ou machines que personne n'éteint ?

    **Erreur fréquente.** Comparer 300 et 180.

## 73.8 À retenir

On achète de la rapidité et des services, rarement une économie. Le coût par unité d'activité se suit chaque mois. La dépendance est le prix du départ ; la souveraineté demande qui peut agir sur vous. On classe les données au lieu de trancher en bloc. Une sortie se chiffre avant l'entrée et s'essaie une fois par an.

**Question de transfert.** Si votre principal fournisseur fermait votre compte ce soir, que pourriez-vous encore lire demain ?

**Pour continuer.** Chapitre 34 pour les contrats, chapitre 40 pour l'extinction, atelier 15 pour la sortie de Numeria. Côté technique, [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md).

**Bibliographie commentée.** *Texte applicable :* règlement (UE) 2023/2854, chapitre VI. *Jurisprudence :* les jugements lillois de 2023 ne vont pas tous dans le même sens et ont fait l'objet d'appels : ne tirez pas de règle générale d'un seul. *Communauté professionnelle :* la FinOps Foundation publie des pratiques de suivi des coûts, soutenues aussi par des fournisseurs.

[^c73-ovh]: Tribunal de commerce de Lille, 26 janvier 2023, [commentaire du cabinet Seban](https://www.seban-associes.avocat.fr/incendie-dun-datacenter-et-pertes-de-donnees-condamnation-de-la-societe-ohv-pour-manquement-contractuel-a-loption-de-sauvegarde-des-donnees-dans-une-infrastructure-isolee-du-serveu/). Un appel a été formé ; nous n'en avons pas vérifié l'issue.
[^c73-37]: [The Register, 21 octobre 2024](https://www.theregister.com/2024/10/21/37signals_aws_savings), d'après les déclarations de l'entreprise.
[^c73-dataact]: Règlement (UE) 2023/2854 du 13 décembre 2023, [articles 23 à 31](https://eur-lex.europa.eu/eli/reg/2023/2854/oj?locale=fr), notamment l'article 29 sur la suppression des frais de changement.

---
