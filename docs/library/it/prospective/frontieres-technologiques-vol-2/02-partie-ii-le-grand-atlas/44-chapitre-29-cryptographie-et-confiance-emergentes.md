---
title: Chapitre 29 — Cryptographie et confiance émergentes
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Le chapitre 28 traitait de l'ancrage. Celui-ci traite des **mécanismes qui produisent des garanties** — et de ce qui se passe quand leurs hypothèses fondatrices sont remises en cause.
>
> **Six entrées**, dont quatre majeures. C'est la proportion la plus élevée de l'atlas, et elle reflète un fait : cette couche est celle où le plus grand nombre de capacités nouvelles sont apparues récemment.

---

## ◆◆◆ Cryptographie post-quantique

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Des algorithmes cryptographiques classiques, conçus pour résister à un attaquant disposant d'un calculateur quantique.

**Pourquoi cette entrée est majeure.** Parce que **c'est une migration d'infrastructure à l'échelle mondiale**, et parce que sa temporalité est contre-intuitive : l'action requise ne dépend pas de la date à laquelle la menace se matérialiserait.

**Le raisonnement, et il tient en trois propositions.**

**Un.** La sécurité de la cryptographie à clé publique déployée aujourd'hui repose sur des **hypothèses de difficulté calculatoire** — on suppose que certains problèmes mathématiques demanderaient un temps de calcul déraisonnable. Ce ne sont pas des impossibilités physiques.

**Deux.** Un calculateur quantique suffisamment grand et fiable affaiblirait certaines de ces hypothèses. La question de savoir si et quand une telle machine existera est ouverte — le chapitre 10 la traite.

**Trois, et c'est le point.** **Une donnée capturée aujourd'hui peut être déchiffrée plus tard.** Un adversaire peut collecter du trafic chiffré maintenant et attendre. **La date pertinente n'est donc pas celle où la machine existerait, mais celle où vos données cesseraient d'avoir de la valeur.**

Si une donnée doit rester confidentielle vingt ans, elle est déjà exposée à cette hypothèse — indépendamment de tout calendrier.

**Comment ça fonctionne.** Les nouveaux algorithmes reposent sur des problèmes mathématiques différents, pour lesquels aucun avantage quantique n'est connu. Plusieurs ont été normalisés à l'issue d'un processus public de sélection. **Ce sont des algorithmes classiques** : ils s'exécutent sur des machines ordinaires.

**Où vous rencontrerez le terme.** Elle concerne les télécommunications, la finance, la santé, la défense, les fournisseurs de cloud, les navigateurs et les systèmes d'exploitation. Les équipements industriels à longue durée de vie sont les plus exposés, parce qu'ils seront encore en service quand les anciennes méthodes ne le seront plus.

**Ce que ça permet.** On protège dès maintenant un échange contre un déchiffrement futur. On continue à signer des logiciels, des certificats et des contrats avec des méthodes censées résister aux deux types de calculateurs. On peut aussi combiner l'ancienne et la nouvelle méthode, de sorte qu'il faudrait casser les deux.

**Ce qui bloque — et le verrou n'est pas l'algorithme.** **La migration.** Il faut remplacer des mécanismes présents dans des équipements, des protocoles, des certificats, des cartes, des dispositifs embarqués — dont certains ont une durée de vie de plusieurs décennies et **ne seront jamais mis à jour**. C'est un problème de base installée au sens du volume 1, et de renouvellement de parc.

S'y ajoutent la **taille des clés et des signatures**, supérieure, ce qui pose des difficultés dans les protocoles contraints et sur les équipements à faible mémoire ; la **performance** sur les dispositifs embarqués ; et le **risque de transition**, les nouveaux algorithmes étant moins éprouvés par le temps — d'où des approches hybrides combinant ancien et nouveau.

**Ce que cela implique.** La compétence à acquérir n'est pas cryptographique mais **inventoriale** : savoir où la cryptographie est utilisée dans son système d'information, avec quelle durée de vie des données, et quels équipements ne pourront pas être mis à jour. **Cette cartographie est le vrai travail, et elle prend des années.**

**Sûreté et sécurité.** Un algorithme solide peut être mal programmé. Les premières fuites viennent souvent du temps de calcul, de la consommation électrique ou d'un générateur de hasard défaillant. Il faut donc des bibliothèques éprouvées et ne jamais écrire soi-même ces fonctions.

