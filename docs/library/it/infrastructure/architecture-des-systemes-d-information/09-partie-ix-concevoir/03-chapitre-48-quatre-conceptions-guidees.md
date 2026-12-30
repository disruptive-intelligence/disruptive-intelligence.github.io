---
title: Chapitre 48 — Quatre conceptions guidées
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IX — Concevoir
  - index.md
---

C'est l'exercice de synthèse du cours. Chaque cas suit une démarche en dix étapes, dont la quatrième, la critique de sa propre proposition, est la plus souvent oubliée.

## 48.0 Avertissement sur les chiffres de ce chapitre

Les valeurs employées dans les corrigés, comme 0,3 personne ou un coût multiplié par 2,5, sont des *données de scénario*, pas des ratios universels. Elles rendent un arbitrage lisible, et ne se transposent pas. La charge réelle dépend de l'outillage, de l'automatisation, des compétences, du nombre d'environnements et des engagements de service.

Ce qu'il faut retenir, c'est la démarche : chiffrer avant d'arbitrer, puis confronter le total à la capacité disponible. Pour obtenir vos propres chiffres, demandez à l'équipe d'exploitation combien de temps elle consacre chaque mois à un composant comparable. C'est la source la plus fiable, et une conversation suffit.

## 48.1 Le déroulé en dix étapes

1. **Le besoin** : quel service, pour qui, avec quelles données.
2. **Les contraintes** : chiffrées. Celles qui ne le sont pas se demandent.
3. **La première proposition** : la solution qui vient spontanément.
4. **La critique** : on applique la grille du [chapitre 49](04-chapitre-49-critiquer-une-architecture.md) *à sa propre proposition*.
5. **La seconde proposition** : ce que la critique fait changer.
6. **Les compromis** : le registre.
7. **Les flux** : une requête type, en douze étapes.
8. **Les ruptures** : l'arbre de dépendance.
9. **L'exploitation** : qui tiendra cela, et saura-t-on le faire ?
10. **Ce qu'on ignore** : ce qu'il reste à vérifier.

Une remarque essentielle avant de commencer : *il n'existe pas une seule bonne architecture*. Chaque cas admet plusieurs réponses défendables. Ce qui distingue une bonne réponse, c'est la qualité de l'arbitrage et la lucidité sur ce qui reste à vérifier. Si votre proposition diffère du corrigé, mais que vous savez dire quelle contrainte vous avez privilégiée et laquelle vous avez dégradée, elle est valable.

## 48.2 Cas 1 — Une application interne pour 200 utilisateurs

**Le besoin.** Une application de gestion, pour 200 utilisateurs sur un site, avec des données internes peu sensibles, un budget contraint et une personne à mi-temps pour l'exploiter.

**Les contraintes.** Une demi-journée d'interruption est tolérable, ainsi que 24 heures de perte de données. L'investissement est limité. L'application n'est utilisée qu'en interne. Il n'y a aucun existant.

**Deux options.**

| | Option A, simple | Option B, redondée |
|---|---|---|
| Composants | 1 applicatif, 1 base | 2 applicatifs, 1 répartiteur, base répliquée |
| Coût | Référence | Environ 2,5 fois plus |
| Interruption en cas de panne | De 2 à 4 heures | Quelques minutes |
| Exploitation | 0,3 personne | Environ 1 personne |

**Retenu : l'option A.** L'interruption tolérable est d'une demi-journée. L'option B résout un problème qui n'existe pas, et demande deux fois plus d'exploitation que l'organisation ne peut en fournir.

**La critique de sa propre proposition.** *Point fort* : elle est proportionnée à la capacité d'exploitation. *Point faible* : elle ne tolère aucune panne, et une sauvegarde quotidienne expose jusqu'à 24 heures de saisie. *Points de rupture* : les deux composants, et l'hôte de virtualisation s'ils le partagent. *Dépendance cachée* : l'authentification ; si elle passe par l'annuaire, voilà un troisième point de rupture. *Risque principal* : une panne matérielle un lundi matin, avec une demi-journée d'arrêt, acceptable, et une journée de saisie perdue, qui l'est peut-être moins. *Une seule amélioration* : sauvegarder trois fois par jour. Pour un coût presque nul, la perte maximale passe de 24 à 8 heures.

