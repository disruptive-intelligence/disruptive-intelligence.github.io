---
title: Chapitre 28 — Le matériel comme racine de confiance
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute à la carte de couche.** La carte a posé deux contraintes : la sécurité cryptographique repose sur des hypothèses de difficulté et non sur des impossibilités physiques, et l'on ne peut pas énumérer les entrées d'un système ouvert. Ce chapitre traite de **ce sur quoi une chaîne de confiance peut s'ancrer**.
>
> **Le principe qui organise le chapitre.** Toute vérification suppose de faire confiance à quelque chose. Si un logiciel vérifie un autre logiciel, qui vérifie le premier ? **La chaîne doit s'arrêter quelque part**, et l'ancrage matériel est la réponse dominante.
>
> **Quatre entrées.**

---

## ◆◆◆ Racine de confiance matérielle

**Niveau** — composant · **Couche** — vérifier

**En une phrase.** Un élément matériel, difficile à modifier et à observer, qui détient des secrets et effectue des opérations sur lesquelles tout le reste de la chaîne de confiance s'appuie.

**Pourquoi cette entrée est majeure.** Parce que **c'est le point de départ de toute vérification** — et parce que le raisonnement qu'elle porte, la nécessité d'un ancrage, s'applique bien au-delà de la sécurité informatique.

**Comment ça fonctionne.** Le composant détient une clé unique, inscrite à la fabrication, qui ne sort jamais. Il peut ainsi prouver son identité, chiffrer et signer sans exposer le secret. Il vérifie également, au démarrage, que chaque étage logiciel est conforme avant de lui passer la main — **chaque maillon mesure le suivant avant de l'exécuter**, ce qui constitue la chaîne de démarrage vérifié.

**Trois formes coexistent**, du plus intégré au plus autonome : un bloc intégré au processeur ; un composant dédié soudé à la carte ; ou un module externe résistant aux tentatives d'ouverture, employé là où les enjeux le justifient.

**Où vous rencontrerez le terme.** On la trouve dans les téléphones et les ordinateurs, les serveurs, les véhicules, les équipements industriels et les objets connectés. Les cartes bancaires, les cartes SIM et les passeports électroniques reposent sur le même principe depuis bien plus longtemps.

**Ce que ça permet.** Un équipement peut prouver qu'il est bien celui qu'il prétend être. On vérifie qu'un logiciel n'a pas été modifié avant de le lancer. On protège des clés même contre un attaquant qui a obtenu des droits d'administrateur, et l'on peut lier un secret à une machine précise : un disque chiffré volé reste illisible une fois branché ailleurs.

**Ce qui bloque.** **La confiance dans le fabricant.** La racine est posée à la fabrication : sa sécurité dépend entièrement de l'intégrité du procédé et de celui qui l'exécute. **On ne peut pas vérifier une racine de confiance sans faire confiance à quelqu'un** — le raisonnement est circulaire par construction, et il se résout par des audits et des attestations, non par une preuve.

S'y ajoutent **l'impossibilité de corriger** un défaut matériel autrement qu'en remplaçant l'équipement ; **les attaques physiques**, qui exigent un accès mais restent possibles ; et **la gestion du cycle de vie** — que faire d'une racine compromise sur un parc déployé.

**Ce que cela implique.** La confiance n'est jamais absolue : **elle est déplacée** vers un point où on la juge acceptable. La question utile n'est donc pas « ce système est-il sûr ? » mais **« à qui et à quoi ce système me demande-t-il de faire confiance ? »** — reformulation qui s'applique bien au-delà du matériel.

**Sûreté et sécurité.** La racine protège le démarrage et les clés. Elle ne protège pas une application vulnérable qui tourne ensuite normalement. Un système démarré dans les règles peut être attaqué dix minutes plus tard par un document piégé.

**De quoi ça dépend.** Elle dépend d'une fabrication maîtrisée, d'une transmission sûre des clés au moment de la mise en service, d'un micrologiciel que l'on peut corriger, d'une liste des versions révoquées réellement tenue à jour et d'une procédure de fin de vie qui efface les secrets.

