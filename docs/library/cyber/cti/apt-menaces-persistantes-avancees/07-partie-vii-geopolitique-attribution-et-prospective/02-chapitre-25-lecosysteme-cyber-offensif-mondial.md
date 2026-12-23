---
title: Chapitre 25 — L’écosystème cyber offensif mondial
source: Cyber/01 CTI & renseignement/Menace cyber/APT — menaces persistantes avancées.md
note: APT — menaces persistantes avancées
up:
- - APT — menaces persistantes avancées
  - ../index.md
- - Partie VII — Géopolitique, attribution et prospective
  - index.md
---

## 25.1 Panorama quantitatif

Plusieurs centaines de groupes APT sont suivis publiquement. Ordres de grandeur (2026) :

- **MITRE ATT&CK Groups** : 182 groupes dans la version 20.1 (2026).
- **Malpedia** (Fraunhofer FKIE) : plusieurs milliers de familles de logiciels malveillants et leurs acteurs associés.
- **CrowdStrike** : 281 acteurs nommés dans son rapport 2026.
- **Mandiant** : 300+ intrusion sets dans son périmètre interne.
- **Microsoft Threat Intelligence** : 150+ threat actors nommés publiquement.

Ces chiffres ne s’additionnent pas : chaque éditeur découpe autrement, et un même groupe porte souvent cinq noms. Ils mesurent aussi ce que chacun **voit**. Le bilan 2025 du CERT-EU suit 174 acteurs, dont 37 % liés à la Chine, 32 % à la Russie, 11 % à la Corée du Nord et 7 % à l’Iran.

## 25.2 La prolifération des capacités

La **prolifération des capacités cyber offensives** est la tendance structurelle la plus préoccupante. Plusieurs dynamiques y contribuent.

**Frameworks C2 accessibles** :

- **Cobalt Strike** : outil commercial de pentest, largement « cracké ». Très répandu de 2018 à 2023 ; en recul depuis l’opération Morpheus (juin 2024) et les actions de son éditeur contre les copies.
- **Brute Ratel C4** : concurrent commercial, également cracké.
- **Sliver** (BishopFox, open source) : framework C2 open source, massivement adopté.
- **Havoc** (open source) : framework récent en progression.
- **Mythic** (open source) : plateforme C2 modulaire.
- **Metasploit** : pentest framework classique.
- **AdaptixC2** (open source) : adopté par des groupes criminels depuis 2025.
- **ARTEX, Cairn, PentAGI** : la génération suivante, où des agents d’IA enchaînent eux-mêmes les étapes (Ch.27).

Ces outils fournissent des capacités sophistiquées à des acteurs qui n’auraient pas les ressources pour les développer. Les TTP autrefois signature d’APT étatique deviennent accessibles à des acteurs moindres.

**Marché de la surveillance privée (PSO)** : NSO, Intellexa, Candiru, Paragon — traités au Ch.15 et Ch.18. Des **dizaines d’États** peuvent désormais **acheter** ces capacités auprès de fournisseurs commerciaux.

**Vulnerability brokers** : marchés légaux (Crowdfense, et Zerodium, qui a vidé son site en janvier 2025 sans explication) et gris, dont des acheteurs russes comme Operation Zero. Prix d’un 0-day iOS full chain : plusieurs millions de dollars. Permettent à des acteurs de niveau intermédiaire d’acquérir des capacités.

**Leaks d’outils étatiques** :

- **Shadow Brokers** (2016-2017) : outils NSA (EternalBlue, réutilisé dans WannaCry et NotPetya, DoublePulsar).
- **Vault 7** (2017) : outils CIA via WikiLeaks.
- **Leak i-Soon** (février 2024) : écosystème contractor chinois.
- **ContiLeaks** (2022) : opérations internes d’un groupe ransomware majeur.

Seules les deux premières ont donné des **armes** à d’autres. i-Soon et Conti ont surtout donné des **preuves** aux enquêteurs.

**Initial Access Brokers (IAB)** : vendent des accès obtenus sur des forums dark web. Un acteur qui ne sait pas compromettre peut acheter un accès pour quelques centaines ou milliers de dollars. Fragmentation de la chaîne d’attaque.

**IA offensive** : usage de LLM et d’IA générative pour améliorer le phishing, générer du code, détecter des vulnérabilités, amplifier les campagnes d’influence. Impact croissant (voir Ch.27).

## 25.3 Le modèle contractor comme industrie offensive

Le modèle des **contractors civils** mandatés pour des opérations cyber étatiques est une dimension structurelle de l’écosystème contemporain.

**Chine — i-Soon et ses pairs** : le leak i-Soon (Ch.8) a documenté un écosystème vaste. D’autres contractors chinois existent. Entreprise privée qui vend des services cyber (outils, opérations, surveillance) à des clients étatiques multiples (MSS, PLA, polices provinciales).

**Russie — écosystème flou entre services et prestataires** : des entreprises travaillent pour les services : **NTC Vulkan** (fuite de 2023, lien avec Sandworm), **SyTech** et **0Day Technologies** (fuites de 2019-2020), **AO AST** et **NPP Gamma** citées en 2026 pour le Centre 16. Les hacktivistes comme NoName057(16) relèvent d’un autre modèle (Ch.3).

