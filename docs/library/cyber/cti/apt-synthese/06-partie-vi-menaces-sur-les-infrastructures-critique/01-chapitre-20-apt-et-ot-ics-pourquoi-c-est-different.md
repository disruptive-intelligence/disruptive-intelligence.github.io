---
title: 'Chapitre 20 — APT et OT/ICS : pourquoi c''est différent'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VI — Menaces sur les infrastructures critiques et l'OT
  - index.md
---

L'environnement OT (Operational Technology) a des spécificités qui changent radicalement la donne de la cybersécurité. Les **protocoles industriels** (IEC 104, IEC 61850, Modbus, DNP3, OPC) n'ont pas d'authentification native — si un attaquant atteint le réseau OT, il peut envoyer des commandes aux automates sans credential. La **convergence IT/OT** croissante (les postes d'ingénierie OT sont connectés au réseau IT pour la maintenance, la supervision, et les mises à jour) crée un chemin d'attaque du réseau bureautique vers les systèmes de contrôle. Les **systèmes hérités** (automates et systèmes de supervision avec 15-20 ans d'âge) ne sont souvent pas patchables et ne supportent pas les agents EDR. Et l'**impact physique** est le différenciateur fondamental : une attaque OT réussie peut provoquer des blackouts, des explosions, des contaminations, ou des accidents industriels.

Le modèle d'attaque OT typique : accès initial via IT (phishing, exploitation de VPN) → mouvement latéral dans le réseau IT → pivot vers OT via un poste d'ingénierie à double connexion (le « jump host ») → reconnaissance du réseau OT (identification des automates, des protocoles, de la topologie) → manipulation des automates (envoi de commandes via les protocoles industriels). L'ensemble prend des semaines à des mois — l'attaquant doit comprendre le processus industriel avant de pouvoir le manipuler.

![Trois modèles côte à côte : Purdue avec DMZ, ISA/IEC 62443 et IIC](../../../../assets/apt-synthese-purdue-iec62443.webp)

*À gauche, le modèle Purdue et ses deux DMZ. Au centre, l’approche ISA/IEC 62443, par zones reliées par des conduits contrôlés. Figure : NIST, [SP 800-82r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), figure 16 (recadrée).*

**Pénétrer n'est pas saboter.** Être entré dans le réseau d'une centrale ne donne pas le pouvoir de l'arrêter. Il faut comprendre quel automate commande quelle vanne, ce que l'opérateur verra, et quelles protections mécaniques prendront le relais. Cette difficulté offre du temps au défenseur. Elle diminue lorsque les installations se ressemblent toutes, comme des centaines de parcs éoliens ou de vitrines réfrigérées équipés du même boîtier. L'attaquant apprend alors une fois et agit partout.

---
