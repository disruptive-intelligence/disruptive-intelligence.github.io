---
title: Partie 6 — Connectiques vidéo
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Voici l'application la plus directe du [chapitre 2](01-partie-1-fondations-physiques.md#2-connecteur-cable-protocole-la-distinction-fondatrice). Une prise, un câble et un protocole doivent s'accorder pour qu'une image arrive, et chacun des trois peut limiter les deux autres.

## 23. VGA et DVI (l'héritage analogique)

### VGA

Le **VGA** est la prise trapézoïdale bleue à 15 broches, née en 1987 pour les écrans cathodiques. Il transporte un signal *analogique*. La qualité se dégrade donc avec la longueur du câble et avec la résolution : au-delà du Full HD, l'image devient floue. On le croise encore sur de vieux projecteurs, des équipements industriels et des serveurs, où une simple console de texte suffit. Il n'a plus sa place dans un achat neuf.

### DVI

Le **DVI** a fait la transition entre l'analogique et le numérique, avec plusieurs variantes que l'on distingue aux broches. Le **DVI-A** est analogique, le **DVI-D** numérique, le **DVI-I** transporte les deux. Il existe de plus en *single link* et en *dual link* ; ce dernier possède des broches supplémentaires pour les hautes résolutions. Le DVI ne transporte officiellement pas le son.

![Trois fiches DVI présentant des dispositions de broches différentes](../../../assets/materiel-informatique-connectique-dvi.webp)

*Trois fiches DVI. La disposition des broches indique la variante : analogique, numérique ou mixte. Image : Hayden Schiff, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:DVI_plug_types_HS1.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Erreur fréquente.** Relier une sortie DVI-D à un écran VGA avec un petit adaptateur sans électronique. Rien ne s'affiche, car il n'y a aucun signal analogique à récupérer : l'adaptateur ne fait que relier des fils. Il faut un convertisseur **actif**, qui recalcule le signal. La distinction du chapitre 1 entre analogique et numérique suffit à l'expliquer.

## 24. HDMI (jusqu'à 2.2 / Ultra96)

Le HDMI est le roi du salon. Il désigne *à la fois* une prise et un protocole, et transporte l'image et le son dans le même câble.

