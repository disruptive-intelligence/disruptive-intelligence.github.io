---
title: Chapitre 29 — Cryptographie et confiance émergentes
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie X — Vérifier (couche H)
  - index.md
---

Le chapitre précédent cherchait un point d'appui dans la matière. Celui-ci s'appuie sur les mathématiques. Il présente les mécanismes qui permettent de prouver, de cacher ou de signer, et ce qui se passe quand l'hypothèse sur laquelle ils reposent vacille.

Les deux premières fiches vont ensemble : il faut changer de méthode de chiffrement, et il faut apprendre à en changer sans douleur. Les deux suivantes décrivent des techniques qui paraissent impossibles à première vue, calculer sur une donnée que l'on ne voit pas et prouver sans montrer. Les deux dernières appliquent la signature à des objets très concrets, une photo et une machine.

---

## ◆◆◆ Cryptographie post-quantique

*Couche : Vérifier · Nature : capacité*

> **En clair.** Ce sont de nouvelles méthodes de chiffrement et de signature. Elles fonctionnent sur les ordinateurs d'aujourd'hui et sont conçues pour résister aussi aux ordinateurs quantiques de demain. Malgré leur nom, elles n'ont rien de quantique elles-mêmes.

### Pourquoi changer ce qui marche ?

Le chiffrement à clé publique repose sur un calcul facile dans un sens et presque impossible dans l'autre. Avec RSA, il s'agit de retrouver deux grands nombres premiers à partir de leur produit. Un ordinateur classique n'a pas de méthode efficace. En 1994, le mathématicien Peter Shor a montré qu'un ordinateur quantique en aurait une. Une telle machine, assez grande et assez fiable, casserait RSA et les courbes elliptiques en quelques heures ou quelques jours.

Cette machine n'existe pas. Le chapitre 10 explique ce qui lui manque. On pourrait donc attendre. Le problème est qu'**une donnée volée aujourd'hui peut être déchiffrée plus tard**. Un service de renseignement peut enregistrer des communications chiffrées, les stocker et patienter. Cette stratégie porte un nom : *récolter maintenant, déchiffrer plus tard*. La date qui compte n'est donc pas celle de l'arrivée de la machine, mais celle où vos informations cesseront d'avoir de la valeur.

**Le calcul à trois durées.** Le raisonnement tient dans une comparaison. Notez combien de temps la donnée doit rester secrète, puis combien de temps prendra votre migration. Additionnez les deux. Si le total dépasse le délai avant l'arrivée d'une machine capable de casser le chiffrement, vous êtes déjà en retard. Un dossier médical à protéger vingt ans et une migration de sept ans donnent vingt-sept ans. Personne ne peut garantir que la menace attendra jusqu'en 2053.

### Ce qui est menacé, et ce qui ne l'est pas

Toute la cryptographie n'est pas logée à la même enseigne.

- **Les méthodes à clé publique** (RSA, Diffie-Hellman, courbes elliptiques) seraient cassées. Elles servent à se mettre d'accord sur une clé au début d'une connexion et à signer.
- **Les méthodes à clé partagée**, comme AES, seraient seulement affaiblies. Doubler la longueur de la clé suffit : AES-256 est considéré comme sûr.
- **Les fonctions de hachage** comme SHA-256 résistent aussi, avec une marge réduite.

Le chantier porte donc sur la première famille. Elle est présente à peu près partout.

### Sur quoi reposent les nouvelles méthodes

Il a fallu trouver d'autres problèmes difficiles, pour lesquels on ne connaît aucune méthode rapide, même quantique.

**Les réseaux euclidiens** sont la famille principale. Imaginez un quadrillage de points, non pas sur une feuille, mais dans un espace à plusieurs centaines de dimensions. On vous donne une position au hasard et l'on demande le point du quadrillage le plus proche. Sur une feuille, c'est immédiat. En centaines de dimensions, personne ne sait le faire efficacement. **ML-KEM**, pour se mettre d'accord sur une clé, et **ML-DSA**, pour signer, reposent sur ce type de problème. Ils s'appelaient auparavant Kyber et Dilithium.

**Les fonctions de hachage** servent de base à une autre famille de signatures, dont **SLH-DSA**. Ses signatures sont plus lourdes, mais son hypothèse de départ est la plus ancienne et la plus rassurante. Elle sert de roue de secours si les réseaux euclidiens révélaient une faiblesse.

**Les codes correcteurs d'erreurs**, utilisés depuis longtemps dans les télécommunications, fournissent une troisième voie, avec notamment **HQC**, retenu en 2025 comme solution de remplacement pour l'échange de clés.

L'organisme américain de normalisation, le NIST, a publié les trois premières normes en août 2024, après huit ans de concours public au cours duquel des équipes du monde entier ont tenté de casser les propositions concurrentes. Plusieurs candidats sérieux ont été éliminés ainsi, l'un d'eux en une heure sur un ordinateur ordinaire.

### Deux chantiers différents

Pour l'échange de clés, l'urgence est réelle : une conversation enregistrée aujourd'hui pourra être lue plus tard. Pour la signature, le risque est différent. Personne ne peut remonter le temps pour falsifier la connexion d'hier. En revanche, il faut avoir remplacé les signatures avant que la machine existe, y compris dans des équipements que l'on ne sait plus mettre à jour.

### À quoi cela sert

Elle concerne les télécommunications, la finance, la santé, la défense, les fournisseurs de cloud, les navigateurs et les systèmes d'exploitation. Les équipements industriels à longue durée de vie sont les plus exposés, parce qu'ils seront encore en service quand les anciennes méthodes ne le seront plus.

On protège dès maintenant un échange contre un déchiffrement futur. On continue à signer des logiciels, des certificats et des contrats avec des méthodes censées résister aux deux types de calculateurs. On peut aussi combiner l'ancienne et la nouvelle méthode, de sorte qu'il faudrait casser les deux. Cette combinaison s'appelle une approche **hybride**. C'est celle que recommandent les agences française et allemande.

### Ce qui bloque encore

