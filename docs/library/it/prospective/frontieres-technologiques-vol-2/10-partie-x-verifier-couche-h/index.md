---
title: Partie X — Vérifier (couche H)
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
---

*Chapitres 28 à 30 — 15 fiches*

**La question de cette partie : comment savoir qu'une machine est bien celle qu'elle prétend être, qu'elle fait bien ce qu'elle prétend faire, et que ce qu'elle produit est authentique ?**

Quand vous achetez un médicament, vous ne l'analysez pas. Vous vous fiez à une boîte scellée, à un numéro de lot, à une pharmacie, à une autorité qui a contrôlé le fabricant. Aucune de ces garanties n'est absolue, mais chacune rend la fraude plus difficile et l'erreur plus visible. La couche *Vérifier* rassemble les équivalents techniques de cette boîte scellée, de ce numéro de lot et de cette autorité, appliqués aux machines, aux logiciels, aux données et aux robots.

Elle ne produit rien par elle-même. Un ordinateur sans mécanisme de vérification calcule aussi vite qu'un autre. Mais personne ne lui confiera un paiement, un dossier médical ou un volant. C'est pourquoi cette couche arrive en dernier dans les projets et décide souvent de leur sort.

## Ce que vous allez trouver ici

### 1. Ancrer la confiance dans la matière (chapitre 28)

Un logiciel peut mentir sur lui-même, puisqu'il suffit de le modifier. On cherche donc un point d'appui plus difficile à falsifier : une puce.

- **La racine de confiance matérielle** est un petit composant électronique qui garde un secret impossible à lire de l'extérieur. L'ordinateur s'en sert pour prouver son identité et pour contrôler, au démarrage, que ses propres programmes n'ont pas été modifiés. La puce de votre carte bancaire en est une.
- **L'environnement d'exécution de confiance** est une pièce fermée à clé à l'intérieur du processeur. Un programme y travaille sur des données que personne d'autre ne peut lire, pas même l'administrateur de la machine.
- **L'attestation** est le certificat que produit la machine pour décrire son état : « voici le matériel que je suis et les programmes que j'ai chargés ». Un tiers éloigné peut le contrôler avant de lui envoyer une donnée.
- **La sûreté mémoire matérielle** est un garde-fou intégré au processeur. Il arrête un programme qui tente de lire ou d'écrire dans une zone de mémoire qui n'est pas la sienne, ce qui est le point de départ de très nombreux piratages.

### 2. Produire des garanties par les mathématiques (chapitre 29)

- **La cryptographie post-quantique** remplace les méthodes de chiffrement qu'un futur ordinateur quantique pourrait casser par d'autres, censées lui résister.
- **La crypto-agilité** est la capacité à changer de méthode de chiffrement sans reconstruire tout le système, comme on change une serrure sans changer la porte.
- **Le chiffrement homomorphe et le calcul multipartite** permettent de calculer sur des données qui restent secrètes pendant tout le calcul.
- **La preuve à divulgation nulle** démontre qu'une affirmation est vraie sans livrer l'information qui la justifie : prouver que l'on est majeur sans donner sa date de naissance.
- **La provenance des contenus** attache à une photo, une vidéo ou un texte l'histoire vérifiable de sa création et de ses modifications.
- **L'identité machine** donne à un serveur, à un objet connecté ou à un agent d'IA l'équivalent d'une pièce d'identité, avec des droits et une date d'expiration.

### 3. Garantir le comportement d'une machine qui décide (chapitre 30)

- **L'architecture de sûreté** entoure un système imprévisible, comme un robot piloté par une IA, d'un dispositif simple et prévisible capable de l'arrêter.
- **La détection de sortie de domaine** reconnaît le moment où la machine se trouve dans une situation pour laquelle elle n'a pas été préparée.
- **La vérification formelle** démontre par un raisonnement mathématique qu'un programme respecte une règle dans tous les cas possibles, et pas seulement dans ceux que l'on a essayés.
- **Le dossier de sûreté** est le document qui rassemble l'affirmation « ce système est assez sûr », les arguments et les preuves, pour qu'un tiers puisse les contester.
- **La dégradation maîtrisée** consiste à prévoir comment continuer en mode réduit quand une partie du système tombe en panne.

## Les deux contraintes qui commandent tout

**La sécurité mathématique repose sur des paris solides, pas sur des impossibilités.** Aucune loi de la physique n'empêche de casser un chiffrement. On sait seulement que toutes les méthodes connues demanderaient un temps absurde. Cette difficulté a résisté à des décennies de recherche publique, ce qui est rassurant. Elle reste une hypothèse. Le jour où elle tombe, le problème n'est pas d'écrire un nouveau logiciel : il faut remplacer la méthode dans des milliards de cartes, de routeurs, de voitures et d'automates déjà installés.

