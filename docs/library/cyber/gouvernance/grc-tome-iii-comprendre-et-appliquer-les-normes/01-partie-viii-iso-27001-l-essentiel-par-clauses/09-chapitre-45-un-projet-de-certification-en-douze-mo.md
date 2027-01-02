---
title: Chapitre 45 — Un projet de certification en douze mois
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie VIII — ISO 27001, l'essentiel par clauses
  - index.md
---

« On sera certifiés en trois mois, j'ai vu un outil qui le promet. » La phrase vient souvent d'un commercial qui a un appel d'offres à rendre. Trois mois permettent d'écrire des documents. Ils ne permettent pas d'avoir vécu avec. Or l'auditeur vérifie que le système a tourné.

## 45.1 Combien de temps, combien d'argent

Pour une entreprise de 50 à 300 personnes qui part d'une hygiène correcte, un an est un délai raisonnable. Une structure déjà certifiée sur la qualité peut gagner trois mois. Une entreprise sans inventaire, sans sauvegardes testées et sans gestion des accès mettra plutôt dix-huit mois, car elle doit d'abord faire les travaux.

Le coût se répartit en quatre postes, et le plus gros n'est pas celui que l'on croit.

| Poste | Ce qu'il contient | Ce qui le fait varier |
|---|---|---|
| **Temps interne** | Pilotage, entretiens, rédaction, preuves | Taille du périmètre ; c'est en général le premier poste |
| **Mise à niveau technique** | MFA, journaux, sauvegardes, cloisonnement | Le point de départ |
| **Accompagnement** | Conseil, audit interne, formation | Ce que l'on sait faire soi-même |
| **Certification** | Étapes 1 et 2, puis surveillances | Nombre de personnes dans le périmètre, sites, complexité |

Les durées d'audit ne sont pas libres. Elles suivent des règles internationales, qui partent du nombre de personnes et s'ajustent selon la complexité. Un devis très inférieur aux autres doit donc inquiéter. Soit l'organisme a mal compris le périmètre, soit le certificat ne sera pas accrédité.

## 45.2 Les quatre trimestres

**Premier trimestre, cadrer.** On obtient l'accord de la direction, on écrit le périmètre et la politique, on nomme les responsables. On mesure l'écart entre l'existant et la norme. On dresse l'inventaire des actifs. À la fin, la direction sait ce qui manque et ce que cela coûte. C'est le bon moment pour renoncer, si le bénéfice ne justifie pas l'effort.

**Deuxième trimestre, décider.** On apprécie les risques avec les métiers, on choisit les traitements, on rédige la déclaration d'applicabilité. Les chantiers techniques les plus longs démarrent sans attendre. Le cloisonnement d'un réseau ne se fait pas en un mois.

**Troisième trimestre, faire vivre.** Les procédures sont en service. On traite de vrais incidents, on revoit de vrais accès, on teste une vraie restauration. Chaque processus laisse des traces datées. C'est la phase la moins spectaculaire, et celle que les projets pressés sautent.

**Quatrième trimestre, vérifier.** Audit interne complet, revue de direction, correction des écarts, étape 1, puis étape 2. Entre les deux étapes, on garde quatre à huit semaines pour corriger.

```mermaid
flowchart LR
    A["T1 Cadrer<br/>périmètre, écart"] --> B["T2 Décider<br/>risques, mesures"]
    B --> C["T3 Faire vivre<br/>traces réelles"]
    C --> D["T4 Vérifier<br/>audit interne, revue"]
    D --> E["Étape 1"] --> F["Étape 2"] --> G["Surveillance<br/>chaque année"]
```


## 45.3 Mesurer l'écart sans se mentir

L'**analyse d'écart** compare ce que demande la norme et ce qui existe. On la fait en deux à cinq jours, avec des entretiens et des preuves, pas avec un questionnaire envoyé par courriel.

Une échelle à quatre niveaux suffit : absent, pratiqué mais pas écrit, écrit et pratiqué, écrit, pratiqué et vérifié. Le deuxième niveau mérite le plus d'attention. Beaucoup d'équipes travaillent bien sans l'avoir formalisé. Il suffit alors de décrire ce qu'elles font. À l'inverse, « écrit mais pas pratiqué » n'apparaît pas dans l'échelle, et c'est volontaire : une règle que personne ne suit vaut moins que rien, puisqu'elle crée un écart.

Le classeur fourni avec ce cours contient une grille prête à remplir.

## 45.4 Choisir son certificateur

On compare au moins trois organismes. Quatre questions les départagent. Sont-ils accrédités pour ISO 27001, et par qui ? Leurs auditeurs connaissent-ils notre secteur ? Peuvent-ils combiner l'audit avec HDS ou la qualité ? Que se passe-t-il si la date doit bouger ?

On ne choisit pas comme certificateur une société qui nous a conseillés sur le même sujet. L'indépendance l'interdit, et un organisme accrédité refusera de lui-même.

## 45.5 Les cinq façons d'échouer

**Acheter les documents.** Un lot de modèles coûte quelques centaines d'euros et fait gagner du temps, si l'on en réécrit chaque ligne. Sinon, l'auditeur découvre que Néoforma interdit « l'accès au site de Birmingham », qui n'a jamais existé.

**Porter le projet seul.** Quand le RSSI répond à toutes les questions, l'auditeur comprend que le système tient dans une tête.

**Tout vouloir corriger avant.** Un écart connu, analysé et planifié est acceptable. Attendre la perfection fait glisser le projet jusqu'à ce que la direction se lasse.

**Oublier l'après.** Le mois qui suit le certificat est le plus dangereux. Tout le monde souffle, les revues s'arrêtent, et la surveillance de l'année suivante trouve un système endormi.

**Certifier pour le logo.** Le certificat a alors un périmètre minuscule que personne n'ose montrer aux clients. L'argent est dépensé, l'avantage commercial est nul.

## 45.6 Après le certificat

Le certificat est valable trois ans, avec une surveillance annuelle. Il se retire si une non-conformité majeure n'est pas corrigée, et se suspend si l'on manque une échéance. Tout changement important du périmètre doit être déclaré à l'organisme.

Pour que le système reste vivant, on répartit le travail sur l'année au lieu de le concentrer avant l'audit. Une revue d'accès en janvier, un test de restauration en mars, un audit de trois clauses en mai, un exercice en septembre. L'annexe J propose un calendrier.
