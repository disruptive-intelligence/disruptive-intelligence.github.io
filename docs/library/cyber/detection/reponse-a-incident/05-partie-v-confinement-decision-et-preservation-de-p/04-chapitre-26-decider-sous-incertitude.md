---
title: Chapitre 26 — Décider sous incertitude
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

## 26.1 La réalité de la prise de décision en IR

L'IR n'est pas seulement collecter, analyser, contenir. C'est **décider** — et décider avec des informations incomplètes, des contraintes métiers contradictoires, des coûts immédiats, des conséquences juridiques potentielles, et un stress intense.

À aucun moment de l'incident l'équipe IR ne dispose de « toutes les informations ». Le scoping est toujours approximatif. L'étendue de la compromission est toujours sous-estimée dans les premières heures. Le volume de données exfiltrées n'est jamais connu avec précision tant que l'investigation n'est pas terminée — et l'investigation prend des jours.

La discipline de décision consiste à expliciter ce qu'on sait, ce qu'on ne sait pas, et ce qu'on suppose, puis à décider en connaissance de cause de cette incertitude — pas à attendre la certitude qui ne viendra pas.

La question qui débloque le plus souvent une réunion n'est pas « sommes-nous sûrs ? » mais « **que se passe-t-il si nous attendons ?** ». Si attendre deux heures apporte une information décisive et ne coûte rien, on attend. Si attendre coûte plus cher que se tromper, on décide maintenant. Quatre lignes au tableau suffisent à poser le problème :

1. ce qu'on **sait** ;
2. ce qu'on **suppose**, avec un niveau de confiance ;
3. ce qu'on **ignore**, et quand on le saura ;
4. ce qui se passe **si l'on attend**.

## 26.2 Arbitrage sécurité vs production

La sécurité veut isoler le réseau (pour contenir). La production veut maintenir le réseau (pour ne pas arrêter les usines). Les deux ont raison dans leur logique. L'arbitrage est une décision de direction, pas une décision technique — mais la direction a besoin de données claires pour décider.

L'IR lead doit formuler des **options** (pas une recommandation unique), avec pour chaque option : l'impact sécurité (quel risque accepte-t-on ?), l'impact business (quel coût subit-on ?), les conséquences (que se passe-t-il si l'option se révèle insuffisante ?), et la réversibilité (peut-on revenir en arrière ?).

Présenter des options ne veut pas dire se cacher derrière elles. La personne qui pilote donne aussi sa préférence et la raison de cette préférence ; elle précise simplement que la décision ne lui appartient pas.

## 26.3 Erreurs réversibles vs irréversibles

