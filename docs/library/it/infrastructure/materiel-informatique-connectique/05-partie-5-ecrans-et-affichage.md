---
title: Partie 5 — Écrans et affichage
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

L'écran est le composant que l'on regarde toute la journée, et souvent celui que l'on choisit le plus vite. Il survit pourtant à deux ou trois ordinateurs. Cette partie explique ce que recouvrent les chiffres d'une fiche, et lesquels comptent vraiment.

## 19. Comprendre un écran : résolution, densité, dalle

### Les caractéristiques

La **taille** est la diagonale de l'image, en pouces ; un pouce mesure 2,54 cm. La **résolution** est le nombre de pixels, en largeur puis en hauteur. Aucune de ces deux valeurs ne dit seule si l'image sera nette. Ce qui compte est leur rapport, la **densité**, exprimée en pixels par pouce ou PPI. Un écran 4K de 27 pouces atteint environ 163 PPI, et le texte y est d'une grande finesse. La même résolution étalée sur 65 pouces tombe à 68 PPI. Elle reste belle depuis un canapé, mais les pixels se voient de près.

La **luminosité** se mesure en candelas par mètre carré, que l'on appelle aussi *nits*. Un bureau ordinaire se contente de 250 à 300 nits ; une pièce très lumineuse en demande davantage. Le **contraste** est l'écart entre le noir le plus profond et le blanc le plus clair. C'est lui qui donne du relief à l'image.

### Résolutions et formats

| Nom courant | Pixels | Densité sur 27 pouces | Usage fréquent |
|---|---|---|---|
| Full HD, 1080p | 1920 × 1080 | 82 PPI | Écrans jusqu'à 24 pouces, portables |
| QHD, 1440p | 2560 × 1440 | 109 PPI | Bureau et jeu en 27 pouces |
| 4K, UHD | 3840 × 2160 | 163 PPI | Création, lecture, téléviseurs |
| 5K | 5120 × 2880 | 218 PPI | Création haut de gamme |
| 8K | 7680 × 4320 | 326 PPI | Très grands téléviseurs, vitrine |

Le **format** est le rapport entre la largeur et la hauteur. Le 16:9 est universel. Le 16:10 ajoute un peu de hauteur, appréciée en bureautique et en programmation. Le 21:9, dit *ultrawide*, remplace souvent deux écrans, et le 32:9 équivaut exactement à deux écrans 16:9 côte à côte.

Une résolution élevée a deux conséquences. La carte graphique travaille davantage : la 4K compte quatre fois plus de pixels que le Full HD. Et les textes deviendraient minuscules si le système ne les agrandissait pas. Cette *mise à l'échelle*, réglée à 125 ou 150 %, est normale sur un écran dense. Quelques vieux logiciels la gèrent mal et paraissent flous, sans que l'écran soit en cause.

### Types de dalles

La dalle est la surface qui forme l'image. Deux grandes familles existent. Dans un écran **LCD**, un rétroéclairage blanc brille derrière des cristaux liquides qui laissent plus ou moins passer la lumière. Dans un écran **OLED**, chaque pixel produit sa propre lumière.

| Dalle | Forces | Faiblesses | Usage idéal |
|---|---|---|---|
| **TN** | Rapide, peu chère | Couleurs et angles médiocres | Jeu compétitif à petit budget |
| **IPS** | Couleurs et angles de vision excellents | Noirs un peu gris | Bureautique, création, usage polyvalent |
| **VA** | Très bon contraste | Traînées possibles dans les scènes sombres | Films, usage mixte |
| **OLED** | Noirs parfaits, pixels très rapides | Risque de marquage, prix | Cinéma, jeu, création |
| **QD-OLED** | OLED aux couleurs plus vives | Noirs qui s'éclaircissent en pièce lumineuse | Jeu et image haut de gamme |
| **Mini-LED** | Très lumineux, bon contraste | Halos autour des objets clairs | HDR en pièce lumineuse |
| **Micro-LED** | Qualités de l'OLED sans le marquage | Prix extrême | Très grands écrans, vitrine |

