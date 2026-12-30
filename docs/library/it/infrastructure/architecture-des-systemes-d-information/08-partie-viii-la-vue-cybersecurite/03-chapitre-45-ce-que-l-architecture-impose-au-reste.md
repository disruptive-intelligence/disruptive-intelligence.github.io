---
title: Chapitre 45 — Ce que l'architecture impose au reste
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VIII — La vue cybersécurité
  - index.md
---

Ce chapitre relie l'architecture aux autres disciplines de la sécurité. Il explique pourquoi celles-ci doivent si souvent assumer des compromis : ils ont été décidés ici.

## 45.1 Ce que l'architecture impose au maintien en condition de sécurité

L'architecture décide de l'*interruptibilité* : un composant que l'on ne peut pas arrêter ne sera pas corrigé, quelle que soit la politique. Elle décide de la *redondance* : sans elle, chaque correction impose une interruption. Elle décide du *nombre de composants uniques*, dont chacun demande une fenêtre de maintenance à négocier. Elle décide des *dépendances* : corriger un composant peut arrêter un service que l'on ne soupçonnait pas. Et le *cycle de vie du plus ancien composant* limite la modernisation de tout ce qui en dépend.

> **Aucune politique de correctifs ne rattrape une architecture que l'on ne peut pas interrompre.**

### Scénario — le correctif ne sera jamais appliqué

Une vulnérabilité critique reste ouverte depuis quatorze mois. On pense que l'équipe ne fait pas son travail. En réalité, le composant est unique, et l'arrêter stoppe une chaîne de production. Le schéma aurait dû montrer cette absence de redondance. La décision qui a créé cette situation date de la conception, pas de l'exploitation. Le cours [Maintien en condition de sécurité (MCS)](../../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) montre comment la gérer.

## 45.2 Ce que l'architecture impose à l'inventaire

Un élément placé sur un segment que l'on ne balaie pas n'apparaîtra pas dans l'inventaire. Un élément éphémère, sans adresse stable, échappe aux méthodes classiques. Ce qui appartient à un tiers ne se découvre pas : cela se déclare. Ce qui se trouve derrière un filtre est invisible au scanner, et existe quand même. Enfin, chaque zone demande sa propre campagne de découverte.

C'est pourquoi, chez HELIOMED, plusieurs zones resteront non couvertes au début de l'inventaire de 2026. Ce ne sera pas un défaut de méthode, mais une conséquence de l'architecture.

## 45.3 Ce que l'architecture impose à la détection

Les *points de passage* sont les endroits où le réseau s'observe. Le *chiffrement* limite ce qu'une sonde peut lire. La *position du mandataire* détermine si l'identité réelle reste visible en aval. Les *composants sans agent* créent des angles morts. Et la *segmentation* détermine si un attaquant qui se déplace traverse un point observable.

Ce dernier point pèse lourd. Dans une architecture plate, le déplacement d'un attaquant ne traverse aucun point de contrôle réseau. Segmenter n'est donc pas seulement protéger, c'est aussi se donner les moyens de voir. Le cours [Analyste SOC](../../../../cyber/detection/analyste-soc/index.md) en montre l'usage quotidien.

## 45.4 Ce que l'architecture impose à la réponse à incident

Les *dépendances* disent ce que l'on peut isoler sans arrêter un service. La *segmentation* dit si l'isolement est possible. Les *chemins d'administration* disent si l'on peut encore administrer sans risque. Les *sauvegardes et leur chemin* disent si l'on peut restaurer depuis un environnement sain. La *journalisation* dit si l'on pourra savoir ce qui s'est passé.

Le chemin d'administration se découvre en crise. S'il passe par le réseau compromis, on ne peut plus administrer sans exposer des identifiants privilégiés. Une décision prise des années plus tôt détermine alors ce que l'on peut faire un dimanche soir.

### Scénario — on ne peut isoler que tout ou rien

