---
title: Chapitre 28 — Le matériel comme racine de confiance
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie X — Vérifier (couche H)
  - index.md
---

Toute vérification suppose de faire déjà confiance à quelque chose. Un antivirus contrôle les programmes, mais qui contrôle l'antivirus ? Le système d'exploitation. Et qui contrôle le système d'exploitation ? On peut poser la question indéfiniment. **La chaîne doit s'arrêter quelque part**, sur un élément que l'on accepte sans le vérifier à son tour.

Un logiciel fait un mauvais point d'arrêt, puisqu'il se modifie à distance et sans trace visible. Une puce est un meilleur candidat : pour la changer, il faut la tenir en main. Ce chapitre présente donc quatre mécanismes logés dans le matériel. Le premier garde un secret, le deuxième protège un calcul, le troisième produit une preuve de l'état de la machine, le quatrième empêche les erreurs de mémoire de devenir des portes d'entrée.

Les notions de clé, d'empreinte, de signature et de démarrage sont expliquées dans [les bases de la couche Vérifier](01-les-bases-pour-comprendre-la-couche-verifier.md).

---

## ◆◆◆ Racine de confiance matérielle

*Couche : Vérifier · Nature : composant*

> **En clair.** C'est une petite puce, ou une partie d'une puce, qui garde un secret que l'on ne peut pas lire de l'extérieur. L'appareil s'appuie sur elle pour prouver son identité, protéger ses clés et vérifier au démarrage que ses programmes n'ont pas été modifiés.

![Petite puce noire rectangulaire soudée sur une carte bleue.](../../../../assets/frontieres-technologiques-vol-2-28-tpm.webp){ width="587" }

*Une puce TPM sur la carte mère d'un ordinateur portable. Elle mesure quelques millimètres et garde des secrets que le reste de la machine ne peut pas lire. Crédit : Raimond Spekking, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lenovo_N20_Chrome_-_motherboard_-_Infineon_SLB9655TT12-49890.jpg), CC BY-SA 4.0.*

### De quoi s'agit-il concrètement ?

Prenez une carte bancaire. La puce dorée contient une clé secrète. Le terminal du commerçant ne lui demande jamais de la montrer. Il lui envoie un nombre tiré au hasard, la puce fait un calcul avec ce nombre et sa clé, puis renvoie le résultat. La banque refait le calcul de son côté et compare. Si les deux concordent, la carte est authentique. Le secret n'a pas quitté la puce, et quelqu'un qui aurait enregistré l'échange n'en tirerait rien, puisque le nombre change à chaque fois.

Une racine de confiance matérielle fait la même chose pour un téléphone, un ordinateur, une voiture ou un serveur. On l'appelle « racine » parce que tout le reste pousse à partir d'elle. Si elle est saine, on peut vérifier le premier programme, qui vérifie le deuxième, et ainsi de suite. Si elle est compromise, toutes les vérifications suivantes sont sans valeur.

### Ce qu'elle contient et ce qu'elle fait

Le composant réunit quelques éléments simples :

- **une clé unique**, inscrite à la fabrication ou générée par la puce elle-même, qui n'en sort jamais ;
- **un générateur de hasard**, car des clés prévisibles seraient inutiles ;
- **un petit processeur** qui chiffre, signe et calcule des empreintes ;
- **une mémoire protégée** pour les autres clés de l'appareil ;
- **des défenses physiques** : capteurs de tension, de lumière ou de température, couches métalliques qui effacent les secrets si on les perce.

Avec cela, il rend trois services. Il **prouve une identité**, en signant un défi que lui seul peut signer. Il **garde les clés** des autres, par exemple celle qui déchiffre le disque dur. Et il **contrôle le démarrage**.

