---
title: Partie 12 — Choisir et diagnostiquer
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - ../index.md
---

Il reste à transformer cette compréhension en décisions. Cette partie apprend à lire une fiche technique, à choisir selon l'usage, puis à résoudre onze pannes avec la même méthode.

## 45. Lire une fiche technique (PC, écran, câble)

Une fiche technique ne ment presque jamais. Elle choisit ce qu'elle met en avant et reste discrète sur le reste. Savoir la lire consiste surtout à remarquer ce qui *manque*.

### Lire une fiche PC

Commencez par le **processeur**, en cherchant sa référence complète, avec sa génération et son suffixe. « Core 7 » ou « Ryzen 7 » ne veut rien dire seul. Sur un portable, un modèle U et un modèle HX portant le même chiffre n'ont ni la même puissance ni la même autonomie. Une recherche rapide de mesures indépendantes vaut mieux que la fréquence annoncée.

Regardez ensuite la **mémoire** : la quantité, puis la mention « soudée », souvent écrite *onboard*. Pour le **stockage**, un SSD NVMe est la norme ; demandez-vous s'il reste un emplacement libre. Un produit d'appel affiche parfois de l'*eMMC* ou de l'*UFS*, des mémoires soudées et plus lentes.

Les **connectiques** réclament le plus de patience. Combien de ports, à quels débits, et lesquels sortent la vidéo ? « 2 ports USB-C » ne répond pas à la question ; « 1 USB4 40 Gb/s avec DisplayPort et charge, 1 USB 5 Gb/s » y répond.

L'**autonomie** annoncée est mesurée dans des conditions très favorables. Retirez un tiers pour vous rapprocher de la réalité, et comparez plutôt les wattheures de la batterie. Terminez par la **réparabilité** et par la durée des mises à jour, en particulier du firmware.

> **À retenir.** Les deux pièges les plus coûteux d'une fiche de portable sont un processeur bridé pris pour un modèle puissant, et une mémoire soudée en trop petite quantité. Le second ne se corrige jamais.

### Lire une fiche écran

La **dalle** annonce les couleurs, le contraste et les angles. La **résolution** rapportée à la **taille** donne la densité, donc la vraie netteté. La **fréquence** doit être lue avec la connectique qui permet de l'atteindre : une petite note de bas de page précise souvent « 144 Hz en DisplayPort, 60 Hz en HDMI ».

Le **HDR** se juge à la luminosité réelle et à la technologie de la dalle, pas au logo. Le « contraste dynamique » en millions n'a aucune valeur ; seul le contraste *natif* se compare. Vérifiez enfin le pied réglable en hauteur, qui changera davantage vos journées que 20 Hz de plus.

**Erreur fréquente.** Lire « 4K » et « 144 Hz » et supposer que l'on aura les deux *en même temps*. Cela dépend de la version du port, du câble et parfois de la compression. On croise toujours quatre éléments : résolution, fréquence, port, câble.

### Lire une fiche câble

C'est le maillon le plus sous-estimé, et souvent le moins documenté. Une annonce qui dit seulement « câble USB-C rapide » ne dit rien. Cinq informations sont nécessaires :

1. **Le débit**, en gigabits par seconde.
2. **La puissance**, 60 ou 240 W.
3. **La vidéo**, prise en charge ou non, et jusqu'à quelle définition.
4. **La longueur**, car le haut débit et la distance s'opposent. En USB4 à 80 Gb/s, un câble passif ne dépasse guère un mètre.
5. **La certification**, avec un logo officiel et si possible un code vérifiable.

Un câble **actif** contient de l'électronique qui régénère le signal et permet d'aller plus loin. Il a parfois un sens, et certains modèles ne transportent qu'une partie des fonctions.

> **À retenir.** Pour un usage exigeant, le câble doit être *explicitement* certifié pour cet usage. Et un câble étiqueté le jour de l'achat vous épargnera un diagnostic dans deux ans.

## 46. Choisir selon l'usage

Il n'existe pas de meilleur matériel dans l'absolu. On part de l'usage réel, on repère le composant qui le limite, on y met le budget, et l'on reste raisonnable sur le reste.

