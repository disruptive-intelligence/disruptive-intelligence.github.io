---
title: Partie 2 — Composants internes d'un PC
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Ouvrir un ordinateur impressionne la première fois. On y trouve pourtant toujours les mêmes éléments, reliés à une grande plaque. Cette partie les prend un par un, avec ce qu'ils font, ce qui les rend compatibles et ce qui les fait tomber en panne.

## 3. Vue d'ensemble et chaîne de démarrage

Le **processeur** calcule et coordonne. La **mémoire vive** garde sous la main ce qu'il manipule en ce moment ; elle est très rapide, mais s'efface à l'extinction. Le **stockage** conserve durablement le système, les programmes et les fichiers ; il est plus lent. La **carte graphique** effectue en parallèle une immense quantité de petits calculs, pour afficher des images ou faire tourner une intelligence artificielle.

Tout cela repose sur la **carte mère**, qui relie les composants entre eux. L'**alimentation** leur fournit du courant continu. Le **refroidissement** évacue la chaleur, et le **boîtier** organise l'ensemble et la circulation d'air. Enfin, le **firmware** met la machine en route avant l'arrivée du système d'exploitation.

On compare souvent l'ensemble à une cuisine. Le processeur est le cuisinier, la mémoire est le plan de travail, le stockage est la réserve. Un cuisinier rapide avec un plan de travail minuscule passe son temps à faire des allers-retours vers la réserve. C'est exactement ce que vit un ordinateur qui manque de mémoire.

![Carte mère vue de dessus, avec son support de processeur, ses emplacements mémoire et ses dissipateurs](../../../assets/materiel-informatique-connectique-carte-mere.webp)

*Une carte mère au format ATX. En haut, le support du processeur et, à sa droite, les emplacements de mémoire ; en bas, les emplacements d'extension. Image : Jacek Halicki, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:2023_P%C5%82yta_g%C5%82%C3%B3wna_Asus_ROG_STRIX_Z690-A_GAMING_WIFI.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

### La chaîne de démarrage (essentielle pour diagnostiquer)

Un ordinateur s'allume toujours dans le même ordre. Le connaître permet de savoir *à quelle étape* il s'arrête, donc où chercher.

1. **L'alimentation** reçoit l'ordre de démarrer, établit les tensions, puis signale à la carte mère qu'elles sont stables. Ce signal s'appelle *Power Good*.
2. **Le firmware UEFI** s'exécute depuis une puce de la carte mère.
3. **Le POST**, pour *Power-On Self-Test*, vérifie le processeur, la mémoire et l'affichage. Une erreur se manifeste par des bips, un code, ou l'une des quatre petites diodes marquées CPU, DRAM, VGA et BOOT.
4. **La recherche du support de démarrage** commence : disque, clé USB ou réseau.
5. **Le chargeur de démarrage** est lancé, puis il charge le système d'exploitation.

```mermaid
flowchart TB
  A["Alimentation"] -->|rien ne s'allume| X1["Prise, bloc, court-circuit"]
  A --> B["Firmware UEFI"] --> C["POST : processeur, mémoire, affichage"]
  C -->|ventilateurs, pas d'image| X2["Mémoire, carte graphique, écran"]
  C --> D["Support de démarrage"]
  D -->|« aucun disque amorçable »| X3["Disque absent ou mauvais ordre"]
  D --> E["Système d'exploitation"]
  E -->|écran bleu, redémarrages| X4["Pilote, système, mémoire, disque"]
```


> **À retenir.** Si les ventilateurs tournent et que rien ne s'affiche, le problème se situe presque toujours *avant* le système d'exploitation : une barrette de mémoire mal enfoncée, une carte graphique mal détectée, un écran ou un câble. Réinstaller Windows n'y changerait rien. Les diodes de la carte mère sont alors votre meilleur indice.

## 4. Le processeur (CPU) : socket, cœurs, architecture

### Les notions de performance

Un processeur contient plusieurs **cœurs**, autant d'unités de calcul indépendantes. Plus il y en a, plus il traite de tâches en parallèle, à condition que le logiciel sache les répartir. Avec le *SMT*, appelé Hyper-Threading chez Intel, un cœur peut faire avancer deux fils d'exécution, ou **threads**, à la fois. Cela occupe ses temps morts, sans doubler sa puissance. Les puces récentes mélangent aussi des cœurs performants et des cœurs économes, et Intel a d'ailleurs retiré l'Hyper-Threading de certaines gammes.