**La migration, bien plus que l'algorithme.** **La migration.** Il faut remplacer des mécanismes présents dans des équipements, des protocoles, des certificats, des cartes, des dispositifs embarqués — dont certains ont une durée de vie de plusieurs décennies et **ne seront jamais mis à jour**. C'est un problème de base installée au sens du volume 1, et de renouvellement de parc.

S'y ajoutent la **taille des clés et des signatures**, supérieure, ce qui pose des difficultés dans les protocoles contraints et sur les équipements à faible mémoire ; la **performance** sur les dispositifs embarqués ; et le **risque de transition**, les nouveaux algorithmes étant moins éprouvés par le temps — d'où des approches hybrides combinant ancien et nouveau.

**Le poids des nouveaux objets.** Une clé publique courante pour l'échange pèse 32 octets. Son équivalent post-quantique le plus répandu en pèse 1 184. Une signature passe de 64 octets à environ 3 300. Pour une page web, la différence se remarque à peine. Pour une carte à puce, un capteur sur batterie ou une liaison radio très lente, elle peut obliger à revoir tout l'échange.

### Conséquences et dépendances

**Ce que cela implique.** La compétence à acquérir n'est pas cryptographique mais **inventoriale** : savoir où la cryptographie est utilisée dans son système d'information, avec quelle durée de vie des données, et quels équipements ne pourront pas être mis à jour. **Cette cartographie est le vrai travail, et elle prend des années.**

**Sûreté et sécurité.** Un algorithme solide peut être mal programmé. Les premières fuites viennent souvent du temps de calcul, de la consommation électrique ou d'un générateur de hasard défaillant. Il faut donc des bibliothèques éprouvées et ne jamais écrire soi-même ces fonctions.

**De quoi ça dépend.** Elle dépend des normes, des bibliothèques qui les mettent en œuvre, des autorités de certification, des puces de sécurité et de la capacité de chaque fournisseur à mettre à jour ce qu'il a déjà vendu.

### À ne pas confondre avec

La **cryptographie quantique** (ch. 10), qui utilise des propriétés physiques et exige du matériel dédié. Ce sont deux réponses de natures opposées au même risque — l'une logicielle et déployable, l'autre physique et contrainte par la distance.

### Où en est-on à la fin de 2026

Les normes sont publiées : ML-KEM pour l'échange de clés et ML-DSA pour la signature.[^f29-fips203] [^f29-fips204] Leur adoption progresse vite là où quelques acteurs contrôlent les deux extrémités. Cloudflare indique que 73 % des connexions venant de navigateurs vers ses serveurs utilisent un échange post-quantique, contre environ la moitié au début de l'année.[^f29-cloudflare] Ce chiffre ne dit rien des réseaux internes, des automates ou des certificats, qui avancent beaucoup plus lentement.

La fin de 2026 a accéléré le calendrier pour une raison inattendue. Le 2 décembre, la NSA, la CISA et le bureau du directeur national du cyber ont indiqué que des entreprises d'IA avaient signalé des découvertes affectant certains systèmes cryptographiques en usage.[^f29-nsa] Selon le Financial Times, RSA-2048 n'est pas concerné à ce stade.[^f29-ft] L'ANSSI juge ces résultats sans conséquence pratique immédiate, tout en y voyant une raison de poursuivre la migration.[^f29-anssi]

Il faut lire ces annonces avec précision. L'une des recherches publiées décrit une attaque théorique qui exigerait elle-même une future machine quantique et vise les mathématiques des nouvelles normes.[^f29-nsa] Une autre, menée à l'université Tsinghua avec l'aide d'un modèle d'OpenAI, vise les courbes elliptiques et reste trop lente pour servir.[^f29-tsinghua] Aucune ne casse une communication réelle. Ensemble, elles rappellent que la solidité d'un algorithme est une hypothèse que l'on réexamine.

Les échéances se précisent. L'Union européenne demande aux États de commencer leur transition avant la fin de 2026 et de protéger les infrastructures critiques au plus tard fin 2030.[^f29-ue] En France, l'ANSSI prévoit de ne plus certifier à partir de 2027 les produits dépourvus de protection post-quantique.[^f29-certif] Microsoft a avancé de 2029 à la fin de 2027 la bascule de ses services critiques.[^f29-microsoft]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour l'échange de clés sur le web, 🔬 émergent pour les signatures, les certificats et les équipements embarqués. Calendriers publics et privés resserrés fin 2026, migration des parcs internes à peine engagée.
>
> 🔄 **À revoir si** une vulnérabilité mathématique est découverte dans un algorithme normalisé, ou si une échéance réglementaire de migration est fixée dans une juridiction majeure.

**Renvois** — Couche : Vérifier · Courant : Trust Technologies (ch. 35) · Voir aussi : calcul quantique (ch. 10).

---

## ◆◆ Crypto-agilité

*Couche : Vérifier · Nature : doctrine*

> **En clair.** C'est la capacité d'une organisation à remplacer une méthode de chiffrement par une autre rapidement, sans refaire ses logiciels et sans arrêter ses services.

### Pourquoi ce mot est apparu

Les méthodes de chiffrement vieillissent. DES, une norme des années 1970, se cassait en quelques jours à la fin des années 1990. MD5 et SHA-1, deux fonctions d'empreinte, ont été abandonnées après des attaques réussies. À chaque fois, le remplacement a pris dix ans ou davantage, parce que la méthode était écrite en dur à des milliers d'endroits que personne n'avait recensés.

**La migration post-quantique n'est pas la dernière** : d'autres suivront, et un système conçu pour une seule migration devra être repris à chaque fois.

L'image d'une serrure aide à comprendre. Si toutes les portes d'un immeuble acceptent un cylindre standard, changer de serrure prend une journée. Si chaque serrure est coulée dans la porte, il faut remplacer les portes.

### Ce qu'il faut mettre en place

**Un inventaire.** On recense où la cryptographie est utilisée : sites web, réseaux privés, sauvegardes, signatures de logiciels, badges, automates. Cette liste s'appelle parfois une nomenclature cryptographique, ou CBOM (*Cryptography Bill of Materials*). Elle surprend presque toujours ceux qui la dressent.

**Une séparation.** Le programme demande « signe ce document » à un service commun, sans savoir quelle méthode est utilisée derrière. On change la méthode à un seul endroit.