**Israël — secteur commercial structurellement lié à l’appareil de défense** : pipeline Unité 8200 → startups → surveillance commerciale (Ch.18). NSO, Candiru et Paragon relèvent du contrôle des exportations israélien ; Intellexa s’est installé en Grèce et ailleurs, hors de ce contrôle.

**Occident — contractors de défense classiques étendus au cyber** : Raytheon, Lockheed Martin, BAE Systems, Thales, Airbus et d’autres ont des divisions cyber. Opèrent généralement dans des cadres juridiques plus formalisés (marchés publics, supervision parlementaire).

**États émergents** : plusieurs pays développent des capacités via acquisition de services privés (achat de spywares commerciaux), recrutement d’opérateurs formés ailleurs, coopération avec des contractors étrangers. Le seuil d’entrée pour un État désireux d’acquérir des capacités cyber est plus bas qu’il y a 10 ans.

**Implications analytiques** : l’attribution devient plus difficile quand plusieurs contractors travaillent pour un même client ou qu’un contractor travaille pour plusieurs clients. Les frontières « opération étatique » / « opération commerciale au service de l’État » s’estompent.

## 25.4 Lecture comparative des doctrines par bloc

Synthèse doctrinale consolidée.

|Acteur                        |Doctrine centrale                |Tradecraft                            |Sophistication     |Tolérance au bruit|
|------------------------------|---------------------------------|--------------------------------------|-------------------|------------------|
|**Russie — SVR/APT29**        |Espionnage stratégique, furtivité|Supply chain, abus cloud, OAuth       |Très élevée        |Très faible       |
|**Russie — GRU/Sandworm**     |Sabotage, destructif ouvert      |Wipers, OT custom                     |Élevée             |Élevée            |
|**Russie — GRU/APT28**        |Espionnage militaire + influence |Spear-phishing, exploits              |Élevée             |Moyenne-élevée    |
|**Russie — FSB/Turla**        |Espionnage long terme            |Rootkits, piggybacking, interception FAI|Exceptionnelle   |Très faible       |
|**Russie — FSB/Static Tundra**|Énergie, accès réseau, sabotage depuis 2025|Équipements réseau, mots de passe d’usine|Moyenne-élevée|Faible puis élevée|
|**Chine — MSS**               |Espionnage massif, patience      |Supply chain, LotL, volume            |Élevée, croissante |Faible            |
|**Chine — Volt Typhoon**      |Pré-positionnement               |LotL dominant, relais compromis            |Très élevée        |Extrême-faible    |
|**DPRK — Lazarus/RGB**        |Financement régime               |Cybervol, social engineering          |Élevée, pragmatique|Moyenne           |
|**Iran — MOIS**               |Espionnage régional              |Webshells, DNS tunneling              |Moyenne-élevée     |Moyenne           |
|**Iran — IRGC (APT35)**       |Surveillance ciblée              |Social engineering extrême            |Élevée (SE)        |Faible            |
|**Iran — MOIS destructif (Agrius, Void Manticore)**|Représailles, intimidation|Wipers, façades hacktivistes|Moyenne|Élevée|
|**Iran — CGRI-CEC (CyberAv3ngers)**|Sabotage d’équipements exposés|Automates, froid, mots de passe faibles|Faible à moyenne|Élevée|
|**US — USCYBERCOM/NSA**       |Defend forward                   |Spectre large, capacités avancées     |Très élevée        |Variable          |
|**UK — NCF/GCHQ**             |Disruption by design             |Ciblage précis, coordination Five Eyes|Très élevée        |Faible            |
|**Israël — Unité 8200/Mossad**|Préemption                       |Ciblage précis, HUMINT intégré        |Très élevée        |Variable          |

## 25.5 L’écosystème comme instrument diplomatique

Les cyberopérations sont **intégrées dans la diplomatie** des États.

**Le cyber comme signal** : une cyberopération peut signaler une position politique (Shamoon comme représailles iraniennes pour Stuxnet, Sandworm comme démonstration de capacité hybride russe, Volt Typhoon, interprété par Washington comme un avertissement lié à Taïwan). Comprendre le signal est aussi important que comprendre l’effet technique.

**Le cyber comme monnaie d’échange** : les attributions, sanctions, indictments peuvent être levés ou maintenus selon l’évolution des relations. L’accord Xi-Obama 2015 sur l’espionnage économique chinois a été suivi d’une baisse observée des intrusions. FireEye la voyait commencer dès 2014, donc l’accord n’explique pas tout ; l’activité est repartie ensuite.

**Le cyber comme test de résolution** : les acteurs testent la volonté des défenseurs de répondre. Une escalade cyber qui ne provoque pas de réponse significative encourage de nouvelles escalades. Une réponse ferme peut décourager.

**Le cyber comme déstabilisation en deçà du seuil du conflit armé** : la zone grise permet des opérations qui, dans le monde physique, appelleraient une réponse militaire — mais qui restent « tolérées » au cyber. Cette asymétrie favorise les États agresseurs.

Pour l’analyste, ces dimensions diplomatiques et stratégiques sont indissociables du technique. Un rapport CTI qui se limite aux IoC et aux TTP, sans considération du contexte diplomatique, donne une vision incomplète.

-----