**Ce que la critique fait changer.** L'architecture reste la même, avec une sauvegarde plus fréquente. La critique n'a pas remis en cause la conception ; elle a corrigé un paramètre dont personne n'avait mesuré l'effet.

**Le registre.**

| Compromis | Privilégié | Dégradé | Conséquence acceptée | Revoir si |
|---|---|---|---|---|
| Aucune redondance | Coût, exploitation | Disponibilité | Interruption jusqu'à 4 h | L'application devient critique |
| Sauvegarde trois fois par jour | Coût | Perte de données | Jusqu'à 8 h de saisie perdue | Le volume de saisie augmente |
| Authentification par l'annuaire | Simplicité | Disponibilité | L'annuaire devient une dépendance | L'annuaire devient instable |

**L'exploitation.** Il faut 0,3 personne, et l'organisation en dispose.

**Ce qu'on ignore encore.** Contre quoi l'application s'authentifie-t-elle ? L'hôte est-il partagé avec d'autres services critiques ? La restauration a-t-elle déjà été testée ?

Ce cas installe un réflexe à garder partout. Une redondance *logique* demande de vérifier la redondance *physique* : hôtes, stockage, site, alimentation. Une séparation logique demande de vérifier par quel mécanisme elle est réalisée. Un chemin logique demande de vérifier le chemin réseau réel. Un service logique demande de vérifier quels processus le rendent vraiment.

## 48.3 Cas 2 — Un service exposé sur Internet

**Le besoin.** Publier un portail pour 3 000 clients, avec des données personnelles et une interruption tolérable de deux heures en journée.

| | Option A, publication directe | Option B, mandataire inverse |
|---|---|---|
| Le serveur est joignable | Directement depuis Internet | Seulement par le mandataire |
| Authentification | Dans l'application | Possible avant l'application |
| Composants | 2 | 3 |
| Filtrage des requêtes | Dans l'application | Possible au mandataire |

**Retenu : l'option B.** Un composant de plus coûte peu, et le gain est structurel. Le serveur n'est plus joignable directement, et l'on peut authentifier et filtrer avant de l'atteindre. Le mandataire ne corrige pas pour autant une faille de l'application : une requête malveillante mais bien formée peut le traverser.

**À écrire au registre, et souvent oublié.** Le mandataire voit tout le trafic en clair. On concentre un risque en un point pour le retirer d'un autre. C'est un compromis, pas un pur gain. Il faut aussi prévoir comment corriger ce composant très vite, puisqu'il est exposé, et vérifier que la seconde frontière existe derrière lui.

## 48.4 Cas 3 — Une extension cloud d'un existant

**Le besoin.** Ajouter un service accessible depuis l'extérieur, en conservant sur site les identités et une partie des données.