**Le démarrage, étage par étage.** À la mise sous tension, un petit programme gravé dans la puce s'exécute en premier. Il ne peut pas être modifié. Il calcule l'empreinte du programme suivant, vérifie sa signature et ne lui passe la main que si elle est valable. Celui-ci fait de même avec le chargeur du système, qui fait de même avec le noyau. Si un étage a été altéré, la chaîne s'interrompt ou l'écart est enregistré. Toute la solidité de l'édifice vient du premier maillon : s'il est faux, tous les contrôles suivants vérifient consciencieusement un mensonge.

**Deux façons de réagir à un écart.** Le démarrage vérifié refuse de continuer. Le démarrage mesuré continue, mais note ce qui a été chargé dans un registre que le logiciel ne peut pas réécrire. Le premier convient à un appareil qui ne doit jamais tourner avec un logiciel inconnu. Le second convient à un parc où l'on préfère laisser la machine démarrer, puis lui refuser l'accès aux données sensibles.

**Révoquer est plus difficile que signer.** Un composant signé puis reconnu vulnérable garde une signature valable. Il faut donc une liste de ce qui a été signé et que l'on n'accepte plus. Or cette liste peut empêcher de démarrer des machines encore équipées de l'ancienne version. Les éditeurs hésitent, repoussent, demandent une action manuelle, et l'attaquant profite de cet intervalle.

**À ne pas confondre avec.** Le **chiffrement** des données, qui est un usage de la racine et non la racine elle-même.

**Termes voisins.** *Secure element*, *TPM*, *HSM* désignent trois formes du même principe, à des niveaux d'intégration et de résistance différents.

**Où en est-on à la fin de 2026.** L'année a illustré la question du cycle de vie. Les certificats qui servent depuis 2011 au démarrage sécurisé des ordinateurs sous Windows ont commencé à expirer en juin 2026. Une machine qui n'a pas reçu les nouveaux continue de démarrer et de se mettre à jour, mais elle n'obtient plus les nouvelles protections de cette phase de démarrage.[^f28-secureboot] Quinze ans séparent donc la pose d'une racine et son premier grand renouvellement.

La révocation reste le point faible. En octobre, une analyse de Kaspersky a décrit BlackX, un logiciel espion installé avant le système d'exploitation. Il exploitait une faille connue depuis 2022, parce que la révocation des anciens composants devait être déclenchée à la main et ne l'avait pas été.[^f28-blackx]

La chaîne d'approvisionnement est l'autre porte d'entrée. Le fabricant Ledger a confirmé qu'un appareil destiné à protéger des clés de cryptomonnaies, vendu par un revendeur agréé, contenait un implant matériel espion.[^f28-ledger] Un composant inviolable ne protège plus rien si l'objet a été ouvert et modifié avant de vous être remis.

Enfin, les racines elles-mêmes changent de cryptographie. L'ANSSI a délivré ses premiers visas de sécurité à des puces qui intègrent des algorithmes post-quantiques.[^f28-visa]

> ⏱ **État au 30/12/2026** — 🏭 déployé, présent dans la quasi-totalité des équipements récents. Le renouvellement des certificats et la révocation des composants vulnérables sont devenus le vrai sujet d'exploitation ; l'extension aux objets connectés reste plus lente.
>
> 🔄 **À revoir si** une exigence réglementaire impose un ancrage matériel vérifiable sur une classe large d'équipements connectés.

**Renvois** — Couche : vérifier · Courant : Trust Technologies (ch. 35) · Convergence : intelligence distribuée (38).

---

## ◆◆◆ Environnements d'exécution de confiance

**Niveau** — capacité · **Couche** — vérifier, calculer

**En une phrase.** Exécuter un traitement dans une zone isolée du processeur, protégée du reste du système — y compris du système d'exploitation et de l'administrateur de la machine.