| Usage | Ce qui compte en premier | Où l'on peut économiser |
|---|---|---|
| **Bureautique** | Écran confortable, 16 Go, SSD | Processeur, carte graphique |
| **Jeu** | Carte graphique, écran rapide avec VRR | Processeur haut de gamme, 64 Go de mémoire |
| **Montage vidéo** | Mémoire, encodage matériel, stockage rapide, écran calibré | Fréquence de l'écran |
| **Cybersécurité** | 32 Go ou plus, virtualisation, SSD, compatibilité x86 | Carte graphique |
| **IA en local** | Mémoire de la carte graphique | Fréquence du processeur |
| **Laboratoire à la maison** | Consommation, mémoire, stockage fiable, accès à distance | Puissance de pointe |
| **Mobilité** | Autonomie, poids, charge USB-C, solidité | Puissance brute |
| **Serveur domestique** | Fiabilité, silence, onduleur, sauvegarde | Carte graphique |

Quelques explications complètent ce tableau. En *cybersécurité*, on fait tourner plusieurs machines virtuelles à la fois, et chacune réserve sa mémoire. C'est elle qui manque en premier, bien avant le processeur. Un ordinateur ARM y pose des difficultés, puisque la plupart des machines d'entraînement sont conçues pour l'architecture x86.

Pour l'*IA en local*, un modèle de langage doit tenir entièrement dans la mémoire de la carte graphique pour répondre vite. Certaines machines à mémoire unifiée, partagée entre le processeur et la puce graphique, acceptent de très gros modèles, plus lentement.

Pour un *laboratoire*, calculez la consommation. Un ancien serveur d'entreprise gratuit qui consomme 200 W en permanence utilise environ 1 750 kWh par an, soit plusieurs centaines d'euros d'électricité. Un mini-PC à 15 W en utilise 130.

Le **reconditionné** mérite d'être envisagé systématiquement, surtout quand la mémoire neuve est chère. Un portable professionnel de trois ans est souvent plus solide et plus réparable qu'un modèle grand public neuf au même prix. Vérifiez l'état de la batterie, la présence d'un TPM 2.0 pour Windows 11, et l'absence de verrou de gestion laissé par l'ancienne entreprise.

> **À retenir.** Avant d'acheter, écrivez en une phrase ce que la machine devra faire dans trois ans. Cette phrase élimine la moitié des options, et presque tous les arguments du vendeur.

## 47. Manuel de diagnostic matériel

Une seule méthode vaut pour les onze pannes qui suivent : **changer une seule chose à la fois**, en allant du plus simple et du plus probable vers le plus complexe. Si l'on change le câble *et* le port en même temps et que tout remarche, on ne sait pas lequel était en cause, et la panne reviendra.

```mermaid
flowchart TB
  A["Décrire le symptôme exact"] --> B["Qu'est-ce qui a changé récemment ?"]
  B --> C["Lister les maillons de la chaîne"]
  C --> D["Tester le plus simple et le plus probable"]
  D --> E{"Le symptôme a-t-il changé ?"}
  E -->|non| F["Remettre en place, passer au suivant"] --> D
  E -->|oui| G["Confirmer en remettant l'ancien élément"]
  G --> H["Corriger, noter, étiqueter"]
```


Deux gestes valent de l'or. Le premier est l'**échange croisé** : on essaie l'élément suspect sur une chaîne qui fonctionne, et un élément qui fonctionne sur la chaîne suspecte. Le second est la **confirmation** : on remet l'ancien câble pour vérifier que la panne revient. Sans elle, on a peut-être seulement réveillé un faux contact.

Avant d'ouvrir une machine, on l'éteint, on débranche le câble secteur et l'on touche une partie métallique du boîtier pour évacuer l'électricité statique.

### 47.1 — PC qui ne démarre pas

**Symptômes.** Rien ne s'allume. Ou bien les ventilateurs tournent sans aucun affichage. Ou encore la machine s'allume puis s'éteint en boucle.

**Causes probables.** L'alimentation peut être en cause, par la prise, le câble ou le bloc. La mémoire mal enfoncée est la cause la plus fréquente après une intervention. Viennent ensuite la carte graphique mal détectée, un court-circuit dû à une entretoise mal placée, le bouton de façade, et un firmware trop ancien pour le processeur.

**Ordre de vérification.**