La question qui décide est celle du [§40.4](../07-partie-vii-les-architectures-modernes/02-chapitre-40-l-hybride.md#404-la-question-a-poser-a-toute-architecture-hybride) : *que se passe-t-il si le lien tombe ?* Avec des **identités synchronisées**, dont les empreintes de mots de passe sont recopiées, le cloud continue d'authentifier seul ; il faut exploiter et superviser une synchronisation. Avec des **identités interrogées en direct**, le cloud devient inaccessible dès que le lien ou l'annuaire tombe ; en échange, aucune empreinte ne quitte le site.

**Retenu : la synchronisation,** avec une condition écrite au registre. Elle doit être supervisée, faute de quoi son arrêt passera inaperçu jusqu'à ce que les mots de passe divergent ou qu'un ancien salarié conserve ses accès.

## 48.5 Cas 4 — Une reprise d'existant

C'est le cas réel, et le plus difficile. Une application métier de 2009, une base ancienne, un client lourd sur 300 postes, un serveur unique qui n'a pas redémarré depuis quatorze mois, un éditeur toujours actif, mais une version qui n'est plus maintenue. On vous demande de « moderniser ».

Un débutant propose de tout refaire. Le [chapitre 4](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md) enseigne de commencer par comprendre. Quatre questions s'imposent.

1. **Qu'est-ce qui dépend de ce système ?** Souvent plus que prévu : des exports, des interfaces oubliées.
2. **Pourquoi n'a-t-il jamais été mis à jour ?** Fréquemment à cause d'une dépendance que personne ne sait refaire.
3. **Que se passe-t-il s'il tombe demain ?** La réponse chiffre l'urgence réelle.
4. **Jusqu'à quand l'éditeur peut-il aider ?** La réponse fixe l'horizon.

Trois stratégies existent. **Remplacer** règle tout, mais c'est long, cher et risqué, et cela mobilise le métier. C'est juste quand l'éditeur arrête ou que le besoin a changé. **Encapsuler** réduit l'exposition et améliore la surveillance, sans résoudre l'obsolescence. C'est juste quand le remplacement n'est pas finançable tout de suite. **Sanctuariser** contient le risque immédiat en figeant le système. C'est juste quand rien d'autre n'est possible, à condition de l'écrire.

**Retenu le plus souvent : encapsuler, puis planifier le remplacement.** On isole le système dans un segment dédié, on limite et l'on journalise ses accès, on vérifie qu'il est sauvegardé et restaurable, et l'on inscrit son remplacement au plan avec une échéance.

Trois éléments distinguent une sanctuarisation d'un abandon : une date de réexamen, un propriétaire nommé et un compromis écrit. Sans eux, ce n'est pas une décision, c'est un renoncement déguisé.

## 48.6 Le capstone — une conception qui évolue

C'est l'exercice principal de la partie. Une architecture ne se conçoit pas d'un coup : elle se corrige à chaque contrainte nouvelle.

### Version 0 — le besoin brut

> *Une organisation de 300 personnes veut publier un portail permettant à ses 600 clients de consulter leurs dossiers et de déposer des documents.*

Rien d'autre. Aucune contrainte chiffrée. C'est la situation habituelle, et la première tâche est de le dire.

### Version 1 — votre première proposition

Avant de lire la suite, prenez dix minutes et dessinez sur une page. Une proposition raisonnable ressemble à ceci :

```mermaid
flowchart LR
  I((Internet)) --> F[Pare-feu] --> M[Mandataire inverse] --> P[Portail] --> B[(Base)]
```


Quatre composants : c'est proportionné à un besoin que l'on ne connaît pas encore.

### Événement 1 — « L'entreprise exige 99,95 % de disponibilité »

Commencez par traduire ce que cela signifie.

| Engagement | Indisponibilité tolérée par an | Par mois |
|---|---|---|
| 99 % | 3 jours et 15 heures | 7 h 18 |
| 99,9 % | 8 h 46 | 44 minutes |
| **99,95 %** | **4 h 23** | **22 minutes** |
| 99,99 % | 53 minutes | 4 minutes |

Vingt-deux minutes par mois ne laissent pas le temps de détecter, de comprendre et d'agir à la main. Il faut une bascule *automatique*. Le pare-feu, le mandataire et le portail sont donc doublés, et la base répliquée.

Le nombre de composants double. La bascule doit être configurée *et testée*. Les sessions doivent être partagées, sinon la redondance ne protège pas les utilisateurs en cours : il faut un magasin de sessions, un composant de plus. Demandez enfin si les maintenances planifiées comptent dans l'engagement ; la réponse change beaucoup de choses.

### Événement 2 — « Ce sont des données de santé »

La sécurité devient dominante, et des obligations s'ajoutent. Quatre conséquences touchent le schéma. Le trafic interne doit être chiffré lui aussi : le mandataire passe en mode C, avec terminaison puis rechiffrement. La traçabilité des accès aux dossiers devient une exigence. Une frontière supplémentaire sépare le portail et la base. L'hébergement, enfin, est contraint : en France, confier des données de santé à un hébergeur impose qu'il soit certifié pour cette activité[^c48-hds].

On oublie souvent que les *sauvegardes* portent les mêmes données et les mêmes obligations, tout comme les environnements de recette s'ils contiennent des données réelles. Il faut donc revoir tous les endroits où la donnée existe.

### Événement 3 — « Le budget est réduit de 30 % »

La première réaction est de retirer un exemplaire de chaque composant. C'est une erreur. Il faut reprendre les contraintes, et demander laquelle on dégrade.

Retirer la redondance du portail fait perdre l'engagement de 99,95 %, qu'il faut alors renégocier. Retirer le chiffrement interne n'est pas négociable, au vu des données traitées. Retirer le magasin de sessions laisse une redondance partielle. *Renoncer au dépôt de documents* fait perdre une fonctionnalité, conserve tout le reste et simplifie beaucoup.

Cette dernière option est celle que l'on n'envisage pas. Or le dépôt impose le stockage, l'analyse des fichiers reçus et une part importante du volume et des risques. Y renoncer dans une première version, quitte à l'ajouter plus tard, peut absorber à lui seul une grande partie de l'économie demandée.

### Événement 4 — « Il y aura deux sites »

Avant de dessiner quoi que ce soit, demandez : *deux sites, pour quoi faire ?* Si c'est pour continuer après un sinistre, il faut répliquer les données, tester la bascule et documenter le plan. Si c'est pour répartir la charge, il faut des données cohérentes entre les deux, ce qui est très difficile. Si c'est pour rapprocher le service des utilisateurs, une réplique en lecture seule peut suffire. Si c'est « parce qu'on a deux salles », ce n'est pas une contrainte.

Ce dernier cas est répandu. Il produit des architectures dont le second site n'a jamais été testé, et ne fonctionnerait pas. Si le motif est la continuité, le schéma devient :

```mermaid
flowchart TB
  N["Résolution de noms<br/>oriente les clients"] --> A
  N -. en cas de bascule .-> B
  subgraph A["SITE A"]
    A1["Pare-feu x2"] --> A2["Mandataire x2"] --> A3["Portail x2"] --> A4[("Base primaire")]
  end
  subgraph B["SITE B"]
    B1["Pare-feu x2"] --> B2["Mandataire x2"] --> B3["Portail x2"] --> B4[("Base secondaire")]
  end
  A4 == réplication ==> B4
```


Trois questions nouvelles apparaissent. La réplication est-elle synchrone ? Sinon, combien perd-on ? Qui décide de basculer, et en combien de temps ? Les certificats et l'annuaire sont-ils disponibles sur les deux sites ? On paie le double de presque tout, une bascule à tester régulièrement, et une décision que quelqu'un devra prendre en pleine nuit.

### Événement 5 — « L'équipe d'exploitation compte trois personnes »

Cet événement remet tout en cause, et c'est volontaire. Faisons le calcul, avec les chiffres du scénario.

| Composant | Exploitation nécessaire, en personnes |
|---|---|
| Deux sites complets | 1,5 |
| Base répliquée, avec bascule testée | 0,5 |
| Magasin de sessions | 0,2 |
| Chiffrement interne et certificats | 0,3 |
| Journalisation applicative détaillée | 0,3 |
| **Total pour ce seul service** | **2,8** |

Or ces trois personnes exploitent *tout* le système d'information. L'architecture absorberait presque toute leur capacité pour un seul portail. Elle se dégraderait donc : la bascule ne serait pas testée, des certificats expireraient, la réplication s'arrêterait sans que personne ne le voie.

Trois options sont honnêtes. *Recruter* : un coût récurrent, et plusieurs mois de délai. *Externaliser l'exploitation* : un prestataire, avec les accès privilégiés qui vont avec. *Simplifier* : renégocier l'engagement de disponibilité.

La troisième est souvent la bonne, et la plus difficile à dire. Il faut retourner voir le métier : « L'engagement de 99,95 % coûte près de deux exploitants que nous n'avons pas. Que se passe-t-il réellement si le portail est indisponible quatre heures ? » Il arrive souvent que la réponse soit « pas grand-chose », et que l'engagement ait été énoncé sans que personne ne l'ait chiffré.

### ⑩ La question finale

> **Expliquez ce que vous avez volontairement décidé de ne pas faire.**

C'est le livrable qui distingue un concepteur d'un assembleur de briques. Voici à quoi ressemble une bonne réponse :

> *Nous avons renoncé au dépôt de documents dans la première version. Ce choix absorbe l'essentiel de la contrainte budgétaire et supprime une part importante des risques liés au stockage. Nous avons renoncé au second site, faute de capacité d'exploitation pour le maintenir en état de fonctionner : un second site non testé aurait donné une illusion de continuité. Nous avons renégocié l'engagement à 99,9 %, avec les maintenances planifiées hors décompte. Nous avons conservé le chiffrement interne et la journalisation des accès, qui ne sont pas négociables au regard des données traitées.*
>
> *Nous n'avons pas pu vérifier le délai réel de restauration de la base, la capacité du lien Internet à absorber le volume, ni si l'équipe sait exploiter un magasin de sessions.*

Cette réponse contient trois renoncements motivés, deux exigences non négociables et trois incertitudes déclarées. Aucune phrase ne décrit un composant pour lui-même.

### Les cinq enseignements du capstone

1. Une contrainte non chiffrée ne se conçoit pas : elle se demande.
2. Un engagement de disponibilité se traduit en minutes par mois, et cela change tout.
3. Une contrainte nouvelle ne s'ajoute pas simplement : elle oblige à en dégrader une autre.
4. Renoncer à une fonctionnalité est un arbitrage légitime, et souvent le moins cher.
5. La capacité d'exploitation est la contrainte qui décide, et elle arrive trop souvent en dernier.

## 48.7 🔬 Mini-labs 11 et 12

### Mini-lab 11 — Concevoir pour trois organisations

Comptez quarante-cinq minutes. Le même besoin, publier un service de suivi pour des clients, se présente chez Atelier Martin, HELIOMED et Novaris. Proposez trois architectures, et justifiez chaque écart par une *contrainte*, jamais par la taille.

**Corrigé**

Chez *Atelier Martin*, la contrainte dominante est l'exploitation : une seule personne, qui a déjà autre chose à faire. Publier un service depuis ses locaux créerait une exposition qu'elle ne saurait pas surveiller. La réponse défendable est un service en ligne prêt à l'emploi, avec un second facteur pour les comptes d'administration. Le compromis est la dépendance au fournisseur.

Chez *HELIOMED*, la contrainte dominante est la sensibilité des données : ce sont des données de santé. Il faut un mandataire inverse dans la zone démilitarisée existante, un chiffrement interne, une journalisation des accès aux dossiers et un hébergement conforme. L'applicatif unique reste acceptable si l'interruption tolérable le permet, à condition que ce soit écrit.

Chez *Novaris*, la contrainte dominante est la variation de charge et l'exigence contractuelle de disponibilité. On justifie alors plusieurs exemplaires à chaque niveau, une diffusion de contenu, une bascule automatique et une équipe pour l'exploiter.

Si votre justification contient « parce que l'entreprise est grande », reprenez-la : la taille n'est pas une contrainte.

### Mini-lab 12 — Le registre des compromis

Comptez trente minutes. À partir du schéma 1.1, reconstituez le registre qui l'a produit. À chaque endroit remarquable, dites quelle contrainte a été privilégiée, laquelle a été dégradée, et ce qui devrait déclencher un réexamen.

**Corrigé**

| Compromis | Privilégié | Dégradé | Revoir si |
|---|---|---|---|
| Un seul applicatif derrière trois serveurs web | Coût de licence (2021) | Disponibilité | La licence change, ou l'interruption tolérable diminue |
| Un lien entre l'industriel et la gestion (2018) | Remontée de données pour le contrôle de gestion | Séparation | Le besoin disparaît, ou une passerelle à sens unique devient finançable |
| Un mandataire en frontal | Sécurité, contrôle | Simplicité, contenu visible en un point | Le composant n'est plus maintenu |
| Applications centralisées à Lyon | Exploitation | Autonomie des sites | Un site ne tolère plus l'arrêt |
| Base unique, seconde frontière non dessinée | Inconnu | Inconnu | Dès maintenant : ce sont des questions, pas des compromis |

La dernière ligne est la plus importante. Là où personne ne sait dire quelle contrainte a été privilégiée, il n'y a pas de compromis, mais une question restée ouverte.

[^c48-hds]: Agence du numérique en santé, *Certification des hébergeurs de données de santé (HDS)*. https://esante.gouv.fr/produits-services/hds
