---
title: 'Chapitre 27 — Sécurité physique avancée : au-delà du badge'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie VI — Dimensions avancées
  - index.md
---

## 27.1 Les systèmes de contrôle d'accès en profondeur

**RFID basse fréquence (125 kHz).** Technologies HID ProxCard, EM4100 — largement déployées, facilement clonables. Un matériel grand public à 200 ou 300 € suffit à les copier en quelques secondes, à quelques centimètres. Ces badges n'ont aucun secret : ils émettent leur numéro à qui le demande. Ces technologies ne devraient plus être utilisées pour le contrôle d'accès de zones sensibles, mais restent massivement déployées par inertie dans de nombreuses organisations.

**RFID haute fréquence (13,56 MHz).** La puce ne fait pas tout (détail en 13.4) :

| Technologie | État fin 2026 | Condition pour s'y fier |
|---|---|---|
| MIFARE Classic | Cassé, avec porte dérobée sur des puces compatibles | Aucune, à remplacer |
| iCLASS d'origine | Cassé | Aucune, à remplacer |
| iCLASS SE, Seos | Solide, mais clé standard extraite en 2024 | Clés propres au site, cartes de configuration protégées |
| DESFire EV2, EV3 | Solide | Application chiffrée et clés diversifiées, pas de lecture du seul UID |

Un badge « compatible » bon marché acheté hors du circuit officiel peut contenir une puce différente de celle annoncée : le faire vérifier avant une commande en volume.

**Badges mobiles (NFC/BLE).** Apple Wallet, Google Wallet, applications dédiées (HID Mobile Access, SALTO JustIN) — protégés par la cryptographie du smartphone (enclave sécurisée), résistants au clonage à distance. L'avantage opérationnel est considérable : révocation à distance (en cas de perte ou de départ), provisioning sans contact physique, audit détaillé des accès. Les inconvénients : dépendance au smartphone (batterie, panne), compatibilité variable entre les fabricants de téléphones et les systèmes de contrôle d'accès, et le fait que certains sites sensibles interdisent les smartphones.

