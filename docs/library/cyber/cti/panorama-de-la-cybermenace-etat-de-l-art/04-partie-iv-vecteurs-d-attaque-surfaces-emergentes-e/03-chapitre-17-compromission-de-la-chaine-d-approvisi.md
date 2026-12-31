---
title: Chapitre 17 — Compromission de la chaîne d'approvisionnement
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE IV — Vecteurs d'attaque, surfaces émergentes et tendances transversales
  - index.md
---

## 17.1 — Anatomie d'une supply chain attack

Les attaques supply chain exploitent les relations de confiance entre une organisation et ses fournisseurs, sous-traitants ou partenaires. Le principe est simple : plutôt que d'attaquer directement une cible bien défendue, compromettre un fournisseur moins protégé qui dispose d'un accès au réseau de la cible. L'ANSSI note que « ces attaques, qui sont en constante expansion depuis la fin des années 2010, illustrent combien la maîtrise du SI, de ses interconnexions et de ses dépendances est un enjeu majeur pour les organisations ».

Les vecteurs de supply chain attack se déclinent en trois catégories principales. La **supply chain logicielle** cible les composants logiciels (bibliothèques, packages, mises à jour). La **supply chain des services** cible les prestataires de services IT (MSP, hébergeurs, éditeurs SaaS). La **supply chain matérielle/physique** cible les composants physiques (COTS embarqués, équipements réseau). Le CSE canadien note l'émergence de **double supply chain attacks** — « une attaque supply chain qui en permet une autre ».

```mermaid
flowchart TB
  F["<b>Un fournisseur compromis</b>"] --> A["<b>Son logiciel</b><br/>la mise à jour contient le piège"]
  F --> B["<b>Son accès</b><br/>il administre les réseaux de ses clients"]
  F --> C["<b>Son service</b><br/>il s'arrête, tous s'arrêtent"]
  A --> X["Vos machines"]
  B --> X
  C --> Y["Votre activité, sans aucune intrusion chez vous"]
```


## 17.2 — Supply chain logicielle : empoisonnement de packages

L'empoisonnement de packages dans les registres publics (npm, PyPI, RubyGems) est un vecteur en croissance. Les attaquants publient des packages malveillants portant des noms similaires à des packages légitimes populaires (typosquatting) ou créent des packages dont les noms correspondent aux hallucinations de LLMs (slopsquatting).

Le cas **Shai-Hulud** (2025) illustre la sophistication croissante : non pas un paquet isolé, mais un ver. Il vole les jetons des développeurs, puis s'en sert pour publier des versions piégées de leurs propres paquets, et se propage ainsi de projet en projet. D'autres vagues ont suivi en 2026. Les **Rules File Backdoors** ciblent les assistants de code IA en injectant des instructions cachées dans les fichiers de configuration des projets.

## 17.3 — Supply chain des services : le cas des prestataires IT

L'ANSSI documente de manière détaillée les cas de compromission en cascade via les prestataires en 2025. « L'ANSSI a été témoin de nombreuses compromissions d'entités par des attaquants en mesure de se latéraliser depuis les systèmes d'information de prestataires vers des clients. À titre d'exemple, un attaquant a compromis et exfiltré des ressources clientes chez un prestataire de nombreuses entités françaises. En tirant parti des interconnexions existantes avec les systèmes d'information des clients et grâce à des authentifiants volés, l'attaquant est parvenu à se latéraliser sur le système d'information de plusieurs clients. »

L'ANSSI a également été témoin de « plusieurs compromissions par rançongiciel de prestataires causant des impacts forts sur les clients ». Le schéma est récurrent : compromission du prestataire → latéralisation via les interconnexions réseau ou les credentials partagées → compromission des clients.

Les **services SaaS** ajoutent une dimension : les API, extensions de marketplace et grants OAuth cross-platform créent des vecteurs de supply chain spécifiques au cloud. Un grant OAuth malveillant peut donner à un attaquant un accès persistant aux données d'une organisation sans jamais compromettre ses credentials.

