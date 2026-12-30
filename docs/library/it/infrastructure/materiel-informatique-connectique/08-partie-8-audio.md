---
title: Partie 8 — Audio
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Le son suit les mêmes règles que l'image, avec une particularité. Il finit toujours en analogique, puisque nos oreilles perçoivent une vibration de l'air. La question est seulement de savoir *à quel endroit* de la chaîne se fait la conversion.

## 31. Jack, audio numérique et DAC

### Jack 3,5 mm

La prise **jack** est analogique et presque universelle. Sa fiche est découpée en zones de contact, séparées par de fines bagues isolantes, souvent noires. Compter ces bagues suffit pour savoir ce qu'elle transporte. Une fiche **TRS** a deux bagues, donc trois contacts : son stéréo, sans micro. Une fiche **TRRS** en a trois, donc quatre contacts : son stéréo *et* micro.

![Quatre fiches jack de tailles différentes posées contre une règle](../../../assets/materiel-informatique-connectique-jack.webp)

*Fiches jack de 2,5, 3,5 et 6,35 mm. Une seule bague isolante pour les fiches TS, deux pour les fiches TRS. Image : Em3rgent0rdr, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Phone-connectors-labeled.jpg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

Deux façons de câbler la fiche TRRS ont existé, **CTIA**, devenue la norme de fait, et **OMTP**, plus ancienne, qui intervertissent la masse et le micro. Quand on les croise, le micro reste muet ou le son paraît lointain et creux.

Les ordinateurs fixes ont, eux, souvent deux prises séparées, une verte pour le casque et une rose pour le micro. Un micro-casque à fiche unique y demande un petit adaptateur en Y.

### Analogique, numérique et DAC

Dans l'ordinateur, le son est une suite de nombres. Un **DAC**, pour convertisseur numérique-analogique, les transforme en une tension électrique qui fait vibrer les écouteurs. Toute sortie casque en contient un, et un casque Bluetooth ou USB embarque le sien. L'opération inverse, quand on enregistre un micro, est assurée par un **ADC**.

La qualité d'un fichier numérique s'exprime par deux valeurs. La fréquence d'échantillonnage, 44,1 ou 48 kHz, fixe la hauteur maximale des sons reproduits, au-delà de ce que l'oreille perçoit. La profondeur, 16 ou 24 bits, fixe l'écart entre le plus faible et le plus fort. Monter plus haut se justifie en studio, où l'on retravaille le signal, et ne s'entend guère à l'écoute.

Une carte son externe ou un DAC dédié règle deux problèmes réels : le souffle ou les parasites d'une sortie bas de gamme, et le manque de puissance face à un casque exigeant. En dehors de ces cas, le casque lui-même change bien plus le résultat que le convertisseur.

**Cas concret.** Un micro-casque fonctionne sur un téléphone, mais son micro reste muet sur un ordinateur. La prise n'accepte peut-être que du TRS, ou la fiche suit l'ancien câblage. Un adaptateur en Y, ou de l'OMTP vers le CTIA, règle le problème. On vérifie aussi que le système a sélectionné le bon micro et que l'application a le droit de l'utiliser, car la cause est souvent là.

## 32. XLR, alimentation fantôme et audio pro

Le connecteur **XLR** est rond, solide, verrouillable, à trois broches. Il transporte un signal **symétrique**. Le principe est élégant : le son circule sur deux fils, dont l'un porte l'image inversée de l'autre. Un parasite touche les deux fils de la même façon. À l'arrivée, l'appareil calcule la différence entre les deux ; le son est conservé et le parasite s'annule. On peut ainsi parcourir des dizaines de mètres sur une scène, au milieu des câbles électriques.

![Fiches XLR mâle et femelle à trois contacts](../../../assets/materiel-informatique-connectique-xlr.webp)