La **fréquence**, en gigahertz, indique le nombre de cycles par seconde. Elle ne se compare qu'à architecture égale, car ce qui compte est aussi le travail accompli à chaque cycle, appelé **IPC**. Le **cache** est une petite mémoire ultrarapide gravée dans le processeur, organisée en trois niveaux nommés L1, L2 et L3, du plus petit et rapide au plus grand. Il lui évite des allers-retours vers la mémoire vive ; certains modèles destinés au jeu doivent l'essentiel de leur avance à un cache très généreux. Le **TDP**, exprimé en watts, donne une idée de la chaleur à évacuer. La consommation réelle en pointe le dépasse souvent nettement.

L'**architecture** désigne le langage que comprend la puce. Le monde du PC et du serveur utilise surtout le **x86**, celui d'Intel et d'AMD. Les téléphones, les Mac récents, certains portables Windows et une part croissante des serveurs du cloud utilisent **ARM**, très efficace sur le plan énergétique. Un logiciel écrit pour l'un doit être recompilé ou traduit pour l'autre. Vérifiez donc, avant d'acheter un portable ARM, que vos pilotes et vos outils spécialisés existent, en particulier pour la virtualisation et les logiciels de sécurité.

### Socket : le point de compatibilité n°1

Le **socket** est l'emplacement où le processeur se pose sur la carte mère. La correspondance doit être *exacte*. Un processeur AMD AM5 n'entre pas dans une carte AM4, et un Intel LGA 1700 ne va pas sur une carte LGA 1851. Le socket détermine aussi, le plus souvent, la génération de mémoire utilisable : l'AM5 impose la DDR5.

Les deux fabricants n'ont pas la même politique. AMD a annoncé qu'il prolongerait l'AM5 jusqu'en 2029, ce qui permet de changer de processeur sans changer de carte. Intel renouvelle ses sockets plus souvent : le LGA 1954 doit succéder au LGA 1851 avec la génération Nova Lake, désormais attendue en 2027. Si vous comptez faire évoluer la machine, ce critère compte autant que la performance du jour.

![Gros plan sur un support de processeur LGA 1700 ouvert](../../../assets/materiel-informatique-connectique-socket.webp)

*Un support LGA 1700. Les contacts, fins et fragiles, se trouvent sur la carte mère et non sous le processeur. Image : Jacek Halicki, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:2023_Podstawka_LGA_1700.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Erreur fréquente.** Comparer deux processeurs sur leur seule fréquence. Un cœur récent à 2,8 GHz dépasse souvent un ancien à 3,5 GHz, parce qu'il fait davantage de travail par cycle. Le nom commercial trompe tout autant : un « Core 7 » d'entrée de gamme peut être plus lent qu'un « Core 5 » d'une autre série. On compare des mesures indépendantes, sur l'usage que l'on a.

### Bridage thermique (throttling)

Quand il chauffe trop, le processeur réduit de lui-même sa fréquence pour se protéger. C'est le **bridage thermique**. Un ordinateur rapide au début puis poussif après quelques minutes d'effort souffre très souvent d'un refroidissement insuffisant, et non d'un processeur trop faible.

**Cas concret.** Un portable démarre vite, puis ralentit après dix minutes de visioconférence. On mesure la température : elle touche la limite, et la fréquence chute au même moment. Le ventilateur est encrassé et la pâte thermique a séché. Un nettoyage et une pâte neuve lui rendent sa vitesse, sans rien remplacer d'autre.

**Cas concret : quand le processeur lui-même est en cause.** En 2024, Intel a reconnu que des processeurs de bureau de 13e et 14e générations recevaient dans certains cas une tension trop élevée, ce qui les dégradait peu à peu et provoquait des plantages. Le remède était une mise à jour du microcode, livrée avec le firmware de la carte mère, et une extension de garantie. Elle prévenait la dégradation, mais ne réparait pas une puce déjà abîmée. La leçon est double : une panne aléatoire peut venir du processeur, et un firmware à jour est aussi une question de fiabilité.

## 5. Carte mère : chipset, VRM, lignes PCIe