1. Tester la prise murale avec une lampe, vérifier l'interrupteur du bloc et l'enfoncement du câble.
2. Chercher des signes de vie. *Aucun signe* oriente vers l'alimentation ou un court-circuit. *Des signes sans image* orientent vers le POST.
3. Lire les diodes CPU, DRAM, VGA et BOOT, ou compter les bips et consulter le manuel.
4. Réenfoncer la mémoire jusqu'au déclic, puis essayer une seule barrette, puis l'autre.
5. Réenfoncer la carte graphique, et contrôler ses câbles d'alimentation.
6. Débrancher tout le superflu : disques secondaires, périphériques USB.
7. Réinitialiser les réglages de l'UEFI, avec le cavalier prévu ou en retirant quelques minutes la pile de la carte mère.
8. Si le processeur est plus récent que la carte, mettre le firmware à jour avec la fonction Flashback.

**Un délai trompeur.** Au premier démarrage après un changement de mémoire, une plateforme DDR5 teste et règle les barrettes. L'écran peut rester noir plusieurs minutes. On attend avant de conclure, et surtout on ne coupe pas le courant.

**Erreurs fréquentes.** Brancher l'écran sur la carte mère alors qu'une carte graphique est installée. Oublier le connecteur d'alimentation EPS du processeur. Conclure que le processeur est mort sans avoir testé la mémoire, bien plus souvent en cause.

**Solution probable.** Mémoire à réenfoncer, connecteur oublié, ou écran branché au mauvais endroit.

### 47.2 — Écran noir (PC qui semble allumé)

**Symptômes.** L'ordinateur tourne, ses voyants sont normaux, mais l'écran reste noir ou affiche « pas de signal ».

**Causes probables.** La mauvaise entrée est sélectionnée sur l'écran. Le câble est défectueux ou inadapté. L'écran est branché sur la mauvaise sortie. Ou le système affiche l'image sur un autre écran.

**Ordre de vérification.**

1. L'écran est-il allumé, et réglé sur la bonne entrée ? Beaucoup ne basculent pas d'eux-mêmes.
2. Essayer un autre câble, puis un autre port.
3. Brancher l'écran sur la carte graphique dédiée.
4. Sous Windows, appuyer sur Windows + P pour changer le mode d'affichage, puis sur Windows + Ctrl + Maj + B pour relancer le pilote graphique.
5. Croiser : l'écran sur un autre ordinateur, l'ordinateur sur un autre écran.

**Erreurs fréquentes.** Confondre un écran noir et un ordinateur qui ne démarre pas. Si l'on entend le son d'ouverture ou que le voyant du clavier réagit à la touche Verr. Maj, le système fonctionne, et seul l'affichage est en cause. Un écran qui montre le logo du fabricant puis devient noir au chargement de Windows désigne plutôt le pilote : on démarre en mode sans échec.

**Solution probable.** Une entrée mal sélectionnée, ou un câble sur la carte mère au lieu de la carte graphique.

### 47.3 — Câble HDMI/DP qui limite la résolution

**Symptômes.** La résolution maximale n'est pas proposée, ou l'image scintille et se coupe par moments en haute résolution.

**Causes probables.** Le câble n'a pas le débit nécessaire. L'un des ports est trop ancien. Un adaptateur limite la liaison. Ou le câble est trop long.

**Ordre de vérification.**

1. Relever la version du port de l'ordinateur *et* celle de l'écran. La plus faible l'emporte.
2. Chercher la certification du câble : Ultra High Speed, Ultra96, DP40, DP54 ou DP80.
3. Retirer les adaptateurs et les rallonges.
4. Essayer un câble court et certifié.
5. Contrôler la résolution choisie dans le système, et le mode de compatibilité HDMI dans le menu de l'écran.

**Erreurs fréquentes.** Croire que tous les câbles HDMI se valent. Accuser l'écran d'un scintillement, alors que le signal numérique est simplement à la limite de ce que le câble peut tenir.

**Un test simple.** Baissez la fréquence à 60 Hz ou la résolution d'un cran. Si le scintillement disparaît, la liaison manquait de débit : le câble est le premier suspect.

**Solution probable.** Un câble sous-dimensionné ou trop long, à remplacer.

