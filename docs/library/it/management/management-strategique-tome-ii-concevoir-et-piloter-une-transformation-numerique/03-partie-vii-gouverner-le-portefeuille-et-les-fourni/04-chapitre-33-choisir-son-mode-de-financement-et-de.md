---
title: Chapitre 33 — Choisir son mode de financement et de réalisation
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VII — Gouverner le portefeuille et les fournisseurs
  - index.md
---

## 33.1 « Au forfait, on est tranquilles »

M11. Karim Lebrun a une préférence nette : *« Un forfait. Un prix, une date, et s'ils dérapent, c'est leur problème. »* Sonia Weber veut des développeurs au temps passé, *« parce que nous ne savons pas encore tout ce qu'il faut »*. Claire rappelle que les accès sont *« le cœur de la sécurité »* et qu'elle ne veut pas les voir partir chez un tiers.

Les trois ont raison sur un morceau du projet. Lequel ?

## 33.2 Acheter, construire, assembler ou s'associer

**Acheter un produit standard.** Rapide, éprouvé, entretenu par un autre. On accepte en échange de travailler comme le produit l'a prévu. Chaque adaptation rapproche du pire des deux mondes : le prix d'un produit et les ennuis d'un développement. L'échec de Lidl avec son progiciel de gestion, abandonné en 2018 après plusieurs années, est souvent cité à ce sujet. La presse a rapporté un coût d'environ 500 millions d'euros et un écart entre la façon dont l'entreprise valorisait ses stocks et celle que prévoyait le logiciel. L'entreprise n'a pas publié d'analyse détaillée, et l'on se gardera d'en tirer une cause unique.

**Construire.** On obtient exactement ce que l'on veut et l'on garde le savoir. Il faut ensuite l'entretenir pendant dix ans.

**Assembler.** On achète les briques communes et l'on construit ce qui fait la différence, ou ce que personne ne vend.

**S'associer** avec un client, un confrère ou un organisme public. On partage le coût, et l'on partage aussi les décisions.

La question stratégique précède la question de prix. *Cette capacité nous distingue-t-elle ? Devons-nous la comprendre pour rester maîtres de nos risques ?* Une réponse positive à l'une d'elles pousse à garder la main.

| Composant | Distinctif ? | À comprendre absolument ? | Choix |
|---|---|---|---|
| Réception des demandes | Non | Non | Garder l'outil actuel |
| Accès à distance | Non | **Oui** | Acheter le produit, **administrer soi-même** |
| Suivi d'une panne de bout en bout | **Oui** | Oui | Assembler, avec un prestataire |
| Nettoyage des données | Non | **Oui** | Ses propres équipes, avec un renfort |
| Exploitation de nuit | Non | En partie | À étudier au chapitre 39 |

Claire obtient l'administration des accès, et pas leur développement. Nuance essentielle : on peut acheter un outil sans externaliser la décision qu'il exécute.

## 33.3 Qui porte le risque ?

Un contrat répartit des risques. Aucun mode de paiement ne les fait disparaître.

**Le forfait** : un prix pour un résultat décrit. Le fournisseur porte le risque de quantité, *à condition que la description soit juste*. Si elle est incomplète, chaque oubli devient un avenant, négocié au moment où vous ne pouvez plus changer de fournisseur. Et le prix initial comprend une prime pour l'incertitude.

**Le temps passé** (souvent appelé régie) : on paie des journées. C'est souple, et le risque de quantité reste chez vous. Il exige que vous sachiez diriger le travail. Le prêt de personnel a aussi ses limites juridiques : si le prestataire ne fait que fournir des bras placés sous vos ordres, le contrat peut être requalifié. Faites relire.

**La tranche courte à objectif** : un prix fixe pour huit semaines et un objectif, avec le droit d'arrêter à chaque fin de tranche. Cela convient à l'incertitude, et demande un client disponible.

**Le paiement au résultat** : une part du prix dépend d'un effet mesuré. Séduisant, et difficile. Le fournisseur n'a souvent prise que sur une partie du résultat, et il optimisera l'indicateur (chapitre 17).

