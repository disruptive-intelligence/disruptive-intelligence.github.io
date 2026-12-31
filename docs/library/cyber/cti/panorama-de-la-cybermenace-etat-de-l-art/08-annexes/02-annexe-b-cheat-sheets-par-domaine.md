---
title: Annexe B — Cheat sheets par domaine
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - Annexes
  - index.md
---

## B.1 — Catégories de menaces (taxonomie ENISA / CERT-EU)

| Catégorie ENISA | Domaine CERT-EU | Exemples |
|----------------|----------------|----------|
| Ransomware | Cybercrime | Akira, SafePay, Qilin, DragonForce, NailaoLocker |
| Malware | Multi-domaine | ShadowPad, PlugX, Lumma Stealer, Cobalt Strike |
| Ingénierie sociale | Multi-domaine | Phishing, vishing, smishing, BEC, pig butchering |
| Menaces sur les données | Multi-domaine | Data breach, exfiltration, vente de données |
| Menaces sur la disponibilité | Hacktivisme/Cybercrime | DDoS, carpet bombing |
| Manipulation de l'information | Influence | Désinformation, deepfakes, AI twinning |
| Attaques supply chain | Multi-domaine | Package poisoning, compromission MSP, double supply chain |
| Compromission de comptes | Multi-domaine | Credential theft, session hijacking, IAB |

## B.2 — Niveaux de confiance analytique

| Code Admiralty | Fiabilité source | Crédibilité info | Seuil CERT-EU |
|---------------|-----------------|------------------|---------------|
| A1 | Complètement fiable | Confirmée | ✅ Utilisable |
| A2 | Complètement fiable | Probablement vraie | ✅ Utilisable |
| B1 | Habituellement fiable | Confirmée | ✅ Utilisable |
| B2 | Habituellement fiable | Probablement vraie | ✅ Utilisable |
| C3 | Relativement fiable | Possiblement vraie | ❌ Exclu |
| D4 | Peu fiable | Douteuse | ❌ Exclu |
| F6 | Impossible à juger | Impossible à juger | ❌ Exclu |

| WEP | Probabilité | Usage |
|-----|-------------|-------|
| Almost certainly | >95% | Quasi-certitude fondée sur des preuves solides |
| Very likely | 80-95% | Forte probabilité, quelques incertitudes mineures |
| Likely | 55-80% | Plus probable que non, incertitudes significatives |
| Roughly even chance | 45-55% | Incertitude élevée, les deux issues sont comparables |
| Unlikely | 20-45% | Moins probable que non |
| Very unlikely | 5-20% | Faible probabilité mais pas impossible |
| Almost certainly not | <5% | Quasi-certitude négative |

## B.3 — Principaux intrusion sets actifs par nexus

| Nexus | Ensemble d'intrusion | Alias | Finalité principale | Cibles prioritaires |
|-------|---------------------|-------|--------------------|--------------------|
| Chine | Volt Typhoon | — | Prépositionnement | Infra critiques US/alliés |
| Chine | Salt Typhoon | — | Espionnage | Télécommunications |
| Chine | Mustang Panda | — | Espionnage | Gouvernements, transport maritime |
| Chine | APT41 | Wicked Panda | Espionnage + cybercrime | Multi-sectoriel |
| Chine | APT40 | Kryptonite Panda | Espionnage | Défense, tech, maritime (Indo-Pac) |
| Russie | APT28 | Fancy Bear, Forest Blizzard (GRU, unité 26165) | Espionnage | OTAN, gouvernements, défense |
| Russie | APT29 | Cozy Bear, Midnight Blizzard (ex-Nobelium), SVR | Espionnage | Diplomatie, tech, think tanks |
| Russie | Sandworm | Unit 74455 | Sabotage/espionnage | Infra critiques, Ukraine |
| Russie | Star Blizzard | Callisto | Espionnage | Think tanks, médias, ONG |
| Iran | APT42 | — | Espionnage/surveillance | Think tanks, dissidents, universités |
| Iran | MuddyWater | — | Espionnage | Finance, gouvernements |
| RPDC | Lazarus | — | Cybercrime + espionnage | Crypto, finance, défense |
| RPDC | Famous Chollima | — | Infiltration | Entreprises tech (faux employés) |
| Inde | Sidewinder | — | Espionnage | Diplomatie |

## B.4 — Vecteurs d'accès initial et défenses

| Vecteur | Prévalence | Défense P0 | Défense P1 |
|---------|-----------|-----------|-----------|
| Phishing/spearphishing | Très fréquent, surtout sur les postes | MFA résistant au phishing, sensibilisation ciblée | Gateway email avancée, sandboxing |
| Exploitation vulnérabilités | Premier vecteur des intrusions étudiées | Patching KEV/EUVD sous 48h | Programme de gestion des vulnérabilités |
| Équipements de bordure | En hausse | Patching VPN/FW, monitoring des interfaces admin | Restriction accès admin aux réseaux de gestion |
| Credentials volées (IAB) | Élevé | MFA, monitoring des forums, reset credentials exposées | PAM, détection des connexions anormales |
| Supply chain logicielle | En hausse | Vérification d'intégrité, SBOM | Audit des dépendances, build sécurisé |
| Living-off-the-Land | En hausse | EDR comportemental | Hunting proactif, restriction des outils (AppLocker) |

---