À la mise sous tension, un petit programme gravé dans la puce s'exécute en premier. Il ne peut pas être modifié. Il calcule l'empreinte du programme suivant, vérifie sa signature et ne lui passe la main que si elle est valable. Celui-ci fait de même avec le chargeur du système, qui fait de même avec le noyau. Si un étage a été altéré, la chaîne s'interrompt ou l'écart est enregistré. Toute la solidité de l'édifice vient du premier maillon : s'il est faux, tous les contrôles suivants vérifient consciencieusement un mensonge.

### Deux réactions possibles à une anomalie

Le démarrage vérifié refuse de continuer. Le démarrage mesuré continue, mais note ce qui a été chargé dans un registre que le logiciel ne peut pas réécrire. Le premier convient à un appareil qui ne doit jamais tourner avec un logiciel inconnu. Le second convient à un parc où l'on préfère laisser la machine démarrer, puis lui refuser l'accès aux données sensibles.

### Les formes que vous rencontrerez

**Le TPM** (*Trusted Platform Module*, module de plateforme de confiance) est la puce de sécurité des ordinateurs personnels et des serveurs. C'est une norme commune à toute l'industrie. Elle conserve des clés et enregistre les empreintes des programmes chargés au démarrage. Windows 11 en exige une. BitLocker, le chiffrement de disque de Windows, lui confie sa clé : si l'on démonte le disque pour le lire ailleurs, la puce n'est plus là et les données restent illisibles.

**L'élément sécurisé** (*secure element*) est une puce autonome et blindée, celle des cartes bancaires, des cartes SIM et des passeports. Les téléphones en contiennent une pour le paiement sans contact. Elle est conçue pour résister à quelqu'un qui la possède physiquement et l'attaque en laboratoire.

**L'enclave ou le bloc intégré** est une zone séparée à l'intérieur même de la puce principale. L'enclave sécurisée d'Apple et Pluton de Microsoft suivent cette logique. L'avantage est de supprimer le fil qui relie le processeur à une puce externe, fil que l'on peut espionner.

**Le HSM** (*Hardware Security Module*, module matériel de sécurité) est un boîtier ou une carte pour centre de données. Il protège les clés d'une banque, d'une autorité de certification ou d'un opérateur. Il coûte de quelques milliers à plusieurs dizaines de milliers d'euros, traite des milliers de signatures par seconde et détruit ses secrets si l'on force le boîtier.

La différence entre ces formes tient à deux questions : contre quel attaquant veut-on se protéger, et combien d'opérations faut-il traiter ?

### À quoi cela sert

On la trouve dans les téléphones et les ordinateurs, les serveurs, les véhicules, les équipements industriels et les objets connectés. Les cartes bancaires, les cartes SIM et les passeports électroniques reposent sur le même principe depuis bien plus longtemps.

Un équipement peut prouver qu'il est bien celui qu'il prétend être. On vérifie qu'un logiciel n'a pas été modifié avant de le lancer. On protège des clés même contre un attaquant qui a obtenu des droits d'administrateur, et l'on peut lier un secret à une machine précise : un disque chiffré volé reste illisible une fois branché ailleurs.

Votre code de téléphone à six chiffres illustre bien l'intérêt. Un million de combinaisons, c'est très peu : un ordinateur les essaierait en moins d'une seconde. Mais la vérification se fait dans la puce, qui impose une attente de plus en plus longue après chaque erreur. Le secret court devient solide parce que l'attaquant est obligé de passer par elle.

### Ce qui bloque encore

**Il faut faire confiance au fabricant.** La clé est posée en usine. Si l'usine en garde une copie, si le plan de la puce contient une porte dérobée ou si un employé détourne un lot, aucun contrôle ultérieur ne le révélera facilement. On ne peut pas vérifier une racine de confiance sans se fier à quelqu'un. On réduit ce risque par des audits, des laboratoires d'évaluation indépendants et des plans publiés, comme ceux du projet ouvert OpenTitan. On ne le supprime pas.

