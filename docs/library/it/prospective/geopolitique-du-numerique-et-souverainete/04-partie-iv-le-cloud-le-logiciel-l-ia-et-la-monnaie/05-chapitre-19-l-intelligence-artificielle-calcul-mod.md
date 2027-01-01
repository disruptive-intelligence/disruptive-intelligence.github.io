---
title: 'Chapitre 19 — L''intelligence artificielle : calcul, modèles, accès'
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie
  - index.md
---

## 19.1 Trois dépendances superposées

Utiliser une IA met en jeu trois choses qu'il faut séparer.

1. **Le calcul** : les processeurs et les centres de données qui entraînent et font fonctionner le modèle.
2. **Le modèle** : un immense fichier de nombres, les **poids**, qui contient ce que l'apprentissage a produit.
3. **L'accès** : la façon dont vous l'utilisez, à distance chez un fournisseur ou sur vos propres machines.

On peut être indépendant sur l'un et dépendant sur un autre. Un modèle français qui tourne sur des puces américaines dans un centre de données suédois combine les trois.

## 19.2 Le calcul : une affaire de puces et d'électricité

Selon l'institut Bruegel, l'Union dispose d'environ 2 gigawatts de capacité de calcul pour l'IA, soit **5 % du total mondial**, contre 78 % pour les États-Unis[^c19-bruegel]. Un gigawatt correspond à peu près à la puissance d'un réacteur nucléaire : l'IA est devenue une industrie lourde, limitée par le raccordement électrique autant que par les puces.

Un appel à projets lancé le 30 juillet 2026 prévoit jusqu'à sept « gigafactories » européennes d'IA, avec jusqu'à 10 milliards d'euros publics pour en mobiliser plus de 30 au total[^c19-ec-giga]. Les sélections sont attendues en 2027. Les processeurs seront pour l'essentiel américains : on augmente la capacité sur le sol européen, sans changer la dépendance du dessous.

## 19.3 Modèles fermés, modèles à poids ouverts

Un modèle **fermé** ne s'utilise qu'à travers le service de son éditeur. Il est souvent meilleur, toujours à jour, et l'éditeur peut vous en priver. L'affaire du chapitre 17 l'a montré.

Un modèle **à poids ouverts** se télécharge. Une fois sur vos machines, personne ne peut l'arrêter. Il faut le matériel pour le faire tourner, il ne se met pas à jour tout seul, et « ouvert » ne veut pas dire qu'on sait avec quelles données il a été entraîné.

La géographie réserve une surprise : **les modèles ouverts les plus téléchargés sont chinois.** Entre février 2025 et février 2026, ils ont représenté 41 % des téléchargements sur la plateforme Hugging Face, contre 36,5 % pour les modèles américains[^c19-hf-spring]. Les sociétés chinoises donnent ce que les Américains vendent. Elles y gagnent des utilisateurs, des développeurs et une influence sur les usages.

Un cas résume le dilemme européen. En octobre 2026, le moteur de recherche allemand Ecosia abandonne le français Mistral, choisi cinq mois plus tôt au nom de l'indépendance, au profit de modèles chinois. Son patron juge les modèles français en retard et les serveurs saturés[^c19-numerama-ecosia]. On peut y voir une trahison, ou un rappel : **la souveraineté ne survit pas longtemps à un écart de qualité trop grand.**

## 19.4 Un modèle chinois est-il dangereux ?

La question mérite mieux qu'un oui ou un non. Il faut distinguer deux usages.

**Utiliser le service en ligne** d'un éditeur chinois revient à envoyer ses données en Chine, sous le droit chinois. Pour une organisation européenne, la réponse est en général non.

**Faire tourner les poids chez soi** n'envoie rien. Restent trois questions. Le modèle répond-il de façon orientée sur certains sujets ? C'est observé pour les thèmes politiquement sensibles. Peut-il contenir un comportement caché ? C'est possible en laboratoire, difficile à détecter, et cela vaut pour un modèle de n'importe quelle origine. La loi de demain permettra-t-elle de s'en servir ? Plusieurs administrations occidentales l'interdisent déjà à leurs agents. Le cours [IA et sécurité](../../../../cyber/ia/ia-et-securite/index.md) traite l'évaluation d'un modèle.

## 19.5 Le refus d'accès comme politique

Depuis 2026, l'accès aux meilleurs modèles devient un objet de négociation entre États. Les Américains reprochent aux laboratoires chinois la **distillation** : interroger massivement un modèle avec de faux comptes pour entraîner le sien avec les réponses. La loi ECMA demande à l'administration de tenir une liste publique des acteurs qui s'y livrent[^c19-wiki-ecma]. En parallèle, Washington encourage ses entreprises à exporter des ensembles complets, des puces aux applications, vers des pays choisis : c'est le programme d'exportation de l'IA américaine, lancé par un décret de 2025[^c19-trade-ai].

Les deux politiques se complètent. **Fermer la porte à l'adversaire, et installer chez les autres une pile complète dont il sera difficile de sortir.**

> **À retenir.** Séparez le calcul, le modèle et l'accès. Un modèle fermé peut être retiré ; un modèle à poids ouverts ne le peut plus une fois téléchargé. Les modèles ouverts dominants sont chinois. L'Europe augmente son calcul avec des puces américaines.

[^c19-bruegel]: [Bruegel, sur le déficit européen de calcul pour l'IA, septembre 2026](https://www.bruegel.org/policy-brief/how-can-europe-address-its-pressing-ai-compute-infrastructure-shortfall).
[^c19-ec-giga]: [Commission européenne, appel à projets pour les gigafactories d'IA, 30 juillet 2026](https://digital-strategy.ec.europa.eu/en/news/eu-launches-ai-gigafactories-call-boost-europes-computing-capacity-and-unlock-more-eu30-billion).
[^c19-hf-spring]: [Hugging Face, « State of Open Source on Hugging Face: Spring 2026 »](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026).
[^c19-numerama-ecosia]: [Numerama, « L'allemand Ecosia lâche Mistral », octobre 2026](https://www.numerama.com/tech/2349811-lallemand-ecosia-lache-mistral-et-ose-evoquer-lenergie-nucleaire-francaise-dans-ses-raisons.html).
[^c19-wiki-ecma]: [Wikipédia (anglais), « Export Controls Modernization Act of 2026 »](https://en.wikipedia.org/wiki/Export_Controls_Modernization_Act_of_2026).
[^c19-trade-ai]: [International Trade Administration, American AI Exports Program, 2026](https://www.trade.gov/press-release/department-commerce-begins-inaugural-call-proposals-american-ai-exports-program).

---