### 47.4 — Écran 144 Hz bloqué à 60 Hz

**Symptômes.** Un écran rapide n'affiche que 60 images par seconde.

**Causes probables.** La fréquence n'a pas été choisie dans le système. Ou le couple formé par le câble et le port n'a pas assez de débit pour cette résolution.

**Ordre de vérification.**

1. Ouvrir les paramètres d'affichage avancés et choisir 144 Hz. C'est de loin la première cause.
2. Vérifier dans le menu de l'écran qu'aucun mode économique ne limite la fréquence.
3. Comparer le besoin et la capacité. En 1440p à 144 Hz, un HDMI 2.0 ou un DisplayPort 1.2 suffit ; en 4K à 144 Hz, il faut un DisplayPort 1.4 avec compression ou un HDMI 2.1.
4. Passer en DisplayPort.
5. Activer FreeSync ou G-Sync une fois la fréquence obtenue.

**Erreurs fréquentes.** Penser que brancher l'écran suffit. Dupliquer l'affichage vers un second écran à 60 Hz, ce qui ramène le premier à la même fréquence.

**Solution probable.** Un réglage du système ; à défaut, un câble DisplayPort convenable.

### 47.5 — USB-C qui ne charge pas (ou charge lentement)

**Symptômes.** L'appareil ne charge pas, charge lentement, ou affiche « chargeur lent ».

**Causes probables.** Le chargeur est trop faible. Le câble est limité à 60 W, ou abîmé. Le port n'accepte pas l'alimentation. Le protocole de la marque n'est pas reconnu.

**Ordre de vérification.**

1. Inspecter le port avec une lampe. Des peluches tassées au fond empêchent souvent le contact ; on les retire avec un cure-dent en bois ou en plastique, appareil éteint.
2. Lire la puissance du chargeur, *par prise* s'il en a plusieurs.
3. Vérifier le câble : mention 240 W, ou limite à 60 W.
4. Essayer chaque port USB-C de l'ordinateur, car certains n'acceptent pas la charge.
5. Se demander si la charge rapide exige le chargeur de la marque.

Un petit **testeur USB-C** à écran, inséré entre le câble et l'appareil, affiche la tension et le courant réels. Pour le prix d'un bon câble, il remplace toutes les suppositions.

**Erreurs fréquentes.** Croire que tous les câbles USB-C se valent. Alimenter un ordinateur avec un chargeur de téléphone de 30 W, alors qu'il en consomme 90 en plein travail.

**Solution probable.** Un câble limité, un port encrassé ou un chargeur trop faible.

### 47.6 — Dock qui ne sort pas la vidéo

**Symptômes.** L'USB et le réseau fonctionnent, mais aucun écran ne s'affiche, ou un seul sur deux.

**Causes probables.** Le port de l'ordinateur ne gère pas la vidéo. La station Thunderbolt est branchée sur un simple port USB-C. Le câble est un câble de charge. Ou le système ne sait pas gérer plusieurs flux.

**Ordre de vérification.**

1. Vérifier sur la fiche du modèle que le port gère le DisplayPort Alt Mode, l'USB4 ou le Thunderbolt. Essayer chaque port.
2. Remettre le câble d'origine de la station.
3. Débrancher la station du secteur une minute, puis la rebrancher : son firmware se bloque parfois.
4. Tester avec un seul écran, à une résolution basse, puis augmenter.
5. Installer le pilote DisplayLink si la station l'exige, et mettre à jour son firmware.

**Erreurs fréquentes.** Attendre deux écrans 4K rapides d'une station d'entrée de gamme. Oublier que certains processeurs, notamment sur les premiers Mac à puce Apple, n'acceptent qu'un seul écran externe.

**Solution probable.** Le bon port et le bon câble ; pour plusieurs écrans exigeants, une station Thunderbolt et un ordinateur compatible.

### 47.7 — SSD non détecté

**Symptômes.** Un SSD, souvent un M.2, n'apparaît pas après son installation.

**Causes probables.** Le type de SSD ne correspond pas à l'emplacement. Les lignes PCIe sont partagées avec un autre connecteur. Le SSD est mal enfoncé. Le disque neuf n'a pas été initialisé.

**Ordre de vérification.**

