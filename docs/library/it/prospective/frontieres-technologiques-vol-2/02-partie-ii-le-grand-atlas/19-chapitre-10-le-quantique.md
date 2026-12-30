---
title: Chapitre 10 — Le quantique
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Les chapitres 8 et 9 traitaient de manières de calculer plus efficacement. Celui-ci traite d'une machine qui ne calcule pas de la même façon — et dont la portée est bien plus étroite, et bien plus profonde, que le discours public ne le laisse entendre.
>
> **Trois entrées seulement**, dont deux majeures. C'est délibéré : le domaine se comprend par trois objets, et le découper davantage produirait des répétitions.
>
> **Un renvoi important.** Les **capteurs quantiques** sont traités au chapitre 7, dans la couche *percevoir*. Ce n'est pas un oubli : c'est l'application de la règle des couches, et c'est la distinction la plus utile de tout le domaine.

---

## ◆◆◆ Calcul quantique

**Niveau** — famille · **Couche** — calculer

**En une phrase.** Une machine qui exploite les propriétés quantiques de systèmes physiques pour effectuer certains calculs d'une manière inaccessible aux machines classiques.

**Pourquoi on en parle.** Parce que c'est la technologie la plus discutée et la plus mal située de cet atlas — et parce que ses effets, s'ils se matérialisent, concernent directement les infrastructures de sécurité existantes.

**Comment ça fonctionne — quatre notions suffisent.**

**Le qubit.** Un système quantique à deux états, qui peut se trouver dans une **superposition** de ces deux états : une combinaison des deux, avec des poids.

**La mesure détruit la superposition.** Quand on observe un qubit, on obtient l'un des deux états, avec une probabilité déterminée par les poids. **On ne peut pas lire une superposition.** C'est la contrainte fondamentale du domaine, et elle explique pourquoi le calcul quantique n'est pas un calcul parallèle massif : l'information est là, mais elle n'est pas directement accessible. Tout l'art consiste à organiser le calcul pour que les mauvaises réponses s'annulent entre elles et que la bonne devienne probable à la mesure.

**L'intrication.** Plusieurs qubits peuvent être corrélés de telle sorte que leur état ne se décrit pas indépendamment. C'est cette propriété, plus que la superposition seule, qui donne au calcul quantique sa puissance potentielle.

**La décohérence.** Un système quantique interagit inévitablement avec son environnement, et cette interaction détruit progressivement superposition et intrication. **C'est l'ennemi principal**, et c'est ce qui impose l'isolement extrême — températures très basses, vide, blindages — qui caractérise ces machines.

**Les familles matérielles.** Plusieurs supports physiques coexistent — circuits supraconducteurs, ions piégés, atomes neutres, photons, spins en semi-conducteur — avec des compromis différents entre vitesse d'opération, durée de cohérence, fidélité et facilité d'assemblage. **Aucune ne s'est imposée**, et c'est en soi une information sur la maturité du domaine.

**Une variante distincte.** Le **recuit quantique** est une approche différente, dédiée à des problèmes d'optimisation, et qui n'est pas un calculateur quantique universel. Les deux sont régulièrement confondus.

**Où vous rencontrerez le terme.** Le sujet revient dans la sécurité et la cryptographie, la chimie et les matériaux, l'optimisation, la finance, les programmes publics de recherche et presque tous les discours sur la souveraineté.

**Ce que ça permet — et la formulation compte.** Pour certaines familles de problèmes à structure particulière, un avantage théorique est démontré. **Il n'existe aucun avantage quantique pour un calcul quelconque.**

**Ce qui bloque.** **Le bruit.** Les qubits physiques sont fragiles et leurs opérations imparfaites ; l'accumulation d'erreurs limite la longueur des calculs réalisables. C'est l'objet de l'entrée suivante, et c'est le verrou central.

S'y ajoutent l'infrastructure de refroidissement et de contrôle, dont le volume et la consommation dépassent largement ceux de la machine elle-même ; la difficulté d'assemblage à grand nombre ; et le fait que **le nombre d'algorithmes offrant un avantage démontré reste restreint**.