**Une négociation.** Quand deux machines se connectent, elles comparent les méthodes qu'elles connaissent et choisissent la meilleure en commun. Le protocole TLS, celui du `https`, fonctionne déjà ainsi.

**Un retrait organisé.** On doit pouvoir interdire une méthode à une date donnée et savoir ce qui cessera de marcher ce jour-là.

### À quoi cela sert

Le terme apparaît dans les cahiers des charges, les politiques de sécurité et les guides de migration post-quantique, souvent accompagné d'une demande d'inventaire cryptographique.

On remplace un algorithme affaibli en quelques semaines au lieu de quelques années. On peut faire coexister deux méthodes pendant une transition, et l'on sait répondre à la question « où utilisons-nous ceci ? » le jour où une faille est annoncée.

**Le précédent des certificats.** Un certificat de site web pouvait durer plus d'un an. Beaucoup d'organisations le renouvelaient à la main, une fois par an, souvent en catastrophe. La durée maximale est désormais réduite par étapes : 200 jours depuis mars 2026, 100 jours en mars 2027, 47 jours en mars 2029.[^f29-47j] Une organisation qui gère mille certificats passera ainsi d'environ trois renouvellements par jour à plus de vingt. À ce rythme, personne ne le fait à la main. L'automatisation imposée par cette règle est exactement ce dont la migration cryptographique a besoin.

### Ce qui bloque encore

**On paie maintenant pour un problème futur.** Un projet d'agilité ne produit aucune fonction visible. Dans un arbitrage budgétaire, il passe après celui qui rapporte cette année.

**Certaines méthodes sont figées dans des normes anciennes.** Des protocoles industriels ou bancaires imposent un algorithme précis et une taille de clé fixe. Il faut d'abord réviser la norme.

**Certains appareils ne se mettent pas à jour.** Un compteur, un badge ou un automate installé il y a quinze ans n'a aucun mécanisme prévu pour cela. Il faudra le remplacer.

**Commencer par une question simple.** Prenez une application importante et demandez combien de temps il faudrait pour changer sa méthode de chiffrement. Si personne ne sait répondre, l'inventaire est la première tâche. Si la réponse est « il faut attendre le fournisseur », la clause à négocier au prochain contrat est toute trouvée.

### Conséquences et dépendances

**Ce que cela implique.** L'agilité est une **propriété d'architecture, décidée à la conception**. On ne la rétrofit pas — ce qui en fait une décision à prendre maintenant pour des systèmes dont la migration surviendra dans dix ans.

**Sûreté et sécurité.** Trop de souplesse crée une faille. Si deux machines acceptent de négocier n'importe quel algorithme, un attaquant placé entre elles peut les pousser vers le plus faible. L'agilité suppose donc aussi de savoir retirer une ancienne méthode, pas seulement d'en ajouter une nouvelle.

**De quoi ça dépend.** Elle dépend d'un inventaire, de bibliothèques partagées plutôt que de fonctions copiées dans chaque programme, d'un renouvellement automatique des certificats et de contrats qui obligent les fournisseurs à suivre.

### Où en est-on à la fin de 2026

Les annonces de décembre 2026 ont donné raison à cette approche. En quelques semaines, un acteur majeur a avancé son échéance de deux ans et les autorités ont proposé des solutions d'attente, comme des clés RSA plus longues, pour les systèmes que l'on ne peut pas encore migrer.[^f29-nsa] Une organisation capable de changer d'algorithme par configuration absorbe ce type de nouvelle. Une organisation qui doit réécrire ses programmes la subit.

> ⏱ **État au 30/12/2026** — 🔬 émergent comme exigence explicite dans les référentiels et les cahiers des charges ; la réduction de la durée des certificats web en impose déjà une partie dans les faits.
>
> 🔄 **À revoir si** l'agilité devient une exigence normalisée pour les équipements à longue durée de vie.

**Renvois** — Couche : vérifier.

---

## ◆◆ Chiffrement homomorphe et calcul multipartite

*Couche : Vérifier, Calculer · Nature : capacité*

> **En clair.** Ce sont deux façons d'obtenir le résultat d'un calcul sans que personne voie les données de départ. Dans la première, une seule machine calcule sur des données chiffrées. Dans la seconde, plusieurs participants se partagent le calcul et aucun n'en sait assez pour reconstituer les secrets des autres.

### Le chiffrement homomorphe : calculer sans ouvrir

Normalement, une donnée chiffrée est inerte. On peut la stocker et la transporter. Pour l'additionner, il faut d'abord la déchiffrer. Le chiffrement homomorphe est construit de telle sorte que certaines opérations sur les messages chiffrés correspondent à des opérations sur les messages d'origine.

Un exemple simplifié montre l'idée. Supposons que chiffrer consiste à multiplier par un nombre secret, ici 7. Vous voulez additionner 3 et 5. Vous envoyez 21 et 35. Le serveur additionne et renvoie 56, sans rien savoir. Vous divisez par 7 et trouvez 8. Le serveur a fait l'addition sans connaître ni les nombres ni le résultat. Un vrai système est évidemment bien plus élaboré, car celui-ci se casserait en un instant.

Le chiffrement homomorphe ressemble plutôt à une boîte fermée munie de gants. Vous y enfermez la matière première et gardez la clé. L'artisan travaille à travers les gants sans jamais ouvrir. Il vous rend la boîte, vous l'ouvrez et trouvez l'objet fini. Le travail est possible, mais lent et maladroit.

Pour être sûr, le chiffrement ajoute un peu de bruit aléatoire à chaque message. Chaque opération fait grossir ce bruit. Au-delà d'un certain point, le résultat devient illisible, même pour le propriétaire de la clé. On parle de chiffrement **partiellement homomorphe** quand le nombre ou le type d'opérations est limité. Il devient **complètement homomorphe** (FHE, *Fully Homomorphic Encryption*) quand on sait nettoyer le bruit en cours de route et poursuivre sans limite. Craig Gentry a montré en 2009 que c'était possible. Ce nettoyage est l'étape la plus coûteuse.

### Le calcul multipartite : se répartir le secret