**De quoi ça dépend.** Elle dépend des normes, des bibliothèques qui les mettent en œuvre, des autorités de certification, des puces de sécurité et de la capacité de chaque fournisseur à mettre à jour ce qu'il a déjà vendu.

**Le calcul à trois durées.** Le raisonnement tient dans une comparaison. Notez combien de temps la donnée doit rester secrète, puis combien de temps prendra votre migration. Additionnez les deux. Si le total dépasse le délai avant l'arrivée d'une machine capable de casser le chiffrement, vous êtes déjà en retard. Un dossier médical à protéger vingt ans et une migration de sept ans donnent vingt-sept ans. Personne ne peut garantir que la menace attendra jusqu'en 2053.

**Échanger une clé et signer sont deux chantiers.** Pour l'échange de clés, l'urgence est réelle : une conversation enregistrée aujourd'hui pourra être lue plus tard. Pour la signature, le risque est différent. Personne ne peut remonter le temps pour falsifier la connexion d'hier. En revanche, il faut avoir remplacé les signatures avant que la machine existe, y compris dans des équipements que l'on ne sait plus mettre à jour.

**Le poids des nouveaux objets.** Une clé publique courante pour l'échange pèse 32 octets. Son équivalent post-quantique le plus répandu en pèse 1 184. Une signature passe de 64 octets à environ 3 300. Pour une page web, la différence se remarque à peine. Pour une carte à puce, un capteur sur batterie ou une liaison radio très lente, elle peut obliger à revoir tout l'échange.

**À ne pas confondre avec.** La **cryptographie quantique** (ch. 10), qui utilise des propriétés physiques et exige du matériel dédié. Ce sont deux réponses de natures opposées au même risque — l'une logicielle et déployable, l'autre physique et contrainte par la distance.

**Où en est-on à la fin de 2026.** Les normes sont publiées : ML-KEM pour l'échange de clés et ML-DSA pour la signature.[^f29-fips203] [^f29-fips204] Leur adoption progresse vite là où quelques acteurs contrôlent les deux extrémités. Cloudflare indique que 73 % des connexions venant de navigateurs vers ses serveurs utilisent un échange post-quantique, contre environ la moitié au début de l'année.[^f29-cloudflare] Ce chiffre ne dit rien des réseaux internes, des automates ou des certificats, qui avancent beaucoup plus lentement.

La fin de 2026 a accéléré le calendrier pour une raison inattendue. Le 2 décembre, la NSA, la CISA et le bureau du directeur national du cyber ont indiqué que des entreprises d'IA avaient signalé des découvertes affectant certains systèmes cryptographiques en usage.[^f29-nsa] Selon le Financial Times, RSA-2048 n'est pas concerné à ce stade.[^f29-ft] L'ANSSI juge ces résultats sans conséquence pratique immédiate, tout en y voyant une raison de poursuivre la migration.[^f29-anssi]

Il faut lire ces annonces avec précision. L'une des recherches publiées décrit une attaque théorique qui exigerait elle-même une future machine quantique et vise les mathématiques des nouvelles normes.[^f29-nsa] Une autre, menée à l'université Tsinghua avec l'aide d'un modèle d'OpenAI, vise les courbes elliptiques et reste trop lente pour servir.[^f29-tsinghua] Aucune ne casse une communication réelle. Ensemble, elles rappellent que la solidité d'un algorithme est une hypothèse que l'on réexamine.

Les échéances se précisent. L'Union européenne demande aux États de commencer leur transition avant la fin de 2026 et de protéger les infrastructures critiques au plus tard fin 2030.[^f29-ue] En France, l'ANSSI prévoit de ne plus certifier à partir de 2027 les produits dépourvus de protection post-quantique.[^f29-certif] Microsoft a avancé de 2029 à la fin de 2027 la bascule de ses services critiques.[^f29-microsoft]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour l'échange de clés sur le web, 🔬 émergent pour les signatures, les certificats et les équipements embarqués. Calendriers publics et privés resserrés fin 2026, migration des parcs internes à peine engagée.
>
> 🔄 **À revoir si** une vulnérabilité mathématique est découverte dans un algorithme normalisé, ou si une échéance réglementaire de migration est fixée dans une juridiction majeure.

