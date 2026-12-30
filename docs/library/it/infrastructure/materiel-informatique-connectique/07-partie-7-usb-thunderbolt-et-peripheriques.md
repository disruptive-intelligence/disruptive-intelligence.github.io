---
title: Partie 7 — USB, Thunderbolt et périphériques
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

L'USB devait tout simplifier. Une seule prise, un seul câble, une seule norme. Il y est presque parvenu pour la prise, et c'est justement ce qui rend le reste si trompeur.

## 27. Comprendre l'USB : connecteurs et standards

Le mot USB recouvre deux choses qu'il faut séparer : des **formes** et des **vitesses**.

### Les formes (connecteurs)

L'**USB-A** est le rectangle classique, celui que l'on insère toujours à l'envers la première fois. L'**USB-B**, plus carré, équipe les imprimantes et certains appareils audio. Le **Mini-USB** et le **Micro-USB** survivent sur de vieux appareils photo et téléphones. L'**USB-C**, ovale et réversible, est la forme actuelle.

### Les vitesses (standards) — et le chaos des renommages

| Appellation technique | Débit | Nom conseillé aujourd'hui |
|---|---|---|
| USB 2.0 | 480 Mb/s | Hi-Speed USB |
| USB 3.0, renommé 3.1 Gen 1, puis 3.2 Gen 1 | 5 Gb/s | USB 5Gbps |
| USB 3.1 Gen 2, renommé 3.2 Gen 2 | 10 Gb/s | USB 10Gbps |
| USB 3.2 Gen 2x2 | 20 Gb/s | USB 20Gbps |
| USB4 | 20 ou 40 Gb/s | USB 20Gbps, USB 40Gbps |
| **USB4 Version 2.0** | **80 Gb/s**, 120 en mode asymétrique | USB 80Gbps |

Le même débit de 5 Gb/s a donc porté trois noms. L'organisme qui gère la norme, l'**USB-IF**, demande maintenant aux fabricants d'afficher simplement le débit, ce qui est bien plus clair. Toutes les fiches ne suivent pas encore. Quand vous lisez « USB 3.2 » sans autre précision, supposez 5 Gb/s.

Le 20 Gb/s mérite une remarque. Il en existe deux sortes qui ne se comprennent pas toujours. Un SSD externe « USB 3.2 Gen 2x2 » branché sur un port USB4 retombe souvent à 10 Gb/s, parce que le mode 2x2 y est facultatif.

> **À retenir.** La forme ne dit pas la vitesse. Un port USB-C peut n'être que de l'USB 2.0, et un port USB-A peut atteindre 10 Gb/s. L'intérieur bleu d'une prise USB-A signale en général un débit d'au moins 5 Gb/s, mais aucune règle n'oblige les fabricants à respecter ce code de couleur.

**Erreur fréquente.** Un disque « USB 3 » transfère à 40 Mo/s. Il est branché sur un port USB 2.0, ou relié par un câble qui n'a que les fils de l'USB 2.0. Le port, le câble et le disque forment une chaîne, et le plus lent des trois impose son rythme.

## 28. USB-C, USB4 et USB Power Delivery

### USB-C : un connecteur, des capacités très variables

La prise USB-C possède 24 contacts. Un fabricant n'est pas obligé de tous les relier, et c'est de là que viennent les différences entre deux câbles jumeaux. Selon les cas, l'ensemble transporte :

- **des données**, de 480 Mb/s à 80 Gb/s ;
- **de l'énergie**, de quelques watts à 240 W ;
- **de la vidéo**, si le port gère l'Alt Mode, l'USB4 ou le Thunderbolt ;
- **des lignes PCIe**, avec le Thunderbolt et certains ports USB4.

![Fiche USB-C blanche](../../../assets/materiel-informatique-connectique-usbc.webp)

*Une fiche USB-C : ovale et réversible. Rien, dans sa forme, n'indique ce que le câble sait transporter. Image : Project Kei, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Usb_type-c_plug_socket.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Le câble livré avec un téléphone est souvent un câble de charge limité à l'USB 2.0. Il recharge très bien, et copie des photos cent fois plus lentement qu'un câble complet.

> **À retenir.** Avant d'attendre d'une liaison USB-C de la vidéo, une charge rapide ou un haut débit, vérifiez que le *câble* et les *deux ports* offrent cette fonction précise.

### USB4 et USB4 Version 2.0 (80 Gb/s, mode asymétrique 120 Gb/s)

L'**USB4** repose sur la technologie Thunderbolt 3, cédée par Intel. Sa nouveauté est le *tunnel* : au lieu de réserver des fils à la vidéo et d'autres aux données, il fait voyager ensemble de l'USB, du DisplayPort et du PCIe, et partage le débit selon les besoins du moment. Sa première génération fonctionne à 20 ou à 40 Gb/s.

