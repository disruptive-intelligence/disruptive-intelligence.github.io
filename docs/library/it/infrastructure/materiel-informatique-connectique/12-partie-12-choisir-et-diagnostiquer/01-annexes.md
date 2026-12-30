---
title: Annexes
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - ../index.md
- - Partie 12 — Choisir et diagnostiquer
  - index.md
---

Ces trois annexes sont des outils : les organismes qui font foi, des fiches à consulter en situation, et cinq exercices pour s'entraîner.

## Annexe A — Sources et standards à surveiller

Les débits, les puissances et les versions changent avec les normes. En cas de doute, l'organisme qui publie la norme fait foi, avant les revendeurs et les blogs.

| Domaine | Organisme | Ce qu'il définit |
|---|---|---|
| Vidéo HDMI | [HDMI Licensing Administrator](https://www.hdmi.org/) | Versions HDMI, câbles Ultra High Speed et Ultra96 |
| Vidéo sur ordinateur | [VESA](https://vesa.org/) | DisplayPort, DisplayHDR, Adaptive-Sync |
| USB | [USB-IF](https://www.usb.org/) | USB, USB4, Power Delivery, logos |
| Thunderbolt | [Intel](https://www.thunderbolttechnology.net/) | Thunderbolt 3, 4 et 5 |
| Wi-Fi | [Wi-Fi Alliance](https://www.wi-fi.org/) et IEEE 802.11 | Certifications et normes sans fil |
| Bus interne | [PCI-SIG](https://pcisig.com/) | PCI Express |
| Mémoire | [JEDEC](https://www.jedec.org/) | DDR4, DDR5, CAMM2 |
| Stockage flash | [NVM Express](https://nvmexpress.org/) | Interface NVMe |
| Stockage d'entreprise | [SNIA](https://www.snia.org/) | Vocabulaire et bonnes pratiques |
| Réseau filaire | IEEE 802.3, TIA et ISO/IEC 11801 | Ethernet, PoE, catégories de câbles |
| Charge sans fil | [Wireless Power Consortium](https://www.wirelesspowerconsortium.com/) | Qi et Qi2 |
| Domotique | [Connectivity Standards Alliance](https://csa-iot.org/) | Matter et Zigbee |
| Gestion des serveurs | [DMTF](https://www.dmtf.org/standards/redfish) | Redfish |
| Électricité | IEC et AFNOR | Sécurité, prises, installations |

Plusieurs de ces organismes tiennent une base publique des produits certifiés. C'est le meilleur moyen de vérifier une mention flatteuse sur un emballage.

## Annexe B — Fiches réflexes

Chaque fiche tient en quelques lignes, à relire en magasin ou devant la machine.

### B.1 — Choisir un câble USB-C (ch. 28)

1. **Pour de la vidéo**, le port doit gérer l'Alt Mode, l'USB4 ou le Thunderbolt, et le câble ne doit pas être un simple câble de charge.
2. **Pour plus de 60 W**, prendre un câble marqué 240 W.
3. **Pour du débit**, lire la mention en Gbps, et rester court : un mètre au plus à 80 Gb/s en passif.
4. **Pour une station ou une carte graphique externe**, exiger l'éclair suivi d'un chiffre.
5. **Dans tous les cas**, étiqueter le câble en rentrant.

### B.2 — Choisir un écran (ch. 19-21, 45)

1. Partir de l'usage : IPS en 16:10 pour écrire, haute fréquence avec VRR pour jouer, écran calibrable pour créer.
2. Calculer la densité, pas seulement la résolution.
3. Vérifier par quelle prise on atteint la fréquence annoncée.
4. Ignorer la mention DisplayHDR 400.
5. Réserver l'OLED aux usages sans interface fixe permanente.

### B.3 — Choisir un chargeur (ch. 1, 39, 28)

1. Un chargeur conforme plus puissant n'abîme pas un petit appareil.
2. Préférer un modèle USB-PD à plusieurs prises, en lisant la puissance de chacune.
3. Viser au moins la puissance du bloc d'origine de l'ordinateur.
4. Vérifier si le téléphone exige le PPS ou un protocole de la marque.
5. Associer un câble de la même puissance.

### B.4 — Diagnostiquer un écran noir (ch. 47.2)

1. Vérifier l'entrée sélectionnée sur l'écran.
2. Changer le câble, puis le port.
3. Brancher sur la carte graphique, pas sur la carte mère.
4. Croiser avec un autre écran et un autre ordinateur.
5. Si l'ordinateur démarre normalement, chercher du côté de l'affichage, pas du démarrage.

### B.5 — Diagnostiquer un problème réseau (ch. 43, 47.8-47.9)

1. Tester en filaire. Si cela marche, le Wi-Fi est en cause.
2. Lire les voyants de la box et de l'ONT.
3. Remonter la chaîne : opérateur, routeur, réseau local, Wi-Fi.
4. Filaire lent : lire la vitesse négociée, changer le câble.
5. Wi-Fi lent : comparer près et loin, puis choisir la bande.

### B.6 — Lire une fiche PC portable (ch. 45)

1. Référence complète du processeur, avec son suffixe.
2. Quantité de mémoire, soudée ou non.
3. SSD remplaçable, emplacement libre.
4. Fonctions exactes de *chaque* port USB-C.
5. Batterie en wattheures, indice de réparabilité, durée des mises à jour.

### B.7 — Sécuriser une box / NAS / imprimante (ch. 44)

1. Changer les identifiants d'usine.
2. Activer les mises à jour automatiques.
3. Ne jamais exposer une interface d'administration ou un NAS sur Internet ; passer par un VPN.
4. Placer les objets connectés et les invités dans un réseau séparé.
5. Activer la double authentification.
6. Remplacer l'appareil quand le fabricant cesse de le mettre à jour.

## Annexe C — Cinq mini-labs de diagnostic (optionnels)

Ces exercices se font avec du matériel courant, ou simplement avec un papier. L'objectif n'est pas de deviner la bonne réponse, mais de dérouler la démarche. Écrivez la vôtre avant de lire la correction.

### Lab 1 — L'écran capricieux

**La situation.** Un écran 1440p à 144 Hz n'affiche que 60 Hz une fois branché à un PC. Listez vos vérifications dans l'ordre, et nommez les maillons possibles.

**La démarche attendue.** On ouvre d'abord les paramètres d'affichage, car c'est gratuit et c'est la première cause. Si 144 Hz n'est pas proposé, on examine le débit nécessaire à ce couple de résolution et de fréquence. On regarde alors le câble, puis la version du port, des deux côtés. On ne change qu'un élément à la fois. La section 47.4 donne le détail.

### Lab 2 — La charge qui n'avance pas

**La situation.** Un portable branché en USB-C se décharge en plein travail. Est-ce une panne ou un sous-dimensionnement ? Prouvez-le.

**La démarche attendue.** Le test décisif consiste à laisser la machine au repos. Si la charge remonte, le chargeur fonctionne, mais il ne suit pas la consommation en plein effort. On compare ensuite les puissances, et l'on vérifie le câble et le port. Si la charge ne remonte pas au repos, on suspecte le port, le câble ou la batterie. Les sections 47.5 et 47.11 complètent.

### Lab 3 — Le SSD fantôme

**La situation.** Un SSD M.2 neuf n'apparaît pas dans l'explorateur de fichiers. Classez les causes par probabilité.

**La démarche attendue.** On regarde dans l'UEFI. Présent, le disque n'a probablement pas été initialisé, ce qui est normal pour un disque neuf. Absent, on vérifie son type, puis le tableau de partage des lignes, puis son enfoncement. Cette première question divise le travail par deux. Voir les chapitres 6 et 8, et la section 47.7.

### Lab 4 — Le Gigabit qui n'en est pas

**La situation.** Une liaison censée atteindre 1 Gb/s plafonne à 100 Mb/s. Quel est le maillon le plus probable, et quel test le confirme ?

**La démarche attendue.** Le chiffre exact est un indice. Une liaison à 100 Mb/s n'utilise que deux paires sur quatre, ce qui oriente vers une paire coupée. On remplace le câble par un autre dont on est sûr, et l'on relit la vitesse négociée. Puis on remet l'ancien pour confirmer. Voir le chapitre 34 et la section 47.8.

### Lab 5 — La baie mystère (orienté admin sys / homelab)

**La situation.** Dans une petite baie, une prise murale ne donne plus de réseau, et un serveur ne répond plus. Décrivez vos deux démarches.

**La démarche attendue.** Avant tout, on se demande si les deux pannes ont une *cause commune* : un commutateur éteint, une alimentation coupée, un onduleur en défaut. Si ce n'est pas le cas, on les traite séparément.

Pour la prise, on suit l'étiquette jusqu'au panneau de brassage, on change le cordon, puis le port, puis on teste le câble fixe. Pour le serveur, on se connecte à son interface de gestion, iDRAC ou iLO, on regarde l'écran et les alertes matérielles, et l'on force un redémarrage si nécessaire. La prise pilotable de la baie est le dernier recours, car elle coupe le courant sans prévenir. Voir les chapitres 15, 18 et 38.

> **À retenir.** Les cinq exercices ont la même colonne vertébrale. On ne devine pas, on *isole*. Et l'on se demande à chaque fois : est-ce la prise, le câble ou le protocole, et quel est le maillon le plus faible ?