Une carte mère ne rend pas l'ordinateur plus rapide. Elle décide *ce que l'on peut y brancher*, et *avec quelle stabilité*.

Le **chipset** est son gestionnaire de trafic. Il détermine le nombre de ports, les prises USB rapides, une partie des lignes PCIe et la possibilité de surcadencer le processeur. Chez AMD, un X870 offre davantage qu'un A620 ; chez Intel, un Z890 davantage qu'un H810. Le modèle d'entrée de gamme suffit pourtant à beaucoup d'usages.

Le **VRM** est le circuit qui transforme le 12 V de l'alimentation en une tension basse, précise et stable, autour de 1 V, dont le processeur a besoin. De bons VRM répartissent le courant entre plusieurs circuits, appelés *phases*, et portent un dissipateur. Bien refroidis, ils tiennent la charge pendant des heures. Des VRM faibles brident un processeur puissant ou le rendent instable. C'est un point souvent ignoré à l'achat, et la raison pour laquelle on ne pose pas un processeur haut de gamme sur la carte la moins chère.

Le reste se voit à l'œil nu : les emplacements de mémoire, les connecteurs PCIe et M.2, la grande prise ATX à 24 broches, la prise EPS du processeur, les connecteurs des ventilateurs et ceux de la façade.

Une configuration cohérente se vérifie en quatre points :

1. **Le processeur et le socket** correspondent exactement.
2. **Le processeur et le chipset** sont compatibles, et le firmware est assez récent pour reconnaître un processeur sorti après la carte.
3. **La mémoire** est de la bonne génération. DDR4 et DDR5 ne se mélangent pas, et leurs emplacements sont physiquement différents.
4. **La carte graphique** dispose d'un emplacement PCIe, d'une alimentation suffisante et de la place nécessaire dans le boîtier.

**Erreur fréquente.** On achète un processeur récent et une carte mère du bon socket, mais fabriquée avant lui. Le firmware d'usine ne le reconnaît pas, et l'ordinateur ne démarre pas. Certaines cartes possèdent une fonction **BIOS Flashback**, qui met le firmware à jour depuis une clé USB, sans processeur. Vérifiez sa présence *avant* l'achat.

## 6. PCIe en profondeur : lignes, versions, partage

Le **PCI Express**, ou PCIe, est la route qui relie le processeur aux composants rapides : carte graphique, SSD NVMe, carte réseau, contrôleur de stockage. C'est une notion centrale, et souvent mal comprise.

### Lignes (lanes) et largeur de slot

Une **ligne** PCIe est une voie de communication à double sens. Les emplacements se nomment d'après leur nombre de lignes. Un x1 convient à une carte son ou à une petite carte réseau. Un x4 est l'usage typique d'un SSD NVMe. Un x8 ou un x16 accueille une carte graphique ou une carte très rapide.

La *taille* d'un emplacement ne dit pas combien de lignes y sont réellement câblées. Un connecteur long comme un x16 peut n'être branché qu'en x4. Les manuels l'écrivent « x16 (mode x4) ».

### Versions et débit (le débit double à chaque génération)

| Version | Débit par ligne, dans chaque sens | En x4 | En x16 | Où la rencontre-t-on ? |
|---|---|---|---|---|
| PCIe 3.0 | Environ 1 Go/s | 4 Go/s | 16 Go/s | Machines d'avant 2020, entrée de gamme |
| PCIe 4.0 | Environ 2 Go/s | 8 Go/s | 32 Go/s | Très courant |
| PCIe 5.0 | Environ 4 Go/s | 16 Go/s | 64 Go/s | Haut du marché grand public |
| PCIe 6.0 | Environ 8 Go/s | 32 Go/s | 128 Go/s | Centres de données |
| PCIe 7.0 | Environ 16 Go/s | 64 Go/s | 256 Go/s | Norme publiée en juin 2025, produits à venir |

La norme avance bien plus vite que les produits. Le PCIe 7.0 a été publié en juin 2025[^m6-pcie7], alors que les ordinateurs vendus en 2026 s'arrêtent au 5.0. Pour un achat, il n'y a donc rien à attendre.

