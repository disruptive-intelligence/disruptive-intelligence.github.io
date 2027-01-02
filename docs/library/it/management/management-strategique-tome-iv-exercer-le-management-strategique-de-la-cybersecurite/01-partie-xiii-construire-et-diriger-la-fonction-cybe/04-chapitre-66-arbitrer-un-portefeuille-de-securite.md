---
title: Chapitre 66 — Arbitrer un portefeuille de sécurité
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIII — Construire et diriger la fonction cyber
  - index.md
---

## 66.1 Le rouge partout

M34. Le portefeuille de sécurité compte cinq projets. Ils demandent 790 k€ la première année. Karim Lebrun en accorde 400. Il regarde votre matrice colorée : quatre des cinq projets réduisent un risque « rouge ».

*« Ils sont tous aussi rouges les uns que les autres. Comment je choisis ? »*

Sa question est excellente, et votre matrice ne sait pas y répondre.

## 66.2 Ce qu'une matrice ne peut pas faire

On place d'ordinaire chaque risque dans un tableau : vraisemblance d'un côté, gravité de l'autre, et une couleur. C'est commode pour ouvrir une conversation. Pour répartir de l'argent, c'est insuffisant. Louis Anthony Cox a montré que ces matrices peuvent attribuer la même note à des risques de tailles très différentes, et qu'elles peuvent même, dans certaines configurations, conduire à des choix moins bons que le hasard[^c66-cox].

Trois pièces manquent à Karim. **De combien** le projet réduit-il le risque ? Une matrice montre où l'on est, et pas ce que l'on gagne. **Combien de temps** cet effet dure-t-il ? Et **que se passe-t-il si l'on ne fait rien** pendant un an ?

## 66.3 Trois familles de bénéfices

On ne compare bien que des choses que l'on a d'abord séparées.

| Projet | Exposition réduite | Continuité | Nouvelle capacité pour l'entreprise | Demande (an 1) |
|---|---|---|---|---:|
| **Séparer le réseau de l'usine** en zones | Un peu | **Beaucoup :** un arrêt resterait local | — | 170 k€ |
| **Surveillance de nuit** par un prestataire | Beaucoup, si l'on sait réagir | Un peu | — | 140 k€ |
| **Identités des prestataires** | Beaucoup | Un peu | **Oui :** accès en 5 min, garantie vendable en Allemagne | 190 k€ |
| **Signature des mises à jour de la PX-40** | Rare, mais très grave | — | **Oui :** exigée par deux clients | 210 k€ |
| **Inventaire complet** | Aucun effet direct | Aucun effet direct | Permet les autres | 80 k€ |

La quatrième colonne change la discussion. Le projet d'identités n'est plus seulement une dépense de protection : une partie de son bénéfice se trouve dans les ventes, et Inès Caron peut le défendre. La dernière ligne est un piège classique. L'inventaire complet paraît raisonnable, et n'apporte rien par lui-même. On lui préférera un inventaire **limité** à ce que les autres projets exigent.

## 66.4 Calculer sans prétendre savoir

Combien coûterait un arrêt général ? Claire et Karim ont travaillé une matinée. Ils estiment la marge perdue et non rattrapée à **160 k€ par jour**, et la remise en état à 600 k€. Un arrêt de dix jours coûterait donc environ 2,2 M€, sans compter la réputation ni d'éventuelles conséquences pour des patients, qui se traitent à part.

Quelle est sa probabilité ? Personne ne le sait. Quelques pour cent par an, sans doute ; entre 3 et 10 %, disent-ils, avec peu d'assurance. Multiplier 2,2 M€ par 6,5 % donnerait un chiffre précis et trompeur.

On inverse donc la question : **à partir de quelle probabilité ce projet se justifie-t-il ?** C'est l'analyse au seuil, rencontrée au chapitre 14.

*Séparer l'usine.* Coût : 160 k€, puis 10 k€ par an. Étalé sur cinq ans à 8 %, cela représente environ **50 k€ par an** (160 / 3,99 + 10). Effet supposé : un arrêt de dix jours serait ramené à quatre, soit 6 × 160 = 960 k€ évités. Seuil : 50 / 960 = **5,2 % par an**.

*Surveillance de nuit, complète.* 140 k€ par an. Effet supposé : les dégâts d'un incident majeur divisés par deux, soit 1 100 k€. Seuil : **12,7 %**.