**Renvois** — Couche : vérifier · Courant : Trust Technologies (ch. 35) · Voir aussi : calcul quantique (ch. 10).

---

## ◆◆ Crypto-agilité

**Niveau** — doctrine · **Couche** — vérifier

**En une phrase.** Concevoir un système de sorte qu'un algorithme cryptographique puisse y être remplacé sans reconstruire l'ensemble.

**Pourquoi cette entrée suit la précédente.** Parce que **la migration post-quantique n'est pas la dernière** : d'autres suivront, et un système conçu pour une seule migration devra être repris à chaque fois.

**Ce que cela suppose.** Il ne faut pas figer un algorithme dans le code, mais laisser les deux parties convenir de celui qu'elles emploient parmi une liste courte et approuvée. Il faut aussi disposer d'un inventaire de ce qui est utilisé et où, puis pouvoir révoquer et remplacer sans interrompre le service.

**Où vous rencontrerez le terme.** Le terme apparaît dans les cahiers des charges, les politiques de sécurité et les guides de migration post-quantique, souvent accompagné d'une demande d'inventaire cryptographique.

**Ce que ça permet.** On remplace un algorithme affaibli en quelques semaines au lieu de quelques années. On peut faire coexister deux méthodes pendant une transition, et l'on sait répondre à la question « où utilisons-nous ceci ? » le jour où une faille est annoncée.

**Ce qui bloque.** **Le coût immédiat pour un bénéfice différé** — configuration classique de sous-investissement. **Les protocoles figés** dans des normes anciennes. Et **les équipements sans mécanisme de mise à jour**, pour lesquels aucune agilité n'est possible : ils devront être remplacés.

**Ce que cela implique.** L'agilité est une **propriété d'architecture, décidée à la conception**. On ne la rétrofit pas — ce qui en fait une décision à prendre maintenant pour des systèmes dont la migration surviendra dans dix ans.

**Sûreté et sécurité.** Trop de souplesse crée une faille. Si deux machines acceptent de négocier n'importe quel algorithme, un attaquant placé entre elles peut les pousser vers le plus faible. L'agilité suppose donc aussi de savoir retirer une ancienne méthode, pas seulement d'en ajouter une nouvelle.

**De quoi ça dépend.** Elle dépend d'un inventaire, de bibliothèques partagées plutôt que de fonctions copiées dans chaque programme, d'un renouvellement automatique des certificats et de contrats qui obligent les fournisseurs à suivre.

**Le précédent des certificats.** Un certificat de site web pouvait durer plus d'un an. Beaucoup d'organisations le renouvelaient à la main, une fois par an, souvent en catastrophe. La durée maximale est désormais réduite par étapes : 200 jours depuis mars 2026, 100 jours en mars 2027, 47 jours en mars 2029.[^f29-47j] Une organisation qui gère mille certificats passera ainsi d'environ trois renouvellements par jour à plus de vingt. À ce rythme, personne ne le fait à la main. L'automatisation imposée par cette règle est exactement ce dont la migration cryptographique a besoin.

**Commencer par une question simple.** Prenez une application importante et demandez combien de temps il faudrait pour changer sa méthode de chiffrement. Si personne ne sait répondre, l'inventaire est la première tâche. Si la réponse est « il faut attendre le fournisseur », la clause à négocier au prochain contrat est toute trouvée.

**Où en est-on à la fin de 2026.** Les annonces de décembre 2026 ont donné raison à cette approche. En quelques semaines, un acteur majeur a avancé son échéance de deux ans et les autorités ont proposé des solutions d'attente, comme des clés RSA plus longues, pour les systèmes que l'on ne peut pas encore migrer.[^f29-nsa] Une organisation capable de changer d'algorithme par configuration absorbe ce type de nouvelle. Une organisation qui doit réécrire ses programmes la subit.

> ⏱ **État au 30/12/2026** — 🔬 émergent comme exigence explicite dans les référentiels et les cahiers des charges ; la réduction de la durée des certificats web en impose déjà une partie dans les faits.
>
> 🔄 **À revoir si** l'agilité devient une exigence normalisée pour les équipements à longue durée de vie.

**Renvois** — Couche : vérifier.

---

## ◆◆ Chiffrement homomorphe et calcul multipartite