Les versions sont compatibles entre elles, dans les deux sens. Une carte PCIe 4.0 fonctionne dans un emplacement 3.0, au débit du plus lent des deux. C'est encore le maillon faible. En pratique, une carte graphique perd peu en descendant d'une génération, sauf si elle manque de mémoire ou n'utilise que huit lignes.

### Le partage des lignes : le piège qui ralentit un SSD

Un processeur grand public n'offre qu'une petite trentaine de lignes au plus. Le reste passe par le chipset, relié au processeur par un lien lui-même limité. Le fabricant doit donc faire des choix, et beaucoup de cartes *partagent* des lignes entre plusieurs connecteurs.

```mermaid
flowchart TB
  P["Processeur"] -->|x16, ou x8 si M.2 n° 2 occupé| G["Carte graphique"]
  P -->|x4| S1["SSD M.2 n° 1"]
  P -.->|lignes prises à la carte graphique| S2["SSD M.2 n° 2"]
  P -->|un seul lien partagé| C["Chipset"]
  C --> S3["SSD M.2 n° 3"]
  C --> R["Carte réseau"]
  C --> U["USB, SATA, son"]
```


**Erreur fréquente.** On ajoute un SSD dans le deuxième emplacement M.2, et la carte graphique passe de x16 à x8. Ou bien deux ports SATA cessent de fonctionner. Ce n'est pas une panne : l'emplacement utilise des lignes prises ailleurs. Le manuel contient un tableau de ce partage. C'est *la* page à lire avant d'ajouter un composant.

**Cas concret.** Dans un petit serveur personnel, on ajoute une carte réseau à 10 Gb/s, et les performances du SSD principal s'effondrent. Les deux dépendaient des mêmes lignes. On déplace l'un des deux vers un emplacement indépendant, d'après le tableau du manuel, et tout revient à la normale.

## 7. La mémoire vive (RAM)

La mémoire vive garde ce que le processeur manipule maintenant. Quand elle est pleine, le système déplace des données vers le stockage, bien plus lent, et tout l'ordinateur ralentit.

![Barrette de mémoire DDR5 au format SO-DIMM](../../../assets/materiel-informatique-connectique-ram.webp)

*Une barrette DDR5 au format SO-DIMM, celui des ordinateurs portables. L'encoche empêche de l'insérer dans un emplacement d'une autre génération. Image : ITEagle Europe - Sebastiaan Broekhoven, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kingston_FURY_Impact_DDR5_SO-DIMM_Laptop_Memory_32GB_Module_-_front_view.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Les **générations** ne sont pas compatibles entre elles. La DDR3 a disparu des machines neuves, la DDR4 équipe encore beaucoup de parcs, la DDR5 s'est imposée dans les ordinateurs récents. L'encoche n'est pas au même endroit et la tension diffère : une barrette DDR5 n'entre pas dans un emplacement DDR4. Le format varie aussi : **DIMM** pour les ordinateurs de bureau, **SO-DIMM**, plus court, pour les portables. Un format plus récent, le **CAMM2**, permet à un portable d'avoir une mémoire à la fois rapide et remplaçable.

La **vitesse** s'exprime en MT/s, pour millions de transferts par seconde. Les fiches parlent par habitude de MHz, à tort : la DDR transfère deux fois par cycle, si bien qu'une mémoire « 3200 MHz » fonctionne avec une horloge à 1600 MHz. La **latence CAS**, notée CL, mesure la réactivité en nombre de cycles. À vitesse égale, plus elle est basse, mieux c'est.

Le **double canal**, ou *dual channel*, fait travailler deux barrettes en parallèle et double la bande passante. L'effet est très visible quand la puce graphique est intégrée au processeur, puisqu'elle se sert de la même mémoire.

Les profils **XMP** et **EXPO** permettent d'atteindre la vitesse inscrite sur la boîte. Sans les activer dans l'UEFI, une mémoire vendue pour 6000 MT/s fonctionne à une vitesse standard plus basse, souvent 4800. Ces profils dépassent la norme de base : en cas d'instabilité, les désactiver est l'un des premiers tests à faire.

L'**ECC**, enfin, détecte et corrige les erreurs à la volée. On l'emploie dans les serveurs et les stations de travail, où une erreur silencieuse corromprait une base de données ou un calcul. Il faut un processeur et une carte mère compatibles. Attention à une confusion fréquente : toutes les puces DDR5 corrigent certaines erreurs *en interne*, mais cela ne protège pas le trajet jusqu'au processeur. Ce n'est pas de l'ECC au sens habituel.