1. Regarder d'abord si le SSD apparaît dans l'*UEFI*. Cette étape sépare deux problèmes différents.
2. S'il y apparaît, ouvrir la Gestion des disques de Windows ou `lsblk` sous Linux : il faut sans doute l'initialiser et le formater.
3. S'il n'y apparaît pas, comparer son type, SATA ou NVMe, avec ce qu'accepte l'emplacement.
4. Lire le tableau de partage des lignes dans le manuel.
5. Éteindre, retirer le SSD, le réinsérer en biais jusqu'au fond, puis le rabattre et le visser.
6. L'essayer dans un autre emplacement, ou dans un boîtier USB.

**Un cas particulier.** Pendant l'installation de Windows, certains portables ne montrent aucun disque. Le contrôleur est en mode RAID ou Intel VMD, et il manque un pilote, à fournir sur la clé d'installation.

**Erreurs fréquentes.** Acheter un M.2 SATA pour un emplacement réservé au NVMe. Oublier que ce nouveau SSD a pu désactiver deux ports SATA. Et surtout initialiser un disque qui contenait *déjà* des données : cette opération les rend inaccessibles.

**Solution probable.** Un disque neuf à initialiser, un mauvais type de M.2 ou un conflit de lignes.

### 47.8 — Ethernet bloqué à 100 Mb/s ou 1 Gb/s

**Symptômes.** La liaison filaire plafonne très en dessous de ce que l'on attend.

**Causes probables.** Une paire est coupée. Le câble est trop ancien. Un port ou une carte est limité. La vitesse a été fixée à la main.

**Ordre de vérification.**

1. Lire la vitesse *négociée* : dans l'état de la connexion sous Windows, ou avec `ethtool eth0` sous Linux.
2. Relever la vitesse maximale de chaque maillon : carte, câble, commutateur, box.
3. Changer le câble. À 1 Gb/s, Ethernet utilise les quatre paires ; à 100 Mb/s, deux suffisent. Une liaison tombée à 100 Mb/s trahit donc souvent une paire coupée.
4. Changer de port sur le commutateur.
5. Rétablir la négociation automatique si quelqu'un l'a désactivée.
6. Mesurer dans le réseau local avec `iperf3`, pour ne pas confondre la liaison et la connexion à Internet.

**Erreurs fréquentes.** Accuser l'opérateur. Confondre les mégabits et les mégaoctets : 112 Mo/s correspondent bien à une liaison de 1 Gb/s en pleine forme.

**Solution probable.** Un câble endommagé ; sinon, une carte ou un commutateur limité.

### 47.9 — Wi-Fi lent

**Symptômes.** Le débit est faible, instable, ou s'effondre quand on s'éloigne.

**Causes probables.** La distance et les murs, une bande encombrée, un canal partagé avec les voisins, un appareil ancien, ou une seule borne pour une trop grande surface.

**Ordre de vérification.**

1. Mesurer en *filaire*. Si c'est lent aussi, le Wi-Fi n'est pas en cause.
2. Mesurer tout près de la box, puis loin. Lent partout, c'est un réglage ou un encombrement ; lent seulement loin, c'est la couverture.
3. Vérifier la bande utilisée : 5 ou 6 GHz de près, 2,4 GHz en dernier recours.
4. Vérifier la génération des *deux* côtés. Un téléphone Wi-Fi 5 ne profite pas d'une box Wi-Fi 7.
5. Observer les canaux des voisins avec une application d'analyse, et en choisir un autre.
6. Placer la box en hauteur, au centre, hors d'un meuble fermé et loin d'un gros objet métallique.
7. Ajouter une borne reliée en Ethernet, ou un système maillé.

**Erreurs fréquentes.** Confondre un Wi-Fi lent et un Internet lent. Empiler des répéteurs : un répéteur simple reçoit et renvoie sur la même bande, ce qui divise le débit par deux environ.

**Solution probable.** Un changement de bande, un meilleur emplacement ou une seconde borne câblée.

### 47.10 — Surchauffe

**Symptômes.** Les ventilateurs s'emballent, la machine ralentit après quelques minutes, ou s'éteint d'un coup sans message.

**Causes probables.** De la poussière, une pâte thermique sèche, des aérations bouchées, un ventilateur arrêté, ou un programme qui occupe le processeur en permanence.