**Ce que cela implique.** Ce ne sera pas un remplacement des machines classiques mais un **accélérateur ciblé**, dans des architectures où une machine classique conduit le calcul et délègue certaines étapes. Cela ne rend pas non plus calculable ce qui ne l'est pas en théorie.

**Sûreté et sécurité — le point qui vous concerne directement.** Certaines hypothèses de difficulté sur lesquelles reposent des mécanismes cryptographiques largement déployés seraient affaiblies par une machine suffisamment grande et fiable.

**La conséquence pratique ne dépend pas d'une date.** Elle dépend de **la durée pendant laquelle vos données doivent rester confidentielles** — car une donnée capturée aujourd'hui peut être déchiffrée plus tard. Et la migration cryptographique est un problème d'infrastructure et de base installée, non de logiciel : elle concerne des équipements dont certains ne seront jamais mis à jour.

**De quoi ça dépend.** Il dépend de la physique de chaque famille de qubits, du froid ou du vide, de lasers ou de micro-ondes très stables, d'une électronique de contrôle rapide et d'un petit nombre de spécialistes capables d'écrire des algorithmes utiles.

**Ce qu'une machine à cent qubits ne fait pas.** On lit souvent qu'elle « essaie toutes les réponses en même temps ». Si c'était vrai, il suffirait de lire la bonne. Or la mesure ne donne qu'une seule réponse, tirée au hasard. Un algorithme quantique utile ressemble plutôt à une salle de concert : on dispose les sources pour que le son s'annule presque partout et se renforce à la place voulue. Cette disposition n'est connue que pour quelques familles de problèmes, dont la recherche de périodes, qui menace certains chiffrements, et la simulation de molécules.

**Où se trouve l'intérêt le plus solide.** Une molécule est un objet quantique. La simuler avec un ordinateur ordinaire demande des ressources qui explosent avec sa taille, alors qu'une machine quantique parle sa langue. C'est pourquoi la chimie des catalyseurs, des engrais et des batteries est l'application la plus crédible à long terme, bien avant la finance ou la logistique.

**Combien de temps devez-vous garder un secret ?** Faites l'addition. Vos données doivent rester confidentielles pendant dix ans. Votre migration en prendra cinq. Vous avez donc besoin de quinze ans de tranquillité. Si une machine capable de casser votre chiffrement apparaît dans moins de quinze ans, vous êtes déjà en retard, même si personne ne peut dire la date. Ce raisonnement tient sans aucune prédiction, et c'est sa force.

**À ne pas confondre avec.** **Les capteurs quantiques** (ch. 7), dont la maturité est sans commune mesure et dont les progrès n'indiquent rien sur le calcul. **Les communications quantiques**, traitées plus bas. **Le recuit quantique**, qui n'est pas universel.

**Où en est-on à la fin de 2026.** Les machines progressent sans avoir changé de catégorie. IBM a annoncé une version de plus de 500 qubits de son processeur Nighthawk et l'ouverture, en 2027, d'un système qui en reliera deux, au lieu des neuf d'abord envisagés.[^f10-ibm] Cette révision à la baisse est aussi instructive que la progression. Les familles matérielles restent en concurrence, et Fujitsu a présenté un prototype fondé sur le diamant, sans cuve cryogénique à azote liquide.[^f10-fujitsu]

Le domaine est entré dans la compétition entre États. Les États-Unis ont durci en décembre leurs contrôles à l'exportation,[^f10-export] et la France accélère son programme militaire d'ordinateur quantique.[^f10-proqcima] L'avantage sur un problème d'intérêt pratique, reproduit indépendamment, manque toujours.

> ⏱ **État au 30/12/2026** — 🔭 prospectif. Machines plus grandes et feuilles de route révisées ; aucun avantage reproduit indépendamment sur un problème d'intérêt pratique. Contrôles à l'exportation renforcés.
>
> 🔄 **À revoir si** un avantage quantique est démontré sur un problème d'intérêt industriel, avec une machine à qubits logiques, et reproduit indépendamment.

**Renvois** — Couche : calculer · Courant : Quantum Tech (ch. 35) · Voir aussi : cryptographie post-quantique (ch. 29).

---

## ◆◆◆ Correction d'erreur quantique

**Niveau** — capacité · **Couche** — calculer

