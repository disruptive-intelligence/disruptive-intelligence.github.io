---
title: 'Partie 10 — Énergie : chargeurs, batteries, protection'
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

L'énergie se négocie, se stocke et se protège. Cette partie applique une même règle, celle du plafond et du maillon faible, à un téléphone, à une voiture et à une salle de serveurs.

## 39. Chargeurs, charge rapide et charge sans fil

Un vieux port USB fournit 2,5 à 5 W, et recharge un téléphone en une nuit. La **charge rapide** augmente la tension, le courant ou les deux, après une négociation. L'**USB Power Delivery**, décrit au [chapitre 28](07-partie-7-usb-thunderbolt-et-peripheriques.md#28-usb-c-usb4-et-usb-power-delivery), est le langage universel. Le **Quick Charge** de Qualcomm est plus ancien, et ses versions récentes s'y rattachent. D'autres fabricants gardent un protocole **propriétaire**, qui atteint 80, 100 W ou davantage, mais *seulement* avec leur chargeur et leur câble.

Dans l'Union européenne, le choix s'est simplifié. Les téléphones, tablettes, casques et appareils semblables vendus depuis la fin de 2024 doivent se recharger en USB-C, et les nouveaux ordinateurs portables depuis le 28 avril 2026[^m39-usbc]. Un appareil qui charge rapidement doit aussi accepter l'USB Power Delivery. Il peut garder son protocole maison, mais seulement en plus. L'acheteur a enfin le droit de prendre l'appareil *sans* chargeur.

Les blocs récents sont petits et puissants grâce au **nitrure de gallium**, ou GaN, un matériau qui remplace le silicium et chauffe moins. La taille n'est donc plus un indice de puissance.

La charge rapide a un coût. Elle produit de la chaleur, et la chaleur use la batterie. C'est pourquoi l'appareil ralentit de lui-même quand il se remplit ou quand il fait chaud. Il n'y a rien d'anormal à passer de 10 à 50 % en vingt minutes, puis à attendre une heure pour les derniers pour cent.

### Charge sans fil

Deux bobines de cuivre se font face, et l'une transmet son énergie à l'autre par un champ magnétique. C'est l'**induction**, et la norme s'appelle **Qi**. Si les bobines sont mal alignées, une grande partie de l'énergie se perd en chaleur.

La version **Qi2** ajoute une couronne d'aimants, issue du MagSafe d'Apple, qui place le téléphone exactement au bon endroit. Elle fournit 15 W, et 25 W dans sa version de juillet 2025[^m39-qi2]. Un téléphone annoncé « Qi2 Ready » n'a pas d'aimants : il lui faut une coque adaptée.

Même bien aligné, le sans-fil reste moins efficace que le câble. Il est plus lent, plus chaud et consomme davantage. On le choisit pour le confort.

**Erreur fréquente.** Attendre la charge ultra-rapide promise sur la boîte avec n'importe quel chargeur puissant. Si la marque utilise son propre protocole, l'appareil se contentera de la vitesse universelle. Rien n'est en panne : les deux ne parlent pas la même langue.

> **À retenir.** Un bon chargeur USB-PD à plusieurs prises remplace presque tous les autres. Lisez la puissance *par prise*, car elle se partage : un bloc de 100 W peut ne plus fournir que 65 W à l'ordinateur dès qu'on y branche un téléphone.

## 40. Batteries lithium-ion

La capacité d'une batterie s'exprime en **mAh** sur les téléphones, et plus rigoureusement en **Wh**. On passe de l'un à l'autre en multipliant les milliampères-heures par la tension, puis en divisant par mille. Une batterie externe de 20 000 mAh à 3,7 V contient donc 74 Wh. Comparer deux batteries en mAh n'a de sens qu'à tension égale ; les wattheures se comparent toujours. Vous ne récupérerez d'ailleurs qu'une partie de cette énergie, car la conversion en consomme.

Un **cycle** correspond à une charge complète *cumulée* : deux recharges de 50 % comptent pour un. Après quelques centaines à un millier de cycles, la capacité baisse nettement. Le téléphone tient moins longtemps, puis s'éteint à 20 % par temps froid, parce que la batterie usée ne fournit plus les pointes de courant.

Trois choses accélèrent ce vieillissement. La chaleur est de loin la première. Viennent ensuite le maintien prolongé à 100 % et les décharges complètes. Les bonnes habitudes en découlent :

- éviter la voiture au soleil et la charge sous un oreiller ;
- activer la limite à 80 % sur un portable qui reste branché ;
- ne pas s'inquiéter d'une charge complète avant un voyage ;
- stocker un appareil inutilisé autour de 50 %, jamais vide.

Le droit européen pousse à la réparation. Depuis juin 2025, les téléphones et tablettes neufs doivent respecter des exigences de durabilité. À partir du 18 février 2027, les batteries portables devront en principe pouvoir être retirées et remplacées par l'utilisateur, avec des outils courants, sous réserve d'exceptions[^m40-batt]. Cela ne signifie pas le retour des coques que l'on ouvre à l'ongle.

**Danger.** Une batterie qui **gonfle** est une urgence. Le capot se soulève, le pavé tactile devient dur, l'écran se décolle. On éteint l'appareil, on le débranche, on cesse de s'en servir. On ne la perce pas, on n'appuie pas dessus pour refermer le capot, et on la dépose dans un point de collecte en prévenant le personnel. Le risque est l'**emballement thermique**, une réaction qui s'entretient seule, dégage des fumées toxiques et reprend parfois après extinction.

**Cas concret.** Un portable de quatre ans ne tient plus que vingt minutes. Sous Windows, la commande `powercfg /batteryreport` crée un rapport qui compare la capacité actuelle à celle d'origine : il en reste 38 %. Remplacer la batterie coûte bien moins qu'une machine neuve et prolonge celle-ci de plusieurs années.