**On ne corrige pas une puce comme un logiciel.** Le premier programme de démarrage est gravé et ne peut pas être modifié : c'est ce qui fait sa force. S'il contient une erreur, elle reste là pour toute la vie de l'appareil. Des générations entières de téléphones ont ainsi gardé une faille de démarrage impossible à corriger.

**L'accès physique change la donne.** Avec du temps, un laboratoire et l'appareil en main, on peut mesurer la consommation électrique de la puce pendant qu'elle calcule, provoquer une erreur par une brève chute de tension ou l'observer au microscope. Ces attaques sont coûteuses et visent des cibles de valeur.

**Révoquer est plus difficile que signer.** Un composant signé puis reconnu vulnérable garde une signature valable. Il faut donc une liste de ce qui a été signé et que l'on n'accepte plus. Or cette liste peut empêcher de démarrer des machines encore équipées de l'ancienne version. Les éditeurs hésitent, repoussent, demandent une action manuelle, et l'attaquant profite de cet intervalle.

### Conséquences et dépendances

**Ce que cela implique.** La confiance n'est jamais absolue : **elle est déplacée** vers un point où on la juge acceptable. La question utile n'est donc pas « ce système est-il sûr ? » mais **« à qui et à quoi ce système me demande-t-il de faire confiance ? »** — reformulation qui s'applique bien au-delà du matériel.

**Sûreté et sécurité.** La racine protège le démarrage et les clés. Elle ne protège pas une application vulnérable qui tourne ensuite normalement. Un système démarré dans les règles peut être attaqué dix minutes plus tard par un document piégé.

**De quoi ça dépend.** Elle dépend d'une fabrication maîtrisée, d'une transmission sûre des clés au moment de la mise en service, d'un micrologiciel que l'on peut corriger, d'une liste des versions révoquées réellement tenue à jour et d'une procédure de fin de vie qui efface les secrets.

### À ne pas confondre avec

Le **chiffrement** des données, qui est un usage de la racine et non la racine elle-même.

### Où en est-on à la fin de 2026

L'année a illustré la question du cycle de vie. Les certificats qui servent depuis 2011 au démarrage sécurisé des ordinateurs sous Windows ont commencé à expirer en juin 2026. Une machine qui n'a pas reçu les nouveaux continue de démarrer et de se mettre à jour, mais elle n'obtient plus les nouvelles protections de cette phase de démarrage.[^f28-secureboot] Quinze ans séparent donc la pose d'une racine et son premier grand renouvellement.

La révocation reste le point faible. En octobre, une analyse de Kaspersky a décrit BlackX, un logiciel espion installé avant le système d'exploitation. Il exploitait une faille connue depuis 2022, parce que la révocation des anciens composants devait être déclenchée à la main et ne l'avait pas été.[^f28-blackx]

La chaîne d'approvisionnement est l'autre porte d'entrée. Le fabricant Ledger a confirmé qu'un appareil destiné à protéger des clés de cryptomonnaies, vendu par un revendeur agréé, contenait un implant matériel espion.[^f28-ledger] Un composant inviolable ne protège plus rien si l'objet a été ouvert et modifié avant de vous être remis.

Enfin, les racines elles-mêmes changent de cryptographie. L'ANSSI a délivré ses premiers visas de sécurité à des puces qui intègrent des algorithmes post-quantiques.[^f28-visa]

> ⏱ **État au 30/12/2026** — 🏭 déployé, présent dans la quasi-totalité des équipements récents. Le renouvellement des certificats et la révocation des composants vulnérables sont devenus le vrai sujet d'exploitation ; l'extension aux objets connectés reste plus lente.
>
> 🔄 **À revoir si** une exigence réglementaire impose un ancrage matériel vérifiable sur une classe large d'équipements connectés.

**Renvois** — Couche : Vérifier · Courant : Trust Technologies (ch. 35) · Convergence : intelligence distribuée (38).

---

## ◆◆◆ Environnements d'exécution de confiance

*Couche : Vérifier, Calculer · Nature : capacité*