**En une phrase.** Encoder l'information d'un qubit fiable sur un grand nombre de qubits fragiles, de manière à détecter et corriger les erreurs en cours de calcul.

**Pourquoi on en parle.** Parce que **c'est la seule voie connue vers un calcul quantique utile**, et parce que la distinction qu'elle introduit — qubit physique contre qubit logique — est celle qui manque à presque tout décompte public.

**Où vous rencontrerez le terme.** Vous rencontrerez l'expression dans toute annonce sérieuse, souvent sous la forme de deux nombres : combien de qubits physiques, pour combien de qubits logiques.

**Comment ça fonctionne.** On ne peut pas copier un état quantique pour le comparer — la mesure le détruirait. La correction repose donc sur un mécanisme indirect : on répartit l'information sur plusieurs qubits physiques et on mesure des **combinaisons** de ces qubits, choisies pour révéler qu'une erreur s'est produite et où, **sans révéler l'information elle-même**.

**Le seuil.** La correction n'aide que si les erreurs sont assez rares au départ. En dessous d'un certain taux d'erreur des opérations élémentaires, ajouter des qubits réduit le taux d'erreur logique ; au-dessus, cela l'augmente. Franchir ce seuil a été le résultat majeur de la période récente.

**Le rapport entre physique et logique.** Il dépend du schéma de correction retenu, du taux d'erreur des qubits et de la longueur du calcul visé. **Ce volume ne le chiffre pas**, pour une raison assumée : le rapport évolue avec les schémas, et un chiffre le figerait. Ce qui compte est la question à poser.

**La question à poser, désormais.** Devant tout décompte de qubits : **physiques ou logiques, avec quel taux d'erreur, et pour quelle durée de calcul ?** Un décompte non qualifié n'est pas une information.

**Ce que ça permet.** Elle rend possibles des calculs longs. Sans elle, une machine doit terminer avant que ses erreurs ne l'emportent, c'est-à-dire en quelques milliers d'opérations au plus.

**Ce qui bloque.** **Le coût en qubits physiques**, considérable. **La rapidité de la correction**, qui doit s'effectuer plus vite que les erreurs n'apparaissent, ce qui impose une électronique de contrôle très rapide fonctionnant à proximité de la machine. Et **l'échelle** : passer de quelques qubits logiques à un nombre utile suppose un assemblage dont la complexité croît fortement.

**Ce que cela implique.** Toute annonce de progrès quantique doit être lue à travers cette entrée. Un doublement du nombre de qubits physiques sans amélioration du taux d'erreur peut ne représenter **aucun progrès vers l'utilité**.

**De quoi ça dépend.** Elle exige des qubits déjà bons, une architecture de liaison entre eux, un ordinateur classique capable de décoder les erreurs en temps réel et des codes de correction efficaces.

**Pourquoi il faut corriger.** Les meilleurs qubits se trompent environ une fois sur mille ou dix mille opérations. Un calcul utile en demande des milliards. Sans correction, la probabilité d'arriver au bout sans erreur est nulle en pratique. Il faut donc gagner un facteur d'un million, au moins, sur la fiabilité.

**Le vote, sans regarder les bulletins.** Imaginez trois personnes qui gardent chacune une copie d'un message secret. Vous n'avez pas le droit de lire les copies, mais vous pouvez demander : « les deux premières sont-elles identiques ? », puis « les deux dernières ? ». Avec ces deux réponses, vous trouvez la copie abîmée sans connaître le message. La correction quantique généralise cette ruse à des dizaines ou des centaines de qubits, et la pose des milliers de fois par seconde.

**À ne pas confondre avec.** **L'atténuation d'erreur**, qui corrige statistiquement les résultats après coup, sans corriger le calcul lui-même. Elle permet d'exploiter des machines bruitées pour certaines tâches, mais ne s'étend pas aux calculs longs.

**Où en est-on à la fin de 2026.** C'est ici que se trouve le vrai progrès de l'année. Quantinuum a montré en octobre des qubits logiques dont certaines erreurs sont divisées par plus de dix à chaque agrandissement, là où les démonstrations antérieures gagnaient peu.[^f10-quantinuum] IBM a rapporté en novembre un calcul enchaînant 70 qubits protégés.[^f10-gcn] Ces résultats portent sur des calculs courts et proviennent des constructeurs, parfois sous forme d'articles non encore relus.