## 41. Charge des véhicules électriques

Une voiture électrique applique à grande échelle tout ce que le [chapitre 1](01-partie-1-fondations-physiques.md#1-electricite-signal-et-energie) a présenté.

### AC vs DC : le point clé

Le réseau fournit du courant alternatif, et une batterie ne se remplit qu'en courant continu. Il faut donc convertir. La seule question est de savoir *où*.

En **charge AC**, la borne se contente de transmettre le courant du réseau. C'est le **chargeur embarqué** de la voiture qui convertit, et comme il doit rester petit et léger, il limite la puissance, en général à 7, 11 ou 22 kW. C'est la charge de la maison et du bureau.

En **charge DC**, la conversion a lieu dans la borne, grosse armoire que personne n'a besoin de transporter. Le courant continu va directement à la batterie. On atteint 50 à 400 kW, sur les autoroutes notamment.

```mermaid
flowchart TB
  R["Réseau électrique, alternatif"] --> A["Borne AC"] --> E["Chargeur embarqué<br/>7, 11 ou 22 kW"] --> B["Batterie, continu"]
  R --> D["Borne DC : convertit elle-même<br/>50 à 400 kW"] --> B
```


### Les prises

La **prise domestique** ordinaire délivre environ 2 kW. Elle dépanne, à condition que l'installation soit saine, car elle n'est pas conçue pour ce courant pendant dix heures. Une **borne murale**, ou *wallbox*, fournit 7 kW en monophasé et jusqu'à 22 kW en triphasé. En France, au-delà de 3,7 kW, elle doit être posée par un installateur qualifié.

Le **Type 2** est la prise européenne de la charge AC. Le **CCS Combo 2** lui ajoute deux gros contacts pour la charge DC. Le **CHAdeMO**, d'origine japonaise, disparaît peu à peu en Europe. En Amérique du Nord, la prise de Tesla s'est imposée sous le nom de **NACS**.

La puissance n'est pas constante pendant la charge. Elle atteint son maximum entre 10 et 50 % environ, puis baisse, et s'effondre au-delà de 80 % pour préserver la batterie. Sur un long trajet, deux arrêts courts font donc gagner du temps sur un seul arrêt long. Par grand froid, la batterie doit d'abord être réchauffée.

> **À retenir.** C'est la logique de l'USB-C, à une autre échelle. La puissance réelle est le *minimum* entre ce que la borne donne, ce que le câble supporte et ce que la voiture accepte.

**Cas concret.** « Ma voiture charge lentement sur une borne de 22 kW. » Son chargeur embarqué plafonne à 11 kW, ou à 7. La borne n'y est pour rien, et payer un modèle plus puissant à la maison n'y changerait rien non plus.

## 42. Onduleurs et protection électrique

Une **multiprise simple** ne protège de rien. Un **parasurtenseur** absorbe les pics de tension, comme ceux que provoque la foudre au loin. Il s'use à chaque choc, et un voyant indique s'il fonctionne encore. Aucun des deux ne sert en cas de coupure.

L'**onduleur**, ou UPS, contient une batterie qui prend le relais. Il en existe trois types. Le modèle **offline** laisse passer le courant du secteur et bascule en quelques millisecondes quand il disparaît ; il convient à un poste de bureau. Le modèle **line-interactive** corrige en plus les variations de tension sans toucher à la batterie ; c'est le bon choix pour un NAS ou un petit serveur. Le modèle **online**, à double conversion, transforme en permanence l'alternatif en continu, puis de nouveau en alternatif. Les appareils ne voient jamais le secteur, et il n'y a aucun temps de basculement. On le réserve aux équipements critiques, car il coûte plus cher, chauffe et consomme.

Deux chiffres figurent sur un onduleur, les **VA** et les **W**. Ce sont les watts qui comptent pour savoir ce que l'on peut brancher, et ils sont toujours inférieurs. L'autonomie dépend de la charge : le même appareil tiendra cinq minutes à pleine puissance et une demi-heure avec une simple box. Une imprimante laser n'y a pas sa place, à cause de ses pointes de consommation.

> **À retenir.** Un onduleur ne sert pas d'abord à continuer de travailler. Il sert à **s'arrêter proprement**. Relié en USB ou par le réseau, il prévient le serveur ou le NAS, qui ferme ses fichiers et s'éteint avant que la batterie soit vide.

La batterie de l'onduleur vieillit aussi. Elle se remplace tous les trois à cinq ans, et beaucoup d'installations découvrent le jour de la coupure qu'elle était morte depuis longtemps. Un essai annuel, planifié et noté, évite cette mauvaise surprise.

**Cas concret.** Un NAS domestique subit plusieurs coupures par hiver. À la troisième, son système de fichiers est endommagé. Un petit onduleur line-interactive, relié en USB et configuré pour lancer l'arrêt au bout de cinq minutes, protège désormais les données pour un coût modeste. On vérifie que cela marche en débranchant réellement l'onduleur du mur.

[^m39-usbc]: Service-Public Entreprendre, *Quels équipements électroniques doivent utiliser le chargeur universel (USB-C) ?* https://entreprendre.service-public.gouv.fr/vosdroits/F38511
[^m39-qi2]: GSMArena, *Qi2 25W is official, promises hundreds of devices will support it*, juillet 2025. https://www.gsmarena.com/qi2_25w_is_official_promises_hundreds_of_devices_will_support_it-news-68741.php
[^m40-batt]: Commission européenne, *Lignes directrices sur la possibilité de retirer et de remplacer les batteries portables*, C/2025/214. https://eur-lex.europa.eu/eli/C/2025/214/oj