> **En clair.** C'est une zone fermée à l'intérieur du processeur. Un programme y travaille sur des données que le reste de la machine ne peut pas lire, même si le système d'exploitation est piraté et même si l'administrateur est malveillant.

### Le problème à résoudre

Une donnée passe par trois états. Elle est **au repos** quand elle dort sur un disque. Elle est **en transit** quand elle circule sur un réseau. Elle est **en cours d'utilisation** quand un programme s'en sert. On sait chiffrer les deux premiers états depuis longtemps. Le troisième posait problème : pour additionner deux nombres, un processeur ordinaire a besoin de les voir en clair.

Or celui qui administre une machine peut lire toute sa mémoire. Si vous louez un serveur chez un hébergeur, vous devez donc lui faire confiance, ainsi qu'à chacun de ses employés, à ses sous-traitants et aux autorités du pays où il se trouve. Pour un dossier médical ou un secret industriel, cette liste est longue.

### Comment ça fonctionne

Le processeur réserve une partie de la mémoire et la chiffre avec une clé qu'il a créée lui-même et qu'il ne donne à personne. Quand le programme protégé a besoin d'une donnée, elle est déchiffrée à l'intérieur de la puce, utilisée, puis chiffrée à nouveau avant de ressortir. Un administrateur qui examine la mémoire ne voit que du bruit. Si le système d'exploitation tente d'entrer dans la zone, le processeur refuse.

Imaginez une chambre d'hôtel dont le client apporterait sa propre serrure. L'hôtelier possède le bâtiment, fournit l'électricité et peut même couper le courant. Il ne peut pas entrer. Cette image contient aussi la limite du système : l'hôtelier peut toujours empêcher le travail de se faire. La zone protège le secret et l'exactitude du calcul, pas sa disponibilité.

Il manque une étape : comment être sûr que la chambre existe vraiment et que c'est le bon programme qui s'y trouve ? Le processeur produit une preuve signée, l'**attestation**, qui fait l'objet de la fiche suivante. Le client la contrôle avant d'envoyer ses données. **La confiance passe ainsi de l'hébergeur au fabricant du processeur.**

### Les noms à connaître

**TEE** (*Trusted Execution Environment*) est le terme général. **Enclave** désigne la zone elle-même. **Informatique confidentielle** (*confidential computing*) est le nom commercial de l'usage dans le cloud.

Les technologies changent selon le fabricant. **TrustZone** d'Arm équipe la plupart des téléphones et coupe le processeur en deux mondes, un normal et un sécurisé. **SGX** d'Intel protégeait un morceau d'application. **TDX** d'Intel et **SEV-SNP** d'AMD protègent une machine virtuelle entière, c'est-à-dire un ordinateur simulé par logiciel, l'unité que loue le cloud. Nvidia propose un mode équivalent sur ses processeurs graphiques récents, pour les calculs d'IA.

**Deux granularités.** Les premières enclaves isolaient un morceau d'application. Le développeur devait découper son programme et décider ce qui entrait dans la zone protégée. Les générations suivantes isolent une machine virtuelle entière. On y dépose un logiciel ordinaire presque sans le modifier. On gagne en simplicité, mais on fait entrer dans la zone de confiance tout un système d'exploitation, donc beaucoup plus de code susceptible de contenir une faille.

### À quoi cela sert

Le terme apparaît surtout dans le cloud, sous le nom d'informatique confidentielle, dans le traitement de données de santé ou de données financières, dans la collaboration entre organisations concurrentes et dans la protection de modèles d'IA confiés à un hébergeur.

On traite des données sensibles sur une infrastructure que l'on ne contrôle pas. Plusieurs parties peuvent croiser des données qu'aucune ne veut divulguer aux autres. Le propriétaire d'un modèle peut le faire tourner chez un tiers sans lui en livrer le contenu.