Trois collègues veulent connaître leur salaire moyen sans dire le leur. Chacun découpe son montant en trois morceaux tirés au hasard, dont la somme redonne le vrai chiffre. Il en garde un et en donne un à chacun des deux autres. Chacun additionne ce qu'il a reçu et annonce son total. La somme des trois totaux est exactement la somme des salaires. On divise par trois, et personne n'a vu autre chose que des nombres sans signification. C'est le principe du calcul multipartite.

La condition de sécurité est claire : les participants ne doivent pas tous s'entendre pour tricher. Si deux des trois collègues mettent leurs papiers en commun, ils retrouvent le salaire du troisième par simple soustraction. Ce n'est pas un défaut de la méthode, puisque le total le permet de toute façon. Mais cela rappelle que le résultat lui-même peut révéler quelque chose.

L'application la plus répandue concerne les clés. Au lieu de garder une clé de grande valeur à un seul endroit, on la découpe entre trois serveurs. Il faut deux d'entre eux pour signer, et la clé complète n'existe jamais nulle part. Un voleur doit donc réussir deux intrusions.

### Deux voisines utiles à connaître

**L'apprentissage fédéré** entraîne un modèle d'IA sur des données qui restent chez chacun : seuls les réglages du modèle voyagent. **La confidentialité différentielle** ajoute un bruit calculé aux statistiques publiées, pour que personne ne puisse y retrouver un individu. Elles répondent à des besoins proches et se combinent souvent avec les deux premières.

### À quoi cela sert

On rencontre ces techniques dans la recherche médicale, la lutte contre la fraude entre banques, les statistiques publiques, la publicité mesurée sans suivi individuel et la conservation de clés de cryptomonnaies partagées entre plusieurs dépositaires.

On confie un traitement sans confier les données. On croise des jeux de données entre organisations qui n'ont pas le droit de les partager. On établit une statistique sur une population sans exposer les individus.

### Ce qui bloque encore

**La lenteur.** Selon l'opération, le chiffrement homomorphe demande de mille à un million de fois plus de travail qu'un calcul en clair. Un traitement d'une seconde devenu mille fois plus lent prend près de dix-sept minutes. C'est acceptable pour une statistique mensuelle, impossible pour une page web. Il faut donc choisir des calculs petits, rares et très sensibles.

**Le volume.** Un nombre de quelques octets devient un message chiffré de plusieurs kilo-octets. Pour le calcul multipartite, c'est le réseau qui souffre : les participants échangent beaucoup de messages.

**L'expertise.** Choisir les paramètres et reformuler un problème pour qu'il se prête à ces méthodes demande des spécialistes rares.

**Une concurrente plus simple.** Les enclaves du chapitre 28 offrent une protection moins absolue, mais avec un ralentissement de quelques pour cent.

### Conséquences et dépendances

**Ce que cela implique.** Ces techniques ont une garantie **plus forte** que les enclaves, puisqu'elles ne supposent aucune confiance dans un fabricant. Elles ont un coût bien supérieur. **L'arbitrage se joue sur le degré de confiance que l'on accepte de déplacer**, et non sur la performance seule.

**De quoi ça dépend.** Elles dépendent de paramètres choisis par des spécialistes, de bibliothèques auditées, d'un problème qui se prête au calcul et, pour le calcul à plusieurs, d'un réseau rapide entre participants qui ne s'entendent pas pour tricher.

### Où en est-on à la fin de 2026

Le matériel spécialisé commence à changer l'ordre de grandeur. En mars 2026, Intel a présenté Heracles, une puce de recherche consacrée à ces calculs. Sur sept opérations de base, elle va de 1 074 à 5 547 fois plus vite qu'un processeur de serveur.[^f29-heracles] Ce résultat compare des opérations isolées et provient du fabricant. Aucun calendrier commercial n'est annoncé.

La concurrence des enclaves reste forte, mais les attaques physiques décrites au chapitre 28 donnent un argument aux méthodes mathématiques : elles restent valables même si l'exploitant peut ouvrir le serveur.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des déploiements sur des cas où la sensibilité justifie le coût. Premières puces d'accélération démontrées en 2026, pas encore commercialisées.
>
> 🔄 **À revoir si** le surcoût de calcul descend sous un ordre de grandeur pour des opérations courantes.

**Renvois** — Couche : Vérifier, calculer.

---

## ◆◆◆ Preuves à divulgation nulle

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est une méthode qui permet de convaincre quelqu'un qu'une affirmation est vraie sans lui donner la moindre information supplémentaire. On prouve que l'on connaît un secret sans le dire.

### L'idée, avec une histoire

Une grotte circulaire possède deux couloirs, séparés au fond par une porte à code. Vous affirmez connaître le code. Je reste dehors pendant que vous entrez par le couloir de votre choix. Puis je crie « gauche » ou « droite » pour vous dire par où ressortir. Si vous connaissez le code, vous réussissez toujours. Sinon, vous avez une chance sur deux. Après vingt essais réussis, la probabilité que vous ayez eu de la chance est d'environ une sur un million. Je suis convaincu, et je n'ai rien appris du code.

Trois qualités sont nécessaires. Si l'affirmation est vraie, l'honnête homme réussit toujours. Si elle est fausse, le tricheur échoue presque toujours. Et celui qui vérifie n'apprend rien d'autre que « c'est vrai ».

### Du jeu à l'outil

La grotte demande vingt allers-retours. C'est peu pratique sur un réseau. Une astuce permet de remplacer celui qui crie « gauche » ou « droite » par une fonction de hachage, dont personne ne peut prévoir ni choisir la réponse. La preuve devient alors un simple fichier, que l'on envoie une fois et que tout le monde peut contrôler.

Pour l'appliquer à une affirmation réelle, il faut d'abord la traduire en équations. « Ce programme, exécuté sur ces données, donne ce résultat » devient une longue liste de contraintes arithmétiques. Le **prouveur** démontre qu'il connaît des valeurs qui les respectent toutes. Le **vérifieur** contrôle quelques points choisis au hasard. S'il y a une seule tricherie dans la liste, la construction mathématique la répercute presque partout, et elle est détectée avec une probabilité écrasante.