```mermaid
flowchart TD
    Q1{"Savons-nous décrire le résultat<br/>et le vérifier ?"}
    Q1 -- oui --> Q2{"Changera-t-il<br/>pendant la réalisation ?"}
    Q2 -- "peu" --> F["Forfait"]
    Q2 -- "sans doute" --> T["Tranches courtes à objectif"]
    Q1 -- non --> Q3{"Avons-nous quelqu'un<br/>pour diriger le travail chaque jour ?"}
    Q3 -- oui --> R["Temps passé, plafonné"]
    Q3 -- non --> N["Ne pas acheter encore :<br/>une étude courte d'abord"]
```


*La case du bas est la plus utile. Beaucoup de contrats malheureux ont été signés par des organisations qui auraient dû s'y arrêter.*

Karim obtient un forfait pour l'outil d'accès, que l'on sait décrire. Sonia, des tranches de huit semaines pour le suivi de panne. Le nettoyage des données reste interne.

## 33.4 D'où vient l'argent, et ce que cela change

Une dépense immobilisée au départ et un abonnement annuel peuvent coûter la même chose sur cinq ans et avoir des effets opposés sur la trésorerie, le compte de résultat et la liberté de partir (chapitre 10). Trois questions suffisent.

*Dans quel budget tombera la dépense dans deux ans ?* L'investissement est souvent porté par un projet, l'abonnement par un service qui n'a pas été consulté. Olivier Sarre découvre ainsi 165 k€ par an à inscrire à son budget : mieux vaut qu'il l'apprenne en M11 qu'en M19.

*Qu'est-ce qui fait monter le prix ?* Le nombre d'utilisateurs, le volume, une indexation ? Demandez le prix pour deux fois le volume prévu.

*Combien coûte le départ, chaque année ?* Un engagement de trois ans vendu avec 20 % de remise retire une option. Cette option a une valeur (chapitre 14).

## 33.5 Le cas de l'achat public

Une collectivité ne choisit pas librement. Elle applique des principes : liberté d'accès, égalité de traitement des candidats, transparence des procédures. Ils protègent l'argent public et les concurrents. Ils imposent aussi un ordre : on définit les critères **avant** de voir les offres, et l'on ne les change plus.

Les procédures dépendent du montant. Les seuils européens en vigueur pour 2026 et 2027 imposent une procédure formalisée à partir de 216 000 € hors taxes pour les fournitures et services des collectivités, et de 140 000 € pour l'État[^c33-seuils]. En dessous, des règles plus souples s'appliquent, et leurs montants ont changé plusieurs fois récemment : vérifiez-les le jour où vous achetez, sur un site officiel.

Une idée reçue mérite d'être écartée. On entend que « le code interdit de parler aux fournisseurs ». Il permet au contraire de consulter le marché en amont, à condition que cela ne fausse pas la concurrence et que tous disposent ensuite des mêmes informations. Rivemont peut rencontrer six éditeurs et une ville voisine avant d'écrire une ligne. Ne pas le faire est la première cause des cahiers des charges auxquels un seul candidat peut répondre.

Le droit offre aussi des marchés à **tranches** ou à **bons de commande**, des **options**, et des procédures qui permettent de négocier ou de dialoguer. Le cadre public n'impose donc pas de tout décrire en un seul document de trois cents pages.

## 33.6 Une méthode : la consultation qui apprend

1. **Écrire le résultat** voulu en deux pages, avec l'énoncé du problème (chapitre 19) et moins de dix exigences éliminatoires (chapitre 29).
2. **Rencontrer** trois à six fournisseurs avec la même question : *qu'est-ce que nous avons oublié ?*
3. **Appeler deux clients** de chacun, choisis par vous si possible, et au moins un **ancien** client. Lui demander comment s'est passé son départ.
4. **Faire travailler** les deux meilleurs sur un cas réel, le même, pendant deux jours, en les payant.
5. **Comparer** le coût complet sur cinq ans, sortie comprise, dans trois hypothèses de volume.
6. **Rencontrer les personnes** qui feront le travail, et non celles qui le vendent.