**Trois hôpitaux et un calcul.** Trois établissements veulent savoir si un traitement rare fonctionne. Aucun n'a assez de patients pour conclure seul, et aucun ne veut transmettre ses dossiers aux deux autres. Ils se mettent d'accord sur un programme, dont ils connaissent l'empreinte. Une machine distante démarre ce programme dans une enclave et en apporte la preuve signée. Chaque hôpital vérifie la preuve, puis envoie ses données chiffrées avec une clé que seule l'enclave possède. Le résultat sort ; les dossiers, non.

Cet exemple montre aussi la limite. L'enclave garantit que le programme convenu s'exécute à l'abri. Elle ne garantit pas que ce programme soit bien écrit ni que le résultat publié ne permette pas de reconnaître un patient.

### Ce qui bloque encore

**Les canaux auxiliaires.** Un coffre-fort peut être parfait et trahir son contenu par le bruit de son mécanisme. Un processeur aussi : la durée d'un calcul, l'électricité consommée ou l'état d'une mémoire partagée dépendent un peu des données traitées. Un attaquant patient qui mesure ces effets peut parfois en déduire une clé. Chaque génération corrige les fuites connues, et les chercheurs en trouvent de nouvelles.

**L'accès physique au serveur** reste mal couvert, comme on le verra plus bas.

**Le surcoût.** Chiffrer et contrôler chaque accès à la mémoire prend du temps. La perte est souvent de quelques pour cent pour un calcul simple et devient sensible pour un programme qui échange beaucoup avec l'extérieur.

**L'absence de langage commun.** Une application préparée pour la technologie d'un fabricant ne passe pas telle quelle chez un autre, et les preuves d'attestation n'ont pas le même format.

### Conséquences et dépendances

**De quoi ça dépend.** Ils dépendent d'un processeur et parfois d'une carte graphique compatibles, d'un micrologiciel à jour, d'un service d'attestation et d'une décision claire sur ce que l'on refuse d'exécuter quand l'attestation échoue.

### À ne pas confondre avec

Le **chiffrement des données au repos ou en transit**, qui protège les données stockées ou transmises. Ces environnements protègent les données **pendant leur traitement**, c'est-à-dire au moment où elles doivent nécessairement être en clair pour être calculées. C'est un troisième état, longtemps sans protection.

### Où en est-on à la fin de 2026

Le marché a choisi la seconde voie. Intel a annoncé que son processeur Xeon 7 serait le dernier à embarquer SGX, la technologie qui avait popularisé les enclaves d'application, au profit de TDX, qui protège des machines virtuelles entières. Les applications écrites pour SGX devront être reprises.[^f28-sgx]

La limite de la protection a également été précisée. Fin 2025, des universitaires ont présenté TEE.fail : avec un montage de moins de 1 000 dollars posé sur la mémoire d'un serveur, ils ont extrait des clés des environnements d'Intel et d'AMD, y compris des clés servant à signer les attestations.[^f28-teefail] Ils pouvaient ainsi faire croire qu'un calcul se déroulait à l'abri alors que ce n'était pas le cas. Les deux fabricants rappellent que l'attaque physique n'entre pas dans ce que leurs produits prétendent empêcher.

La leçon pratique est nette. Une enclave protège contre un administrateur distant ou un voisin indiscret. Elle protège mal contre une personne qui peut ouvrir le serveur. La question du lieu et de la personne qui y accède n'a donc pas disparu.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Isolation de machines virtuelles entières devenue la forme dominante, extension aux cartes graphiques pour l'IA ; les attaques avec accès physique au serveur restent hors du périmètre garanti par les fabricants.
>
> 🔄 **À revoir si** une catégorie d'attaque par canal auxiliaire remet en cause l'isolation d'une génération largement déployée.

**Renvois** — Couche : Vérifier, Calculer · Courant : Trust Technologies (ch. 35).

---

## ◆◆ Attestation

*Couche : Vérifier · Nature : capacité*

> **En clair.** C'est un certificat d'état produit par une machine : « voici mon matériel, voici les programmes que j'ai chargés, et ma puce de sécurité le signe ». Celui qui le reçoit décide ensuite s'il lui fait confiance.