**On ne peut pas essayer toutes les situations du monde réel.** Une calculatrice reçoit des nombres : on peut raisonner sur l'ensemble de ce qui peut lui arriver. Une voiture autonome reçoit une rue, avec ses reflets, ses déguisements de carnaval et ses matelas tombés d'un camion. Aucune liste ne couvre ces cas. Il faut donc remplacer l'essai exhaustif par autre chose : une garantie statistique, une surveillance pendant l'utilisation, ou une limitation stricte des conditions d'emploi.

## De quoi cette couche dépend, et pourquoi

**Des semi-conducteurs.** Les secrets sont gardés dans des puces, et les contrôles sont exécutés par des puces. Si la fabrication de la puce est compromise, ou si son plan contient une erreur, tout ce qui s'appuie dessus hérite du problème. Le semi-conducteur est expliqué depuis le début dans [les bases de la couche Calculer](../03-partie-iii-calculer-couche-b/01-les-bases-pour-comprendre-la-couche-calculer.md).

**Du calcul.** Chiffrer, signer et vérifier demandent des opérations. Pour un ordinateur récent, elles sont presque gratuites. Pour un capteur alimenté par une pile, elles peuvent décider de l'autonomie. Certaines techniques de cette partie, comme le chiffrement homomorphe, multiplient le travail par mille ou davantage, et c'est leur principal défaut.

**De la normalisation.** Une garantie n'est utile que si l'autre partie sait la vérifier. Votre navigateur reconnaît le certificat d'un site japonais parce que les deux suivent le même format, écrit noir sur blanc dans une norme. Sans accord commun, chaque fabricant produit des preuves que lui seul comprend. Rédiger une norme prend des années, parce qu'il faut mettre d'accord des concurrents et des États.

**Des institutions.** Une preuve technique ne devient une autorisation que si une autorité l'accepte. L'agence qui certifie les avions, celle qui homologue les voitures, l'assureur qui couvre un robot : ces organisations avancent au rythme des textes, des procès et des accidents, beaucoup plus lentement que les laboratoires.

## Ce que cette couche rend possible

Elle permet de payer sur un site inconnu, d'installer une mise à jour sans craindre qu'elle ait été remplacée en route, de confier un traitement à un hébergeur sans lui livrer ses données, de laisser deux machines conclure un échange sans intervention humaine, et d'obtenir le droit de faire rouler un véhicule sans conducteur. Elle rend aussi un risque assurable : un assureur ne couvre que ce qu'il sait évaluer.

## Ce qui a bougé en cinq ans, et ce qui n'a pas bougé

Les premières normes de chiffrement résistant au calcul quantique ont été publiées et la migration a commencé. Les agents logiciels ont fait apparaître une nouvelle catégorie d'identités à gérer. Le marquage des contenus générés par IA est passé du laboratoire à l'obligation légale dans l'Union européenne. Les autorités ont commencé à écrire des règles pour les systèmes qui apprennent.

En revanche, **une signature atteste toujours l'origine et l'intégrité, jamais la véracité**. Un thermomètre piraté peut signer correctement une température fausse : la donnée est authentique, et elle est fausse. Une certification porte toujours sur une version précise d'un produit, et mettre à jour un système certifié reste long et coûteux.

## L'erreur la plus fréquente dans ce domaine

Il s'agit en fait de deux confusions.

**Confondre authenticité et véracité.** « Ce document vient bien du ministère » et « ce document dit vrai » sont deux affirmations différentes. La technique établit la première.

**Confondre sûreté et sécurité.** La **sûreté** protège contre l'accident : une pièce s'use, un capteur tombe en panne, un opérateur se trompe. La **sécurité** protège contre un adversaire qui cherche la faille. La différence est profonde. Deux freins indépendants ont très peu de chances de lâcher le même jour par hasard. Un saboteur, lui, coupera les deux.

![Au centre, une chaîne de confiance : racine matérielle, attestation, signature, provenance, authenticité. Elle s'arrête avant la question « est-ce vrai ? ». De part et d'autre, la sûreté et la sécurité.](../../../../assets/frontieres-technologiques-vol-2-couche-h-verifier.svg)

*La chaîne de confiance établit d'où vient une donnée. Elle ne dit pas si cette donnée est exacte.*

---

## Dans cette partie

- [Les bases pour comprendre la couche Vérifier](01-les-bases-pour-comprendre-la-couche-verifier.md)
- [Chapitre 28 — Le matériel comme racine de confiance](02-chapitre-28-le-materiel-comme-racine-de-confiance.md)
- [Chapitre 29 — Cryptographie et confiance émergentes](03-chapitre-29-cryptographie-et-confiance-emergentes.md)
- [Chapitre 30 — Sûreté des systèmes autonomes](04-chapitre-30-surete-des-systemes-autonomes.md)
- [Clôture de la couche Vérifier](05-cloture-de-la-couche-verifier.md)