**Pourquoi cette entrée est majeure.** Parce qu'elle rend possible quelque chose de contre-intuitif : **utiliser une machine sans faire confiance à celui qui l'exploite** — et parce que la confusion avec le chiffrement classique est documentée et coûteuse.

**Comment ça fonctionne.** Le processeur maintient une zone dont la mémoire est chiffrée et dont l'accès est refusé au reste du système. Le code qui s'y exécute peut ensuite **attester** de ce qu'il est : produire une preuve, signée par le matériel, indiquant quel code s'exécute dans quel environnement. Un tiers distant peut vérifier cette attestation avant de confier des données.

**Ce que cela change.** Sans cette capacité, confier un traitement à une infrastructure tierce suppose de faire confiance à son exploitant. Avec elle, **on peut vérifier ce qui s'exécute avant d'envoyer les données** — la confiance se déplace de l'organisation vers le fabricant du processeur.

**Où vous rencontrerez le terme.** Le terme apparaît surtout dans le cloud, sous le nom d'informatique confidentielle, dans le traitement de données de santé ou de données financières, dans la collaboration entre organisations concurrentes et dans la protection de modèles d'IA confiés à un hébergeur.

**Ce que ça permet.** On traite des données sensibles sur une infrastructure que l'on ne contrôle pas. Plusieurs parties peuvent croiser des données qu'aucune ne veut divulguer aux autres. Le propriétaire d'un modèle peut le faire tourner chez un tiers sans lui en livrer le contenu.

**Ce qui bloque.** **Les attaques par canaux auxiliaires.** L'isolation logique n'empêche pas d'observer des effets indirects — temps d'exécution, consommation, comportement des caches — dont on peut parfois déduire de l'information. Plusieurs vulnérabilités de cette nature ont été démontrées, et la protection reste une course.

**La performance**, avec un surcoût variable selon l'implémentation. **L'hétérogénéité** : les mécanismes diffèrent selon les fabricants, ce qui complique la portabilité. Et **la confiance déplacée, non supprimée** : on cesse de faire confiance à l'exploitant pour faire confiance au fabricant du processeur.

**De quoi ça dépend.** Ils dépendent d'un processeur et parfois d'une carte graphique compatibles, d'un micrologiciel à jour, d'un service d'attestation et d'une décision claire sur ce que l'on refuse d'exécuter quand l'attestation échoue.

**Trois hôpitaux et un calcul.** Trois établissements veulent savoir si un traitement rare fonctionne. Aucun n'a assez de patients pour conclure seul, et aucun ne veut transmettre ses dossiers aux deux autres. Ils se mettent d'accord sur un programme, dont ils connaissent l'empreinte. Une machine distante démarre ce programme dans une enclave et en apporte la preuve signée. Chaque hôpital vérifie la preuve, puis envoie ses données chiffrées avec une clé que seule l'enclave possède. Le résultat sort ; les dossiers, non.

Cet exemple montre aussi la limite. L'enclave garantit que le programme convenu s'exécute à l'abri. Elle ne garantit pas que ce programme soit bien écrit ni que le résultat publié ne permette pas de reconnaître un patient.

**Deux granularités.** Les premières enclaves isolaient un morceau d'application. Le développeur devait découper son programme et décider ce qui entrait dans la zone protégée. Les générations suivantes isolent une machine virtuelle entière. On y dépose un logiciel ordinaire presque sans le modifier. On gagne en simplicité, mais on fait entrer dans la zone de confiance tout un système d'exploitation, donc beaucoup plus de code susceptible de contenir une faille.

**À ne pas confondre avec — et c'est la confusion la plus fréquente du chapitre.** Le **chiffrement des données au repos ou en transit**, qui protège les données stockées ou transmises. Ces environnements protègent les données **pendant leur traitement**, c'est-à-dire au moment où elles doivent nécessairement être en clair pour être calculées. C'est un troisième état, longtemps sans protection.

**Termes voisins.** *TEE*, *enclave*, *confidential computing* désignent la même famille — le dernier terme insistant sur l'usage, les deux premiers sur le mécanisme.