*Surveillance de nuit, réduite* aux identités et aux six serveurs les plus importants. 55 k€ par an, effet supposé de 35 %, soit 770 k€. Seuil : **7,1 %**.

Comparez ces seuils à la fourchette de 3 à 10 %. Le premier projet se justifie si l'on juge la probabilité supérieure à 5 %. Le deuxième suppose un danger plus élevé que ce que l'on croit. Le troisième est au milieu.

Karim n'est plus invité à croire un nombre. On lui demande de prendre position : *« Pensez-vous qu'un arrêt général ait plus d'une chance sur vingt de se produire dans l'année ? »* Il a répondu oui. Le confrère de Pierre a aidé.

## 66.5 Les limites de ce calcul

Il faut les dire avant que d'autres ne les trouvent.

**L'effet supposé** est aussi incertain que la probabilité. « Dix jours ramenés à quatre » est un jugement d'expert. On le teste : si l'on n'arrivait qu'à sept jours, le seuil monterait à 50 / 480 = 10,4 %.
**Les effets ne s'additionnent pas.** Deux projets qui réduisent chacun le même dommage de moitié ne l'annulent pas.
**Les pertes extrêmes** échappent à la moyenne. Un événement à une chance sur cent qui ferait disparaître l'entreprise ne se traite pas comme cent petits incidents.
**La vie humaine** n'entre pas dans le tableau. La signature des mises à jour protège des patients. On la juge selon les exigences de sûreté applicables à l'appareil, et non selon sa rentabilité.

Faut-il pour autant renoncer à chiffrer ? Certains praticiens le pensent : ces nombres donneraient une fausse assurance. D'autres, comme Douglas Hubbard, répondent que l'on décide de toute façon, et qu'une fourchette explicite vaut mieux qu'une couleur[^c66-hubbard]. Nous retenons une position intermédiaire. Le calcul ne sert pas à prouver. Il sert à **trouver l'hypothèse sur laquelle repose la décision**, puis à la discuter.

## 66.6 Décider, et dire ce qui reste

Avec 400 k€, le comité retient :

- la signature des mises à jour, 210 k€, pour des raisons de sûreté ;
- la séparation de l'usine, 170 k€ ;
- un inventaire limité aux prestataires, 20 k€.

Total : 400. La surveillance de nuit et les identités attendent. Il faut maintenant écrire la phrase que l'on évite toujours.

> **Ce que ce financement laisse subsister.** Jusqu'au prochain budget, une attaque commencée la nuit ne sera probablement vue que le matin. Les comptes de prestataires restent contrôlés à la main, avec un retard possible de plusieurs semaines lors d'un départ. Mesures provisoires : coupure automatique des connexions extérieures entre minuit et 5 heures, sauf astreinte ; revue mensuelle des comptes. *Accepté par Pierre Vasseur, le 12 M34, jusqu'en M40.*

Cette phrase n'est pas une menace, ni un parapluie. Elle décrit une décision prise en connaissance de cause. Elle a une date de fin. Six mois plus tard, elle servira à rouvrir le sujet.

```mermaid
flowchart TD
    P["Projet de sécurité"] --> S{"Touche-t-il la sûreté<br/>des personnes, ou une obligation ?"}
    S -- oui --> O["Chercher la meilleure façon de le faire,<br/>et non s'il faut le faire"]
    S -- non --> N{"Ouvre-t-il une capacité<br/>pour l'entreprise ?"}
    N -- oui --> B["Le faire défendre par<br/>celui qui en profite"]
    N -- non --> T["Calculer le seuil :<br/>à partir de quelle probabilité ?"]
    O --> C["Comparer, avec l'enveloppe"]
    B --> C
    T --> C
    C --> R["Écrire le risque qui reste,<br/>qui l'accepte, jusqu'à quand"]
```


*Tous les projets ne passent pas par le calcul. Les trois chemins se rejoignent sur la dernière case.*

## 66.7 Une méthode : la fiche à cinq lignes

Par projet : **le dommage** évité, en mots simples ; **la fourchette** de son coût ; **le mécanisme** par lequel le projet le réduit ; **le seuil** ; **ce que l'on fait si l'on attend**. Une heure par projet, à deux, avec quelqu'un de la finance. Classez ensuite en réunion, et **notez les désaccords**.