![Schéma du brochage d'une prise HDMI à dix-neuf contacts](../../../assets/materiel-informatique-connectique-hdmi.webp)

*Le brochage d'une prise HDMI. Les paires TMDS transportent l'image ; les autres contacts servent au dialogue entre les appareils et à la détection du branchement. Image : Vincent Nys, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HDMI_Connector_Pins.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

### Les versions — la version compte plus que le mot « HDMI »

| Version | Bande passante | Ce qu'elle permet |
|---|---|---|
| HDMI 1.4 | Environ 10 Gb/s | 4K à 30 Hz |
| HDMI 2.0 | 18 Gb/s | 4K à 60 Hz, HDR |
| HDMI 2.1 | 48 Gb/s | 4K à 120 Hz, 8K, VRR, eARC |
| **HDMI 2.2** | **96 Gb/s** | 4K à 240 Hz, 8K à 60 Hz en 4:4:4, au-delà avec compression |

La version **2.2** a été publiée le 25 juin 2025[^m24-hdmi]. Elle double la bande passante et ajoute un mécanisme qui améliore la synchronisation du son et de l'image à travers une barre de son ou un amplificateur. À la fin de 2026, elle reste une information à suivre plutôt qu'un critère d'achat : les premiers appareils sont attendus pour l'essentiel en 2027, et les téléviseurs, consoles et cartes graphiques du commerce s'arrêtent au HDMI 2.1.

### Les câbles — la nouveauté Ultra96

Le câble possède sa propre certification, distincte de la version des appareils. Le câble **Ultra High Speed** garantit 48 Gb/s, donc tout ce que permet le HDMI 2.1. Le câble **Ultra96** garantit 96 Gb/s, pour le HDMI 2.2. Les deux portent sur l'emballage une étiquette avec un code à scanner, qui permet de vérifier la certification. C'est le moyen le plus simple d'écarter une contrefaçon.

Le mot *Ultra96* demande de l'attention. Appliqué à un *appareil*, il signale une bande passante maximale qui peut être de 64, 80 ou 96 Gb/s selon le modèle. Il faudra donc lire la fiche jusqu'au bout.

Le bon réflexe d'achat est simple. Pour un téléviseur ou une console d'aujourd'hui, un câble Ultra High Speed court suffit et coûte peu. L'Ultra96 n'a d'intérêt que pour un câble que l'on noie dans un mur pour dix ans.

### Fonctions à connaître

L'**ARC** et l'**eARC** renvoient le son du téléviseur vers une barre ou un amplificateur ; l'eARC accepte les formats non compressés. Le **CEC** permet à une seule télécommande de piloter plusieurs appareils. Sa marque commerciale change selon le fabricant, et il explique qu'une console allume le téléviseur toute seule. Le **HDCP**, enfin, est une protection contre la copie. S'il n'est pas reconnu par toute la chaîne, l'écran reste noir uniquement pendant les films ou le streaming, ce qui déroute.

Au-delà de quelques mètres à haut débit, un câble ordinaire ne suffit plus. On utilise un câble **actif**, qui contient de l'électronique, ou un câble **optique**. Ces câbles ont un sens : une extrémité est marquée pour la source, l'autre pour l'écran.

**Erreur fréquente : le piège « HDMI 2.1 ».** La norme autorise un appareil à ne prendre en charge qu'une partie des fonctions. Un écran peut donc s'afficher « HDMI 2.1 » sans gérer la 4K à 120 Hz ni le VRR. Le numéro ne garantit rien : on lit la liste des fonctions réellement prises en charge et le débit en gigabits par seconde.

**Cas concret.** Une console récente reste bloquée en 4K à 60 Hz sur un téléviseur vendu comme « HDMI 2.1 ». Deux vérifications règlent presque tous les cas. Le câble est-il bien Ultra High Speed ? Et la prise utilisée est-elle la bonne ? Beaucoup de téléviseurs n'offrent le 120 Hz que sur une ou deux de leurs entrées, repérées par une mention, et exigent d'activer une option dans leurs réglages.

## 25. DisplayPort

Le DisplayPort est l'équivalent informatique du HDMI, défini par l'organisme VESA. On le trouve sur les cartes graphiques et les écrans d'ordinateur, rarement sur les téléviseurs. Sa fiche se verrouille avec deux petits crochets : on appuie sur le bouton avant de tirer.

![Fiche DisplayPort vue de trois quarts avec son loquet](../../../assets/materiel-informatique-connectique-dp.webp)

*Une fiche DisplayPort, reconnaissable à son angle coupé. Le bouton du dessus libère les deux petits crochets. Image : D-Kuru, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:DisplayPort_connector-male-front_oblique_PNr%C2%B00440.jpg), [CC BY-SA 3.0 at](https://creativecommons.org/licenses/by-sa/3.0/at/deed.fr).*

| Version | Bande passante | Ce qu'elle permet |
|---|---|---|
| DP 1.2 | 21,6 Gb/s | 4K à 60 Hz |
| DP 1.4 | 32,4 Gb/s | 4K à 120 Hz, davantage avec la compression DSC |
| DP 2.1 | 40, 54 ou 80 Gb/s selon le mode | 4K à 240 Hz, 8K à haute fréquence |

La troisième ligne cache un piège désormais familier. Un appareil DisplayPort 2.1 peut fonctionner à trois vitesses différentes, appelées **UHBR10**, **UHBR13.5** et **UHBR20**. Le seul numéro de version ne dit pas laquelle. Du côté des câbles, les mentions **DP40**, **DP54** et **DP80** indiquent le débit garanti en gigabits par seconde. Les câbles DP80 ordinaires sont très courts, de l'ordre du mètre ; la révision 2.1b a introduit en 2025 des câbles actifs **DP80LL**, qui tiennent ce débit jusqu'à trois mètres[^m25-dp80].

Deux fonctions méritent d'être connues. Le **MST** transporte plusieurs images sur une seule prise : on chaîne les écrans l'un derrière l'autre, ou l'on utilise un répartiteur. macOS ne le prend pas en charge pour étendre le bureau, ce qui surprend souvent. La **DSC** est une compression légère, sans perte visible en usage courant, qui permet d'atteindre des résolutions et des fréquences hors de portée du débit brut.

Pour passer vers une autre prise, un adaptateur du DisplayPort vers le HDMI est en général simple, parce que beaucoup de sorties savent émettre les deux signaux. L'inverse, du HDMI vers le DisplayPort, exige un convertisseur actif, souvent alimenté. Les adaptateurs ont donc un *sens*, qu'il faut vérifier avant l'achat.

> **À retenir.** Sur un ordinateur, pour une fréquence élevée, le DisplayPort est généralement le premier choix. Il gère bien le VRR et le chaînage des écrans. Le HDMI 2.2 le dépasse sur le papier, avec 96 Gb/s contre 80, mais les appareils qui en profitent restent à venir.

## 26. Vidéo sur USB-C et choix d'une connectique vidéo

La distinction entre prise et protocole devient ici vitale. Un port USB-C peut transporter de la vidéo, ou pas, et rien dans sa forme ne le révèle.

Le mécanisme s'appelle **DisplayPort Alt Mode**. Le port USB-C prête une partie de ses fils à un véritable signal DisplayPort. Sans ce mode, *aucune image* ne sortira, quel que soit le câble. Avec l'USB4 et le Thunderbolt, la vidéo voyage autrement, encapsulée au milieu des données, mais le résultat est le même pour l'utilisateur. Un équivalent pour le HDMI a existé sans jamais s'imposer : les câbles « USB-C vers HDMI » du commerce contiennent en réalité un convertisseur DisplayPort vers HDMI.

L'intérêt du procédé est de tout réunir. Un seul câble alimente l'ordinateur, affiche l'image et relie le clavier, la souris et le réseau. Il faut toutefois partager. Dans un câble USB-C classique, un écran très exigeant peut prendre toutes les voies rapides, et l'USB retombe alors à 480 Mb/s.

**Erreur fréquente : la première cause des écrans USB-C noirs.** Tous les ports USB-C ne savent pas sortir de la vidéo. Beaucoup de portables ne l'offrent que sur un seul de leurs ports. Un petit logo DisplayPort ou un éclair l'indique parfois ; à défaut, seule la fiche technique du modèle exact fait foi.

Il existe un cas particulier. Certaines stations d'accueil utilisent la technologie **DisplayLink**, qui compresse l'image et l'envoie comme des données USB ordinaires. Elle fonctionne même sans Alt Mode, mais demande un pilote, consomme du processeur et peut poser problème avec les vidéos protégées.

### Choisir sa connectique vidéo, en résumé

| Besoin | Choix recommandé |
|---|---|
| Ordinateur fixe, 144 Hz ou plus | DisplayPort |
| Téléviseur, console, projecteur | HDMI, câble Ultra High Speed |
| Portable relié par un seul câble | USB-C avec Alt Mode, USB4 ou Thunderbolt |
| Plusieurs écrans depuis un portable | Station Thunderbolt ou USB4 |
| Installation prévue pour dix ans | Gaine permettant de changer le câble |

**Cas concret.** Une station d'accueil USB-C alimente l'ordinateur et relie la souris, mais l'écran reste noir. Le port de l'ordinateur est en cause bien plus souvent que la station. On vérifie qu'il gère la vidéo, on essaie l'autre port, puis un câble complet. La section 47.6 détaille la démarche.

[^m24-hdmi]: HDMI Licensing Administrator, présentation du HDMI 2.2 et de la mention Ultra96. https://www.hdmi.org/spec2sub/ultra96
[^m25-dp80]: TFTCentral, *VESA Tackle Short Cable Problem with Updated DisplayPort 2.1b Spec and Active Cables up to 3m*. https://tftcentral.co.uk/news/vesa-tackle-short-cable-problem-with-updated-displayport-2-1b-spec-and-active-cables-up-to-3m