Un principe directeur en situation d'incertitude : **privilégier les actions réversibles**. Isoler un serveur via EDR est réversible (on peut lever l'isolation en un clic). Éteindre un serveur sans collecte mémoire est irréversible (la RAM est perdue pour toujours). Restaurer un système depuis une sauvegarde est irréversible (les artefacts forensic sont écrasés). Communiquer publiquement est irréversible (on ne peut pas « dé-communiquer »). Payer une rançon est irréversible (l'argent est parti).

D'autres gestes trompent par leur apparence anodine. Désactiver un compte est réversible, mais le **supprimer** ne l'est pas : son identifiant unique disparaît, et avec lui ses droits et une partie de l'enquête. Suspendre une tâche planifiée malveillante permet de l'étudier ; l'effacer fait perdre son contenu et sa date de création.

Quand deux options offrent un niveau de sécurité comparable, choisir la plus réversible.

| Réversible | Difficile ou impossible à défaire |
|---|---|
| Isoler une machine par l'EDR | Éteindre sans collecte |
| Désactiver un compte | Supprimer un compte (l'identifiant est perdu) |
| Couper Internet | Restaurer par-dessus un système compromis |
| Suspendre une tâche planifiée | Publier un communiqué |
| Dire « nous vérifions » | Payer une rançon |

## 26.4 Documentation des décisions

Chaque décision significative est documentée dans le journal d'incident : qui a décidé, quand, sur la base de quelles informations (y compris les incertitudes), quelles alternatives ont été considérées, et pourquoi cette option a été retenue. Cette documentation protège les décideurs (ils ont agi raisonnablement avec les informations disponibles), alimente le retex (quelles informations manquaient pour mieux décider ?), et sert de preuve de bonne foi en cas de contentieux.

Le format importe peu tant qu'il est rapide à remplir, sinon personne ne le fera à trois heures du matin. Cinq lignes suffisent :

```text
DÉCISION n° 04      14/03 00:30 UTC
Quoi        : couper Internet et les liens des sites de Fos, Lyon et Cologne
Qui         : RSSI, sur proposition de l'IR lead
Pourquoi    : chiffrement en cours sur 3 serveurs de fichiers
Écarté      : isolement des seules machines connues (périmètre incertain)
Révision    : à 06:00 UTC, ou si une machine d'un autre site est touchée
```


La ligne « Révision » est la plus utile : elle transforme une décision prise dans le doute en décision provisoire, avec une date et une condition pour la revoir.

## 26.5 Comment formuler des options à la direction

La direction ne veut pas un briefing technique de 30 minutes. Elle veut 3 options, chacune sur une ligne, avec : ce qu'on fait, ce que ça coûte en arrêt de production, ce que ça risque en termes de sécurité, et le délai de reprise estimé. Un tableau situation/options/risques/recommandation sur une page, avec un niveau de confiance explicite, est le format le plus efficace.

Voici les trois options présentées à la direction d'Arvantis :

| Option | Arrêt | Risque restant | Retour à la normale |
|---|---|---|---|
| **A — Reprise immédiate** depuis les sauvegardes | 2 jours | Très élevé : l'attaquant est encore dans l'annuaire | Incertain, rechute probable |
| **B — Reprise contrôlée**, après éviction | 5 à 12 jours | Modéré, surveillance renforcée | Progressif, par priorité |
| **C — Reconstruction complète** | 4 à 8 semaines | Faible | Long |

Elles rejoignent les trois scénarios que l'ANSSI propose dans son guide destiné aux décideurs[^c26-strat]. Le premier consiste à **restaurer au plus vite des services vitaux** : il coûte peu au départ, mais le risque de rechute est élevé. Le deuxième vise à **reprendre le contrôle du système d'information**, avec un retour rapide à l'état antérieur et une sécurisation étalée ensuite. Le troisième **saisit l'opportunité pour préparer une maîtrise durable** : il est plus cher au départ, et plus solide.

![Trois courbes de coût dans le temps : pics répétés et croissants, pics décroissants, un seul pic puis un niveau stable](../../../../assets/reponse-a-incident-couts-trois-scenarios.webp)

*Allure du coût dans le temps, à titre illustratif. Redémarrer au plus vite coûte peu, puis revient plusieurs fois. Courbes : [ANSSI, Les clés de décision](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_strat%C3%A9gique_cyberattaquesetrem%C3%A9diation_v1g.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), réunies en une image.*

Il reste à dire son **niveau de confiance**, et ce qui ferait changer d'avis : « nous recommandons l'option B avec une confiance moyenne ; si nous découvrons que la sauvegarde du 6 mars est elle aussi contaminée, il faudra passer à l'option C ». Une direction accepte très bien l'incertitude quand elle est formulée ainsi. Elle pardonne beaucoup moins une certitude démentie.

## 26.6 Fil rouge — BLACKTIDE : les arbitrages du COMEX

> **🔍 BLACKTIDE — Épisode 26**
>
> Samedi 10h00. Réunion de la cellule de crise exécutive. Le CEO, Pierre Gautier, pose la question directe : « On redémarre quand ? »
>
> Marc (RSSI) présente les trois options du § 26.5. Le CEO choisit l'option B (reprise contrôlée, J+5 à J+12). La décision est documentée dans le PV de la réunion de crise, avec les réserves du RSSI (« le risque résiduel de l'option B n'est pas nul — nous recommandons un threat hunting post-reprise de 4 semaines ») et la signature du CEO.
>
> Deuxième arbitrage : la demande de rançon de 4,2 M€ arrivée à 09h00 via le portail de négociation PhantomCrypt. Le RSSI recommande de ne pas payer (les sauvegardes offline sont intactes, la production peut reprendre sans les données chiffrées). Le directeur juridique confirme qu'il n'y a pas d'obligation de payer, et que le paiement pourrait exposer Arvantis à des risques si l'opérateur est sanctionné par l'OFAC. Le CEO valide : pas de paiement. Décision documentée.

[^c26-strat]: ANSSI, [Cyberattaques et remédiation : les clés de décision](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_strat%C3%A9gique_cyberattaquesetrem%C3%A9diation_v1g.pdf), décembre 2023.

---