**Combien en faut-il ?** Huit gigaoctets sont devenus justes pour un poste de bureau. Seize conviennent à la plupart des usages, trente-deux au montage, au développement ou aux machines virtuelles, et davantage à un laboratoire. La *quantité* passe avant la vitesse : 16 Go ordinaires valent mieux que 8 Go très rapides.

**Un contexte à connaître.** Depuis la fin de 2025, les fabricants de mémoire réservent une part croissante de leur production aux centres de données consacrés à l'intelligence artificielle. Les prix ont fortement augmenté, et un comparateur de prix allemand relevait encore des records pour les kits DDR5 en décembre 2026[^m7-prix]. Cela change les calculs : prolonger une machine, récupérer des barrettes d'occasion ou acheter d'emblée la bonne quantité sont redevenus des décisions importantes. C'est encore plus vrai quand la mémoire est soudée.

**Erreur fréquente.** Mélanger des barrettes de vitesses ou de marques différentes. Le système aligne tout sur la plus lente, ou devient instable. Pour une évolution sûre, on remplace l'ensemble par un kit assorti. Si le budget ne le permet pas, on ajoute une barrette aussi proche que possible, puis on lance un test de mémoire complet, avec MemTest86 par exemple.

## 8. Le stockage (HDD, SSD SATA, NVMe, M.2)

| Type | Technologie | Vitesse typique | Usage |
|---|---|---|---|
| **HDD** | Plateaux magnétiques en rotation | 100 à 300 Mo/s | Gros volumes, archives, sauvegardes |
| **SSD SATA** | Mémoire flash, ancienne interface | Environ 550 Mo/s | Moderniser une vieille machine |
| **SSD NVMe** | Mémoire flash sur lignes PCIe | 3 500 à plus de 14 000 Mo/s | Système, jeux, montage, machines virtuelles |

Le **disque dur** déplace physiquement une tête de lecture au-dessus de plateaux qui tournent. Il est imbattable pour le prix au téraoctet, mais lent dès qu'il faut lire beaucoup de petits fichiers dispersés, et il craint les chocs. Le **SSD** n'a aucune pièce mobile. Il atteint n'importe quelle donnée presque instantanément, et c'est cette réactivité, plus que le débit, qui transforme un vieil ordinateur.

![Disque dur ouvert montrant le plateau et le bras de lecture](../../../assets/materiel-informatique-connectique-hdd.webp)

*L'intérieur d'un disque dur : le plateau tourne pendant que le bras se déplace juste au-dessus de sa surface, sans la toucher. Image : Zzubnik, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Open_hard-drive.jpg), domaine public.*

**M.2 n'est pas une vitesse.** C'est un *format*, une fine barrette que l'on visse sur la carte mère. Un SSD M.2 peut être SATA ou NVMe, et la forme ne le dit pas clairement. Placé dans un emplacement qui n'accepte que l'autre type, il ne sera pas détecté. Revoilà la distinction entre connecteur et protocole. La longueur compte aussi : 2280 signifie 22 mm de large et 80 mm de long, et certains portables n'acceptent que du 2230.