### Pourquoi en a-t-on besoin ?

Une entreprise reçoit une demande de connexion d'un ordinateur portable. Le mot de passe est bon. Mais l'ordinateur est-il à jour ? Son antivirus est-il actif ? Un logiciel espion s'est-il installé avant Windows ? On peut poser la question à l'ordinateur. S'il est piraté, il répondra que tout va bien.

L'attestation résout cette difficulté en faisant témoigner un élément que le pirate ne contrôle pas : la racine de confiance matérielle de la première fiche.

### Comment ça fonctionne, étape par étape

1. **Mesurer.** Au démarrage, chaque programme est résumé par une empreinte avant d'être lancé. « Mesurer » veut dire ici calculer cette empreinte.
2. **Enregistrer.** Les empreintes sont versées dans un registre de la puce. Ce registre a une particularité : on ne peut pas y écrire une valeur choisie, on peut seulement y ajouter une mesure, qui se mélange aux précédentes. Un programme malveillant lancé plus tard ne peut donc pas effacer sa trace.
3. **Signer.** Le vérificateur envoie un nombre au hasard. La puce signe ensemble ce nombre et le contenu du registre.
4. **Comparer.** Le vérificateur contrôle la signature, puis compare les empreintes à une liste de valeurs connues et acceptées.
5. **Décider.** L'accès est accordé, réduit ou refusé.

On distingue trois rôles : la machine qui témoigne, le service qui vérifie, et celui qui utilise le résultat pour prendre une décision. Dans une petite installation, les deux derniers se confondent.

**Deux formes.** L'attestation **locale**, où un composant vérifie un autre sur la même machine. L'attestation **à distance**, où un tiers vérifie une machine qu'il ne contrôle pas — c'est la forme qui change les architectures possibles.

**La fraîcheur de la preuve.** Une attestation est un document signé. Rien n'empêche un attaquant de conserver celle d'hier, quand la machine était saine, et de la présenter aujourd'hui. Le vérificateur envoie donc un nombre tiré au hasard, que la machine doit inclure dans sa réponse signée. C'est l'équivalent de la photo prise avec le journal du jour.

### À quoi cela sert

On la rencontre dans le cloud, dans l'accès des ordinateurs portables au réseau d'une entreprise, dans les applications bancaires qui vérifient l'intégrité d'un téléphone et dans la gestion de flottes d'objets connectés.

On n'accorde un accès qu'à une machine dans un état vérifié. On établit une confiance entre organisations sans audit préalable de chaque équipement. On détecte une modification non autorisée, et l'on peut conditionner la livraison d'une clé ou d'une donnée à l'état de celui qui la reçoit.

### Ce qui bloque encore

**Pourquoi le catalogue est le vrai travail.** Prenons un poste composé de trente éléments logiciels mesurés, chacun existant en quatre versions acceptables. Si l'on compare chaque élément séparément, il faut tenir à jour 120 empreintes de référence. Si l'on compare une seule empreinte globale, le nombre de combinaisons légitimes dépasse le milliard de milliards. On choisit donc la première méthode, et il faut encore que chaque éditeur publie ses empreintes, à temps et dans un format commun.

**Une attestation décrit le chargement, pas le comportement.** Elle dit quels programmes ont été lancés. Elle ne dit pas ce qu'ils font une heure plus tard. Un logiciel parfaitement reconnu peut contenir une faille et être détourné après la mesure. L'attestation atteste **un état, à un instant** — pas un comportement. Un système attesté conforme peut avoir été compromis après la mesure. C'est une garantie plus faible qu'il n'y paraît, et il faut le savoir.

**Une version attestée peut devenir dangereuse.** Le jour où l'on y découvre une faille, il faut la retirer de la liste sans bloquer d'un coup toutes les machines qui l'utilisent encore.

