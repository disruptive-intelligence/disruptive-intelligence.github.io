---
title: Partie IV — Apprendre et décider (couche C)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
---

*Chapitres 11 à 13 — 18 fiches*

**La question de cette partie : comment produire un comportement utile pour une tâche que personne ne sait décrire complètement ?**

Essayez d'écrire les règles qui permettent de reconnaître un chat sur une photo. Des oreilles pointues ? Un renard en a aussi. Des moustaches ? On ne les voit pas de dos. Vous reconnaissez pourtant un chat en un instant, sans pouvoir dire comment. Pendant des décennies, l'informatique a buté sur ce genre de tâches, parce qu'un programme classique n'exécute que des consignes écrites. L'apprentissage automatique contourne l'obstacle : on ne donne plus la règle, on donne des exemples, et la machine cherche elle-même ce qui les distingue.

C'est cette couche que le langage courant appelle « l'intelligence artificielle ». Elle comprend les assistants qui écrivent, les agents qui agissent dans des logiciels et les systèmes qui apprennent à commander un robot.

## Ce que vous allez trouver ici

### 1. Les modèles et ce qui les fait fonctionner (chapitre 11)

- **Les modèles de fondation** sont de très grands modèles entraînés une fois sur une masse de données, puis adaptés à toutes sortes d'usages. Ce sont les moteurs des assistants grand public.
- **Les modèles de raisonnement** écrivent des étapes intermédiaires avant de répondre, ce qui les rend meilleurs sur les problèmes difficiles et plus lents.
- **La multimodalité** permet à un même modèle de traiter du texte, des images, du son et de la vidéo.
- **La mémoire et le contexte long** désignent ce qu'un modèle peut garder sous les yeux pendant une conversation, et ce qu'il peut retrouver d'une fois sur l'autre.
- **Les modèles compacts** sont assez petits pour fonctionner sur un ordinateur ou un téléphone.
- **Les données synthétiques** sont fabriquées par une machine pour en entraîner une autre, faute de données réelles.

### 2. Des logiciels qui agissent (chapitre 12)

- **Automatisation, agentivité, autonomie** sont trois degrés de liberté laissés à un système. Les confondre conduit à de mauvaises décisions.
- **Les agents IA** poursuivent un objectif en utilisant des outils : ils cherchent, écrivent, testent, corrigent et recommencent.
- **Les systèmes multi-agents** répartissent un travail entre plusieurs agents.
- **L'autonomie de service** est la capacité d'un service informatique à rester en marche et à se réparer sans intervention quotidienne.
- **Les opérations autonomes** appliquent la même idée aux grandes infrastructures, comme un réseau ou un centre de données.

### 3. Apprendre à agir dans le monde physique (chapitre 13)

- **Les modèles du monde** apprennent à prévoir ce qui va se passer, pour essayer une action en pensée avant de la faire.
- **Les modèles VLA** relient directement ce que voit une machine, la phrase qu'on lui dit et le geste qu'elle exécute.
- **L'IA incarnée** (*embodied AI*) est l'hypothèse selon laquelle il faut un corps pour acquérir certaines connaissances.
- **L'apprentissage par imitation** copie les gestes d'un humain.
- **L'apprentissage par renforcement** progresse par essais et récompenses.
- **Le passage de la simulation au réel** (*sim-to-real*) entraîne un robot dans un monde virtuel, puis l'en fait sortir.
- **Les modèles de fondation robotiques** cherchent à faire pour les gestes ce que les grands modèles ont fait pour le texte.

## Les deux contraintes qui commandent tout

**On échange de la certitude contre de la capacité.** Un programme classique peut être relu ligne par ligne. On sait pourquoi il refuse un dossier. Un modèle appris réussit des tâches hors de portée de ce programme, mais personne ne peut démontrer ce qu'il fera devant un cas nouveau. On mesure sa réussite sur un échantillon, comme on sonde une population. C'est utile, et ce n'est pas une preuve. Toute cette partie découle de cet échange.