**Niveau** — capacité · **Couche** — vérifier, calculer

**En une phrase.** Calculer sur des données sans les déchiffrer, ou faire calculer plusieurs parties sur leurs données respectives sans qu'aucune ne révèle les siennes.

**Où vous rencontrerez le terme.** On rencontre ces techniques dans la recherche médicale, la lutte contre la fraude entre banques, les statistiques publiques, la publicité mesurée sans suivi individuel et la conservation de clés de cryptomonnaies partagées entre plusieurs dépositaires.

**Comment ça fonctionne.** Le **chiffrement homomorphe** permet d'effectuer des opérations sur des données chiffrées, le résultat déchiffré étant celui qu'on aurait obtenu sur les données en clair. Le **calcul multipartite** répartit le calcul entre plusieurs participants de telle sorte qu'aucun ne dispose d'assez d'information pour reconstituer les entrées des autres.

**Ce que ça permet.** On confie un traitement sans confier les données. On croise des jeux de données entre organisations qui n'ont pas le droit de les partager. On établit une statistique sur une population sans exposer les individus.

**Ce qui bloque.** **Le coût en calcul**, encore très supérieur au traitement en clair — plusieurs ordres de grandeur selon les opérations, malgré des progrès continus. **La complexité de mise en œuvre**, qui exige une expertise rare. Et **la concurrence des enclaves** (ch. 28), qui offrent une garantie de nature différente — matérielle plutôt que mathématique — à un coût de performance bien inférieur.

**Ce que cela implique.** Ces techniques ont une garantie **plus forte** que les enclaves, puisqu'elles ne supposent aucune confiance dans un fabricant. Elles ont un coût bien supérieur. **L'arbitrage se joue sur le degré de confiance que l'on accepte de déplacer**, et non sur la performance seule.

**De quoi ça dépend.** Elles dépendent de paramètres choisis par des spécialistes, de bibliothèques auditées, d'un problème qui se prête au calcul et, pour le calcul à plusieurs, d'un réseau rapide entre participants qui ne s'entendent pas pour tricher.

**Le salaire moyen sans révéler les salaires.** Trois collègues veulent connaître leur salaire moyen sans dire le leur. Chacun découpe son montant en trois morceaux tirés au hasard, dont la somme redonne le vrai chiffre. Il en garde un et en donne un à chacun des deux autres. Chacun additionne ce qu'il a reçu et annonce son total. La somme des trois totaux est exactement la somme des salaires. On divise par trois, et personne n'a vu autre chose que des nombres sans signification. C'est le principe du calcul multipartite.

**La boîte à gants.** Le chiffrement homomorphe ressemble plutôt à une boîte fermée munie de gants. Vous y enfermez la matière première et gardez la clé. L'artisan travaille à travers les gants sans jamais ouvrir. Il vous rend la boîte, vous l'ouvrez et trouvez l'objet fini. Le travail est possible, mais lent et maladroit.

**Ce que coûte cette lenteur.** Un traitement d'une seconde devenu mille fois plus lent prend près de dix-sept minutes. C'est acceptable pour une statistique mensuelle, impossible pour une page web. Il faut donc choisir des calculs petits, rares et très sensibles.

**Où en est-on à la fin de 2026.** Le matériel spécialisé commence à changer l'ordre de grandeur. En mars 2026, Intel a présenté Heracles, une puce de recherche consacrée à ces calculs. Sur sept opérations de base, elle va de 1 074 à 5 547 fois plus vite qu'un processeur de serveur.[^f29-heracles] Ce résultat compare des opérations isolées et provient du fabricant. Aucun calendrier commercial n'est annoncé.

La concurrence des enclaves reste forte, mais les attaques physiques décrites au chapitre 28 donnent un argument aux méthodes mathématiques : elles restent valables même si l'exploitant peut ouvrir le serveur.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec des déploiements sur des cas où la sensibilité justifie le coût. Premières puces d'accélération démontrées en 2026, pas encore commercialisées.
>
> 🔄 **À revoir si** le surcoût de calcul descend sous un ordre de grandeur pour des opérations courantes.

**Renvois** — Couche : vérifier, calculer.

---

## ◆◆◆ Preuves à divulgation nulle

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Prouver qu'une affirmation est vraie sans révéler pourquoi elle l'est.