Une administration délivre à votre téléphone une attestation signée contenant votre date de naissance. Un site demande si vous avez plus de dix-huit ans. Le téléphone calcule une preuve qui signifie : « je possède une attestation valable, signée par cette administration, et la date qu'elle contient remonte à plus de dix-huit ans. » Le site vérifie et n'obtient ni la date, ni le nom, ni la signature d'origine, qui aurait permis de vous reconnaître ailleurs.

### Cacher et résumer : deux propriétés à distinguer

**La divulgation nulle** signifie que la preuve ne révèle rien du secret. **La succinctité** signifie qu'elle est courte et rapide à contrôler, même si le calcul prouvé a duré des heures.

La seconde est souvent la plus utile, et l'on peut la vouloir sans avoir le moindre secret. Vous confiez un énorme calcul à un inconnu. Il vous rend le résultat et une preuve de quelques kilo-octets. Vous vérifiez en une fraction de seconde. Vous n'avez pas eu à lui faire confiance ni à refaire le travail.

Deux familles reviennent dans les documents. Les **SNARK** donnent des preuves minuscules, de quelques centaines d'octets, mais beaucoup reposent sur les courbes elliptiques et certaines exigent une phase de préparation dont les secrets doivent être détruits. Les **STARK** donnent des preuves plus lourdes, sans cette préparation, et s'appuient sur des fonctions de hachage qui résistent mieux à un ordinateur quantique. Une **zkVM** est une machine virtuelle qui produit automatiquement une preuve pour un programme ordinaire, sans que le développeur ait à écrire les équations.

### À quoi cela sert

Le terme circule dans les systèmes d'identité, la conformité réglementaire, les registres distribués, la vérification de calculs délégués et l'authentification respectueuse de la vie privée.

On délègue un calcul à un tiers auquel on ne fait pas confiance, puis on vérifie son résultat à faible coût. On prouve qu'une règle est respectée sans divulguer les données. On établit une propriété d'un ensemble de données sans le publier.

Les registres distribués, comme Ethereum, en sont le premier utilisateur. Des milliers de transactions sont exécutées à l'écart, puis résumées par une seule preuve inscrite dans le registre principal. Tout le monde peut vérifier le lot sans rejouer les transactions.

### Ce qui bloque encore

**Prouver coûte cher.** Produire la preuve demande des milliers à des millions de fois plus de travail que le calcul lui-même. C'est le marché passé : la vérification devient presque gratuite, la fabrication devient très lourde.

**La traduction est délicate.** Une preuve parfaite d'un énoncé mal écrit ne vaut rien. La plupart des erreurs viennent d'une contrainte oubliée dans la traduction : la preuve est valide, mais elle ne prouve pas ce que l'on croyait.

**La preuve ne valide pas les données de départ.** Démontrer que l'on a bien calculé la moyenne d'une liste de températures ne dit pas si le thermomètre était à l'ombre.

**Une solution plus simple suffit parfois.** On peut aussi préparer une attestation dont chaque case se dévoile séparément. Le téléphone montre alors la seule case « majeur : oui ». Cette divulgation sélective est moins coûteuse. Elle laisse toutefois circuler un même objet signé, qui peut servir à relier deux visites si l'on n'y prend pas garde.

### Conséquences et dépendances

**Ce que cela implique.** L'usage le plus structurant n'est pas la confidentialité mais **la vérifiabilité du calcul délégué**. Dans un monde où l'on confie des traitements à des tiers, pouvoir vérifier un résultat sans le recalculer change l'économie de la confiance.

**De quoi ça dépend.** Elles dépendent d'une traduction correcte du problème en équations, d'une bibliothèque auditée, d'une source digne de confiance pour les données de départ et de la capacité de calcul du prouveur.

### À ne pas confondre avec

Le **chiffrement**, qui rend illisible ; ici, on ne cache pas une donnée, on prouve une propriété. Et avec les **registres distribués**, où ces techniques sont employées mais dont elles sont indépendantes.

### Où en est-on à la fin de 2026

L'identité numérique est le terrain le plus concret. L'Union européenne demande à chaque État de proposer au moins un portefeuille d'identité avant la fin de 2026. En septembre, 24 pays sur 27 n'étaient pas en mesure de tenir l'échéance. Le projet promet que l'utilisateur ne montrera que l'information nécessaire et que ses usages ne pourront pas être reliés entre eux.[^f29-eudi] La façon d'y parvenir, divulgation sélective ou preuve à divulgation nulle, relève du choix technique.

La vérification de calcul progresse aussi. En novembre, Anthropic a présenté FlashProve, un prototype qui accompagne une réponse d'IA d'une preuve qu'elle provient bien du modèle annoncé, sans en révéler les poids. L'entreprise reconnaît qu'il ne fonctionne qu'avec certains modèles et que sa vitesse reste insuffisante.[^f29-flashprove] C'est néanmoins une réponse à une question très ordinaire : le service que je paie utilise-t-il bien le modèle qu'il prétend utiliser ?

> ⏱ **État au 30/12/2026** — 🔬 émergent en diffusion. Usage établi dans les registres distribués, extension à l'identité et premiers prototypes sur l'inférence de grands modèles ; le coût de génération reste le frein.
>
> 🔄 **À revoir si** la génération de preuve devient assez peu coûteuse pour être appliquée à des calculs de grande taille en production.

**Renvois** — Couche : Vérifier · Courant : Trust Technologies (ch. 35).

---

## ◆◆◆ Provenance et authenticité des contenus

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est l'étiquette de traçabilité d'une image, d'une vidéo, d'un son ou d'un texte : qui l'a créé, avec quel outil, et ce qui a été modifié depuis. Cette étiquette est signée, donc difficile à falsifier.

### Le problème à résoudre

Pendant un siècle et demi, une photographie a servi de quasi-preuve. La falsifier demandait du talent et du temps. Les générateurs d'images et de voix ont supprimé cet obstacle. Quelques secondes suffisent pour produire une scène qui n'a jamais eu lieu. Il y a aussi un effet inverse, plus sournois : quelqu'un que l'on a vraiment filmé peut désormais prétendre que la vidéo est fausse.