**Erreur fréquente.** Confondre l'OLED et le Mini-LED. L'OLED éteint le *pixel* : un noir est vraiment noir. Le Mini-LED reste un écran LCD, dont le rétroéclairage est découpé en centaines ou en milliers de *zones*. Il éteint des zones, d'où un léger halo autour d'un sous-titre blanc sur fond noir. En contrepartie, il monte plus haut en luminosité et ne craint pas les images fixes. Quant à l'appellation « QLED », elle désigne un écran LCD enrichi, pas un OLED.

**Cas concret.** Un écran OLED sert de poste de travail, huit heures par jour. Au bout de deux ans, l'ombre de la barre des tâches reste visible en permanence. C'est le **marquage**, ou *burn-in* : les pixels très sollicités ont vieilli plus vite que leurs voisins. Les modèles récents le retardent avec des cycles d'entretien et de légers décalages de l'image, et certaines garanties le couvrent. Pour une interface fixe toute la journée, une dalle IPS reste le choix tranquille.

> **À retenir.** La bonne question n'est pas « combien de pixels ? » mais « combien de pixels *par pouce*, à la distance où je me tiens ? ». Et l'on choisit une résolution que la machine sait réellement alimenter.

## 20. Fréquence, fluidité, VRR et latence

La **fréquence de rafraîchissement**, en hertz, est le nombre de fois où l'écran redessine son image chaque seconde. Le passage de 60 à 120 Hz se voit immédiatement, même en déplaçant une fenêtre. Au-delà, chaque palier apporte moins que le précédent : une image dure 16,7 ms à 60 Hz, 8,3 ms à 120 Hz et 4,2 ms à 240 Hz.

La carte graphique, elle, ne produit pas ses images à un rythme régulier. Quand elle en envoie une nouvelle au milieu d'un rafraîchissement, l'écran affiche un morceau de chacune, et l'image paraît *déchirée*. C'est le **tearing**. La **fréquence variable**, ou VRR, le supprime : l'écran attend la carte et s'adapte à son rythme. AMD l'appelle **FreeSync**, NVIDIA **G-Sync**, et l'organisme VESA **Adaptive-Sync**. Dans la pratique, beaucoup d'écrans fonctionnent aujourd'hui avec les deux marques.

Deux délais sont ensuite souvent confondus. Le **temps de réponse** est la rapidité avec laquelle un pixel change de couleur ; trop lent, il laisse des traînées derrière les objets mobiles. L'**input lag** est le délai entre votre geste et son effet à l'écran. Un téléviseur peut avoir des pixels rapides et un input lag élevé, parce qu'il retouche longuement l'image avant de l'afficher. Le chiffre de « 1 ms » imprimé sur les boîtes est mesuré dans les conditions les plus favorables et ne dit rien de l'input lag.

**Erreur fréquente : le grand classique.** « Mon écran est un 144 Hz, mais Windows reste à 60 Hz. » La fréquence n'a pas été choisie dans les paramètres d'affichage. Ou le *câble* ne tient pas 144 Hz à cette résolution. Ou le *port* utilisé est trop ancien. Cette panne est traitée en détail à la section 47.4.

## 21. HDR, couleurs et calibration

### HDR : la plage dynamique

Une image classique, dite SDR, comprime les écarts de lumière d'une scène. Le **HDR** les élargit : un reflet de soleil éblouit presque, tandis que les ombres gardent leurs détails. Il faut pour cela trois éléments, un contenu en HDR, une chaîne qui le transmet et un écran capable de le montrer.

Plusieurs formats coexistent. Le **HDR10** est la base ouverte, reconnue partout ; il donne un seul réglage pour tout le film. Le **HDR10+** et le **Dolby Vision** ajustent les réglages scène par scène. Enfin, l'organisme VESA délivre aux écrans d'ordinateur une certification, **DisplayHDR**, suivie d'un nombre qui indique la luminosité de pointe : 400, 600, 1000. Une variante, *True Black*, s'adresse aux OLED.

