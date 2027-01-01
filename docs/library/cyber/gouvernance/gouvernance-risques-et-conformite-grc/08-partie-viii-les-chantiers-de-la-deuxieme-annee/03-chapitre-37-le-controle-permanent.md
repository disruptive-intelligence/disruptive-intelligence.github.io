---
title: Chapitre 37 — Le contrôle permanent
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

vérifier que les mesures tiennent

## 37.1 Une mesure en place n'est pas une mesure qui fonctionne

Une protection se dégrade sans bruit. Un agent de sécurité cesse de remonter ses données, une exception provisoire devient définitive, un certificat expire. Le jour de l'audit, tout le monde affirme de bonne foi que la mesure existe.

L'affaire Equifax en donne l'illustration la plus connue. En 2017, cette société américaine d'évaluation de crédit a perdu les données d'environ 148 millions de personnes. Elle possédait un équipement chargé d'inspecter le trafic chiffré de l'application attaquée. Le certificat dont il avait besoin pour déchiffrer ce trafic avait expiré le 31 janvier 2016, et l'appareil, réglé pour laisser passer les flux en cas de problème, ne voyait plus rien. D'après l'enquête de la Chambre des représentants, l'angle mort a duré dix-neuf mois. Le jour où les équipes ont enfin remplacé le certificat, elles ont vu le trafic suspect[^c37-equifax]. Equifax avait aussi cherché la vulnérabilité exploitée par les attaquants, et son analyse n'avait rien trouvé. L'entreprise avait donc l'outil, la procédure et le compte rendu. Il lui manquait la vérification que l'outil regardait bien au bon endroit.

Le **contrôle permanent** est cette vérification, répétée à intervalle régulier et confiée à quelqu'un. Il se distingue de la surveillance du SOC, qui cherche des attaquants, et de l'audit, qui examine l'ensemble de temps en temps. Lui cherche des défenses en panne.