**Biométrie.** Empreintes digitales, reconnaissance faciale, reconnaissance de l'iris — offrent un facteur d'authentification non transférable (en théorie). En pratique, les systèmes biométriques ont des taux de faux rejet (l'employé légitime est refusé — frustration et contournement) et de faux acceptation (un attaquant est accepté — plus rare mais possible avec des attaques de présentation). Côté CNIL : nécessité démontrée, analyse d'impact et gabarit de préférence détenu par le salarié (23.3).

## 27.2 Le crochetage et le bypass physique

Dans le cadre d'un red team autorisé, les techniques de bypass physique complètent le social engineering quand l'accès par manipulation humaine échoue ou n'est pas applicable.

**Lock picking.** Le crochetage de serrures à goupilles standard est une compétence de base du red teamer physique. Les serrures à goupilles standard (cylindres européens de base) peuvent être ouvertes en quelques minutes par une personne entraînée. Les cylindres de haute sécurité sont bien plus résistants. En France, la certification A2P (une à trois étoiles) donne un temps de résistance testé, et une carte de propriété limite la copie des clés.

![Coupe d’une serrure à goupilles avec la clé insérée](../../../../assets/humint-social-engineering-serrure-goupilles.webp)

*Une serrure à goupilles, clé insérée : la clé aligne toutes les goupilles sur la même ligne, et le cylindre peut tourner. Image : Wapcaplet et Pbroks13, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pin_tumbler_with_key.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Portes à verrouillage électrique.** Trois points sont à contrôler lors d'un audit. Le premier est **la demande de sortie (REX, *Request to Exit*)** : une ventouse se libère de l'intérieur par un bouton ou un détecteur. Un détecteur de mouvement trop sensible ou mal orienté peut se déclencher depuis l'extérieur. On vérifie donc son réglage, et que l'ouverture est journalisée.

Le deuxième est **le pêne**. Une porte simplement claquée, sans pêne verrouillé, ne résiste pas ; on contrôle l'ajustement de la porte, le contre-pêne et la présence d'une cornière de protection.

Le troisième est **la coupure de courant**. Une ventouse s'ouvre quand l'alimentation tombe, ce que la sécurité incendie impose souvent. On prévoit une alimentation de secours et une alarme, sans jamais supprimer la fonction : l'évacuation des personnes passe avant.

**Les faiblesses architecturales.** Faux plafonds (passage entre deux pièces par le plénum), gaines techniques (passage par les conduits de câblage ou de ventilation), fenêtres non verrouillées aux étages supérieurs, cloisons légères (une cloison qui s'arrête au faux plafond ne ferme pas la pièce). Un audit de sécurité physique sérieux inclut l'évaluation de ces vecteurs.

## 27.3 Les implants physiques

Les implants physiques sont des dispositifs matériels déployés par le red teamer pour maintenir un accès persistant après l'intrusion physique.

**Clé USB drop.** Rubber Ducky (émule un clavier et exécute des commandes en quelques secondes), Bash Bunny (multi-payload, émulation de périphériques multiples), O.MG Cable (câble USB avec implant intégré — visuellement indistinguable d'un câble normal). En contexte offensif, la clé USB est déposée dans un lieu où elle sera trouvée et branchée (parking, accueil, salle de réunion) — le baiting exploite la curiosité et l'envie de rendre l'objet (Ch.2).

**Implant réseau.** LAN Turtle (implant qui se place sur un port Ethernet et fournit un accès distant au réseau interne), rogue access point WiFi (Raspberry Pi ou device dédié émettant un réseau WiFi qui capture les connections ou fournit un accès au réseau filaire), keylogger hardware (se place entre le clavier et le port USB — capture toutes les frappes).

Ces implants ne se rencontrent pas seulement dans les tests. Dans **une banque, en 2025**, un Raspberry Pi avec modem 4G est découvert sur le commutateur d'un distributeur de billets. Le modem donnait au groupe, suivi sous le nom UNC2891, un accès qui ne passait pas par le pare-feu.[^unc2891] À Sète, en décembre 2025, un outil d'accès à distance est trouvé à bord du ferry **Fantastic**. Un membre d'équipage est mis en examen et l'enquête est confiée à la DGSI.[^ferry]

**La défense** commence sur le réseau, avec l'authentification des équipements (802.1X), les ports inutilisés coupés et les prises des zones publiques isolées. Elle continue dans les locaux : un inventaire des baies avec photos de référence permet de voir ce qui a été ajouté. Une alerte signale l'apparition d'un équipement inconnu, en gardant à l'esprit qu'un modem cellulaire ne passe pas par le réseau surveillé.

La documentation de chaque implant déployé (localisation, horodatage, durée de présence, données collectées) est une obligation du rapport de red team. Chaque implant porte une étiquette avec le contact de la mission et chiffre ses données. Tous doivent être retirés à la fin du test — un implant oublié constitue une vulnérabilité réelle.

## 27.4 Conception d'un site résistant au social engineering physique

La sécurité physique contre le social engineering se conçoit dès l'architecture du site, pas comme un ajout après coup.

**Flux de circulation.** Les visiteurs et les prestataires doivent emprunter des circuits distincts des employés, avec accompagnement systématique. Les zones sensibles (R&D, salle serveur, direction) doivent être physiquement séparées des zones communes (accueil, réfectoire, salles de réunion visiteurs) avec un contrôle d'accès intermédiaire.

**Zone d'accueil comme sas de sécurité.** L'accueil ne doit pas être une simple réception — c'est un sas de sécurité qui vérifie l'identité, contacte l'hôte, émet le badge visiteur et assure l'accompagnement. Le gardien/réceptionniste doit être formé au contre-social engineering (détection des prétextes, refus poli, procédure d'escalade).

**Surveillance intégrée.** Caméras aux points d'accès et de circulation, avec monitoring en direct (pas seulement enregistrement). Détection d'anomalies (accès en horaires inhabituels, badge utilisé simultanément à deux endroits, tentatives d'accès répétées échouées).

**Durée de conservation** : la CNIL recommande de ne pas dépasser un mois pour la vidéosurveillance, avec information des salariés et des visiteurs. Pas de caméra dirigée en continu sur un poste de travail, ni dans les lieux de repos.

[^unc2891]: Group-IB, [UNC2891 bank heist](https://www.group-ib.com/blog/unc2891-bank-heist/), 2025.
[^ferry]: Security Affairs, [GNV ferry Fantastic under cyberattack probe](https://securityaffairs.com/185800/hacking/gnv-ferry-fantastic-under-cyberattack-probe-amid-remote-hijack-fears.html), décembre 2025. Enquête en cours, la personne mise en examen est présumée innocente.

---
