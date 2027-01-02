---
title: Chapitre 74 — Généraliser une assistance par IA
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XV — Décider dans des transformations complexes
  - index.md
---

## 74.1 « Quarante personnes sur quarante »

M39. Le pilote d'un assistant d'écriture et de recherche a réuni 40 volontaires pendant trois mois. Ils déclarent gagner **3,1 heures par semaine** et veulent tous continuer. Pierre Vasseur propose 600 licences à 30 € par mois, soit 216 k€ par an.

Calcul rapide de Karim : une licence se rembourse en **47 minutes par mois**, à 38 € l'heure. L'affaire semble entendue.

Que voudriez-vous voir ?

## 74.2 Une frontière irrégulière

Deux résultats de recherche méritent d'être connus ensemble.

Dans un centre d'assistance, l'introduction d'un assistant génératif auprès de plus de 5 000 agents a augmenté d'environ 15 % en moyenne les demandes résolues par heure, avec des gains bien plus forts pour les débutants et très faibles pour les plus expérimentés[^c74-bryn].

Dans une expérience menée avec 758 consultants, ceux qui utilisaient l'IA ont travaillé plus vite et mieux sur des tâches adaptées à l'outil. Sur une tâche choisie pour se situer au-delà de ses capacités, ils ont donné **moins souvent** la bonne réponse que les autres, de 19 points en moyenne[^c74-dell]. Les auteurs parlent d'une frontière *irrégulière* : deux tâches qui se ressemblent peuvent se trouver chacune d'un côté.

L'erreur vient donc moins de l'outil que de notre incapacité à savoir de quel côté nous sommes. « L'IA fait gagner 3 heures » est une moyenne de tâches que l'on n'a pas séparées.

## 74.3 Tâche par tâche

On mesure quatre tâches, sur trente cas chacune, chronométrés et relus par une personne qui ignore la méthode employée.

| Tâche | Sans IA | Avec IA, vérification comprise | Erreurs sans IA | Erreurs avec IA, après vérification |
|---|---:|---:|---:|---:|
| Compte rendu de réunion | 45 min | 22 min | 2 sur 30 | 2 sur 30 |
| Réponse à un client, cas courant | 18 min | 16 min | 1 sur 30 | 1 sur 30 |
| Recherche dans la documentation technique | 25 min | 11 min | 1 sur 30 | **4 sur 30** |
| Note réglementaire | 3 h | 3 h 20 | 1 sur 30 | 3 sur 30 |

Trois situations apparaissent. Pour la première tâche : utiliser. Pour la deuxième, le gain est mince, parce que **la vérification mange l'économie** ; l'outil sert surtout aux débutants. Pour la troisième, on va deux fois plus vite et l'on compte quatre erreurs au lieu d'une, sur des procédures de réparation de pompes. La quatrième ne gagne rien.

La troisième ligne est la plus dangereuse, précisément parce qu'elle séduit. Les techniciens avaient cessé d'ouvrir le document d'origine. On a donc modifié le service : l'assistant **montre le passage exact** et ne répond pas s'il n'en trouve pas. Le temps remonte à 15 minutes, et l'on ne relève plus qu'une erreur sur trente.

Trente cas par tâche, c'est peu. Passer d'une erreur à quatre est un signal, pas une mesure précise : le hasard pourrait en produire une partie. On agit pourtant, parce que corriger coûte quatre minutes et que l'erreur peut coûter un patient. On continue ensuite de compter.

Combien vaut une erreur ? Le tome II donnait la règle : comparez le temps gagné au coût de l'erreur, et non à rien. Une erreur de compte rendu coûte un courriel. Une erreur de procédure peut coûter un patient.

## 74.4 Ce qui change sans que l'on y pense

**La compétence.** Un débutant qui laisse toujours l'outil rédiger sa première version n'apprend pas à la construire. Les gains les plus élevés concernent justement les débutants : c'est une bonne nouvelle aujourd'hui, et une question pour dans cinq ans. HELIOMED demande aux nouveaux de rédiger seuls leurs dix premiers rapports.