**Pourquoi cette entrée est majeure.** Parce que **c'est une capacité contre-intuitive dont les usages dépassent largement le domaine où le terme est né** — et parce qu'elle est très mal comprise.

**Le principe, en une image.** Prouver qu'on connaît un secret sans le dire. Prouver qu'on a plus de dix-huit ans sans révéler sa date de naissance. Prouver qu'un calcul a été effectué correctement sans refaire le calcul ni montrer les données d'entrée.

**Comment ça fonctionne, au niveau utile.** Le prouveur transforme son affirmation et son secret en un objet mathématique — la preuve — que le vérifieur peut contrôler. La vérification est **beaucoup plus rapide que le calcul d'origine**, et elle ne révèle rien d'autre que la validité de l'affirmation.

**Deux propriétés distinctes**, souvent confondues sous le même terme. La **divulgation nulle** — la preuve ne révèle rien du secret. La **succinctité** — la preuve est courte et rapide à vérifier, même si le calcul prouvé était long. **La seconde est souvent la plus utile**, et elle est indépendante de la première : on peut vouloir une preuve courte sans avoir de secret à protéger.

**Où vous rencontrerez le terme.** Le terme circule dans les systèmes d'identité, la conformité réglementaire, les registres distribués, la vérification de calculs délégués et l'authentification respectueuse de la vie privée.

**Ce que ça permet.** On délègue un calcul à un tiers auquel on ne fait pas confiance, puis on vérifie son résultat à faible coût. On prouve qu'une règle est respectée sans divulguer les données. On établit une propriété d'un ensemble de données sans le publier.

**Ce qui bloque.** **Le coût de génération**, très supérieur au calcul prouvé — c'est le compromis central : on rend la vérification très bon marché en rendant la production très chère. **La complexité de conception** : traduire un problème en une forme prouvable est un travail d'expert. Et **l'hypothèse de sécurité**, ces constructions reposant sur des hypothèses mathématiques dont certaines ne résistent pas à un attaquant quantique — ce qui relie cette entrée à la première du chapitre.

**Ce que cela implique.** L'usage le plus structurant n'est pas la confidentialité mais **la vérifiabilité du calcul délégué**. Dans un monde où l'on confie des traitements à des tiers, pouvoir vérifier un résultat sans le recalculer change l'économie de la confiance.

**Sûreté et sécurité.** Une preuve parfaite d'un énoncé mal écrit ne vaut rien. La plupart des erreurs viennent d'une contrainte oubliée dans la traduction : la preuve est valide, mais elle ne prouve pas ce que l'on croyait.

**De quoi ça dépend.** Elles dépendent d'une traduction correcte du problème en équations, d'une bibliothèque auditée, d'une source digne de confiance pour les données de départ et de la capacité de calcul du prouveur.

**La grotte à deux couloirs.** Une grotte circulaire possède deux couloirs, séparés au fond par une porte à code. Vous affirmez connaître le code. Je reste dehors pendant que vous entrez par le couloir de votre choix. Puis je crie « gauche » ou « droite » pour vous dire par où ressortir. Si vous connaissez le code, vous réussissez toujours. Sinon, vous avez une chance sur deux. Après vingt essais réussis, la probabilité que vous ayez eu de la chance est d'environ une sur un million. Je suis convaincu, et je n'ai rien appris du code.

**Prouver son âge.** Une administration délivre à votre téléphone une attestation signée contenant votre date de naissance. Un site demande si vous avez plus de dix-huit ans. Le téléphone calcule une preuve qui signifie : « je possède une attestation valable, signée par cette administration, et la date qu'elle contient remonte à plus de dix-huit ans. » Le site vérifie et n'obtient ni la date, ni le nom, ni la signature d'origine, qui aurait permis de vous reconnaître ailleurs.

**Une solution plus simple suffit parfois.** On peut aussi préparer une attestation dont chaque case se dévoile séparément. Le téléphone montre alors la seule case « majeur : oui ». Cette divulgation sélective est moins coûteuse. Elle laisse toutefois circuler un même objet signé, qui peut servir à relier deux visites si l'on n'y prend pas garde.

**À ne pas confondre avec.** Le **chiffrement**, qui rend illisible ; ici, on ne cache pas une donnée, on prouve une propriété. Et avec les **registres distribués**, où ces techniques sont employées mais dont elles sont indépendantes.