![Immeuble du siège d'Equifax à Atlanta](../../../../assets/gouvernance-risques-et-conformite-grc-37-equifax.webp)

*Le siège d'Equifax, à Atlanta. L'entreprise avait l'outil de surveillance, mais personne n'avait vérifié qu'il fonctionnait encore. Crédit : Tyler Lahti, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Equifax_HQ.jpg), CC BY-SA 4.0.*

## 37.2 Qui vérifie qui : les trois lignes

Le monde de la banque et de l'audit interne a répandu un modèle que l'on retrouve partout sous le nom de **trois lignes**.

- **La première ligne** est celle des équipes qui font le travail. L'exploitation vérifie elle-même que ses sauvegardes se sont bien exécutées.
- **La deuxième ligne** définit les règles et contrôle par sondage. C'est la place du RSSI, du DPO ou du contrôle interne.
- **La troisième ligne** est l'audit interne, indépendant des deux autres, qui rend compte au plus haut niveau. Il vérifie que les deux premières fonctionnent.

Le modèle rappelle une règle de bon sens : personne ne contrôle seul son propre travail. Dans une petite structure, une même personne occupe forcément plusieurs places. On compense en confiant le sondage à un collègue d'un autre service, ou en échangeant une journée de contrôle par an avec une entreprise voisine.

![Les trois lignes de contrôle et la direction](../../../../assets/gouvernance-risques-et-conformite-grc-37-trois-lignes.svg)

*Trois regards successifs sur la même mesure : celui qui l'applique, celui qui l'encadre, celui qui l'audite.*

## 37.3 Écrire un plan de contrôle

Un **plan de contrôle** est un tableau court qui dit, pour chaque mesure importante, comment on sait qu'elle fonctionne. Une bonne fiche répond à six questions.

| Question | Exemple pour les sauvegardes |
|---|---|
| Quel risque la mesure couvre-t-elle ? | SS1, rançongiciel |
| Que vérifie-t-on exactement ? | Une restauration complète d'un serveur tiré au sort, avec ouverture de l'application |
| À quel rythme ? | Chaque trimestre |
| Qui fait le test, qui le relit ? | Infrastructure ; RSSI |
| Quel résultat est acceptable ? | Restauration en moins de 8 heures, données de moins de 24 heures |
| Que se passe-t-il en cas d'échec ? | Ticket prioritaire, nouvel essai sous 15 jours, information du comité |

La deuxième ligne fait toute la différence. « Vérifier que les sauvegardes sont faites » conduit à regarder un voyant vert. « Restaurer un serveur tiré au sort » apprend quelque chose. On se demande à chaque fois : ce contrôle aurait-il échoué si la mesure était en panne ? Pour Equifax, une question utile aurait été « l'équipement a-t-il déchiffré du trafic aujourd'hui, et combien ? ».

Quinze contrôles choisis valent mieux que cent. On commence par les mesures dont dépendent les scénarios critiques : couverture de l'EDR, sauvegardes, comptes d'administration, MFA, correctifs exposés, réception des journaux, départs du personnel, accès des prestataires.

## 37.4 Choisir un échantillon

Quand on ne peut pas tout vérifier, on prend un échantillon. Encore faut-il savoir ce qu'il permet d'affirmer. Un exemple suffit pour comprendre : sur 400 départs de salariés, on en contrôle 25 tirés au sort, et les 25 comptes ont bien été fermés. Peut-on conclure que tous l'ont été ?

Non, et la question se calcule. Si 10 % des comptes étaient restés ouverts, la chance de n'en rencontrer aucun en 25 tirages serait de 0,9 multiplié par lui-même 25 fois, soit environ 7 %. L'échantillon écarte donc assez bien l'hypothèse d'un problème touchant un compte sur dix ou davantage. En revanche, si 2 % seulement étaient en défaut, on aurait 60 % de chances de ne rien voir. Pour détecter un défaut rare, il faut un échantillon plus grand, ou un contrôle automatique qui regarde tout.

Trois précautions rendent le résultat crédible. Le tirage est fait au hasard, et jamais par la personne contrôlée. La liste de départ vient d'une source indépendante : les départs viennent des ressources humaines, pas de l'annuaire, sinon les comptes oubliés n'apparaissent pas. On complète enfin par un choix délibéré des cas à risque, comme les administrateurs, en le disant.

## 37.5 Automatiser ce qui peut l'être

Certains contrôles n'ont besoin de personne. Chaque nuit, un script compare la liste des machines de l'inventaire à celle des machines vues par l'EDR et produit les écarts. Un autre croise les départs du mois et les comptes actifs. On parle de **contrôle continu** (*continuous control monitoring*).

Deux pièges accompagnent cette automatisation. Le script peut lui aussi tomber en panne : on lui demande donc d'envoyer un message même quand tout va bien, et l'on s'inquiète de son silence. Il peut aussi produire chaque matin trente écarts que personne ne traite. Un contrôle automatisé a donc un destinataire nommé, et l'on suit le temps de correction et non le nombre d'écarts trouvés.

## 37.6 S'outiller : du tableur à la plateforme GRC

Un tableur partagé suffit pour quinze contrôles et un seul référentiel. Il atteint ses limites lorsque la même preuve doit servir à ISO 27001, à NIS 2, à HDS et au questionnaire de trois clients. Une plateforme GRC apporte alors un **catalogue unique de mesures** relié à plusieurs référentiels : on vérifie la MFA une fois, et le résultat se reporte sur toutes les exigences correspondantes.

**CISO Assistant**, développé par la société française intuitem, en est un exemple libre, sous licence AGPL pour son édition communautaire[^c37-ciso]. Il sépare justement la conformité et les mesures, embarque plus de deux cents référentiels, et comprend un module EBIOS RM, un registre des risques, le suivi des exceptions, des prestataires, des incidents et des preuves. Il s'installe sur un serveur interne avec Docker. Une organisation peut donc l'essayer sans acheter de licence ni envoyer ses faiblesses chez un tiers.

L'outil ne remplace pas la méthode. Une entreprise qui n'a ni propriétaires de risques ni rythme de revue remplira la plateforme en une semaine et ne l'ouvrira plus. On commence par faire vivre le tableau, puis l'on change d'outil quand il déborde. Une précaution s'impose dans tous les cas : cette base décrit chaque faiblesse de l'organisation. Elle mérite le niveau de protection des systèmes les plus sensibles.

> **📊 COMPLIANCE, deuxième année — Épisode 8**
>
> Le premier passage du plan de contrôle est humiliant. L'EDR couvre « 100 % » du parc selon sa propre console. Comparée à l'inventaire, la couverture tombe à 93 % : quatre-vingt-dix machines n'ont jamais reçu l'agent, et la console ne pouvait pas les connaître.
>
> L'analyste propose d'attendre la correction avant d'en parler au comité. Marine inscrit le chiffre en première ligne du tableau de bord, avec l'explication. Le comité retient surtout qu'un indicateur affiché depuis un an était faux, et demande la source de tous les autres.

[^c37-equifax]: Chambre des représentants des États-Unis, commission de la surveillance, [The Equifax Data Breach](https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf), décembre 2018. Le rapport distinct du GAO retient une durée d'environ dix mois ([résumé de The Register](https://www.theregister.com/2018/09/17/gao_report_equifax_mega_breach/)).
[^c37-ciso]: intuitem, [CISO Assistant, édition communautaire](https://github.com/intuitem/ciso-assistant-community).

---