**La charge.** Le temps gagné sert-il à mieux travailler, à travailler moins, ou à recevoir davantage de textes à lire ? Si chacun produit deux fois plus de comptes rendus, quelqu'un devra les lire.

**Les accès.** C'est votre sujet. L'assistant cherche dans tout ce que la personne a le droit de voir. Or les droits étaient trop larges depuis des années, sans conséquence, parce que personne ne savait que ces dossiers existaient. Le troisième jour du pilote, quelqu'un a demandé *« les salaires de l'équipe »*. L'outil a répondu. Il n'y avait aucune faille : un dossier mal rangé, et un excellent moteur de recherche.

**Les données confiées.** Où vont-elles, servent-elles à entraîner un modèle, combien de temps sont-elles gardées ? Ces points se trouvent au contrat.

**Les instructions cachées.** Un document reçu de l'extérieur peut contenir un texte destiné à manipuler l'assistant. Plus l'outil peut agir (envoyer, supprimer, acheter), plus le risque augmente. Le [IA et sécurité](../../../../cyber/ia/ia-et-securite/index.md) traite ce point en détail.

## 74.5 Qui peut l'arrêter ?

Un service généralisé à 600 personnes doit pouvoir être réduit ou retiré. Cela se prévoit au lancement, quand personne n'y tient encore.

| Décision | Qui | Sur quel signe | Délai |
|---|---|---|---|
| Suspendre une fonction pour tous | Claire Nadeau | Fuite, action non voulue | Immédiat, explication sous 24 h |
| Retirer un usage | Responsable du métier | Erreurs au-dessus du seuil pendant un mois | Une semaine |
| Contester une réponse | Toute personne concernée | — | Un humain répond sous cinq jours |
| Mettre fin au contrat | Comité de direction | Revue semestrielle | Préavis contractuel |

La troisième ligne protège ceux qui subissent le résultat sans avoir choisi l'outil : un client, un candidat, un collègue.

Le **règlement européen sur l'IA** ajoute des obligations selon l'usage. Un assistant de rédaction est peu encadré. Un outil qui trie des candidatures ou évalue des salariés relève des systèmes à haut risque, dont les obligations principales ont été repoussées à décembre 2027. L'entreprise doit également favoriser la maîtrise de ces outils par ses équipes[^c74-aiact]. Ajoutez la protection des données, et le dialogue social du chapitre 50, dont les juges apprécient la nécessité au cas par cas.

```mermaid
flowchart TD
    T["Une tâche"] --> M["Mesurer : temps, erreurs,<br/>vérification comprise"]
    M --> E{"Les erreurs restantes<br/>sont-elles acceptables ici ?"}
    E -- non --> C{"Peut-on changer<br/>la façon de s'en servir ?"}
    C -- oui --> M
    C -- non --> N["Ne pas l'utiliser pour cela, et le dire"]
    E -- oui --> G{"Le gain est-il réel,<br/>et pour qui ?"}
    G -- non --> N
    G -- oui --> D["Ouvrir à ceux qui ont cette tâche"]
    D --> S["Seuil d'arrêt, responsable,<br/>nouvelle mesure tous les six mois"]
    S --> M
```


*On ouvre une tâche, et non une licence. Le modèle change souvent sous vos pieds ; d'où la mesure régulière.*

## 74.6 La décision

Plutôt que 600 licences, HELIOMED en ouvre **240**, pour les personnes qui rédigent beaucoup de comptes rendus ou réalisent des recherches documentaires, avec la version corrigée. Coût : 86 k€ par an. Avant l'ouverture, trois semaines pour resserrer les droits sur les dossiers partagés. Une heure d'apprentissage à partir des erreurs du pilote. Une liste courte : *permis, permis avec relecture, interdit*.

Les autres salariés se servaient-ils déjà d'outils gratuits avec leur compte personnel ? Oui, 35 % d'après une enquête anonyme. Cet argument pèse en faveur d'une solution officielle : interdire sans rien offrir déplace l'usage hors de votre vue.