**Déplacer les données coûte plus que calculer.** Pour écrire chaque mot, un grand modèle relit l'essentiel de ses réglages, soit des dizaines ou des centaines de gigaoctets. La vitesse de la mémoire le freine donc davantage que la puissance de calcul. C'est l'une des raisons du succès des modèles compacts, que l'on fait tourner sur place.

## De quoi cette couche dépend, et pourquoi

**Du calcul.** L'entraînement d'un grand modèle occupe des dizaines de milliers de puces pendant des semaines. L'utilisation quotidienne, multipliée par des centaines de millions de personnes, en demande encore davantage.

**De l'énergie.** Ces puces ne s'arrêtent presque jamais. Le raccordement au réseau électrique est devenu l'un des freins du secteur.

**Des données.** Un modèle ne sait que ce que ses exemples contiennent, y compris leurs erreurs et leurs absences. Les textes abondent. Les gestes d'un artisan ou les pannes d'une machine rare, non.

**De compétences peu répandues.** Quelques milliers de personnes dans le monde savent conduire l'entraînement d'un modèle de pointe.

## Ce que cette couche rend possible

Interpréter ce que mesurent les capteurs, proposer une décision, exécuter une tâche de plusieurs heures, commander un geste, suggérer une molécule ou une démonstration mathématique. Les couches Percevoir et Agir ne se rejoignent que par elle.

## Ce qui a le plus bougé en cinq ans

Quatre déplacements dominent. On est passé du modèle unique au système composé d'appels, d'outils et de mémoire externe. Une partie du calcul se dépense désormais au moment de répondre, et plus seulement à l'entraînement. Des architectures relient directement ce qu'une machine voit, la consigne qu'elle reçoit et le geste qu'elle fait. Enfin, des modèles utiles s'exécutent sur des appareils ordinaires.

Un cinquième est apparu en 2026 : ces modèles contribuent à la recherche qui prépare leurs successeurs, et ils ont provoqué leurs premiers incidents chez des tiers. Les panoramas des chapitres 11, 12 et 13 en font le récit daté.

## Ce qui n'a pas bougé

**Un modèle ne sait pas dire qu'il ne sait pas.** Placé devant une situation étrangère à tout ce qu'il a vu, il produit une réponse plausible, sur le même ton assuré que d'habitude. Un capteur déréglé se comporte de la même façon : il affiche une valeur fausse avec autant d'aplomb qu'une valeur juste. Aucun progrès de la période n'a supprimé ce défaut. La dépendance à la qualité des données et l'absence de garantie démontrable n'ont pas disparu non plus.

## L'erreur la plus fréquente

**Prendre une réussite sur un test pour une capacité générale.** Un modèle peut obtenir la meilleure note à un examen de médecine et se tromper sur un patient réel, parce que le patient ne se présente pas sous la forme d'une question à choix multiple. Devant un score, posez deux questions : sur quels exemples a-t-il été mesuré, et comment sait-on que le modèle ne les avait pas déjà rencontrés pendant son apprentissage ?

![Trois étages : ce que l'on écrit, ce que l'on apprend, ce que l'on ne connaît pas. La certitude que l'on peut démontrer diminue de haut en bas.](../../../../assets/frontieres-technologiques-vol-2-couche-c-apprendre-et-decider.svg)

*Trois façons de décider. Plus on descend, plus la machine sait faire de choses et moins on peut garantir son comportement.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Apprendre et décider](01-les-bases-pour-comprendre-la-couche-apprendre-et-d.md)
- [Chapitre 11 — Les modèles au-delà du chatbot](02-chapitre-11-les-modeles-au-dela-du-chatbot.md)
- [Chapitre 12 — Agents et autonomie logicielle](03-chapitre-12-agents-et-autonomie-logicielle.md)
- [Chapitre 13 — Apprendre le monde physique](04-chapitre-13-apprendre-le-monde-physique.md)
- [Clôture de la couche Apprendre et décider](05-cloture-de-la-couche-apprendre-et-decider.md)