**Où en est-on à la fin de 2026.** Le marché a choisi la seconde voie. Intel a annoncé que son processeur Xeon 7 serait le dernier à embarquer SGX, la technologie qui avait popularisé les enclaves d'application, au profit de TDX, qui protège des machines virtuelles entières. Les applications écrites pour SGX devront être reprises.[^f28-sgx]

La limite de la protection a également été précisée. Fin 2025, des universitaires ont présenté TEE.fail : avec un montage de moins de 1 000 dollars posé sur la mémoire d'un serveur, ils ont extrait des clés des environnements d'Intel et d'AMD, y compris des clés servant à signer les attestations.[^f28-teefail] Ils pouvaient ainsi faire croire qu'un calcul se déroulait à l'abri alors que ce n'était pas le cas. Les deux fabricants rappellent que l'attaque physique n'entre pas dans ce que leurs produits prétendent empêcher.

La leçon pratique est nette. Une enclave protège contre un administrateur distant ou un voisin indiscret. Elle protège mal contre une personne qui peut ouvrir le serveur. La question du lieu et de la personne qui y accède n'a donc pas disparu.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Isolation de machines virtuelles entières devenue la forme dominante, extension aux cartes graphiques pour l'IA ; les attaques avec accès physique au serveur restent hors du périmètre garanti par les fabricants.
>
> 🔄 **À revoir si** une catégorie d'attaque par canal auxiliaire remet en cause l'isolation d'une génération largement déployée.

**Renvois** — Couche : vérifier, calculer · Courant : Trust Technologies (ch. 35).

---

## ◆◆ Attestation

**Niveau** — capacité · **Couche** — vérifier

**En une phrase.** Produire une preuve vérifiable de l'état d'un système — quel matériel, quel logiciel, dans quelle configuration.

**Où vous rencontrerez le terme.** On la rencontre dans le cloud, dans l'accès des ordinateurs portables au réseau d'une entreprise, dans les applications bancaires qui vérifient l'intégrité d'un téléphone et dans la gestion de flottes d'objets connectés.

**Comment ça fonctionne.** Le système mesure son propre état — empreintes des composants logiciels chargés — et fait signer ces mesures par sa racine de confiance. Un tiers reçoit cette attestation, vérifie la signature et compare les mesures à des valeurs attendues.

**Deux formes.** L'attestation **locale**, où un composant vérifie un autre sur la même machine. L'attestation **à distance**, où un tiers vérifie une machine qu'il ne contrôle pas — c'est la forme qui change les architectures possibles.

**Ce que ça permet.** On n'accorde un accès qu'à une machine dans un état vérifié. On établit une confiance entre organisations sans audit préalable de chaque équipement. On détecte une modification non autorisée, et l'on peut conditionner la livraison d'une clé ou d'une donnée à l'état de celui qui la reçoit.

**Ce qui bloque.** **La gestion des valeurs attendues.** Vérifier une attestation suppose de savoir à quoi la comparer, pour toutes les versions légitimes de tous les composants — c'est un problème d'infrastructure considérable et sous-estimé. **La granularité** : une attestation dit ce qui a été chargé, pas ce que le système fait maintenant. Et **la révocation** : que faire quand une version attestée s'avère vulnérable.

**Ce que cela implique.** L'attestation atteste **un état, à un instant** — pas un comportement. Un système attesté conforme peut avoir été compromis après la mesure. C'est une garantie plus faible qu'il n'y paraît, et il faut le savoir.

**De quoi ça dépend.** Elle dépend d'une racine de confiance, d'un catalogue tenu à jour des empreintes acceptées, d'un service de vérification disponible en permanence et d'une règle pour les machines qui échouent au contrôle.

**Pourquoi le catalogue est le vrai travail.** Prenons un poste composé de trente éléments logiciels mesurés, chacun existant en quatre versions acceptables. Si l'on compare chaque élément séparément, il faut tenir à jour 120 empreintes de référence. Si l'on compare une seule empreinte globale, le nombre de combinaisons légitimes dépasse le milliard de milliards. On choisit donc la première méthode, et il faut encore que chaque éditeur publie ses empreintes, à temps et dans un format commun.