L'étape 4 a tout changé. Le fournisseur le mieux noté sur dossier a traité le cas réel en ignorant l'exception de la pompe utilisée par un patient. Le second a posé la question au bout de dix minutes.

**Là où la méthode se retourne.** Ces six étapes prennent huit à dix semaines. Pour un abonnement à 200 € par mois, c'est absurde : essayez-le, et vérifiez que vous pouvez repartir. Chez Atelier Martin, le neveu propose de développer gratuitement le logiciel de devis. C'est un mode de réalisation. Sa particularité est que l'on ne peut ni le licencier ni lui appliquer de pénalités, et qu'il passe son diplôme en juin.

## 33.7 Exercice : trois offres

Une entreprise cherche un outil de gestion des vulnérabilités. Horizon : cinq ans. Montants en k€.

| | Offre X | Offre Y | Offre Z |
|---|---|---|---|
| Mise en place | 20 | 90 | 45 |
| Par an, 2 000 équipements | 60 | 30 | 42 |
| Par équipement supplémentaire, par an | 0,03 | 0 | 0,01 |
| Sortie des données | 25 | « sur devis » | incluse, essayée |
| Engagement | 3 ans | 5 ans | 1 an |

L'entreprise prévoit 2 000 équipements, peut-être 4 000 après une acquisition dans un an.

**À produire :** le coût sur cinq ans dans les deux cas (4 000 équipements à partir de la deuxième année), et votre choix.

??? success "Corrigé"

    *À 2 000 équipements.* X : 20 + 300 + 25 = **345**. Y : 90 + 150 = **240**, sortie inconnue. Z : 45 + 210 = **255**.

    *À 4 000 dès l'année 2.* On ajoute 2 000 équipements pendant quatre ans. X : 2 000 × 0,03 = 60 par an, soit +240 → **585**. Y : **240**. Z : 20 par an, soit +80 → **335**.

    *Choix.* Y est la moins chère dans les deux cas, et la seule dont on ignore le coût de sortie, avec cinq ans d'engagement. Z coûte 15 k€ de plus sans acquisition, et 95 k€ de plus avec. C'est le prix de la liberté de partir chaque année.

    On peut retenir **Y** après avoir obtenu par écrit un prix de sortie et un essai de restitution. On peut retenir **Z** si l'acquisition risque d'apporter un autre outil, ce qui est fréquent. X ne se défend que par une qualité très supérieure, à prouver.

    Le taux d'actualisation est négligé ici. Il avantagerait légèrement les offres dont les dépenses sont tardives, et ne changerait pas l'ordre entre Y et Z de façon importante.

    **Erreur fréquente.** Écarter Y à cause du coût de mise en place, ou la choisir sans poser la question de la sortie.

## 33.8 À retenir

On achète ce qui est commun et l'on garde ce qui distingue ou ce qu'il faut comprendre. Un contrat répartit des risques, il ne les supprime pas. Le forfait suppose une description juste ; le temps passé suppose un client qui dirige. Quand on ne sait ni décrire ni diriger, on commence par une étude. L'ancien client est la référence la plus instructive.

**Question de transfert.** Quelle compétence de sécurité votre organisation a-t-elle externalisée au point de ne plus pouvoir juger le travail rendu ?

**Pour continuer.** Chapitre 34 pour les clauses, chapitre 67 pour le choix entre interne et externe en sécurité, chapitre 73 pour la dépendance à un service en nuage.

**Bibliographie commentée.** *Texte applicable :* code de la commande publique, article L. 3 pour les principes, articles R. 2111-1 et suivants pour la consultation préalable du marché. *Évaluation publique :* la Cour des comptes, 2020, discute le recours aux prestataires et les compétences internes de l'État. *Presse :* le cas Lidl n'est connu que par des articles ; nous l'utilisons comme illustration, pas comme preuve.

[^c33-seuils]: Seuils applicables du 1<sup>er</sup> janvier 2026 au 31 décembre 2027, issus des règlements délégués de la Commission européenne. Montants relevés dans des sources secondaires concordantes ; à vérifier sur [economie.gouv.fr](https://www.economie.gouv.fr/daj) avant tout achat.

---