**Où en est-on à la fin de 2026.** L'identité numérique est le terrain le plus concret. L'Union européenne demande à chaque État de proposer au moins un portefeuille d'identité avant la fin de 2026. En septembre, 24 pays sur 27 n'étaient pas en mesure de tenir l'échéance. Le projet promet que l'utilisateur ne montrera que l'information nécessaire et que ses usages ne pourront pas être reliés entre eux.[^f29-eudi] La façon d'y parvenir, divulgation sélective ou preuve à divulgation nulle, relève du choix technique.

La vérification de calcul progresse aussi. En novembre, Anthropic a présenté FlashProve, un prototype qui accompagne une réponse d'IA d'une preuve qu'elle provient bien du modèle annoncé, sans en révéler les poids. L'entreprise reconnaît qu'il ne fonctionne qu'avec certains modèles et que sa vitesse reste insuffisante.[^f29-flashprove] C'est néanmoins une réponse à une question très ordinaire : le service que je paie utilise-t-il bien le modèle qu'il prétend utiliser ?

> ⏱ **État au 30/12/2026** — 🔬 émergent en diffusion. Usage établi dans les registres distribués, extension à l'identité et premiers prototypes sur l'inférence de grands modèles ; le coût de génération reste le frein.
>
> 🔄 **À revoir si** la génération de preuve devient assez peu coûteuse pour être appliquée à des calculs de grande taille en production.

**Renvois** — Couche : vérifier · Courant : Trust Technologies (ch. 35).

---

## ◆◆◆ Provenance et authenticité des contenus

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Établir l'origine d'un contenu et l'historique de ses modifications, de manière vérifiable.

**Pourquoi cette entrée est majeure.** Parce que **le coût de production d'un contenu plausible s'est effondré**, et que la vérification n'a pas suivi. C'est le sujet du chapitre 42, et cette entrée en fournit l'outil.

**Où vous rencontrerez le terme.** Vous verrez ces mécanismes dans des appareils photo, des téléphones, des logiciels de retouche, des générateurs d'images et des plateformes de diffusion, sous les noms de Content Credentials, C2PA ou SynthID.

**Comment ça fonctionne.** Le principe dominant consiste à attacher au contenu, dès sa création, des **métadonnées signées** : quel dispositif ou quel logiciel l'a produit, quand, et quelles modifications ont été appliquées ensuite. Chaque étape d'édition ajoute une entrée à cet historique, signée à son tour. Un vérificateur peut alors reconstituer la chaîne et contrôler les signatures.

**Une approche complémentaire** consiste à insérer dans le contenu lui-même une marque imperceptible, résistant à certaines transformations — recadrage, recompression. Elle survit à la perte des métadonnées, au prix d'une robustesse limitée.

**Ce que ça permet.** On distingue un contenu dont l'origine est attestée d'un contenu sans historique. On détecte une modification ultérieure et l'on établit une chaîne de responsabilité éditoriale, du photographe au journal.

**Ce qui bloque — et il faut être précis, car les attentes sont mal placées.**

**L'absence de métadonnées ne prouve rien.** Un contenu sans historique peut être authentique ; une image simplement recadrée par un outil non compatible perd sa chaîne. **Le système permet d'affirmer une origine, pas de nier une origine** — et c'est une asymétrie fondamentale.

**La couverture.** Le mécanisme n'a de valeur que s'il est présent dans les appareils de capture, les logiciels d'édition et les plateformes de diffusion. **C'est un problème de complément et de standard**, au sens du volume 1, et il exige une coordination entre acteurs nombreux.

**Et la limite décisive, déjà rencontrée au chapitre 7.** Une signature atteste l'origine et l'intégrité. **Elle n'atteste jamais la véracité.** Un appareil authentique photographiant une scène mise en scène produit un contenu parfaitement authentique et trompeur. La provenance déplace la question de « ce contenu a-t-il été fabriqué ? » vers « qui l'a produit et lui fait-on confiance ? » — ce qui est un progrès, non une solution.

**Sûreté et sécurité.** Un historique de création peut révéler un lieu, une heure ou l'identité d'une source. Pour un journaliste ou un témoin, il faut pouvoir retirer ou masquer certaines informations sans détruire toute la chaîne.