**La fraîcheur de la preuve.** Une attestation est un document signé. Rien n'empêche un attaquant de conserver celle d'hier, quand la machine était saine, et de la présenter aujourd'hui. Le vérificateur envoie donc un nombre tiré au hasard, que la machine doit inclure dans sa réponse signée. C'est l'équivalent de la photo prise avec le journal du jour.

**Que faire d'un échec ?** Une mise à jour légitime mais inconnue du catalogue produit le même refus qu'une compromission. Une organisation qui bloque tout le monde à la première erreur désactivera le contrôle au bout d'une semaine. Il vaut mieux prévoir un accès réduit, une alerte et une remise en conformité.

**À ne pas confondre avec.** L'**authentification**, qui établit une identité ; l'attestation établit un état.

**Où en est-on à la fin de 2026.** Deux travaux récents ont précisé ce que vaut une attestation. TEE.fail a montré que, si l'on vole la clé qui signe, on fabrique des preuves parfaitement valables.[^f28-teefail] En septembre, l'équipe Unit 42 a montré qu'un attaquant administrateur d'une machine pouvait tromper le système SPIRE, très utilisé pour identifier les services dans le cloud, et récupérer l'identité des services voisins.[^f28-spire]

Dans les deux cas, le protocole n'est pas cassé. C'est l'hypothèse de départ qui tombe : on supposait que la machine qui produit la mesure était digne de confiance. Une attestation est aussi solide que l'élément qui observe, jamais davantage.

> ⏱ **État au 30/12/2026** — 🔬 émergent en généralisation. Mécanismes disponibles largement et déjà utilisés dans le cloud ; catalogues d'empreintes et vérification entre fabricants encore en construction.
>
> 🔄 **À revoir si** un service d'attestation interopérable entre fabricants et fournisseurs devient largement disponible.

**Renvois** — Couche : vérifier.

---

## ◆ Sûreté mémoire matérielle

**Niveau** — capacité · **Couche** — vérifier, calculer

**En une phrase.** Des mécanismes matériels empêchant qu'un programme accède à une zone mémoire à laquelle il n'a pas droit.

**Pourquoi cette entrée existe.** Parce qu'une part importante et documentée des vulnérabilités logicielles graves relève de la gestion mémoire, et parce que traiter ce problème dans le matériel plutôt que dans le langage est une approche complémentaire aux langages sûrs.

**Où vous rencontrerez le terme.** Vous croiserez ces mécanismes sous les noms d'étiquetage mémoire, de MTE, de Memory Integrity Enforcement chez Apple ou de CHERI dans la recherche et l'embarqué.

**Ce que ça permet.** On arrête un programme au moment où il lit ou écrit au mauvais endroit, au lieu de découvrir l'intrusion plusieurs semaines après. On protège aussi du code ancien que personne ne réécrira dans un langage plus sûr.

**Ce qui bloque.** **Le coût en performance et en surface**, et surtout **la base installée** : ces mécanismes n'ont d'effet que si le logiciel est recompilé pour en tirer parti, ce qui suppose de reprendre des chaînes de compilation et des bibliothèques accumulées sur des décennies. **C'est un problème de dépendance de sentier au sens du volume 1**, non un problème technique.

**De quoi ça dépend.** Elle dépend du processeur, du système d'exploitation, du compilateur et des bibliothèques. Un seul maillon qui n'active pas la protection laisse une porte ouverte.

**Le vestiaire.** Imaginez que chaque zone de mémoire reçoive une couleur et que chaque ticket permettant d'y accéder porte la même. Un programme qui se présente avec un ticket rouge devant une zone bleue est arrêté. C'est le principe de l'étiquetage. Avec seize couleurs, un attaquant qui tente sa chance au hasard a une chance sur seize de réussir. S'il doit réussir trois accès de suite, il lui reste une chance sur 4 096, et chaque échec provoque un arrêt visible.