**Là où la méthode se retourne.** Mesurer trente cas par tâche coûte du temps, et l'outil change tous les trimestres ; gardez ce soin pour les tâches où l'erreur blesse. Les volontaires d'un pilote sont plus enthousiastes et plus habiles que les suivants. Et un humain chargé de vérifier mille réponses justes ne verra pas la mille et unième : « un humain contrôle » n'est une garantie que s'il a le temps, la compétence et le droit de dire non. Chez Atelier Martin, le patron utilise un assistant pour écrire ses courriels aux clients. Il a cessé le jour où un client lui a répondu : *« C'est toi qui as écrit ça ? »*

## 74.7 Exercice : le tri des candidatures

Une entreprise reçoit 3 000 candidatures par an. Un outil les classe ; les recruteurs lisent les 300 premières. Gain annoncé : 500 heures. Sur un échantillon de 100 candidatures écartées, un recruteur en aurait retenu 9. Parmi ces 9, sept personnes ont une interruption de carrière.

**À produire :** l'estimation du nombre de personnes écartées à tort, le problème principal, la décision et le recours.

??? success "Corrigé"

    *Estimation.* 2 700 candidatures écartées × 9 % = **environ 243 par an**. L'échantillon est petit : une fourchette de 130 à 440 est raisonnable. C'est presque autant que les 300 lues.

    *Problème.* Sept sur neuf ont une interruption de carrière. L'outil a probablement appris à la pénaliser. Elle touche plus souvent les femmes, les personnes malades et les aidants : il existe un risque sérieux de discrimination, même si aucun de ces critères n'apparaît dans l'outil.

    *Décision.* Suspendre le classement. Ce n'est pas un réglage de confort : l'usage relève en outre des systèmes à haut risque du règlement européen, et une décision fondée uniquement sur un traitement automatisé est encadrée par la protection des données. Étudier une aide plus modeste, comme vérifier la présence d'un diplôme obligatoire, avec lecture humaine.

    *Recours.* Réexaminer les candidatures écartées pour des postes encore ouverts. Informer les candidats de l'usage d'un outil et de la personne à contacter.

    Conserver l'outil pour **ajouter** des candidatures à lire, et jamais pour en écarter, est une variante intéressante.

    **Erreur fréquente.** Proposer de « corriger le biais » et de continuer pendant ce temps.

## 74.8 À retenir

Un gain moyen mélange des tâches qui n'ont rien à voir. On mesure tâche par tâche, vérification comprise, en regardant les erreurs qui restent. L'outil révèle des droits d'accès trop larges. On prépare l'arrêt au moment du lancement. Un humain ne contrôle que s'il en a le temps, la compétence et le droit. On surveille ce que les débutants n'apprennent plus.

**Question de transfert.** Pour quelle tâche faites-vous déjà confiance à un assistant sans rouvrir la source ?

**Pour continuer.** Chapitre 28 pour la place de l'IA, chapitre 55 pour les compétences, chapitre 50 pour le dialogue social.

**Bibliographie commentée.** *Études de terrain :* Brynjolfsson, Li et Raymond, 2025, une entreprise, un métier ; Dell'Acqua et ses coauteurs, des consultants et un modèle de 2023, dépassé depuis. Les chiffres vieillissent vite. L'idée d'une frontière irrégulière résiste mieux.

[^c74-bryn]: E. Brynjolfsson, D. Li et L. Raymond, « Generative AI at Work », [*The Quarterly Journal of Economics*, vol. 140, n° 2, 2025, p. 889-942](https://econpapers.repec.org/RePEc:oup:qjecon:v:140:y:2025:i:2:p:889-942.). La version de travail de 2023 donnait 14 % en moyenne et 34 % pour les débutants.
[^c74-dell]: F. Dell'Acqua et coauteurs, « Navigating the Jagged Technological Frontier », [*Organization Science*](https://pubsonline.informs.org/doi/10.1287/orsc.2025.21838) ; [document de travail de 2023](https://papers.ssrn.com/abstract=4573321), d'où vient l'écart de 19 points.
[^c74-aiact]: Règlement (UE) 2024/1689, [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=fr), articles 4, 26 et 50 et annexe III, modifié par le règlement (UE) 2026/1744. Vérifiez la version consolidée.

---