![Deux SSD au format M.2 de longueurs et d'encoches différentes](../../../assets/materiel-informatique-connectique-m2.webp)

*Deux SSD M.2 : à gauche un modèle NVMe court, à droite un modèle plus long à deux encoches. Le format est le même, les encoches et la longueur diffèrent. Image : User5515, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:256GB_2230_NVME_SSD_%2B_256GB_NGFF_SSD.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

### Endurance de la flash

Une cellule de mémoire flash peut stocker un ou plusieurs bits. Plus elle en stocke, moins elle coûte, mais plus elle est lente à écrire et moins elle supporte de réécritures. La **SLC** en stocke un, la **MLC** deux, la **TLC** trois, la **QLC** quatre. La TLC est le choix équilibré ; la QLC convient à des données que l'on écrit peu. L'endurance figure sur la fiche sous le nom de **TBW**, le total de téraoctets que l'on peut écrire pendant la garantie. Un usage normal l'atteint rarement.

**SMART** est le système d'autosurveillance des disques. Il remonte la température, les heures de fonctionnement, les secteurs remplacés et l'usure. C'est un bon outil de prévention, mais pas un oracle : un disque peut tomber en panne sans aucun avertissement.

**Erreur fréquente.** Se fier à la vitesse imprimée sur la boîte. Un SSD bon marché est très rapide sur les premiers gigaoctets, grâce à une zone tampon, puis s'effondre quand elle est pleine. Pour copier de gros volumes, c'est la vitesse *soutenue* qui compte. Méfiez-vous aussi des clés et des SSD externes de plusieurs téraoctets vendus à un prix dérisoire : leur firmware ment sur la capacité, et les données écrites au-delà de la vraie limite sont perdues. Un outil comme H2testw ou F3 le révèle.

**Cas concret.** Un PC se fige de plus en plus souvent. On lit les données SMART avec CrystalDiskInfo sous Windows ou `smartctl` sous Linux, et le nombre de secteurs remplacés augmente d'un jour à l'autre. Le disque est en train de mourir. La première action n'est pas de le réparer : c'est de *sauvegarder immédiatement*, en le sollicitant le moins possible.

**Sécurité.** Effacer un fichier d'un SSD ne garantit pas que les données aient disparu, et réécrire par-dessus non plus, car le contrôleur décide seul des cellules qu'il utilise. Pour se séparer d'un disque, on emploie la commande d'effacement sécurisé du fabricant. Mieux encore, on le chiffre dès le premier jour : il suffit alors de détruire la clé. Le cours [Investigation numérique (forensic)](../../../cyber/forensic/investigation-numerique-forensic/index.md) explique ce que l'on peut, ou ne peut plus, y retrouver.

## 9. La carte graphique (GPU)

Un processeur classique ressemble à quelques experts capables de tout faire. Un **GPU** ressemble à des milliers d'exécutants qui font tous la même opération simple au même moment. C'est idéal pour calculer des millions de pixels, et aussi pour le calcul scientifique et l'intelligence artificielle, qui reposent sur d'immenses multiplications de matrices.

![Carte graphique à deux ventilateurs avec son connecteur PCIe](../../../assets/materiel-informatique-connectique-gpu.webp)

*Une carte graphique à deux ventilateurs. Le connecteur doré, sur le bord, s'insère dans l'emplacement PCIe de la carte mère. Image : FreeMediaKid!, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nvidia_GeForce_RTX_5060_Ti_16GB%2C_PNY_Overclocked_Dual_Fan%2C_front.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Une puce graphique **intégrée** loge dans le processeur et partage la mémoire vive. Elle suffit à la bureautique, à la vidéo et à des jeux légers. Une carte **dédiée** possède sa propre mémoire, la **VRAM**, bien plus rapide. Cette quantité devient décisive en haute résolution et en intelligence artificielle : un modèle qui n'y tient pas déborde dans la mémoire vive et devient beaucoup plus lent.

D'autres termes figurent sur les fiches. **CUDA** est la plateforme de calcul de NVIDIA, dominante dans l'intelligence artificielle, et beaucoup de logiciels en dépendent. Le **ray tracing** simule le trajet de la lumière. Les techniques de **mise à l'échelle**, comme DLSS ou FSR, calculent une image plus petite puis l'agrandissent ; les fréquences d'images annoncées par les fabricants les incluent souvent. L'**encodage matériel** décharge le processeur pour la diffusion et le montage.

Sur un ordinateur équipé d'une carte dédiée, on branche l'écran *sur la carte*, pas sur la carte mère.

**Erreur fréquente.** Acheter une carte « avec beaucoup de mémoire » et une puce faible. La mémoire ne sert à rien si le reste ne suit pas. Vérifiez aussi le nom exact : deux cartes presque homonymes peuvent avoir des performances très différentes.

> **À retenir.** Le GPU se choisit d'après l'écran qu'il doit alimenter ou le calcul qu'il doit porter. Une carte puissante devant un écran Full HD à 60 Hz est en grande partie gaspillée.

## 10. Alimentation, refroidissement et boîtier

### Alimentation (PSU)

Le bloc d'alimentation convertit le 230 V alternatif en 12, 5 et 3,3 V continus. La ligne de **12 V** est la principale, puisqu'elle nourrit le processeur et la carte graphique.

La **puissance** se choisit d'après la consommation de pointe, avec une marge raisonnable. La certification **80 PLUS**, de Bronze à Titanium, mesure le *rendement*, c'est-à-dire la part d'énergie qui n'est pas perdue en chaleur. Ce n'est pas une note de qualité générale : un bloc Gold peut être mal protégé. Les essais indépendants sont plus parlants. Un modèle **modulaire** permet de ne brancher que les câbles utiles.

Les principaux connecteurs sont la prise ATX à 24 broches de la carte mère, la prise EPS à 8 broches du processeur, et les prises PCIe de la carte graphique. Les cartes les plus gourmandes utilisent un connecteur compact à 16 broches, prévu pour 600 W. Sa première version, le **12VHPWR**, a connu des cas de fusion, souvent liés à une fiche mal enfoncée. La version révisée, le **12V-2x6**, raccourcit les broches de détection pour couper le courant si le contact est incomplet. Des incidents ont pourtant encore été rapportés en 2026 sur les cartes les plus puissantes. On enfonce donc la fiche à fond, sans pli serré à proximité, avec le câble d'origine du bloc plutôt qu'un adaptateur.

**Erreur dangereuse.** Réutiliser les câbles modulaires d'un autre bloc. Les fiches entrent parfois parfaitement, mais aucun standard n'impose l'ordre des fils du côté de l'alimentation. On peut ainsi détruire tous ses disques d'un coup. Et l'on n'ouvre jamais un bloc d'alimentation : ses condensateurs gardent une charge dangereuse, même débranché.

> **À retenir.** L'alimentation est le dernier poste sur lequel rogner, car sa défaillance peut endommager tout le reste. Il est inutile, en revanche, d'acheter 1 000 W pour une machine qui en consomme 300.

### Refroidissement

Un radiateur à **air** et son ventilateur suffisent dans la grande majorité des cas. Un circuit **liquide fermé**, ou AIO, convient aux processeurs très puissants ; il a une pompe, donc une pièce de plus qui peut lâcher. La **pâte thermique** comble les minuscules irrégularités entre le processeur et le radiateur. Elle sèche avec les années.

Le **flux d'air** compte autant que le radiateur : l'air frais entre par l'avant et le bas, l'air chaud sort par l'arrière et le haut. Au repos, un processeur se situe en général entre 30 et 50 °C. En charge, il se porte bien entre 70 et 85 °C. Certains modèles récents sont conçus pour monter à 95 °C et y rester. Ce qui doit alerter, c'est une chute de performance, un arrêt soudain, ou une température qui a nettement augmenté par rapport à l'an dernier.

### Boîtier et formats

Les cartes mères existent en trois formats courants, du plus grand au plus petit : **ATX**, **micro-ATX** et **mini-ITX**. Le boîtier doit accepter celui que l'on choisit. Trois mesures se vérifient avant l'achat : la longueur de la carte graphique, la hauteur du radiateur et le format de l'alimentation.

**Cas concret.** Une tour devient bruyante et chaude au bout de trois ans. La poussière bouche les radiateurs. On éteint, on débranche, on dépoussière à l'air sec en bloquant les ventilateurs pour qu'ils ne s'emballent pas. La température baisse souvent de dix degrés, et le bruit avec elle.

## 11. Firmware, BIOS/UEFI, TPM et Secure Boot

Cette brique est souvent absente des cours grand public. Elle est pourtant centrale, en dépannage comme en sécurité.

### Firmware : du logiciel gravé dans le matériel

Un **firmware** est un logiciel stocké dans une puce, qui fait fonctionner un appareil à bas niveau. Presque tout en possède un : la carte mère, le SSD, la carte réseau, l'écran, le routeur, l'imprimante, la webcam. On le met à jour par une opération appelée *flash*. Un firmware ancien peut ne pas reconnaître un composant récent, ou contenir une faille connue.

Une mise à jour de firmware se prépare. On vérifie le modèle exact, on lit la note de version, on branche le portable sur secteur, et l'on n'interrompt jamais l'opération : une coupure au mauvais moment peut rendre l'appareil inutilisable. Sur un poste chiffré avec BitLocker, on suspend d'abord la protection et l'on s'assure de détenir la clé de récupération.

### BIOS et UEFI

Le **BIOS** est l'ancien firmware des PC : interface en mode texte, démarrage à l'ancienne avec une table de partitions MBR, disques limités à 2,2 To. L'**UEFI** l'a remplacé. Il gère les grands disques grâce aux tables GPT, démarre plus vite et prend en charge Secure Boot. On continue de dire « le BIOS » par habitude, mais il s'agit presque toujours de l'UEFI.

C'est là que l'on règle l'ordre de démarrage, les profils de mémoire, les ventilateurs et la **virtualisation matérielle**, appelée VT-x chez Intel et AMD-V ou SVM chez AMD. Sans elle, les machines virtuelles refusent de démarrer ou se traînent. Un mot de passe protège l'accès à ces réglages, ce qui empêche un passant de démarrer sur une clé USB.

### TPM (Trusted Platform Module)

Le **TPM** est un composant de sécurité, soudé sur la carte ou intégré au processeur sous le nom de *fTPM* chez AMD et de *PTT* chez Intel, qui garde des secrets cryptographiques à l'écart du système. Il conserve notamment la clé qui déverrouille le **chiffrement du disque**, avec BitLocker sous Windows ou LUKS sous Linux. Il *mesure* aussi le démarrage : chaque étape laisse une empreinte, et la clé n'est libérée que si les empreintes sont celles attendues. Windows 11 exige un TPM 2.0.

Grâce à lui, le chiffrement peut être invisible pour l'utilisateur. Le disque retiré de la machine reste illisible, et pourtant personne ne tape de mot de passe au démarrage. Ce confort a une limite. Si la machine entière est volée, la clé est libérée automatiquement au démarrage, et des chercheurs ont montré qu'on pouvait parfois l'intercepter entre la puce et le processeur. Pour un portable qui voyage avec des données sensibles, on ajoute un **code PIN** au démarrage.

### Secure Boot

**Secure Boot** vérifie la *signature* de ce qui se charge au démarrage. Son but est d'empêcher un **bootkit**, un logiciel malveillant qui s'installerait avant le système et lui deviendrait invisible. Seuls les composants signés par une clé de confiance se lancent.

Ces clés de confiance ne sont pas éternelles. Les certificats de Microsoft installés dans la plupart des PC dataient de 2011, et ils ont commencé à expirer en juin 2026, le dernier en octobre[^m11-sb]. Un ordinateur qui n'a pas reçu les certificats de 2023 continue de démarrer. Mais il ne peut plus recevoir les correctifs de sécurité des composants de démarrage, et il refusera des logiciels signés avec les nouvelles clés. Windows Update déploie ces certificats ; sur certains modèles, il faut aussi une mise à jour du firmware. Dans un parc, l'état des certificats est donc devenu un point de contrôle à part entière.

**Cas concret.** Une distribution Linux ou un pilote refuse de démarrer avec Secure Boot actif. La bonne solution est d'utiliser une distribution signée, comme le sont la plupart des grandes, ou d'enregistrer sa propre clé. Désactiver Secure Boot règle le symptôme et ouvre une brèche ; si l'on doit le faire pour un test, on le réactive ensuite.

> **À retenir.** Firmware, TPM et Secure Boot forment la *racine de confiance* de la machine : tout ce qui s'exécute ensuite en dépend. Une attaque à ce niveau se place *sous* le système d'exploitation et survit à sa réinstallation. Nous y reviendrons au [chapitre 44](11-partie-11-materiel-domestique-multimedia-et-securi.md#44-securite-materielle).

[^m6-pcie7]: TechPowerUp, *PCI-SIG Releases PCIe 7.0 Specification to Support 128.0 GT/s Transfer Rates*, 11 juin 2025. https://www.techpowerup.com/337950/pci-sig-releases-pcie-7-0-specification-to-support-128-0-gt-s-transfer-rates
[^m7-prix]: PC Games Hardware, *DDR5 prices December 2026: RAM barometer*. https://www.pcgameshardware.de/RAM-Hardware-154108/Specials/DDR5-prices-December-2026-RAM-barometer-1562045/
[^m11-sb]: Microsoft, *Windows Secure Boot certificate expiration and CA updates*. https://support.microsoft.com/help/5062710