La condition de révision de cette fiche, plusieurs dizaines de qubits logiques exploitables pendant une durée utile, est donc approchée sur le nombre et pas encore sur la durée.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Seuil largement franchi sur de petits systèmes et premières démonstrations à plusieurs dizaines de qubits logiques, sur des calculs encore courts.
>
> 🔄 **À revoir si** un système démontre plusieurs dizaines de qubits logiques exploitables simultanément avec une durée de calcul utile.

**Renvois** — Couche : calculer.

---

## ◆◆ Communications quantiques

**Niveau** — capacité · **Couche** — relier, vérifier

**En une phrase.** Utiliser des propriétés quantiques pour transmettre de l'information de manière dont la sécurité repose sur la physique plutôt que sur une hypothèse calculatoire.

**Où vous rencontrerez le terme.** Des opérateurs, des banques, des programmes européens et des missions spatiales expérimentent ces liaisons. Des vendeurs les présentent aussi comme un chiffrement « inviolable », ce qui est inexact.

**Comment ça fonctionne.** L'application principale est la **distribution quantique de clés**. Deux parties échangent des états quantiques ; toute tentative d'interception les perturbe de façon détectable. Les parties comparent un échantillon, détectent une éventuelle écoute et, en son absence, disposent d'une clé partagée dont la confidentialité repose sur les lois physiques.

**Ce que ça permet.** Elles établissent une clé dont l'interception laisse une trace détectable. Elles pourraient, à long terme, relier plusieurs machines ou capteurs quantiques entre eux, ce qu'aucun réseau ordinaire ne sait faire.

**Ce qui bloque.** **La distance.** Les signaux s'atténuent et **on ne peut pas amplifier un état quantique** — un répéteur classique le détruirait. La portée est donc limitée à quelques centaines de kilomètres en fibre, ce qui impose soit des relais de confiance, qui affaiblissent la garantie, soit des liaisons satellitaires, soit des répéteurs quantiques encore expérimentaux.

S'y ajoutent le **débit**, faible, et le fait que **cela ne résout qu'un problème** : l'échange de clés. L'authentification, l'intégrité et la signature restent à assurer par d'autres moyens.

**Ce que cela implique.** La distribution quantique de clés et la cryptographie post-quantique sont deux réponses au même risque, de natures différentes : l'une repose sur la physique et exige du matériel dédié, l'autre repose sur de nouvelles hypothèses mathématiques et se déploie logiciellement.

**Les positions publiques des autorités nationales de sécurité convergent davantage qu'on ne le dit, et c'est un point de vocabulaire à tenir.** Une prise de position commune de plusieurs agences européennes — dont les agences française, allemande, néerlandaise et suédoise — conclut que la technologie actuelle ne convient qu'à des usages de niche et que la cryptographie post-quantique et les clés symétriques prépartagées doivent être les solutions principales. Les agences américaine et britannique vont plus loin et ne soutiennent pas son emploi pour leurs systèmes gouvernementaux ou de sécurité nationale tant que ses limites ne sont pas levées.

**Trois arguments reviennent dans tous ces textes**, et ils sont techniques et non doctrinaux : la distribution quantique de clés **n'assure pas l'authentification**, qui reste à fournir par de la cryptographie classique ou post-quantique ; elle exige un **matériel spécialisé** et des liaisons dédiées, là où la seconde est une mise à jour logicielle ; et les **relais de confiance** réintroduisent une hypothèse de confiance physique que la garantie théorique prétendait supprimer.

**Ce que ce désaccord n'est pas.** Un débat sur la physique, qui n'est pas contestée. **C'est un désaccord sur le rapport entre le bénéfice et le coût d'infrastructure** — exactement la forme de verrou décrite au chapitre 3, et la raison pour laquelle des politiques publiques de soutien à des infrastructures de communication quantique coexistent sans contradiction avec ces réserves techniques.

**De quoi ça dépend.** Elles demandent des sources et des détecteurs de photons uniques, une fibre ou un satellite dédiés, une authentification fournie par ailleurs et, pour l'avenir, des mémoires quantiques.