Deux stratégies s'offrent alors. On peut chercher les faux, ou marquer ce dont on connaît l'origine. La première est une course sans fin, car chaque détecteur sert à entraîner un meilleur générateur. Cette fiche traite de la seconde.

### Première méthode : l'historique signé

**C2PA** est la norme principale. Elle a été écrite par un consortium où se trouvent Adobe, Microsoft, la BBC et des fabricants d'appareils photo. Le public la voit sous le nom de *Content Credentials*.

Le fichier transporte un bloc d'informations appelé **manifeste**. On y trouve l'appareil ou le logiciel utilisé, la date, les modifications et l'empreinte de l'image. Le tout est signé avec une clé dont le certificat identifie le fabricant ou l'éditeur. Si quelqu'un change un pixel sans le déclarer, l'empreinte ne correspond plus.

Un appareil prend une image et la signe. Le photographe la recadre dans un logiciel compatible, qui ajoute « recadrée » et signe à son tour. Le journal corrige la lumière et publie. Le lecteur peut remonter les trois étapes. Un internaute fait ensuite une capture d'écran et la partage. L'image est la même à l'œil, mais son historique a disparu. L'absence de preuve ne signifie donc pas qu'elle est fausse : elle signifie que l'on est revenu au point de départ.

### Deuxième méthode : le filigrane invisible

Le **filigrane** modifie très légèrement le contenu lui-même. Dans une image, on décale imperceptiblement certaines nuances selon un motif connu du seul détecteur. Dans un texte, on favorise discrètement certains mots plutôt que d'autres, tout aussi corrects, de sorte que leur répartition trahit la machine. SynthID, de Google, fonctionne ainsi.

L'avantage est qu'il voyage avec le contenu : une capture d'écran le conserve souvent. L'inconvénient est qu'une réécriture ou une transformation forte l'efface, et que seuls les générateurs volontaires le posent.

**Trois outils, trois réponses.** La signature répond à « qui l'a produit et qu'est-ce qui a changé ? ». Le filigrane répond à « ce contenu sort-il de tel générateur ? ». Le détecteur statistique répond à « ce contenu ressemble-t-il à une production artificielle ? ». La première réponse est une preuve, la deuxième un indice solide quand il est présent, la troisième une estimation. Les mélanger conduit à accuser à tort des auteurs humains.

### À quoi cela sert

Vous verrez ces mécanismes dans des appareils photo, des téléphones, des logiciels de retouche, des générateurs d'images et des plateformes de diffusion, sous les noms de Content Credentials, C2PA ou SynthID.

On distingue un contenu dont l'origine est attestée d'un contenu sans historique. On détecte une modification ultérieure et l'on établit une chaîne de responsabilité éditoriale, du photographe au journal.

### Ce qui bloque encore

Un contenu sans historique peut être authentique ; une image simplement recadrée par un outil non compatible perd sa chaîne. **Le système permet d'affirmer une origine, pas de nier une origine** — et c'est une asymétrie fondamentale.

**Le mécanisme n'a de valeur que s'il est partout.** Il faut que l'appareil signe, que le logiciel de retouche conserve, que le réseau social n'efface pas et que le lecteur comprenne le symbole affiché. Un seul maillon indifférent rompt la chaîne. C'est un problème de coordination entre de très nombreux acteurs, bien plus qu'un problème technique.

**Une origine prouvée n'est pas une vérité prouvée.** Un appareil authentique qui photographie une scène jouée par des figurants produit un document parfaitement authentique et trompeur. La question passe de « ce contenu a-t-il été fabriqué ? » à « qui l'a produit, et a-t-il ma confiance ? ». C'est un progrès, pas une solution.

### Conséquences et dépendances

**Sûreté et sécurité.** Un historique de création peut révéler un lieu, une heure ou l'identité d'une source. Pour un journaliste ou un témoin, il faut pouvoir retirer ou masquer certaines informations sans détruire toute la chaîne.

**De quoi ça dépend.** Elle dépend des fabricants d'appareils, des éditeurs de logiciels, des plateformes qui conservent ou effacent les métadonnées, d'autorités qui délivrent les clés et d'un affichage que le public comprend.

### À ne pas confondre avec

La **détection de contenus synthétiques**, qui tente de reconnaître une origine artificielle par analyse du contenu. Approche opposée — l'une prouve l'origine, l'autre la devine — et dont la fiabilité se dégrade à mesure que les générateurs progressent.

### Où en est-on à la fin de 2026

Le marquage est devenu une obligation. Depuis le 2 décembre 2026, le règlement européen sur l'IA impose aux fournisseurs de marquer de façon lisible par une machine les images, vidéos et textes générés.[^f29-aiact] Google affirme que plus de 180 milliards d'images et de vidéos portent son filigrane SynthID, utilisé aussi par OpenAI et Nvidia, et a ouvert son détecteur au public.[^f29-synthid]

La capture suit. Les iPhone 18 Pro signent les données au niveau du capteur et permettent de comparer une image reçue à une référence conservée. Il faut toutefois activer un mode particulier, une capture d'écran n'est pas reconnue et la fonction n'était pas proposée dans l'Union européenne à son annonce.[^f29-apple]

Les limites sont déjà visibles. Le filigrane de texte d'Anthropic peut être évité sur deux modèles anciens en changeant un réglage.[^f29-texte] Un modèle libre exécuté chez soi n'est tenu par aucun fournisseur. Et la portée du sujet n'est plus théorique : le Conseil d'État a annulé l'élection municipale de Vars, dans les Hautes-Alpes, après la diffusion d'une vidéo générée par IA.[^f29-vars]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le filigrane des grands générateurs, rendu obligatoire dans l'Union européenne en décembre 2026 ; 🔬 émergent pour la signature à la capture et la conservation de l'historique par les plateformes.
>
> 🔄 **À revoir si** l'affichage d'une provenance vérifiée devient une pratique par défaut sur une plateforme de diffusion majeure.

**Renvois** — Couche : Vérifier · Convergence : voir chapitre 42 · Voir aussi : peau électronique et perception tactile (ch. 7).

---

