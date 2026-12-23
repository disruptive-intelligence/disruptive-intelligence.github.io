---
title: Annexe F — Faux positifs classiques en cartographie d'écosystèmes
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Annexes
  - index.md
---

| Faux positif | Mécanisme | Comment le détecter | Gravité |
|-------------|-----------|-------------------|---------|
| **Co-localisation d'infrastructure** | Deux domaines sur la même IP chez un hébergeur bulletproof partagé | Vérifier les indicateurs de co-gestion (certificat multi-domaines, même identifiant de mesure d'audience, même code sur mesure). Si absents, le lien est non significatif. | Élevée (très fréquent) |
| **Pseudo recyclé** | Un acteur reprend le pseudo abandonné d'un autre | Vérifier la continuité (même clé PGP ? même style d'écriture ? changement brutal de comportement ?) | Élevée |
| **Wallet de transit** | Les fonds transitent par un wallet d'un service (mixer, exchange) utilisé par de nombreux acteurs | Identifier si le wallet est un nœud de service (volume élevé, flux multidirectionnels) ou un wallet personnel | Élevée |
| **Copie de TTP** | Un acteur imite délibérément les techniques d'un autre groupe | Chercher des incohérences (TTP trop parfaitement reproduites, éléments anachroniques, métadonnées qui contredisent le code) | Élevée (dans le contexte étatique) |
| **Même registrar** | Deux domaines enregistrés chez le même registrar | Non significatif sauf si le registrar est très marginal (un registrar gérant des millions de domaines ne crée pas de lien) | Faible |
| **Même crypter** | Deux malwares obfusqués avec le même service | Non significatif — les crypters sont des services commerciaux utilisés par des centaines de clients | Modérée |
| **Même loader** | Deux payloads distribués par le même loader | Faiblement significatif — les loaders distribuent de multiples payloads de clients différents | Modérée |
| **Contamination analytique** | L'analyste relie deux comptes sur la base d'un indice faible, puis interprète toutes les données suivantes à travers ce lien | Appliquer l'ACH, formuler systématiquement l'hypothèse alternative, réexaminer le lien initial | Critique (erreur méthodologique) |
| **Corrélation temporelle fortuite** | Deux événements proches dans le temps mais sans lien causal | Vérifier si la séquence temporelle est corroborée par d'autres types de liens (technique, financier, social) | Modérée |
| **Amplification médiatique** | Trois sources citent le même fait → interprété comme trois confirmations indépendantes | Remonter à la source primaire. Si les trois sources citent la même origine, c'est un seul indice | Modérée (fréquent en CTI) |
| **Infra louée successivement** | Un serveur loué par A puis restitué et reloué par B crée un faux lien temporel | Vérifier les dates de location, les changements de configuration, les discontinuités | Faible à Modérée |
| **Transaction reçue** | Dusting ou empoisonnement d'adresse : n'importe qui peut envoyer des fonds | Ne retenir que les flux sortants, ou récurrents et de montant cohérent ; comparer les adresses en entier | Modérée |
| **Marque reprise** | Un forum ou un groupe réapparaît sous le même nom, tenu par d'autres | Chercher une continuité vérifiable : clé PGP, administrateurs, accès aux anciennes bases | Élevée |
| **Certificat ou IP de CDN** | Des sites sans rapport partagent le même intermédiaire | Vérifier le propriétaire de la plage et le nombre de domaines | Élevée (très fréquent) |
| **Sinkhole** | Des domaines saisis pointent tous vers la même adresse | Reconnaître les serveurs de la police et des éditeurs ; dater la bascule | Modérée |
| **Lien inventé par un assistant** | Un modèle de langage propose une relation plausible et fausse | Exiger une source ouverte et relue par un humain | Élevée |

---

> **Note de clôture**
>
> Une cartographie utile distingue les liens établis, les rapprochements incertains et les implications pour la décision. Sa valeur dépend autant de la rigueur de la méthode que de la prudence des conclusions.
>
> La cybercriminalité est un phénomène dynamique. Les acteurs, les outils, les plateformes et les modèles économiques décrits ici évolueront. Ce qui ne changera pas, c'est la nécessité de penser en écosystème, de qualifier les liens avant de les affirmer, de distinguer ce que l'on sait de ce que l'on suppose, et de produire du renseignement analytique qui informe des décisions concrètes.
>
> *Comprendre • Relier • Analyser • Produire — avec rigueur et humilité.*