**Pourquoi la distance tue le signal.** Une bonne fibre laisse passer 1 % des photons après cent kilomètres. Après deux cents, un sur dix mille. Après cinq cents, un sur dix milliards. Dans un réseau ordinaire, on amplifie en route, et cela suffit. Ici, on ne peut pas recopier un état inconnu, donc on attend qu'un photon passe par chance. Avec un milliard d'essais par seconde, il en arrive un toutes les dix secondes. Voilà pourquoi des relais ou des satellites sont nécessaires, et pourquoi le répéteur quantique est la pièce que tout le monde attend.

**À ne pas confondre avec.** **Le calcul quantique**, dont c'est un domaine entièrement distinct. **La cryptographie post-quantique** (ch. 29), qui n'a rien de quantique — c'est de la cryptographie classique résistante à un attaquant quantique.

**Où en est-on à la fin de 2026.** Rien n'a modifié cette année le jugement des agences de sécurité. Les efforts publics se poursuivent sur les liaisons spatiales et sur les répéteurs, qui restent expérimentaux. La recommandation pratique est inchangée pour une organisation ordinaire : consacrer son énergie à la migration logicielle décrite ci-dessous et au chapitre 29.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Liaisons restreintes et essais spatiaux ; répéteurs en recherche. La migration logicielle reste la voie recommandée par les agences.
>
> 🔄 **À revoir si** un répéteur quantique fonctionnel permet une liaison longue distance sans relais de confiance.

**Renvois** — Couche : relier, vérifier · Voir aussi : cryptographie post-quantique (ch. 29).

---

## Panorama à la fin de 2026

la menace se rapproche, la date reste inconnue

### Des estimations qui fondent

Pour casser une clé RSA de 2 048 bits, combien faudrait-il de qubits ? La réponse publiée a beaucoup changé.

| Année de l'estimation | Machine supposée nécessaire | Durée du calcul |
|---|---|---|
| 2019 | environ 20 millions de qubits physiques | 8 heures |
| 2025 | moins d'un million | moins d'une semaine |
| Février 2026 | moins de 100 000, avec d'autres codes de correction | variable |
| Novembre 2026 | 22 600 qubits « de chat », d'un type particulier | un peu plus de trois jours |

Les deux premières lignes viennent des travaux de Google,[^f10-gidney] les deux suivantes de jeunes entreprises, Iceberg Quantum et la française Alice & Bob.[^f10-iceberg][^f10-alice] Il faut lire ce tableau avec soin. Chaque ligne suppose une machine différente, qui n'existe pas. Les qubits de chat résistent mieux à une catégorie d'erreurs, et leur nombre ne se compare pas directement aux autres. Aucune ligne ne dit qu'une machine est proche. Toutes disent que **l'obstacle théorique a baissé d'un facteur proche de mille en sept ans**, sans qu'aucun matériel n'ait changé.

### L'année où l'IA s'en est mêlée

Fin novembre, Anthropic a publié une attaque quantique théorique, trouvée par des versions internes de son modèle, contre la structure mathématique des nouveaux standards ML-KEM et ML-DSA. Elle ne permet aucune attaque pratique.[^f10-claude] Quelques jours plus tard, plusieurs agences américaines ont demandé d'accélérer la migration, en évoquant des découvertes signalées par des entreprises d'IA.[^f10-nsa] L'ANSSI a jugé ces résultats sans implication pratique immédiate, tout en appelant elle aussi à poursuivre la migration.[^f10-anssi]

La réaction des cryptographes mérite d'être retenue : une faiblesse théorique dans un nouveau standard n'est pas une raison d'attendre, puisque les anciens sont condamnés de façon certaine face à une grande machine quantique. Elle est une raison de conserver la possibilité de **changer d'algorithme**, qu'on appelle l'agilité cryptographique, et de combiner un ancien et un nouveau procédé pendant la transition.

### Le calendrier que l'on peut inscrire dans un plan