**Ordre de vérification.**

1. Ouvrir le gestionnaire des tâches. Un processus inconnu qui utilise 90 % du processeur au repos peut être une mise à jour, un logiciel bloqué, ou un mineur de cryptomonnaie installé à votre insu.
2. Mesurer les températures et les fréquences au repos, puis en charge, avec HWiNFO ou `sensors` sous Linux.
3. Vérifier que chaque ventilateur tourne.
4. Dépoussiérer à l'air sec, machine éteinte, ventilateurs bloqués.
5. Dégager les entrées d'air ; poser un portable sur une surface dure.
6. Refaire la pâte thermique sur une machine âgée.

**Erreurs fréquentes.** Remplacer un ordinateur « trop vieux » qui n'avait besoin que d'un nettoyage. Utiliser un portable sur une couette, qui bouche ses aérations.

**Solution probable.** Un nettoyage, puis une pâte neuve si cela ne suffit pas.

### 47.11 — Batterie qui se vide même branchée

**Symptômes.** Un portable branché perd de la charge, ou n'en gagne que très lentement pendant le travail.

**Causes probables.** Le chargeur fournit moins que la machine ne consomme. Le câble limite la puissance. Le port n'accepte pas l'alimentation. La batterie est en fin de vie.

**Ordre de vérification.**

1. Comparer la puissance du chargeur d'origine et celle du chargeur utilisé. Un portable de jeu peut demander 200 W ; un bloc de 65 W ne suivra pas.
2. Vérifier le câble et le port, comme à la [section 47.5](#475-usb-c-qui-ne-charge-pas-ou-charge-lentement).
3. Faire le test décisif : laisser la machine au repos une demi-heure. Si la charge remonte au repos et descend en plein effort, il s'agit d'un *sous-dimensionnement*, pas d'une panne.
4. Consulter l'état de la batterie, et regarder si le châssis se déforme. En cas de gonflement, on arrête tout et l'on applique le [chapitre 40](../10-partie-10-energie-chargeurs-batteries-protection.md#40-batteries-lithium-ion).
5. Contrôler qu'une limite de charge à 80 % n'est pas simplement active.

**Erreurs fréquentes.** Croire à une panne quand la batterie s'arrête à 80 %, alors que c'est un réglage. Utiliser un petit bloc universel sur une machine puissante.

**Solution probable.** Un chargeur de la bonne puissance et un câble de 240 W ; sinon, une batterie à remplacer.

## Conclusion : la culture matérielle en deux idées

> **1. Connecteur, câble et protocole sont trois choses distinctes.**
>
> **2. La performance réelle d'une chaîne est celle de son maillon le plus faible.**

Vous pouvez maintenant répondre à toutes ces questions, et chaque réponse tient dans l'une de ces deux phrases.

- *Pourquoi ce câble USB-C ne charge-t-il pas mon ordinateur ?* Le câble ou le port ne transporte pas assez de puissance.
- *Pourquoi mon écran 144 Hz reste-t-il à 60 Hz ?* Un réglage, un câble ou un port le limite.
- *Pourquoi « HDMI 2.1 » ne garantit-il pas la 4K à 120 Hz ?* La norme autorise une prise en charge partielle, et le câble doit suivre.
- *Pourquoi mon chargeur de 240 W ne délivre-t-il que 60 W ?* L'appareil et le câble participent à la décision.
- *Pourquoi un disque disparaît-il quand j'ajoute un SSD ?* Ils partageaient les mêmes lignes.
- *Pourquoi mon Gigabit est-il tombé à 100 Mb/s ?* Une paire du câble est coupée.

Une troisième idée s'est ajoutée en chemin : *protéger d'une panne n'est pas protéger de tout*. Un RAID n'est pas une sauvegarde, un onduleur n'est pas un parafoudre universel, et un disque chiffré dans une machine allumée n'est pas à l'abri.

La suite se joue avec les mains. Démontez une vieille machine, étiquetez vos câbles, mesurez une liaison, remplacez une barrette. Et chaque fois qu'« en théorie, cela devrait marcher », revenez aux deux principes : la réponse s'y trouve presque toujours.

## Dans cette partie

- [Annexes](01-annexes.md)