La **version 2.0**, annoncée en 2022, monte à 80 Gb/s dans chaque sens. Elle code le signal sur trois niveaux au lieu de deux, une technique nommée PAM-3, ce qui transmet davantage d'information à chaque impulsion.

Elle introduit aussi un mode **asymétrique**. Une liaison USB4 utilise quatre voies, deux dans chaque sens. Or un écran reçoit énormément de données et n'en renvoie presque pas. Le système peut donc retourner une voie : trois servent à l'aller, une au retour. On obtient 120 Gb/s vers l'écran et 40 Gb/s dans l'autre sens.

```mermaid
flowchart TB
  subgraph S["Mode symétrique : 80 Gb/s dans chaque sens"]
    direction LR
    A1["Ordinateur"] -->|2 voies| B1["Écran, station"]
    B1 -->|2 voies| A1
  end
  subgraph T["Mode asymétrique : 120 Gb/s à l'aller, 40 au retour"]
    direction LR
    A2["Ordinateur"] -->|3 voies| B2["Écran, station"]
    B2 -->|1 voie| A2
  end
  S --> T
```


### USB Power Delivery (PD) — jusqu'à 240 W

Au branchement, le chargeur annonce ce qu'il sait fournir, et l'appareil choisit. Cette conversation, appelée **USB Power Delivery**, commence toujours à 5 V, une tension sans danger. Elle peut ensuite passer à 9, 15 ou 20 V, ce qui mène à 100 W. Depuis la version 3.1, une plage étendue nommée **EPR** ajoute 28, 36 et 48 V, jusqu'à **240 W**.

| Puissance | Usage typique |
|---|---|
| 20 à 45 W | Téléphone, tablette |
| 65 W | Ultraportable |
| 100 W | Portable performant |
| 140 W | Grand portable, station mobile |
| 180 à 240 W | Portable de jeu ou de calcul |

Un mode appelé **PPS** ajuste la tension par petits pas pendant la charge. Certains téléphones l'exigent pour atteindre leur vitesse maximale ; un chargeur puissant mais sans PPS les recharge alors plus lentement.

### Les logos USB-IF à reconnaître

L'USB-IF a défini des logos qui affichent en clair le débit et la puissance : « 40Gbps », « 60W », « 240W ». Un câble certifié porte ceux qui le concernent. Du côté de la puissance, deux familles existent aujourd'hui :

- le câble **60 W**, qui laisse passer 3 A ;
- le câble **240 W**, qui laisse passer 5 A et contient une puce d'identification, l'**e-marker**.

La puce sert de garantie. Avant d'envoyer 5 A, le chargeur demande au câble s'il peut les supporter ; sans réponse, il s'arrête à 3 A, donc à 60 W. Vous croiserez aussi des câbles marqués **100 W**. Ils possèdent une puce et acceptent 5 A, mais datent d'avant la plage étendue. Ils restent valables jusqu'à 100 W, et l'organisme ne les certifie plus au profit des modèles à 240 W.

Un point trompe beaucoup d'acheteurs : la puissance et le débit sont *indépendants*. Un câble 240 W peut n'offrir que l'USB 2.0. Pour un câble qui sait tout faire, il faut lire les deux mentions.

**Erreur fréquente.** « Mon chargeur de 240 W ne charge qu'à 60 W. » Trois maillons décident : ce que le chargeur peut donner, ce que le câble laisse passer et ce que l'appareil demande. Ici, le câble n'a pas de puce. Le chargeur a bien fait son travail en refusant de le surcharger.

**Cas concret.** « Mon ordinateur charge lentement avec le chargeur d'un collègue. » On vérifie les trois maillons dans l'ordre. La puissance du chargeur est-elle suffisante sur *cette* prise du bloc ? Le câble porte-t-il la mention 240 W ? Le port de l'ordinateur accepte-t-il l'alimentation ? Dans un bureau où circulent vingt câbles identiques, une étiquette sur chacun évite des heures de recherche.

## 29. Thunderbolt (jusqu'à Thunderbolt 5)

Le Thunderbolt est un protocole développé par Intel, qui emprunte la prise USB-C depuis sa troisième version. Sa particularité n'est pas seulement la vitesse. C'est la **garantie** : là où l'USB4 laisse beaucoup de fonctions facultatives, un port Thunderbolt certifié les offre toutes.

