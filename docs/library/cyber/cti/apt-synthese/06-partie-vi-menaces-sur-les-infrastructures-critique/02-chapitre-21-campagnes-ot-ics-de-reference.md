---
title: Chapitre 21 — Campagnes OT/ICS de référence
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VI — Menaces sur les infrastructures critiques et l'OT
  - index.md
---

**Stuxnet (2010)** : la première arme cyber conçue pour causer des dommages physiques. Co-attribution US/Israël. Ciblage des centrifugeuses d'enrichissement d'uranium à Natanz (Iran). Le malware manipulait les automates Siemens S7-300 pour modifier la vitesse de rotation des centrifugeuses, causant leur destruction, tout en affichant des valeurs normales aux opérateurs (manipulation de l'affichage). ~1 000 centrifugeuses mises hors service fin 2009 ou début 2010 ; l'ampleur du retard reste débattue. Stuxnet a démontré que le cyber peut causer des dommages physiques — il a ouvert l'ère des armes cyber OT.

**BlackEnergy / KillDisk — Ukraine 2015** : Sandworm a compromis 3 distributeurs d'électricité ukrainiens, coupant l'alimentation d'environ 225 000 clients pendant jusqu'à 6 heures. Premier blackout confirmé causé par une cyberattaque. L'attaque a été conduite manuellement par des opérateurs qui prenaient le contrôle à distance des systèmes SCADA.

**Industroyer / CrashOverride — Ukraine 2016** : Sandworm a déployé un malware qui manipulait directement les protocoles industriels (IEC 104, IEC 61850, OPC DA) pour ouvrir des disjoncteurs dans un poste de transformation électrique à Kiev, causant un blackout d'~1 heure. C'est le premier malware conçu spécifiquement pour attaquer les systèmes de contrôle du réseau électrique via les protocoles natifs.

**Triton / TRISIS — Arabie Saoudite 2017** : le scénario le plus dangereux. Un attaquant (attribué à la Russie, via le Central Scientific Research Institute of Chemistry and Mechanics — TsNIIKhM) a ciblé les systèmes de sécurité SIS (Safety Instrumented Systems) d'une usine pétrochimique saoudienne — les systèmes dont la seule fonction est d'empêcher les accidents en arrêtant le processus en cas de paramètres dangereux. Désactiver les SIS AVANT de provoquer une condition dangereuse = un potentiel de dommages physiques catastrophiques (explosion, fuite toxique). L'attaque a échoué car le malware a provoqué un arrêt de sécurité non anticipé, révélant l'intrusion.

**Industroyer2 — Ukraine 2022** : tentative de blackout pendant l'invasion russe, déjouée par le CERT-UA et ESET grâce à une détection en quelques heures et une réponse coordonnée. Preuve que les capacités OT continuent d'être développées et déployées. En octobre 2022, Sandworm réussit une coupure en détournant un logiciel de supervision légitime.

**Colonial Pipeline (2021)** : ransomware DarkSide sur le réseau IT de l'opérateur d'oléoduc. L'OT n'a pas été directement touché, mais l'opérateur a coupé l'OT par précaution — illustrant que la convergence IT/OT signifie qu'un incident IT peut paralyser l'OT même sans compromission directe.

**FrostyGoop — Lviv, janvier 2024** : des commandes Modbus coupent le chauffage de 600 immeubles pendant près de deux jours. Non attribué.

**Pologne — 29 décembre 2025** : plus de 30 parcs éoliens et solaires, une centrale de cogénération et une usine. Des équipements de télécommande sont rendus inutilisables ; la production et la chaleur tiennent, l'EDR bloque l'effaceur à la centrale. Des pare-feu exposés sans second facteur ont servi d'entrée.[^certpl-3] En août 2026, le CERT Polska a révélé un autre cas : une centrale qui chauffe 50 000 habitants, atteinte par un réseau mobile privé où les équipements pouvaient se joindre librement. La turbine et le traitement de l'eau se sont arrêtés, mais les opérateurs ont maintenu le chauffage.[^certpl8]

**Froid commercial français — octobre 2026** : voir Ch.14. L'accès à distance d'un équipement banal suffit à causer un dégât physique.

**Ce que ces cas ont en commun.** Alignons-les : Ukraine 2015, Pologne 2025, froid commercial 2026. Dans les trois, l'accès à distance n'était pas indispensable à la seconde près, le second facteur manquait ou ne couvrait pas tout, et l'homme sur place a limité les dégâts. La liste des mesures en découle : retirer d'Internet, exiger une authentification forte, garder une commande manuelle connue et répétée. Le code spectaculaire de Triton fait de meilleurs articles ; la télécommande oubliée fait davantage de victimes.

[^certpl-3]: CERT Polska, [rapport sur l'incident du secteur de l'énergie](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/), 30 janvier 2026.
[^certpl8]: CERT Polska, [rapport complémentaire sur le secteur de l'énergie](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/), 8 août 2026.

---