## ◆◆◆ Identité machine

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est l'équivalent d'une pièce d'identité pour un programme, un serveur, un objet connecté ou un agent d'IA. Elle permet de savoir qui agit, de limiter ce qu'il a le droit de faire et de lui retirer ce droit.

![Carte électronique longue et noire, destinée à un serveur.](../../../../assets/frontieres-technologiques-vol-2-29-hsm.webp){ width="640" }

*Un module matériel de sécurité, ou HSM. Il conserve les clés qui signent les certificats d'une organisation. Crédit : Alexander Klink, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NCipher_nShield_F3_Hardware_Security_Module.jpg), CC BY 3.0.*

### Pourquoi une machine a besoin d'une identité

Ouvrez une application de livraison. Votre téléphone parle à un serveur, qui interroge un service de cartes, un service de paiement, une base de données et un service de notification. Chacun doit savoir à qui il répond. Un service de paiement qui accepterait les ordres de n'importe quel programme du réseau serait vidé en une nuit.

Chaque programme présente donc un justificatif. Dans une grande organisation, ces identités sont des dizaines de fois plus nombreuses que les employés. Elles apparaissent quand un développeur crée un service, et disparaissent rarement quand le service s'arrête.

### Les formes qu'elle prend

- **Le compte de service** est un compte d'utilisateur ordinaire, attribué à un programme. C'est la forme la plus ancienne et souvent la plus négligée, avec un mot de passe inchangé depuis des années.
- **La clé d'API** est une longue suite de caractères que le programme joint à chaque demande. Elle fonctionne comme un ticket au porteur : quiconque la recopie peut s'en servir.
- **Le certificat** associe une clé publique au nom de la machine. La machine prouve qu'elle possède la clé privée sans la montrer. Quand les deux côtés d'une connexion présentent un certificat, on parle de TLS mutuel.
- **Le jeton** est un justificatif de courte durée, valable quelques minutes ou quelques heures, délivré par un service central. OAuth 2.0 est le protocole le plus répandu pour les obtenir.
- **L'identité de charge de travail** (*workload identity*) est attribuée automatiquement à un programme selon l'endroit où il s'exécute. Il n'a plus de secret à garder dans un fichier. SPIFFE est la norme ouverte de ce domaine et SPIRE son logiciel de référence.

La tendance est claire : on passe de secrets permanents copiés dans des fichiers à des justificatifs brefs, délivrés à la demande et renouvelés sans intervention.

### Ce qui la distingue de l'identité d'une personne

**Le nombre et la vitesse.** Un service peut démarrer mille copies en une minute et les supprimer une heure plus tard. Aucune procédure manuelle ne suit ce rythme.

**L'absence de second facteur.** On ne peut pas demander à un programme de valider une notification sur son téléphone. Il faut donc s'appuyer sur autre chose : l'endroit où il tourne, l'attestation de la machine, la durée très courte du justificatif.

**La question de la responsabilité.** Une machine n'a pas d'intention. Il faut toujours pouvoir remonter à la personne ou à l'équipe qui en répond.

### À quoi cela sert

On parle selon les cas de compte de service, de certificat, de clé d'API, d'identité de charge de travail ou d'identité d'agent. Tous les systèmes d'information un peu étendus en contiennent, souvent sans les avoir comptés.

On contrôle ce qu'un service peut faire, on remonte d'une action à son auteur non humain, on révoque un accès sans interrompre les autres et l'on établit une confiance entre des systèmes qui appartiennent à des organisations différentes.

### Le cas nouveau : les agents d'IA

Un programme classique fait toujours la même chose, et l'on peut lui donner exactement les droits nécessaires. Un agent d'IA choisit lui-même ses actions en fonction de la demande. On ne sait pas d'avance ce dont il aura besoin.

**L'agent qui réserve un voyage.** Vous demandez à un agent d'organiser un déplacement. Il consulte votre agenda, interroge un second agent chargé des tarifs, puis paie. S'il utilise votre compte, le journal dira que c'est vous qui avez tout fait. S'il utilise un compte à lui, muni de droits larges, il pourra agir pour n'importe qui. La bonne réponse combine les deux : une identité propre à l'agent et une délégation qui précise au nom de qui il agit, pour quoi faire, jusqu'à quel montant et jusqu'à quand.

**La délégation en chaîne.** La difficulté augmente à chaque maillon. Le second agent doit recevoir moins de droits que le premier, jamais davantage. Et si vous annulez la mission, l'annulation doit atteindre tous les agents qui en ont reçu une part. Les protocoles actuels traitent bien une délégation simple. Ils traitent encore mal une chaîne.

### Ce qui bloque encore

**Les secrets oubliés.** Des clés se retrouvent dans du code publié sur Internet, dans des messageries internes, dans des sauvegardes. Des robots parcourent en permanence les dépôts publics et exploitent une clé exposée en quelques minutes.

**Les droits trop larges.** Quand un service ne fonctionne pas, le réflexe est d'élargir ses droits jusqu'à ce qu'il marche. Personne ne revient ensuite les réduire.

**Les identités orphelines.** L'employé qui avait créé le compte est parti, le projet est terminé, et le compte existe toujours. Le supprimer fait peur, parce que nul ne sait ce qui cesserait de fonctionner.

**Le renouvellement.** Un secret qui dure est dangereux. Un secret bref exige une infrastructure automatique qui, si elle tombe en panne, arrête tout le système.

### Conséquences et dépendances

**Ce que cela implique.** L'identité machine était un sujet d'exploitation ; elle devient un sujet d'architecture. **Un système où des agents agissent doit répondre, avant tout déploiement, à la question : qui a fait cela, avec quels droits, et qui en répond ?**

**Sûreté et sécurité.** Le vol d'une identité machine est discret. Aucun employé ne reçoit d'alerte et l'activité ressemble à celle du service légitime. Des droits réduits au strict nécessaire et des secrets qui expirent vite limitent ce que l'attaquant peut en faire.

**De quoi ça dépend.** Elle dépend d'un inventaire, d'un responsable humain désigné pour chaque identité, d'un service qui délivre des secrets de courte durée et de journaux conservés assez longtemps.

### À ne pas confondre avec