| Version | Débit | Puissance de charge | Particularité |
|---|---|---|---|
| Thunderbolt 3 | 40 Gb/s | Jusqu'à 100 W | A servi de base à l'USB4 |
| Thunderbolt 4 | 40 Gb/s | Jusqu'à 100 W en général | Mêmes débits, exigences minimales relevées |
| **Thunderbolt 5** | **80 Gb/s** dans chaque sens | Jusqu'à 240 W selon l'appareil | **120 Gb/s** vers l'écran, mode *Bandwidth Boost* |

Thunderbolt 5 a été présenté par Intel en septembre 2023[^m29-tb5], et les premiers appareils sont arrivés en 2024. On le rencontre sur des portables haut de gamme, des Mac et des stations d'accueil. Il s'appuie sur les mêmes bases que l'USB4 version 2.0.

Le Thunderbolt fait passer du **PCIe dans le câble**. Tout ce qui se branche normalement *à l'intérieur* d'un ordinateur peut donc se brancher à l'extérieur. Cela rend possibles des stations d'accueil complètes, des SSD externes presque aussi rapides qu'un disque interne, des cartes graphiques externes, ou *eGPU*, et le chaînage de plusieurs appareils sur un seul port. Une carte graphique externe reste toutefois un peu moins rapide que la même carte à l'intérieur, parce que la liaison est plus étroite.

### Thunderbolt vs USB-C, la clarification

L'USB-C est la forme de la prise ; le Thunderbolt est un protocole qui l'utilise. Tout port Thunderbolt accepte un appareil USB-C ordinaire. L'inverse n'est pas vrai : un appareil Thunderbolt branché sur un simple port USB-C fonctionnera mal, ou pas du tout. Un petit **éclair** à côté de la prise signale le Thunderbolt. Le même éclair désigne parfois, sur un téléphone ou une batterie externe, une simple charge rapide ; on le confirme donc sur la fiche.

**Sécurité.** Donner accès au PCIe, c'est donner accès à la mémoire de l'ordinateur. Un appareil malveillant branché sur un port Thunderbolt peut tenter d'y lire des secrets sans passer par le système. En 2020, le chercheur Björn Ruytenberg a montré sous le nom de *Thunderspy* que les protections alors en place pouvaient être contournées avec un accès physique de quelques minutes. Les machines récentes disposent de défenses, décrites au chapitre 44.

**Erreur fréquente.** Relier une station Thunderbolt avec un câble de charge trouvé dans un tiroir. Il faut un câble qui porte l'éclair *et* un chiffre, 3, 4 ou 5. Un câble de charge ne fera jamais passer 40 Gb/s, ni la moindre ligne PCIe.

## 30. Périphériques, hubs et docks

Un **clavier** ou une **souris** se relie de trois façons. Le fil est le plus simple et le plus fiable. Le Bluetooth évite d'occuper un port, avec un léger délai et parfois une absence dans l'UEFI. Le récepteur radio à 2,4 GHz, vendu avec l'appareil, offre une réactivité proche du fil ; il convient au jeu.

Pour une **webcam**, la taille du capteur et la lumière de la pièce comptent davantage que la résolution annoncée. Pour un **disque externe**, la vitesse réelle est celle du plus lent des trois maillons : le disque, le câble, le port. Mettre un disque dur mécanique dans un boîtier à 20 Gb/s ne l'accélère pas.

Un **hub** multiplie les prises, mais ne multiplie rien d'autre : tous les appareils se partagent le débit et le courant du port d'origine. Un hub **alimenté**, avec son propre bloc, devient nécessaire dès que l'on y branche des disques. Une **station d'accueil**, ou *dock*, va plus loin et réunit écrans, réseau, USB et charge. Ses possibilités dépendent d'abord du port de l'ordinateur, et ensuite seulement de la station.

**Erreur fréquente.** Un disque externe se déconnecte sans cesse sur un hub déjà chargé. Le courant ne suffit pas. On le branche directement, ou l'on passe à un hub alimenté.

**Cas concret.** Une station n'affiche qu'un seul écran alors qu'on en veut deux. Reliée en USB-C simple, elle ne reçoit qu'un flux DisplayPort, qu'elle peut diviser par MST si l'ordinateur le permet. Avec un Mac, qui n'étend pas le bureau en MST, le second écran affichera la même image que le premier. Une station Thunderbolt ou USB4 règle la question, à condition que l'ordinateur ait le port correspondant et que son processeur accepte deux écrans externes. Le nombre de prises présentes sur la station ne prouve rien.

[^m29-tb5]: Intel, *Intel Introduces Thunderbolt 5 Connectivity Standard*, 12 septembre 2023. https://www.intc.com/news-events/press-releases/detail/1648/intel-introduces-thunderbolt-5-connectivity-standard
