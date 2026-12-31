---
title: Partie IX — Comprendre ce qu'est une enquête interne
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - index.md
tome: Tome III — L'enquête interne, après un incident
---

Le tome III commence ici. On quitte la vérification préalable d'une personne pour l'enquête **après un événement**. La question change : il ne s'agit plus d'apprécier un risque, mais d'établir ce qui s'est passé. Les règles deviennent plus strictes, parce que quelqu'un peut perdre son emploi ou sa réputation.


## Chapitre 36 — Un même mot, quatre réalités

Le mot « enquête » recouvre des démarches qui n'ont ni les mêmes pouvoirs, ni les mêmes règles, ni le même juge. Les confondre est la première erreur, et elle conduit à deux travers opposés : se croire policier, ou se croire impuissant.

```mermaid
flowchart TB
  A["Un fait à éclaircir"] --> B{"Qui a le pouvoir<br/>de chercher ?"}
  B --> C["L'autorité judiciaire<br/>établir une infraction"]
  B --> D["L'administration<br/>vérifier une compatibilité"]
  B --> E["L'employeur<br/>comprendre et protéger"]
  B --> F["Un professionnel privé<br/>défendre un client"]
```


### 36.1 L'enquête judiciaire

La police et la gendarmerie, sous la direction d'un magistrat, recherchent les auteurs d'infractions. Elles seules peuvent contraindre : perquisitionner, placer en garde à vue, obtenir d'un opérateur l'identité qui se cache derrière une adresse. Une organisation n'a rien de tout cela. Elle peut en revanche **déposer plainte**, transmettre ses constats et préserver les traces dont les enquêteurs auront besoin.

### 36.2 L'enquête administrative

Avant d'autoriser une personne à exercer certaines fonctions ou à entrer dans certains lieux, l'État vérifie que son comportement n'est pas incompatible avec cette autorisation. On ne lui reproche rien. On évalue un risque futur. Le tome II lui est consacré. Le même mot désigne aussi, dans la fonction publique, l'enquête interne menée par un chef de service. Le contexte permet de les distinguer.

### 36.3 L'enquête interne

L'employeur cherche à comprendre un fait survenu chez lui, pour faire cesser un trouble, protéger des personnes, réparer un système ou décider d'une sanction. Il agit avec les pouvoirs ordinaires d'un employeur, donc avec leurs limites. Le code du travail ne fixe pas de procédure générale. Une proposition de loi déposée en décembre 2025 voulait en créer une ; aucune adoption n'a été repérée au moment de la rédaction.[^ppl] Les règles viennent donc des juges, des autorités indépendantes et des bonnes pratiques.

### 36.4 L'enquête privée

Un avocat, un cabinet spécialisé ou un agent de recherches privées peut enquêter pour un client. L'activité d'agent de recherches est réglementée et soumise à autorisation. Le chapitre 45 précise ce que l'on peut en attendre.