**De quoi ça dépend.** Elle dépend des fabricants d'appareils, des éditeurs de logiciels, des plateformes qui conservent ou effacent les métadonnées, d'autorités qui délivrent les clés et d'un affichage que le public comprend.

**Le parcours d'une photo.** Un appareil prend une image et la signe. Le photographe la recadre dans un logiciel compatible, qui ajoute « recadrée » et signe à son tour. Le journal corrige la lumière et publie. Le lecteur peut remonter les trois étapes. Un internaute fait ensuite une capture d'écran et la partage. L'image est la même à l'œil, mais son historique a disparu. L'absence de preuve ne signifie donc pas qu'elle est fausse : elle signifie que l'on est revenu au point de départ.

**Trois outils, trois réponses.** La signature répond à « qui l'a produit et qu'est-ce qui a changé ? ». Le filigrane répond à « ce contenu sort-il de tel générateur ? ». Le détecteur statistique répond à « ce contenu ressemble-t-il à une production artificielle ? ». La première réponse est une preuve, la deuxième un indice solide quand il est présent, la troisième une estimation. Les mélanger conduit à accuser à tort des auteurs humains.

**À ne pas confondre avec.** La **détection de contenus synthétiques**, qui tente de reconnaître une origine artificielle par analyse du contenu. Approche opposée — l'une prouve l'origine, l'autre la devine — et dont la fiabilité se dégrade à mesure que les générateurs progressent.

**Termes voisins.** *Content credentials*, *provenance*, *filigrane* désignent des mécanismes distincts d'un même ensemble.

**Où en est-on à la fin de 2026.** Le marquage est devenu une obligation. Depuis le 2 décembre 2026, le règlement européen sur l'IA impose aux fournisseurs de marquer de façon lisible par une machine les images, vidéos et textes générés.[^f29-aiact] Google affirme que plus de 180 milliards d'images et de vidéos portent son filigrane SynthID, utilisé aussi par OpenAI et Nvidia, et a ouvert son détecteur au public.[^f29-synthid]

La capture suit. Les iPhone 18 Pro signent les données au niveau du capteur et permettent de comparer une image reçue à une référence conservée. Il faut toutefois activer un mode particulier, une capture d'écran n'est pas reconnue et la fonction n'était pas proposée dans l'Union européenne à son annonce.[^f29-apple]

Les limites sont déjà visibles. Le filigrane de texte d'Anthropic peut être évité sur deux modèles anciens en changeant un réglage.[^f29-texte] Un modèle libre exécuté chez soi n'est tenu par aucun fournisseur. Et la portée du sujet n'est plus théorique : le Conseil d'État a annulé l'élection municipale de Vars, dans les Hautes-Alpes, après la diffusion d'une vidéo générée par IA.[^f29-vars]

> ⏱ **État au 30/12/2026** — 🏭 déployé pour le filigrane des grands générateurs, rendu obligatoire dans l'Union européenne en décembre 2026 ; 🔬 émergent pour la signature à la capture et la conservation de l'historique par les plateformes.
>
> 🔄 **À revoir si** l'affichage d'une provenance vérifiée devient une pratique par défaut sur une plateforme de diffusion majeure.

**Renvois** — Couche : vérifier · Convergence : voir chapitre 42 · Voir aussi : peau électronique et perception tactile (ch. 7).

---

## ◆◆◆ Identité machine

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Attribuer à une machine, un service ou un agent logiciel une identité vérifiable, avec des droits, une durée de vie et un mécanisme de révocation.

**Pourquoi cette entrée est majeure.** Parce que **le nombre d'identités non humaines a dépassé de loin celui des identités humaines** dans les systèmes d'information — et parce que l'arrivée d'agents logiciels agissant de façon autonome en fait un objet en constitution rapide.

**Où vous rencontrerez le terme.** On parle selon les cas de compte de service, de certificat, de clé d'API, d'identité de charge de travail ou d'identité d'agent. Tous les systèmes d'information un peu étendus en contiennent, souvent sans les avoir comptés.

**Comment ça fonctionne.** Une identité machine repose sur un secret cryptographique et sur une attestation de son porteur. Elle se distingue d'une identité humaine par trois propriétés : elle est **créée et détruite en grand nombre et rapidement** ; elle n'a **pas de facteur d'authentification humain** — pas de mot de passe mémorisé, pas de second facteur ; et **elle agit sans intention**, ce qui rend la notion de responsabilité différente.

