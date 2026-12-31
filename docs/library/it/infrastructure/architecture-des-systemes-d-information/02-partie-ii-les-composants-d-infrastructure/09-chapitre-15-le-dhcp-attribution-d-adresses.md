---
title: Chapitre 15 — Le DHCP (attribution d'adresses)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 15.1 À quoi ça sert

Ce composant, le service **DHCP**, donne automatiquement à une machine qui démarre son adresse, son masque, sa passerelle et l'adresse de son résolveur. Configurer six cents postes à la main serait très long, et le moindre changement de plan d'adressage obligerait à tous les reprendre. L'attribution automatique rend le poste indifférent au réseau sur lequel on le branche.

## 15.2 La séquence, et ce qu'elle distribue

La machine démarre sans adresse. Elle demande à la cantonade : « quelqu'un peut-il me configurer ? ». Le serveur répond et lui propose une adresse pour une durée limitée, appelée *bail*, avec un masque, une passerelle, un ou plusieurs résolveurs, et parfois un domaine, un serveur de temps ou un proxy. La machine accepte, puis renouvelle avant l'expiration.

Retenez bien ce que contient la réponse. Ce composant ne distribue pas seulement une adresse : il distribue la *configuration réseau complète*. Une erreur dans l'adresse du résolveur, et six cents postes perdent la résolution de noms.

Remarquez aussi que la machine fait confiance au premier qui répond. Un serveur non déclaré, branché par erreur ou par malveillance, peut donc distribuer une fausse passerelle ou un faux résolveur. Les switchs savent s'en protéger en n'acceptant ces réponses que sur certaines prises, à condition que la fonction soit activée.

### Exemple — un seul serveur pour douze VLAN

La demande « à la cantonade » ne sort pas du segment : c'est une diffusion, et un routeur ne la transmet pas. Faut-il un serveur DHCP par VLAN ? Non. On configure sur le routeur de chaque segment un **relais DHCP**, qui reprend la demande et l'adresse au serveur central en précisant d'où elle vient. Le serveur choisit alors une adresse dans la bonne plage. Quand un nouveau VLAN est créé et que ses machines n'obtiennent aucune adresse, alors que tout va bien ailleurs, c'est très souvent ce relais que l'on a oublié.

## 15.3 Le bail, et pourquoi la panne est différée

Prenons un bail de huit jours, que les machines commencent à renouveler à mi-parcours. Le jour 0, le serveur tombe. Il ne se passe rien, car toutes les machines ont encore une adresse valide. À partir du jour 4 au plus tard, les renouvellements échouent, mais les machines gardent leur adresse et réessaient. Ensuite, les baux arrivent à échéance les uns après les autres, et les machines perdent leur adresse une par une, dans un ordre qui paraît aléatoire.

C'est la panne différée par excellence, et l'une des plus difficiles à relier à sa cause. Plusieurs jours peuvent séparer l'incident de ses premiers effets.

### Scénario — des postes tombent au hasard depuis trois jours

Chaque jour, quelques postes n'ont plus de réseau, sans point commun apparent. On soupçonne le matériel, puis le switch. En réalité, le serveur d'attribution est arrêté depuis plusieurs jours. Il ne figure sur aucun schéma. Pour le reconnaître, regardez qui est touché : des postes dont le bail a expiré, ou qui viennent d'arriver sur ce réseau, et non un groupe géographique. Sous Windows, une adresse commençant par `169.254` confirme que la machine n'a reçu aucune réponse.

## 15.4 Ce qu'il fait à la donnée

Rien. Mais il sait quelle machine est apparue, quand, et avec quelle adresse matérielle. C'est une source précieuse pour un inventaire, et elle est rarement exploitée.

## 15.5 Sur un schéma

Presque jamais. C'est encore un flux de dépendance.

### Contrainte et coût

L'attribution automatique évite de configurer chaque machine et permet de changer un plan d'adressage sans toucher aux postes. Elle ajoute une dépendance au démarrage, et une erreur s'y propage à tout le parc. Surtout, une machine peut apparaître sur le réseau sans être déclarée nulle part : on la branche, elle obtient une adresse, elle fonctionne, sans avoir été inventoriée, autorisée ni supervisée. Le [§24.1](../04-partie-iv-les-reseaux-et-les-zones/01-chapitre-24-le-lan-reseau-local-et-la-segmentation.md#241-le-segment-unite-de-base) présentera le contrôle d'accès au réseau, qui répond à ce problème.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Il est en DHCP » | La machine reçoit sa configuration automatiquement | Son adresse change-t-elle ? Cela affecte les règles de filtrage par adresse |
| « On lui a mis une IP fixe » | Une adresse constante | En dur sur la machine, ou réservée sur le serveur ? Ce n'est pas la même chose |
| « Un poste a pris une mauvaise IP » | Un conflit, ou un serveur non autorisé | Un serveur d'attribution non déclaré est un incident de sécurité |