[^ppl]: F. Chhum, [*Enquêtes internes : analyse de la proposition de loi*](https://consultation.avocat.fr/blog/frederic-chhum/article-2978912-salaries-cadres-cadres-dirigeants-enquetes-internes--analyse-de-la-proposition-de-loi-visant-a-donner-un-cadre-legislatif-aux-enquetes-internes-et-rappel-de-la-jurisprudence..html). Proposition n° 2208 déposée à l'Assemblée nationale le 9 décembre 2025.


## Chapitre 37 — Fait, indice, preuve, conviction

Une enquête transforme des bribes en connaissance. Pour ne pas se perdre, il faut savoir à tout moment **de quelle matière est faite** l'information que l'on tient.

### 37.1 Les mots justes

Un **fait** est ce qui s'est produit, indépendamment de ce qu'on en pense. On n'y accède presque jamais directement. Une **trace** est ce que le fait a laissé : une ligne dans un journal, une rayure, un souvenir. Un **indice** est une trace qui rend une explication plus ou moins probable. Une **preuve** est un élément que l'on peut présenter à quelqu'un d'autre, avec son origine, et qui résiste à la critique. Une **hypothèse** est une explication possible, encore à éprouver. Une **conviction** est un sentiment. Elle peut guider la recherche. Elle ne prouve rien.

Dans l'affaire BOUSSOLE, l'entretien d'embauche de Marc est un fait établi. Il n'est pas encore un indice de fuite. Des milliers de commerciaux passent des entretiens sans rien voler. Le directeur a sauté du fait à la conviction en enjambant tout le reste.

### 37.2 Ce qu'une trace dit vraiment

Une ligne de journal affirme : « le compte de Lise Ferrand s'est connecté à 16 h 50 ». Elle ne dit pas que **Lise** s'est connectée. Entre un compte et une personne, il y a un mot de passe qui a pu être volé, un poste resté ouvert, un collègue à qui l'on a rendu service. La phrase juste est toujours la plus étroite. On élargit ensuite, à condition d'avoir de quoi le faire.

Ce principe s'applique aux humains. « Marc a dit qu'il allait se venger » signifie en réalité : « Paul rapporte, trois mois après, que Marc aurait prononcé cette phrase pendant un déjeuner. » Ce n'est plus la même information.

### 37.3 Trois questions pour peser un élément

**D'où vient-il ?** Une source de première main vaut mieux qu'une source qui répète. **Est-il intact ?** Une capture d'écran découpée et transférée trois fois perd presque toute valeur. **De quoi me rapproche-t-il ?** Un élément compatible avec toutes les hypothèses est inutile, si solide soit-il. L'heure à laquelle Marc a badgé ne départage rien si tout le service était présent.

### 37.4 Le piège du taux de base

Un logiciel repère « 95 % des comportements frauduleux » et ne se trompe que dans 5 % des cas ordinaires. Il désigne quelqu'un. Quelle est la probabilité que cette personne soit coupable ? Presque tout le monde répond 95 %.

Faisons le compte. Sur mille salariés, supposons que deux fraudent. L'outil les repère probablement tous les deux. Il désigne aussi 5 % des 998 autres, soit environ cinquante personnes honnêtes. Sur cinquante-deux alertes, deux sont justes. La personne désignée a donc près de **quatre chances sur cent** d'être coupable, malgré un outil présenté comme fiable.

Ce calcul s'applique à tous les signes d'alerte : le train de vie, les horaires tardifs, les téléchargements inhabituels. Plus le fait recherché est rare, plus un bon indicateur produit d'innocents. Il sert à choisir où **regarder**, jamais à dire qui a **fait**.


## Chapitre 38 — Les principes d'une enquête interne

Quelques principes reviennent dans tous les textes, quelle que soit la nature de l'enquête. Ils ne sont pas décoratifs. Chaque fois qu'un rapport s'effondre devant un juge, c'est que l'un d'eux a cédé.

### 38.1 Légalité, nécessité, proportionnalité

On ne fait que ce que l'on a le droit de faire. Parmi ce qui est permis, on ne fait que ce qui est utile à la question. Et parmi ce qui est utile, on choisit le moyen qui empiète le moins sur la vie des gens. Lire toute la messagerie d'un salarié pour vérifier un seul envoi viole le troisième principe, même si le premier est respecté.

En pratique, on se pose cette question avant chaque acte : **pourrais-je obtenir la même réponse autrement, en dérangeant moins de monde ?** Si oui, on commence par là.

### 38.2 Impartialité et présomption d'innocence

L'enquêteur cherche ce qui accuse **et** ce qui innocente. Il n'a pas de lien d'amitié, d'autorité ou de conflit avec les personnes concernées. Le Défenseur des droits a relevé dans une affaire que l'enquêtrice travaillait depuis des années avec le mis en cause, le tutoyait et lui faisait la bise, ce qui pouvait faire douter de son objectivité.[^ddd] L'apparence compte, parce que personne n'accepte les conclusions d'un arbitre qui dîne avec l'une des équipes.

### 38.3 Loyauté

On n'obtient pas une information par un piège, une fausse identité ou un enregistrement caché. La jurisprudence civile a assoupli les conséquences d'une preuve déloyale, comme on le verra au chapitre 43. Elle n'en a pas fait une méthode de travail.

### 38.4 Confidentialité

Elle protège trois personnes : celle qui a parlé, celle que l'on soupçonne et celle qui enquête. Une rumeur d'enquête détruit une réputation en une matinée et prévient l'auteur réel d'effacer ses traces. On tient une liste courte des personnes informées, avec la date et la raison.

### 38.5 Traçabilité

Tout ce qui est fait est écrit, au moment où on le fait. Quelqu'un d'autre doit pouvoir refaire le chemin. C'est le plus fastidieux des principes, et celui que l'on bénit deux ans plus tard, quand un avocat demande pourquoi tel témoin n'a pas été entendu.

[^ddd]: Défenseur des droits, [*Décision-cadre n° 2025-019*](https://www.defenseurdesdroits.fr/sites/default/files/2025-02/DDD_decision-cadre_enquete-interne_2025-019_0.pdf), 5 février 2025, « Discrimination et harcèlement sexuel dans l'emploi privé et public : recueil du signalement et enquête interne ».


## Chapitre 39 — Qui fait quoi dans une enquête interne

Une enquête se dégrade quand une seule personne reçoit la plainte, cherche les preuves, juge et sanctionne. Séparer les rôles n'est pas une politesse administrative. C'est ce qui empêche une erreur de traverser toute la chaîne sans être vue.

### 39.1 Cinq rôles

Le **commanditaire** décide d'ouvrir l'enquête et fixe la question. L'**enquêteur** cherche et établit les faits. Le **conseil juridique** dit ce qui est permis et relit les actes délicats. Les **experts** répondent à une question technique précise. Le **décideur** tire les conséquences. Le commanditaire et le décideur sont parfois la même personne. L'enquêteur, lui, ne devrait jamais être le décideur.

Le Défenseur des droits recommande que l'enquête soit menée ou supervisée par **au moins deux personnes**.[^ddd-2] L'une pose les questions pendant que l'autre note et surveille ce qui a été oublié. À deux, on se contredit, et c'est tout l'intérêt.

### 39.2 Interne ou externe ?

Un enquêteur interne connaît la maison et coûte moins cher. Il connaît aussi tout le monde. On se tourne vers l'extérieur lorsque la direction est mise en cause, lorsque les compétences manquent ou lorsque le résultat sera contesté quoi qu'il arrive. Un prestataire n'apporte pas l'indépendance par magie : celui qui paie doit s'interdire d'influencer la conclusion, et le mandat doit le dire.

### 39.3 Dire non

Maud commence par refuser une partie de la demande. Elle répond par écrit au directeur : elle enquêtera sur l'origine de la fuite, toutes hypothèses ouvertes, et ne cherchera pas de motif de licenciement. Ce message d'une dizaine de lignes la protège, et protège l'entreprise. Si l'enquête avait démarré avec la consigne initiale, tout ce qu'elle aurait trouvé ensuite aurait paru fabriqué.

### 39.4 Ceux que l'on oublie d'associer

Le **délégué à la protection des données** aide à choisir la base juridique et relit l'information donnée aux personnes. Les **représentants du personnel** ont des droits propres lorsqu'ils ont déclenché une alerte, et leur participation doit alors être réelle : le Défenseur des droits rappelle que l'on ne peut pas se prévaloir de leur présence s'ils n'ont pas pu intervenir dans les choix. Le **médecin du travail** protège des personnes et reste tenu au secret ; on ne lui demande pas de renseignements médicaux. Le **service de communication** prépare une phrase simple en cas de fuite, sans recevoir le dossier.

On décide pour chacun ce qu'il doit savoir, et à quel moment. « Une affaire est en cours et nous aurons peut-être besoin de vous » suffit souvent.

[^ddd-2]: Défenseur des droits, [*Décision-cadre n° 2025-019*](https://www.defenseurdesdroits.fr/sites/default/files/2025-02/DDD_decision-cadre_enquete-interne_2025-019_0.pdf), 5 février 2025, « Discrimination et harcèlement sexuel dans l'emploi privé et public : recueil du signalement et enquête interne ».


## Chapitre 40 — Comment une enquête déraille

Les erreurs d'enquête se ressemblent. Elles tiennent rarement à un manque d'outils. Elles viennent de l'esprit humain, qui préfère une histoire cohérente à une histoire vraie.

### 40.1 La vision en tunnel

Dès qu'un suspect apparaît, tout ce que l'on découvre semble l'accuser. Il est calme ? Il cache quelque chose. Il est nerveux ? Il a peur. Il coopère ? Il manipule. Quand **tous** les comportements possibles confirment une idée, c'est que l'idée ne dépend plus des faits. Le remède est mécanique : écrire au moins trois hypothèses dès le premier jour, et consacrer du temps à chacune.

L'histoire en offre un exemple célèbre. Alphonse Bertillon avait créé à Paris une méthode d'identification fondée sur les mesures du corps, et passait pour l'un des plus grands spécialistes de son temps. En 1894, on lui soumit le document qui accusait le capitaine Dreyfus. L'écriture ne correspondait pas parfaitement. Au lieu d'y voir un doute, il soutint que Dreyfus avait **imité sa propre écriture** pour tromper les experts. Les ressemblances accusaient, et les différences accusaient aussi. Dreyfus était innocent. La compétence ne protège pas du tunnel ; elle fournit parfois de meilleurs arguments pour y rester.

![Fiche anthropométrique d'Alphonse Bertillon, avec son portrait de face et de profil](../../../assets/manuel-d-enquete-de-securite-bertillon.webp)

*La fiche qu'Alphonse Bertillon établit pour lui-même, avec ses propres mesures. Image : Jebulon, [CC0](https://commons.wikimedia.org/wiki/File:Bertillon,_Alphonse,_fiche_anthropom%C3%A9trique_recto-verso.jpg).*

### 40.2 La précipitation

La direction veut une réponse vendredi. On interroge alors le suspect tout de suite, sans rien savoir. Il nie, demande ce qu'on lui reproche, repart en sachant ce que l'on cherche et le raconte. On a perdu l'effet de l'entretien et peut-être les traces. La règle tient en quelques mots : **préserver vite, chercher calmement, entendre tard.**

### 40.3 L'accumulation

À l'inverse, certaines enquêtes ne finissent jamais. On copie des disques entiers, on relit dix ans de messages, on ouvre des pistes sans rapport. Outre son coût, cette pêche au filet est illégale dans la plupart des cas, puisque la nécessité disparaît. Une question précise est le seul moyen de savoir quand s'arrêter.

### 40.4 Le silence sur les limites

Le rapport dit « il est établi que » là où l'on devrait lire « nous pensons que ». L'affirmation tombe à la première contradiction, et entraîne tout le reste. Avouer une incertitude renforce ce qui l'entoure.

### 40.5 Exercice de synthèse

**Mission.** Un directeur vous écrit : « Le stagiaire a volé un ordinateur, trouvez les preuves. » Pièces : l'inventaire signale un appareil manquant ; le stagiaire a quitté l'entreprise vendredi ; le même inventaire comptait déjà un appareil de moins il y a six mois ; le gardien a vu sortir « quelqu'un avec un sac ». Réécrivez la mission, classez les éléments et indiquez l'erreur en train de se produire.

**Corrigé.** Mission : « Établir quand et comment l'appareil a cessé d'être localisé. » L'inventaire d'il y a six mois est l'élément le plus important : si le même appareil manquait déjà, le départ du stagiaire n'explique rien. Un sac n'indique pas son contenu. Le directeur a commencé par un coupable et cherche ensuite un fait. On vérifie d'abord les prêts, les réparations et le stock. Dans la version réelle de cette histoire, l'ordinateur se trouve presque toujours chez le réparateur.