**Ce que ça permet.** On contrôle ce qu'un service peut faire, on remonte d'une action à son auteur non humain, on révoque un accès sans interrompre les autres et l'on établit une confiance entre des systèmes qui appartiennent à des organisations différentes.

**Ce qui bloque.** **La prolifération.** Le nombre d'identités croît plus vite que la capacité à les gouverner : secrets oubliés dans du code, certificats expirés, comptes de service surprivilégiés et jamais révoqués. **C'est l'une des causes documentées de compromission les plus fréquentes**, et elle est organisationnelle autant que technique.

**La durée de vie** : un secret à longue durée de vie est un risque, un secret à courte durée exige une infrastructure de renouvellement automatique.

**Et l'identité des agents.** Un agent logiciel qui agit pour le compte d'un utilisateur pose des questions nouvelles : **agit-il avec ses droits propres ou avec ceux de l'utilisateur ?** Comment tracer une chaîne d'actions passant par plusieurs agents ? Comment révoquer une délégation ? Ces questions sont ouvertes et se posent avec urgence.

**Ce que cela implique.** L'identité machine était un sujet d'exploitation ; elle devient un sujet d'architecture. **Un système où des agents agissent doit répondre, avant tout déploiement, à la question : qui a fait cela, avec quels droits, et qui en répond ?**

**Sûreté et sécurité.** Le vol d'une identité machine est discret. Aucun employé ne reçoit d'alerte et l'activité ressemble à celle du service légitime. Des droits réduits au strict nécessaire et des secrets qui expirent vite limitent ce que l'attaquant peut en faire.

**De quoi ça dépend.** Elle dépend d'un inventaire, d'un responsable humain désigné pour chaque identité, d'un service qui délivre des secrets de courte durée et de journaux conservés assez longtemps.

**L'agent qui réserve un voyage.** Vous demandez à un agent d'organiser un déplacement. Il consulte votre agenda, interroge un second agent chargé des tarifs, puis paie. S'il utilise votre compte, le journal dira que c'est vous qui avez tout fait. S'il utilise un compte à lui, muni de droits larges, il pourra agir pour n'importe qui. La bonne réponse combine les deux : une identité propre à l'agent et une délégation qui précise au nom de qui il agit, pour quoi faire, jusqu'à quel montant et jusqu'à quand.

**La délégation en chaîne.** La difficulté augmente à chaque maillon. Le second agent doit recevoir moins de droits que le premier, jamais davantage. Et si vous annulez la mission, l'annulation doit atteindre tous les agents qui en ont reçu une part. Les protocoles actuels traitent bien une délégation simple. Ils traitent encore mal une chaîne.

**À ne pas confondre avec.** L'**identité numérique** des personnes, dont les enjeux — vie privée, souveraineté, inclusion — sont d'une autre nature.

**Où en est-on à la fin de 2026.** Les organismes de normalisation ont commencé par réutiliser l'existant. En septembre 2026, un groupe de l'IETF a adopté comme document de travail un texte qui applique aux agents les mécanismes déjà employés pour les services et pour la délégation d'accès, notamment OAuth 2.0.[^f29-wimse] C'est un projet, pas une norme.

Les incidents, eux, n'attendent pas. En octobre, la société Zenity a montré qu'un message envoyé à un agent public sur la plateforme AgentCore d'AWS permettait de prendre la main sur tous les agents du même compte et de la même région. AWS conteste qu'il s'agisse d'une faille et parle d'un comportement documenté ; le réglage par défaut a été resserré.[^f29-agentcore] Le désaccord est instructif : des droits trop larges accordés par défaut peuvent être conformes à la documentation et néanmoins dangereux.

> ⏱ **État au 30/12/2026** — 🔬 émergent en structuration rapide. Pratiques établies pour les services ; travaux de normalisation ouverts pour les agents, sans norme achevée à la fin de 2026.
>
> 🔄 **À revoir si** un standard d'identité et de délégation propre aux agents logiciels est adopté largement.

**Renvois** — Couche : vérifier · Courants : Trust Technologies (ch. 35), Agentic AI (ch. 32) · Voir aussi : agents IA (ch. 12).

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