L'Union européenne demande aux États membres d'avoir commencé leur transition à la fin de 2026, de protéger les usages à haut risque au plus tard fin 2030 et d'achever l'essentiel en 2035.[^f10-ue] Google s'est fixé 2029 pour ses propres systèmes.[^f10-google] Microsoft a avancé son échéance de 2029 à la fin de 2027, en invoquant les attaques découvertes à l'aide de l'IA.[^f10-microsoft] Pour une organisation, quatre étapes se dégagent.

1. **Inventorier** les endroits où l'on chiffre et où l'on signe : sites, réseaux privés, messageries, sauvegardes, mises à jour logicielles, objets connectés.
2. **Classer** selon la durée de vie du secret. Un dossier médical passe avant une réservation de salle.
3. **Exiger** des fournisseurs une date et une version, dès les contrats signés aujourd'hui.
4. **Tester** sur un périmètre réduit, car les nouvelles clés et signatures sont plus longues et gênent parfois de vieux équipements.

La première étape est la plus longue, et elle ne dépend d'aucune percée.

[^f10-ibm]: Ars Technica, [la feuille de route quantique d'IBM](https://arstechnica.com/science/2026/11/ibm-to-offer-access-to-a-dual-processor-quantum-system-in-2027/), novembre 2026.
[^f10-fujitsu]: LeMagIT, [le prototype sur diamant de Fujitsu](https://www.lemagit.fr/actualites/366652697/Ordinateur-quantique-Fujitsu-presente-un-prototype-base-sur-un-diamant), octobre 2026.
[^f10-export]: Le Monde, [les contrôles américains sur l'informatique quantique](https://www.lemonde.fr/economie/article/2026/12/12/les-etats-unis-durcissent-les-regles-d-exportation-sur-l-informatique-quantique-pour-proteger-la-securite-nationale_6820939_3234.html), décembre 2026.
[^f10-proqcima]: Zone Militaire, [l'accélération du programme PROQCIMA](https://www.opex360.com/2026/12/11/le-ministere-des-armees-accelere-le-developpement-de-lordinateur-quantique-proqcima/), décembre 2026.
[^f10-quantinuum]: Ars Technica, [la correction d'erreurs de Quantinuum](https://arstechnica.com/science/2026/10/quantum-error-correction-goes-well-beyond-breakeven/), octobre 2026.
[^f10-gcn]: GCN, [un calcul sur qubits logiques chez IBM](https://gcn.com/logical-qubits-chilled-processor-finished-calculation/23718/), décembre 2026.
[^f10-gidney]: Google, [le coût estimé de la factorisation quantique](https://blog.google/security/tracking-cost-of-quantum-factori/), mai 2025.
[^f10-iceberg]: PostQuantum, [l'évolution des estimations contre RSA-2048](https://postquantum.com/quantum-research/quantum-breakthrough-rsa-2048/), mise à jour en 2026.
[^f10-alice]: Next, [l'annonce d'Alice & Bob décortiquée](https://next.ink/265217/casser-rsa-2048-en-3-jours-on-decortique-lannonce-dalice-bob/), novembre 2026.
[^f10-claude]: Numerama, [l'attaque théorique contre les réseaux de modules](https://www.numerama.com/tech/2388389-apres-lattaque-quantique-de-claude-des-cryptographes-appellent-a-ne-pas-retarder-la-transition-vers-le-chiffrement-du-futur.html), décembre 2026.
[^f10-nsa]: The Record, [la déclaration de la NSA, de la CISA et de l'ONCD](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance), décembre 2026.
[^f10-anssi]: 01net, [l'avis de l'ANSSI du 4 décembre](https://www.01net.com/actualites/plus-important-que-jamais-face-a-lia-lanssi-appelle-la-france-a-blinder-son-chiffrement.html), décembre 2026.
[^f10-ue]: Commission européenne, [feuille de route coordonnée pour la transition post-quantique](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography), juin 2025.
[^f10-google]: The Quantum Insider, [l'échéance de 2029 annoncée par Google](https://thequantuminsider.com/2026/04/28/why-2026-matters-quantum-security/), avril 2026.
[^f10-microsoft]: The Decoder, [Microsoft avance son échéance post-quantique](https://the-decoder.com/microsoft-moves-up-its-quantum-safe-encryption-deadline-to-the-end-of-2027-citing-ai-risks/), décembre 2026.

---