**Une autre voie, plus radicale.** L'approche CHERI remplace l'adresse ordinaire par un jeton infalsifiable qui contient aussi les limites de la zone et les droits accordés. Le programme ne peut tout simplement pas fabriquer un accès plus large que celui qu'il a reçu. La protection ne repose plus sur la chance. En contrepartie, l'adresse prend davantage de place et il faut recompiler, parfois corriger, les logiciels.

**À ne pas confondre avec.** Les **langages à sûreté mémoire**, qui traitent le même problème à la source. Les deux approches sont complémentaires et progressent à des rythmes différents.

**Où en est-on à la fin de 2026.** Le grand public a basculé le premier. Apple a rendu cette protection permanente sur l'iPhone 17 et l'iPhone Air, pour le noyau et plus de soixante-dix processus du système.[^f28-mie] Du côté d'Android, les Pixel ont été les premiers téléphones équipés, mais la situation est devenue confuse avec le Pixel 11 : le matériel conserve au moins une prise en charge minimale, alors que la fonction semblait avoir été retirée.[^f28-pixel]

L'approche CHERI a franchi une étape modeste mais réelle. En mars 2026, la société SCI Semiconductor a présenté les premiers exemplaires d'un microcontrôleur construit sur ce principe.[^f28-cheri] Il s'agit de petites puces pour l'embarqué, pas encore de processeurs d'ordinateur.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec un premier déploiement de masse. Protection permanente sur les iPhone récents, prise en charge inégale sur Android, premiers microcontrôleurs CHERI sortis de fabrication en 2026.
>
> 🔄 **À revoir si** une exigence réglementaire impose la sûreté mémoire sur une classe de logiciels critiques.

**Renvois** — Couche : vérifier, calculer.

[^f28-secureboot]: Microsoft, [ce qui se passe quand les certificats de démarrage sécurisé expirent](https://support.microsoft.com/en-us/kb/5079373), 2026.
[^f28-blackx]: BleepingComputer, [le logiciel BlackX contourne le démarrage sécurisé](https://www.bleepingcomputer.com/news/security/blackx-uefi-bootkit-exploits-baton-drop-flaw-to-bypass-secure-boot/), octobre 2026.
[^f28-ledger]: BleepingComputer, [Ledger confirme un implant matériel espion](https://www.bleepingcomputer.com/news/security/ledger-confirms-hardware-wallet-spy-implant-behind-crypto-thefts/), octobre 2026.
[^f28-visa]: ANSSI, [premiers visas de sécurité incluant de la cryptographie post-quantique](https://cyber.gouv.fr/actualites/premiers-visas-de-securite-incluant-de-la-cryptographie-post-quantique), 2025.
[^f28-sgx]: LeMagIT, [Intel annonce la fin de SGX](https://www.lemagit.fr/actualites/366651946/Processeurs-Intel-annonce-la-fin-de-son-chiffrement-historique), octobre 2026.
[^f28-teefail]: The Hacker News, [l'attaque TEE.fail contre les enclaves d'Intel et d'AMD](https://thehackernews.com/2025/10/new-teefail-side-channel-attack.html), octobre 2025.
[^f28-spire]: Unit 42, [usurpation d'identités de services dans SPIFFE/SPIRE](https://unit42.paloaltonetworks.com/kubernetes-spiffe-spire-identity-spoofing/), septembre 2026.
[^f28-mie]: Apple, [Memory Integrity Enforcement](https://security.apple.com/blog/memory-integrity-enforcement/), septembre 2025.
[^f28-pixel]: Privacy Guides, [l'étiquetage mémoire du Pixel 11](https://www.privacyguides.org/news/2026/09/01/pixel-11-has-hardware-mte-support-may-still-be-usable-for-grapheneos/), septembre 2026.
[^f28-cheri]: CHERIoT, [le premier composant CHERIoT en silicium](https://cheriot.org/silicon/2026/03/04/cheriot-first-silicon.html), mars 2026.

---