**Que faire d'un échec ?** Une mise à jour légitime mais inconnue du catalogue produit le même refus qu'une compromission. Une organisation qui bloque tout le monde à la première erreur désactivera le contrôle au bout d'une semaine. Il vaut mieux prévoir un accès réduit, une alerte et une remise en conformité.

**La vie privée.** Une puce qui signe toujours avec la même clé permet de reconnaître la machine d'un service à l'autre. Les systèmes bien conçus utilisent des clés intermédiaires pour éviter ce pistage.

### Conséquences et dépendances

**De quoi ça dépend.** Elle dépend d'une racine de confiance, d'un catalogue tenu à jour des empreintes acceptées, d'un service de vérification disponible en permanence et d'une règle pour les machines qui échouent au contrôle.

### À ne pas confondre avec

L'**authentification**, qui établit une identité ; l'attestation établit un état.

### Où en est-on à la fin de 2026

Deux travaux récents ont précisé ce que vaut une attestation. TEE.fail a montré que, si l'on vole la clé qui signe, on fabrique des preuves parfaitement valables.[^f28-teefail] En septembre, l'équipe Unit 42 a montré qu'un attaquant administrateur d'une machine pouvait tromper le système SPIRE, très utilisé pour identifier les services dans le cloud, et récupérer l'identité des services voisins.[^f28-spire]

Dans les deux cas, le protocole n'est pas cassé. C'est l'hypothèse de départ qui tombe : on supposait que la machine qui produit la mesure était digne de confiance. Une attestation est aussi solide que l'élément qui observe, jamais davantage.

> ⏱ **État au 30/12/2026** — 🔬 émergent en généralisation. Mécanismes disponibles largement et déjà utilisés dans le cloud ; catalogues d'empreintes et vérification entre fabricants encore en construction.
>
> 🔄 **À revoir si** un service d'attestation interopérable entre fabricants et fournisseurs devient largement disponible.

**Renvois** — Couche : vérifier.

---

## ◆ Sûreté mémoire matérielle

*Couche : Vérifier, Calculer · Nature : capacité*

> **En clair.** Un dispositif intégré au processeur arrête un programme au moment où il touche une zone de mémoire qui ne lui appartient pas. Il transforme une faille exploitable par un pirate en simple plantage.

### Le problème : une erreur vieille de cinquante ans

Un programme demande dix cases de mémoire pour y ranger un nom. L'utilisateur en saisit trente caractères. Si le programmeur a oublié de vérifier la longueur, les vingt caractères de trop s'écrivent dans les cases voisines, qui contenaient autre chose. C'est un **débordement de tampon**. Dans le meilleur des cas, le programme plante. Dans le pire, un attaquant choisit soigneusement ces vingt caractères pour modifier la suite des instructions et prendre le contrôle.

Il existe une variante moins connue et tout aussi fréquente, l'**utilisation après libération**. Le programme rend une zone de mémoire dont il n'a plus besoin, puis s'en sert encore par erreur. Entre-temps, la zone a été attribuée à quelqu'un d'autre.

Microsoft et Google ont tous deux constaté, dans leurs bilans, qu'environ 70 % de leurs failles graves venaient de ce type d'erreur dans du code écrit en C et en C++. Des langages plus récents, comme Rust, empêchent ces erreurs par construction. Mais des milliards de lignes existent déjà et ne seront pas réécrites avant longtemps. D'où l'idée d'aider le processeur à surveiller lui-même.

### Première approche : colorier la mémoire

Imaginez que chaque zone de mémoire reçoive une couleur et que chaque ticket permettant d'y accéder porte la même. Un programme qui se présente avec un ticket rouge devant une zone bleue est arrêté. C'est le principe de l'étiquetage. Avec seize couleurs, un attaquant qui tente sa chance au hasard a une chance sur seize de réussir. S'il doit réussir trois accès de suite, il lui reste une chance sur 4 096, et chaque échec provoque un arrêt visible.

