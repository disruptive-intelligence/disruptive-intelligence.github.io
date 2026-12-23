---
title: Annexe D — Cheat sheets techniques
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Annexes
  - index.md
---

## Explorateurs blockchain (interface web)

```
# Adresse et transaction Bitcoin
https://mempool.space/address/[ADRESSE_BTC]
https://mempool.space/tx/[TXID]

# Adresse Ethereum (Etherscan)
https://etherscan.io/address/[ADRESSE_ETH]

# Adresse Tron, réseau principal de l'USDT (Tronscan)
https://tronscan.org/#/address/[ADRESSE_TRON]

# Arkham (compte gratuit, étiquettes d'attribution à vérifier)
https://intel.arkm.com/explorer/address/[ADRESSE]
```


> **Une adresse consultée est une adresse révélée.** L'explorateur voit votre IP et ce que vous cherchez. Pour une enquête sensible, passer par une connexion de recherche dédiée ou par son propre nœud.

## Requêtes d'infrastructure (identification de bulletproof hosting)

```bash
# RDAP d'un domaine (remplace le WHOIS pour les domaines génériques)
curl -sL "https://rdap.org/domain/[DOMAINE]"

# WHOIS, encore utile pour certaines extensions nationales
whois [DOMAINE]

# WHOIS historique : service payant, à interroger depuis l'interface
# (DomainTools, SecurityTrails)

# Domaines vus sur la même IP : interface SecurityTrails,
# ou base de DNS passif. Résultat jamais exhaustif.

# Certificate Transparency (certificats émis pour un domaine)
# Via crt.sh :
curl "https://crt.sh/?q=%25.[DOMAINE]&output=json"

# Shodan (services exposés sur une IP)
shodan host [IP]

# Censys (alternative à Shodan) : interface web
https://platform.censys.io/

# Réputation d'une IP dans AbuseIPDB (clé d'API gratuite)
curl -G "https://api.abuseipdb.com/api/v2/check" \
  --data-urlencode "ipAddress=[IP]" -d maxAgeInDays=90 \
  -H "Key: [CLE_API]" -H "Accept: application/json"
```


**Lire ces résultats sans se tromper :**

- **AbuseIPDB et consorts** reflètent des signalements, pas une vérification. Une IP de CDN ou de proxy partagé peut avoir un mauvais score sans être malveillante, et une IP neuve un score nul.
- **crt.sh** montre les certificats *émis*. Un nom qui y figure n'a pas forcément servi, et le service est souvent lent : réessayer avant de conclure à l'absence.
- **Interroger est parfois visible.** Une requête DNS vers le domaine de l'attaquant arrive sur son serveur. Préférer les bases passives, et ne jamais visiter directement le site.

## Requêtes Maltego (transforms clés pour la cartographie)

| Objectif | Transform recommandée | Source |
|----------|----------------------|--------|
| Enrichir un domaine | DNS → IP, RDAP/WHOIS, sous-domaines | Standard |
| Reverse IP | IP → Domaines co-hébergés | SecurityTrails |
| Certificats | Domaine → Certificats CT | crt.sh, Censys |
| Réputation hash | Hash → VirusTotal reports | VirusTotal |
| Recherche de pseudo | Pseudo → Profils sociaux (faux positifs fréquents) | Sherlock, WhatsMyName |
| Enrichissement email | Email → Breaches, domaines | HIBP |
| Analyse wallet | Wallet → Transactions, clusters | Connecteur de l'éditeur retenu |

## Outils OSINT — Aide-mémoire

| Besoin | Outil | Gratuit/Payant | URL |
|--------|-------|---------------|-----|
| WHOIS historique | DomainTools | Payant | domaintools.com |
| WHOIS historique | SecurityTrails | Freemium (Recorded Future) | securitytrails.com |
| Certificate Transparency | crt.sh | Gratuit | crt.sh |
| Recherche de pseudo | Sherlock | Gratuit (OSS) | github.com/sherlock-project |
| Recherche de pseudo | WhatsMyName | Gratuit (OSS) | whatsmyname.app |
| Données compromises | DeHashed | Payant ; revend des données issues de fuites, à n'utiliser qu'après avis juridique | dehashed.com |
| Présence dans une fuite | Have I Been Pwned | Gratuit (limité) ; n'expose pas les données elles-mêmes | haveibeenpwned.com |
| Données compromises, archives | IntelX | Freemium ; même réserve juridique | intelx.io |
| Scan de ports | Shodan | Freemium | shodan.io |
| Scan de ports | Censys | Freemium | platform.censys.io |
| Blockchain Bitcoin | mempool.space | Gratuit (OSS) | mempool.space |
| Blockchain Ethereum | Etherscan | Gratuit | etherscan.io |
| Blockchain Tron (USDT) | Tronscan | Gratuit | tronscan.org |
| Adresses signalées | Chainabuse | Gratuit ; signalements non vérifiés | chainabuse.com |
| Blockchain attribution | Arkham Intelligence | Freemium | intel.arkm.com |
| Blockchain forensics | Chainalysis Reactor | Payant (institutions) | chainalysis.com |
| Blockchain forensics | TRM Labs | Payant | trmlabs.com |
| Blockchain forensics | Crystal Intelligence | Payant | crystalintelligence.com |
| Analyse de réseau | Gephi | Gratuit (OSS) | gephi.org |
| Cartographie relationnelle | Maltego | Freemium | maltego.com |
| Notes liées | Obsidian | Gratuit | obsidian.md |
| Analyse formelle | i2 Analyst's Notebook | Payant (institutionnel) | i2group.com |
| Graphes simples | yEd | Gratuit | yworks.com |
| Suivi des groupes de rançongiciel | Ransomware.live | Gratuit ; agrège des revendications | ransomware.live |
| Partage d'indicateurs | MISP, OpenCTI | Gratuit (OSS) | misp-project.org, filigran.io |
| Monitoring dark web | Flare | Payant | flare.io |
| Monitoring forums | Recorded Future | Payant | recordedfuture.com |

---