L'**identité numérique** des personnes, dont les enjeux — vie privée, souveraineté, inclusion — sont d'une autre nature.

### Où en est-on à la fin de 2026

Les organismes de normalisation ont commencé par réutiliser l'existant. En septembre 2026, un groupe de l'IETF a adopté comme document de travail un texte qui applique aux agents les mécanismes déjà employés pour les services et pour la délégation d'accès, notamment OAuth 2.0.[^f29-wimse] C'est un projet, pas une norme.

Les incidents, eux, n'attendent pas. En octobre, la société Zenity a montré qu'un message envoyé à un agent public sur la plateforme AgentCore d'AWS permettait de prendre la main sur tous les agents du même compte et de la même région. AWS conteste qu'il s'agisse d'une faille et parle d'un comportement documenté ; le réglage par défaut a été resserré.[^f29-agentcore] Le désaccord est instructif : des droits trop larges accordés par défaut peuvent être conformes à la documentation et néanmoins dangereux.

> ⏱ **État au 30/12/2026** — 🔬 émergent en structuration rapide. Pratiques établies pour les services ; travaux de normalisation ouverts pour les agents, sans norme achevée à la fin de 2026.
>
> 🔄 **À revoir si** un standard d'identité et de délégation propre aux agents logiciels est adopté largement.

**Renvois** — Couche : Vérifier · Courants : Trust Technologies (ch. 35), Agentic AI (ch. 32) · Voir aussi : agents IA (ch. 12).

[^f29-fips203]: NIST, [FIPS 203, norme ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), août 2024.
[^f29-fips204]: NIST, [FIPS 204, norme ML-DSA](https://csrc.nist.gov/pubs/fips/204/final), août 2024.
[^f29-cloudflare]: PYMNTS, [73 % des connexions vers Cloudflare protégées](https://www.pymnts.com/cybersecurity/2026/cloudflare-reports-73-percent-of-connections-are-post-quantum-encrypted/), décembre 2026.
[^f29-nsa]: The Record, [les agences américaines pressent la transition](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance), décembre 2026.
[^f29-ft]: The Decoder, [les recherches à l'origine de l'alerte](https://the-decoder.com/confidential-anthropic-and-openai-research-prompted-the-call-to-move-to-post-quantum-cryptography/), décembre 2026.
[^f29-anssi]: 01net, [l'avis de l'ANSSI sur l'IA et le chiffrement](https://www.01net.com/actualites/plus-important-que-jamais-face-a-lia-lanssi-appelle-la-france-a-blinder-son-chiffrement.html), décembre 2026.
[^f29-tsinghua]: The Decoder, [une attaque théorique contre les courbes elliptiques](https://the-decoder.com/gpt-6-3-astra-helps-a-tsinghua-researcher-build-a-theoretical-attack-on-widely-used-web-and-bitcoin-encryption/), décembre 2026.
[^f29-ue]: Commission européenne, [la feuille de route post-quantique](https://digital-strategy.ec.europa.eu/en/news/eu-reinforces-its-cybersecurity-post-quantum-cryptography), juin 2025.
[^f29-certif]: Solutions Numériques, [l'ANSSI fixe l'échéance de certification](https://www.solutions-numeriques.com/cryptographie-lanssi-fixe-lheure-du-quantum-safe/), juin 2026.
[^f29-microsoft]: The Decoder, [Microsoft avance sa bascule à fin 2027](https://the-decoder.com/microsoft-moves-up-its-quantum-safe-encryption-deadline-to-the-end-of-2027-citing-ai-risks/), décembre 2026.
[^f29-47j]: CA/Browser Forum, [la réduction de la durée des certificats](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/), avril 2025.
[^f29-heracles]: Tom's Hardware, [la puce Heracles d'Intel](https://www.tomshardware.com/tech-industry/cyber-security/intels-heracles-chip-computes-fully-encrypted-data-without-decrypting-it-chip-is-1-074-to-5-547-times-faster-than-a-24-core-intel-xeon-in-fhe-math-operations), mars 2026.
[^f29-eudi]: Euronews, [24 pays sur 27 manqueront l'échéance du portefeuille d'identité](https://www.euronews.com/2026/09/16/eu-digital-wallet-24-of-27-members-will-miss-the-deadline), septembre 2026.
[^f29-flashprove]: Clubic, [FlashProve, une preuve de l'identité d'un modèle](https://www.clubic.com/actualite-637522-anthropic-developpe-un-systeme-pour-prouver-l-identite-des-modeles-d-ia.html), novembre 2026.
[^f29-aiact]: Le Monde, [le marquage obligatoire des contenus générés](https://www.lemonde.fr/pixels/article/2026/12/02/les-contenus-generes-par-ia-doivent-desormais-etre-marques-d-un-filigrane-dans-l-union-europeenne_6817488_4408996.html), décembre 2026.
[^f29-synthid]: The Decoder, [180 milliards de contenus filigranés](https://the-decoder.com/google-says-180-billion-images-and-videos-now-carry-synthid-watermarks-as-detector-goes-public/), octobre 2026.
[^f29-apple]: Next, [Reference Image et SynthID chez Apple](https://next.ink/255892/apple-sattaque-aux-images-truquees-avec-reference-image-et-synthid/), septembre 2026.
[^f29-texte]: The Decoder, [une lacune du filigrane textuel d'Anthropic](https://the-decoder.com/anthropics-watermark-rollout-leaves-a-loophole-on-two-older-claude-models/), novembre 2026.
[^f29-vars]: Le Monde, [une élection annulée après la diffusion d'une vidéo truquée](https://www.lemonde.fr/pixels/article/2026/12/04/dans-les-hautes-alpes-une-election-annulee-a-cause-d-un-deepfake_6818295_4408996.html), décembre 2026.
[^f29-wimse]: IETF, [projet de système d'identité pour les agents d'IA](https://www.ietf.org/archive/id/draft-ietf-wimse-aims-00.txt), septembre 2026.
[^f29-agentcore]: The Decoder, [la prise de contrôle d'agents sur AWS](https://the-decoder.com/a-single-prompt-was-enough-to-hijack-every-ai-agent-in-an-aws-account-zenity-researchers-found/), octobre 2026.

---