**Erreur fréquente.** Acheter un écran « HDR » certifié DisplayHDR 400 et attendre un résultat spectaculaire. Ce premier niveau n'exige ni forte luminosité ni gestion du rétroéclairage par zones. L'effet est souvent négligeable, et parfois moins agréable que l'image ordinaire. Un HDR convaincant demande un OLED, ou un LCD à zones nombreuses qui dépasse nettement 600 nits.

### Espaces colorimétriques

Un espace colorimétrique définit l'ensemble des couleurs qu'un écran peut reproduire. Le **sRGB** est le standard du web et de la bureautique. Le **DCI-P3**, plus étendu, vient du cinéma et sert au HDR. L'**Adobe RGB** s'étend vers les verts et les cyans, utiles à l'impression photographique.

Pouvoir afficher beaucoup de couleurs ne garantit pas qu'elles soient *justes*. Un écran large mal réglé montre des visages trop roses et des pelouses fluorescentes. La justesse s'exprime par un écart, le **Delta E** : en dessous de 2 environ, l'œil perçoit difficilement la différence.

La **calibration** corrige l'écran à l'aide d'une sonde posée sur la dalle et d'un logiciel, qui produit un *profil* de couleur. Elle est indispensable en photo et en vidéo professionnelles, et se refait de temps en temps, car un écran dérive avec l'âge.

**Cas concret.** Une graphiste constate que ses visuels paraissent ternes chez son client. Son écran affiche tout en couleurs étendues, sans profil, et elle a compensé à l'œil. Elle calibre l'écran, travaille en sRGB pour le web et exporte ses images avec leur profil. Les deux affichages se rejoignent.

## 22. TV vs écran PC

Un téléviseur et un écran d'ordinateur se ressemblent beaucoup. Ils ne sont pourtant pas réglés pour le même spectateur : l'un est assis à trois mètres et regarde un film, l'autre est à soixante centimètres et lit du texte.

| Critère | Écran d'ordinateur | Téléviseur |
|---|---|---|
| **Input lag** | Faible | Élevé, sauf en mode Jeu |
| **Traitement de l'image** | Minimal | Important : lissage, agrandissement, contraste |
| **Densité de pixels** | Élevée | Faible, compensée par la distance |
| **Netteté du texte** | Bonne | Variable selon le réglage |
| **Son et réception TV** | Rares ou absents | Intégrés |

La netteté du texte dépend d'un détail technique, le **sous-échantillonnage de la chrominance**. L'œil est moins sensible aux détails de couleur qu'aux détails de lumière. Pour gagner de la place, la vidéo transmet donc la couleur avec moins de précision : c'est le 4:2:0. C'est invisible dans un film, mais une fine lettre rouge sur fond bleu devient baveuse. En **4:4:4**, chaque pixel reçoit toute son information de couleur. Pour travailler sur un téléviseur, on active donc le mode PC, qui rétablit en général le 4:4:4, et l'on désactive la netteté artificielle.

Un téléviseur renvoie aussi le son vers une barre ou un amplificateur grâce à l'**ARC** ou à l'**eARC**, décrits au [chapitre 33](08-partie-8-audio.md#33-bluetooth-et-audio-du-salon). Enfin, c'est un ordinateur connecté, avec ses applications, ses mises à jour limitées dans le temps et ses questions de confidentialité. Le [chapitre 43](11-partie-11-materiel-domestique-multimedia-et-securi.md#43-box-tv-connectee-consoles-nas-impression) y revient.

> **À retenir.** Un téléviseur fait un écran d'appoint correct, à trois conditions : activer le mode Jeu ou PC, obtenir le 4:4:4, et s'en éloigner un peu. À l'inverse, un écran d'ordinateur fait un piètre téléviseur, sans réception ni son convenable.