Une ligne supplémentaire, très utile : *que faut-il déjà avoir pour que cela fonctionne ?* Une surveillance de nuit sans personne à réveiller achète des courriels.

**Là où la méthode se retourne.** Les seuils se manipulent. Avec un effet supposé de 90 %, tout devient rentable. Faites donc estimer l'effet par quelqu'un d'autre que le promoteur du projet. Une direction pressée retiendra « 5,2 % » et oubliera les hypothèses ; affichez les deux ensemble. Chez Atelier Martin, le calcul est plus court. Une semaine d'arrêt coûterait 30 000 €. Un second disque de sauvegarde, débranché et rangé chez le patron, coûte 120 €. On ne calcule pas le seuil, on va l'acheter.

## 66.8 Exercice : trois projets, deux possibles

Budget : 150 k€. Un arrêt de l'entreprise coûte 50 k€ par jour. **A.** Sauvegarde isolée, 60 k€ par an : arrêt ramené de 12 à 5 jours. **B.** Filtrage de courriels avancé, 45 k€ par an : 30 % d'incidents majeurs en moins ; un incident dure 12 jours. **C.** Assurance, 80 k€ par an : rembourse 400 k€, si les sauvegardes sont isolées et testées.

**À produire :** les seuils, la remarque sur C et le choix.

??? success "Corrigé"

    *A :* évite 7 × 50 = 350 k€. Seuil : 60 / 350 = **17 %**.
    *B :* un incident coûte 12 × 50 = 600 k€ ; l'effet moyen est de 180 k€. Seuil : 45 / 180 = **25 %**.
    *C :* 80 / 400 = **20 %**. Mais C ne fonctionne **que si A est réalisé**. Seule, elle ne rembourse peut-être rien.

    Les seuils sont élevés. Aux probabilités habituellement discutées, aucun projet ne se « rentabilise » en moyenne. Cela ne clôt pas la question : une entreprise qui ne survivrait pas à douze jours d'arrêt paiera plus que la moyenne pour l'éviter, comme un particulier assure sa maison.

    *Choix.* A en premier : elle agit quelle que soit la cause de l'arrêt et conditionne C. Avec 90 k€ restants, B ou C. Nous choisirions C si la trésorerie est fragile, B sinon. Les deux se défendent.

    On peut aussi négocier A : une version limitée aux trois systèmes vitaux coûterait peut-être la moitié.

    **Erreur fréquente.** Additionner les effets de A et de B, ou présenter 17 % comme « la probabilité d'attaque ».

## 66.9 À retenir

Une matrice de couleurs ouvre la discussion et ne répartit pas un budget. On sépare l'exposition, la continuité et les capacités nouvelles. Le seuil remplace une probabilité inconnue par une question à laquelle un dirigeant peut répondre. La sûreté des personnes ne se rentabilise pas. Toute décision de financement s'accompagne de ce qu'elle laisse subsister, avec un nom et une date.

**Question de transfert.** Pour votre projet le plus cher, à partir de quelle probabilité se justifie-t-il ? Y croyez-vous ?

**Pour continuer.** Atelier 13, chapitre 75 pour les transitions longues, chapitre 78 pour présenter une incertitude.

**Bibliographie commentée.** *Article théorique :* Cox, 2008, exigeant, dont l'introduction suffit. *Ouvrage :* Hubbard et Seiersen, convaincant sur les fourchettes, optimiste sur les données disponibles. *Modèle économique :* L. A. Gordon et M. P. Loeb, « The Economics of Information Security Investment », *ACM Transactions on Information and System Security*, 2002, montre que l'investissement optimal est souvent bien inférieur à la perte attendue ; la règle de « 37 % » qu'on en tire dépend d'hypothèses particulières et ne s'applique pas telle quelle.

[^c66-cox]: L. A. Cox, « What's Wrong with Risk Matrices? », [*Risk Analysis*, vol. 28, n° 2, 2008, p. 497-512](https://doi.org/10.1111/j.1539-6924.2008.01030.x).
[^c66-hubbard]: D. W. Hubbard et R. Seiersen, *How to Measure Anything in Cybersecurity Risk*, Wiley, 2016 ; 2ᵉ édition, 2023.

---
