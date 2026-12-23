---
title: Annexe E — Mapping ATT&CK par acteur
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Annexes
  - index.md
---

*Techniques ATT&CK les plus caractéristiques de 15 groupes majeurs. Les techniques marquées en gras sont les signatures distinctives. Liste simplifiée — la matrice complète pour chaque acteur est sur MITRE ATT&CK Groups.*

|Acteur                         |Initial Access                                             |Execution                                      |Persistence                                       |Cred Access                                       |Lateral Movement            |C2                                                 |Impact / Signature                                        |
|-------------------------------|-----------------------------------------------------------|-----------------------------------------------|--------------------------------------------------|--------------------------------------------------|----------------------------|---------------------------------------------------|----------------------------------------------------------|
|**APT29** (Russie/SVR)|**T1195.002** Supply chain, T1566, T1110.003 Password spraying|T1059.001 PowerShell, T1553.002 Signature valide|T1098.001 Secrets d’application, T1098.005 Appareil enregistré|**T1606.002** Jetons SAML, T1528 Jetons applicatifs|T1550.001 Jeton d’accès|T1071.001 HTTPS, **T1102** Services cloud, T1090.002|Furtivité, identité cloud|
|**APT28** (Russie/GRU 26165)|**T1566.001** Pièce jointe, T1190, T1669 Wi-Fi voisin|T1059.001 PowerShell|T1543.003, T1547|**T1003.001**, T1187 Authentification forcée (Outlook), T1557|T1021.001, T1021.002|T1071.001, T1102, T1584.008|Détournement DNS de routeurs|
|**Sandworm** (Russie/GRU 74455)|**T1195** Supply chain, T1190 Edge exploit                 |T1059, custom malware                          |**T1543.003** Services, T1053 Scheduled tasks     |T1003 Mimikatz                                    |T1021 PsExec, T1047 WMI     |T1071.001 HTTPS, custom                            |**T1485 Data Destruction, T1561 Disk Wipe**, OT protocoles|
|**Unit 29155** (Russie/GRU)    |T1190, T1566                                               |T1059, Impacket                                |T1543, T1053                                      |T1003 Mimikatz                                    |T1021                       |T1071.001                                          |T1485/T1561 Wipers (WhisperGate)                          |
|**Turla** (Russie/FSB)|**T1189** Watering hole, T1557 Interception FAI|T1059|T1014 Rootkit, T1505.002 Agent Exchange|Outils propres|T1021|T1090 Relais, T1102, liaisons satellites détournées|T1584 Infrastructure d’autres groupes|
|**Static Tundra** (Russie/FSB)|**T1190** CVE-2018-0171, T1078|T1059.008 CLI réseau|T1542.004 ROMMONkit, T1136|T1602.002 Configurations réseau|T1021|T1572 Tunnel|**T1561**, T1485 (Pologne 2025)|
|**APT41** (Chine/MSS)          |**T1195** Supply chain, T1190                              |Custom malware                                 |**T1542 Bootkits** (MoonBounce), T1014            |T1003                                             |T1021.001 RDP, T1021.002 SMB|T1071.001 HTTPS                                    |**Double mission** espionnage + cybercrime                |
|**APT40** (Chine/MSS Hainan)   |**T1190** Edge appliances                                  |Scripts, web shells                            |**T1505.003** Web shells                          |T1003                                             |T1021 SMB, RDP              |T1071.001                                          |Exploitation rapide CVE                                   |
|**APT10** (Chine/MSS Tianjin)  |**T1199** Trusted relationship (MSP)                       |Custom malware                                 |T1543.003, T1547                                  |T1003                                             |T1021                       |T1071.001                                          |MSP-based supply chain                                    |
|**Volt Typhoon** (Chine)|**T1190** Bordure|**T1059** LotL dominant|T1078 Valid accounts|**T1003.003** NTDS|T1021.001 RDP|**T1584.008** Équipements réseau, T1090.003|Pré-positionnement, T1685.005 Journaux effacés|
|**Salt Typhoon** (Chine)|T1190 failles connues|T1059.008 CLI réseau|T1136 Compte, T1098.004 Clés SSH|T1040 Capture (TACACS+)|T1021.004 SSH|**T1572** Tunnels GRE|T1602.002, interception légale|
|**Lazarus** (DPRK)|**T1566.003** Message via un service, T1195.002|**T1204** Exécution par la cible|T1543, T1547|T1555 Coffres, T1539 Cookies|T1021|T1071.001|**T1657** Vol financier|
|**APT38** (DPRK/BlueNoroff)    |**T1566** Finance social eng                               |Custom malware                                 |T1543                                             |Custom                                            |T1021                       |T1071                                              |**SWIFT**, DeFi exploits                                  |
|**APT35** (Iran/IRGC)|**T1566.002**, T1566.003 Faux profils|T1059|T1547, T1098|T1111 Interception du second facteur|Minimal|T1071.001|Usurpation individuelle|
|**APT33** (Iran/IRGC)          |**T1110.003 Password spraying** massif                     |T1059 PowerShell                               |T1543 Services                                    |T1110.003                                         |T1021.001 RDP               |T1071.001                                          |Volume, énergie                                           |
|**MuddyWater** (Iran/MOIS)     |T1566 Phishing                                             |**T1059.001 PowerShell obfusqué**              |T1547                                             |T1003                                             |T1021                       |T1071                                              |Outils open source                                        |
|**CyberAv3ngers** (Iran/CGRI-CEC)|**T0883** Équipement exposé|—|—|T1078.001 Comptes par défaut|—|—|**T0836** Paramètre modifié, T0831|

Ce tableau suit la version 20.1 d’ATT&CK (2026) ; les numéros `T08xx` viennent de la matrice industrielle. Pour consulter la matrice complète de chaque acteur : **attack.mitre.org/groups/**.

-----