Une compromission est confirmée sur un serveur, et aucun confinement partiel n'est possible. On veut couper le réseau. En réalité, tout se trouve dans une seule zone, et rien ne dit ce qui dépend de ce serveur. Il aurait fallu l'arbre de dépendance du service. Faute de quoi l'on coupe tout, ou l'on ne coupe rien, et les deux options sont mauvaises. Le cours [Réponse à incident](../../../../cyber/detection/reponse-a-incident/index.md) détaille la conduite à tenir.

## 45.5 Le tableau de synthèse

| Une décision d'architecture… | …détermine, des années plus tard |
|---|---|
| Redonder ou non | Si un correctif pourra être appliqué |
| Segmenter ou non | Si une compromission sera visible et contenue |
| Isoler l'administration ou non | Si l'on pourra intervenir pendant un incident |
| Journaliser et conserver ou non | Si l'on pourra savoir ce qui s'est passé |
| Documenter les dépendances ou non | Si l'on pourra confiner sans tout casser |

Aucune de ces lignes ne se rattrape vraiment par un produit ou une procédure au moment où l'on en a besoin. Elles se décident en amont. C'est ce qui rend l'architecture si importante pour la sécurité.

## 45.6 🔬 Mini-lab 10 — Placer les cinq actions

L'objectif est de décider où placer chaque action, et de déclarer ce que l'on ne couvre pas. Comptez quarante minutes.

L'architecture est celle du mini-lab 7 : cinq zones, aucune frontière visible entre la zone démilitarisée et l'intérieur, un annuaire dans le segment des 400 postes, une supervision industrielle joignable depuis ces postes. Votre budget permet trois actions cette année. Lesquelles choisissez-vous, où, et que déclarez-vous non couvert ?

**Corrigé**

*Première action : segmenter entre les 400 postes et l'industriel.* Aujourd'hui, un poste compromis atteint la supervision sans traverser de filtre. C'est le chemin le plus court vers le risque le plus grave, puisque la sûreté des personnes peut être en jeu.

*Deuxième action : créer la seconde frontière,* entre la zone démilitarisée et l'intérieur. Sans elle, un composant exposé compromis atteint tout.

*Troisième action : journaliser l'applicatif et l'annuaire.* L'un connaît l'action métier, l'autre l'authentification. Ensemble, ils relient une personne à ce qu'elle a fait.

On a écarté la *sonde au périmètre*, qui voit ce qui entre, mais pas les 400 postes. La *détection sur les postes* est très souhaitable, et ce serait la quatrième action ; elle ne corrige toutefois pas les deux brèches structurelles. L'*authentification renforcée* est pertinente, mais ne change rien tant qu'un poste compromis atteint directement la supervision.

Voici la déclaration de ce qui n'est pas couvert :

> *Les échanges à l'intérieur du segment des 400 postes ne sont ni observés ni filtrés. Un poste compromis atteint les 399 autres sans traverser aucun point de contrôle. Cette situation est connue, n'est pas traitée cette année faute de moyens, et sera réexaminée au prochain budget.*

Trois erreurs sont attendues : choisir la sonde au périmètre par réflexe ; choisir l'authentification renforcée en premier, alors que le chemin direct subsiste ; et ne rien déclarer non couvert. Trois actions ne couvrent pas tout. Ce qui n'est pas traité doit être écrit, sinon ce n'est pas un arbitrage mais un angle mort.

## Ce que vous savez à la fin de la Partie VIII

Vous savez que la sécurité opérationnelle se ramène à cinq actions, et que chacune exige un point d'observation ou de décision. Vous savez où elles sont impossibles, et pour quelle raison. Vous savez que le mandataire inverse est le point le plus riche techniquement, mais seulement pour ce qui le traverse, et que l'applicatif relie l'utilisateur à l'action.

Vous savez que le bon emplacement dépend de l'architecture et non du produit. Vous savez que, face à une impossibilité, on déplace, on remplace ou l'on déclare. Vous savez enfin qu'une décision d'architecture ancienne détermine ce que vous pourrez faire en pleine crise.

Il reste à proposer vous-même une architecture, et à critiquer celle des autres. C'est l'objet de la Partie IX.

---