**Trois questions à poser avant de signer.** Par quel chemin entrez-vous chez nous, et pouvons-nous le fermer nous-mêmes ? Combien de vos employés ont cet accès, et le partagent-ils ? Si vous êtes attaqués un samedi, qui nous appelle, et sous combien d'heures ? Un fournisseur sérieux répond en quelques minutes. Un silence embarrassé vaut mieux avant la signature qu'après l'incident. Demandez ensuite à voir la fermeture : un accès que l'on n'a jamais essayé de couper ne se coupera pas le jour voulu.

## 17.4 — Concentration des fournisseurs comme risque systémique

Le CSE canadien identifie la « concentration des fournisseurs » comme l'une des cinq tendances structurantes. La dépendance d'un grand nombre d'organisations aux mêmes fournisseurs de services cloud, de sécurité ou d'infrastructure crée des **points de défaillance uniques** (single points of failure). L'incident CrowdStrike de juillet 2024 — une mise à jour défectueuse ayant paralysé des millions de systèmes Windows dans le monde — illustre ce risque systémique, même en l'absence de cyberattaque.

## 17.5 — SBOM et hygiène des dépendances

Les Software Bills of Materials (SBOM) — inventaires exhaustifs des composants logiciels d'un produit — sont promus par le CRA européen et les régulateurs américains comme outil de transparence et de gestion des risques supply chain. Les SBOM permettent de savoir, lorsqu'une vulnérabilité est découverte dans un composant, quels produits sont affectés. Leur adoption reste cependant inégale, et la gestion opérationnelle des SBOM (mise à jour, corrélation avec les bases de vulnérabilités, intégration dans les processus de patching) est un défi non trivial.

**La liste des ingrédients.** Un industriel rappelle un gâteau parce qu'un lot de farine est contaminé. Il peut le faire car il sait quels gâteaux contenaient ce lot. Beaucoup d'éditeurs de logiciels ne le savent pas : quand un composant s'avère vulnérable, ils cherchent pendant des jours. Le SBOM est cette liste d'ingrédients. Elle ne rend pas le gâteau meilleur. Elle transforme une semaine d'incertitude en une recherche de dix minutes, à condition d'être à jour.

## 17.6 — 🔴 Fil rouge : la surprise — convergence étatique-criminel

> **📌 FIL ROUGE — Épisode 17**
>
> L'investigation sur l'incident du prestataire (Ch. 11) réserve la surprise annoncée. L'analyse forensique approfondie du SI d'EuroDefense révèle, en plus des traces de l'affilié Qilin (ransomware), la présence d'un implant **ShadowPad** sur un serveur de gestion de contrats OTAN — un outil historiquement associé à l'espionnage chinois. L'implant est différent du ransomware : il est discret, persistent, et configuré pour l'exfiltration de données, pas pour le chiffrement.
>
> Deux hypothèses se forment :
> — Hypothèse A : un acteur étatique chinois a exploité le même accès initial que l'affilié Qilin (les credentials du prestataire), indépendamment de l'attaque ransomware. C'est le scénario de « victimes multiples du même IAB ».
> — Hypothèse B : l'affilié Qilin est lui-même un opérateur hybride mêlant ransomware (gain financier) et espionnage (pour un commanditaire étatique). C'est le scénario NailaoLocker/ShadowPad documenté par l'ANSSI et Orange CyberDefense.
>
> Sophie ne peut pas trancher entre les deux hypothèses avec les données disponibles. Elle rédige un assessment à confiance basse distinguant explicitement les deux scénarios et recommande une escalade vers l'ANSSI (qui a l'expertise et les données comparatives nécessaires). Le RSSI Marc Vidal réalise la gravité : « Si c'est le scénario B, on n'est pas face à un simple ransomware — on est face à une opération d'espionnage étatique qui utilise le ransomware comme couverture. »

---