C'est la méthode **MTE** (*Memory Tagging Extension*) d'Arm, reprise par Apple sous le nom de *Memory Integrity Enforcement*. Elle ne change presque rien aux programmes, ce qui explique son avance.

### Seconde approche : rendre les adresses infalsifiables

L'approche CHERI remplace l'adresse ordinaire par un jeton infalsifiable qui contient aussi les limites de la zone et les droits accordés. Le programme ne peut tout simplement pas fabriquer un accès plus large que celui qu'il a reçu. La protection ne repose plus sur la chance. En contrepartie, l'adresse prend davantage de place et il faut recompiler, parfois corriger, les logiciels.

CHERI vient de l'université de Cambridge et de l'institut SRI. Une adresse y devient l'équivalent d'une clé d'hôtel : elle ouvre une chambre précise, jusqu'à une date précise, et on ne peut pas en fabriquer une autre en modifiant un numéro.

### À quoi cela sert

On arrête un programme au moment où il lit ou écrit au mauvais endroit, au lieu de découvrir l'intrusion plusieurs semaines après. On protège aussi du code ancien que personne ne réécrira dans un langage plus sûr.

Vous croiserez ces mécanismes sous les noms d'étiquetage mémoire, de MTE, de Memory Integrity Enforcement chez Apple ou de CHERI dans la recherche et l'embarqué.

Cela sert aussi pendant le développement. Beaucoup d'erreurs de mémoire ne provoquent rien de visible et restent cachées pendant des années. Avec le contrôle activé, elles se signalent dès le premier essai.

### Ce qui bloque encore

**Il faut de la place et du temps.** Les couleurs occupent un peu de mémoire, et chaque accès demande une comparaison. Les fabricants ont réduit ce coût, sans l'annuler.

**La base installée.** Le mécanisme n'agit que si le système d'exploitation, le compilateur (le programme qui traduit le code en instructions) et les bibliothèques l'activent. Il faut donc reprendre des chaînes de production logicielle accumulées pendant des décennies. C'est ce que le volume 1 appelle une dépendance de sentier : on reste sur l'ancien chemin parce que tout a été construit autour.

**Un plantage reste un plantage.** Arrêter un programme empêche l'intrusion, mais le service est interrompu. Dans un pacemaker ou un avion, il faut prévoir la suite.

### Conséquences et dépendances

**De quoi ça dépend.** Elle dépend du processeur, du système d'exploitation, du compilateur et des bibliothèques. Un seul maillon qui n'active pas la protection laisse une porte ouverte.

### À ne pas confondre avec

Les **langages à sûreté mémoire**, qui traitent le même problème à la source. Les deux approches sont complémentaires et progressent à des rythmes différents.

### Où en est-on à la fin de 2026

Le grand public a basculé le premier. Apple a rendu cette protection permanente sur l'iPhone 17 et l'iPhone Air, pour le noyau et plus de soixante-dix processus du système.[^f28-mie] Du côté d'Android, les Pixel ont été les premiers téléphones équipés, mais la situation est devenue confuse avec le Pixel 11 : le matériel conserve au moins une prise en charge minimale, alors que la fonction semblait avoir été retirée.[^f28-pixel]

L'approche CHERI a franchi une étape modeste mais réelle. En mars 2026, la société SCI Semiconductor a présenté les premiers exemplaires d'un microcontrôleur construit sur ce principe.[^f28-cheri] Il s'agit de petites puces pour l'embarqué, pas encore de processeurs d'ordinateur.

> ⏱ **État au 30/12/2026** — 🔬 émergent, avec un premier déploiement de masse. Protection permanente sur les iPhone récents, prise en charge inégale sur Android, premiers microcontrôleurs CHERI sortis de fabrication en 2026.
>
> 🔄 **À revoir si** une exigence réglementaire impose la sûreté mémoire sur une classe de logiciels critiques.

**Renvois** — Couche : Vérifier, calculer.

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