*Les deux moitiés d'une liaison XLR : la fiche mâle à trois broches, à gauche, et la fiche femelle, à droite. Image : Jud McCranie, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:XLR_connectors%2C_male_and_female.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Deux grandes familles de micros s'y branchent. Le micro **dynamique** est robuste, sans alimentation, et capte surtout ce qui est proche. C'est le choix de la scène et des pièces bruyantes. Le micro **statique**, ou à condensateur, est plus sensible et plus détaillé ; il capte aussi l'écho de la pièce et le clavier du voisin. Il a besoin d'une **alimentation fantôme** de 48 V, notée +48V, que l'appareil lui envoie par le même câble.

Une **interface audio** relie tout cela à l'ordinateur. Elle amplifie le faible signal du micro, fournit les 48 V et le numérise. Une **table de mixage** fait de même pour plusieurs sources à la fois. Beaucoup de micros USB intègrent l'ensemble dans leur pied, ce qui simplifie la vie d'une personne seule.

**Erreur fréquente.** Brancher un micro statique et oublier le +48V : on n'entend rien, ou presque. C'est le grand classique du studio à domicile. À l'inverse, le 48 V peut abîmer certains vieux micros à ruban. On l'active donc après avoir branché le micro, volume baissé, et seulement quand il est nécessaire.

## 33. Bluetooth et audio du salon

### Bluetooth audio

Le Bluetooth n'a pas assez de débit pour transmettre un son sans le compresser. Le **codec** est la méthode employée, et les deux appareils doivent connaître la même. Le **SBC** est la base commune, l'**AAC** est privilégié par Apple, l'**aptX** vient de Qualcomm, le **LDAC** de Sony vise la haute résolution. Une nouvelle génération, le **Bluetooth LE Audio** et son codec **LC3**, offre une meilleure qualité à débit égal, consomme moins et permet de diffuser un même son à de nombreux auditeurs, une fonction nommée **Auracast**. Elle intéresse les lieux publics et les porteurs d'aides auditives.

La **latence** reste la principale limite. Les applications vidéo la compensent en retardant l'image, mais un jeu ne peut pas le faire. La fonction **multipoint** relie un casque à deux appareils à la fois, par exemple un ordinateur et un téléphone.

**Erreur fréquente.** S'étonner que le son d'un casque Bluetooth se dégrade brusquement en visioconférence. En Bluetooth classique, dès que le micro du casque est actif, la liaison bascule dans un mode conçu pour la téléphonie, avec une qualité bien inférieure. Utiliser le micro de l'ordinateur, en gardant le casque pour l'écoute, rend souvent au son toute sa qualité.

### Audio du salon : RCA, optique, ARC/eARC

Les fiches **RCA**, une rouge et une blanche, transportent un son analogique stéréo. Le **Toslink**, ou câble optique, transmet un son *numérique* par la lumière ; il ne craint donc pas les parasites électriques. Il utilise le protocole **S/PDIF**, qui existe aussi en version coaxiale. Encore une fois, la prise et le protocole sont deux choses.

L'**ARC** fait circuler le son du téléviseur vers la barre de son *dans le câble HDMI*, en sens inverse de l'image. L'**eARC**, plus récent, dispose d'un débit bien supérieur et accepte les formats sans perte.

Une nuance évite des achats inutiles. Le Dolby Atmos des services de streaming voyage dans un format compressé, que l'ARC ordinaire transmet en principe déjà. L'eARC devient nécessaire pour les pistes sans perte des disques Blu-ray. L'optique, elle, n'accepte ni l'un ni l'autre.

> **À retenir.** Pour relier un téléviseur à une barre de son, on utilise la prise HDMI marquée ARC ou eARC, avec un câble certifié. Une seule télécommande suffit alors. L'optique reste une bonne solution de repli, en stéréo ou en Dolby Digital.

**Cas concret.** Une barre reliée en optique ne reçoit jamais le son Atmos. On passe en HDMI sur la prise ARC, on active la fonction dans les réglages du téléviseur, puis on règle sa sortie audio sur *bitstream* ou *passthrough* plutôt que PCM. Le téléviseur, le câble, la barre et l'abonnement au service doivent tous être compatibles.
