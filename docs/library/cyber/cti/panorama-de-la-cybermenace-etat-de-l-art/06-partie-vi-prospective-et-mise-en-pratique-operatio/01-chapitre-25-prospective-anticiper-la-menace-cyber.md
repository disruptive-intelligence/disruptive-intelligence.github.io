---
title: 'Chapitre 25 — Prospective : anticiper la menace cyber 2026-2030'
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE VI — Prospective et mise en pratique opérationnelle
  - index.md
---

## 25.1 — Prévisions CERT-EU pour 2026

Le CERT-EU formule des prévisions spécifiques pour 2026 fondées sur l'analyse des tendances observées. L'**ingénierie sociale multi-canal assistée par IA** devrait s'intensifier — des campagnes coordonnées combinant email, voix et SMS orchestrées par des systèmes d'IA. Les **attaques supply chain SaaS** devraient cibler les API, extensions et grants OAuth pour obtenir des accès persistants sans compromettre les credentials. L'**exploitation mobile** devrait augmenter — les menaces mobiles représentent déjà 42,4% de la distribution des catégories de menaces selon l'ENISA. Les vecteurs émergents identifiés incluent ClickFix, QR phishing et vishing-to-OAuth.

**Un an après, que valent ces prévisions ?** Revenons-y honnêtement. L'ingénierie sociale à plusieurs canaux s'est bien intensifiée ; ClickFix est même devenu une porte d'entrée majeure.[^mddr-4] Les attaques par composants et services en ligne se sont multipliées. Deux événements manquaient en revanche au tableau : l'ampleur du conflit avec l'Iran et ses effets sur des automates américains,[^plc-2] et la vitesse à laquelle les agents d'IA sont entrés dans les attaques réelles.[^ncta-4]

Le bilan est instructif. Les méthodes se prévoient assez bien, car elles évoluent par petites étapes. Les ruptures politiques, elles, se prévoient mal. Un bon plan prépare donc les méthodes probables et garde une réserve pour l'événement que personne n'avait inscrit.

## 25.2 — Expansion de la surface d'attaque

Le CSE canadien identifie plusieurs facteurs d'expansion. L'**adoption continue de l'IoT** (véhicules connectés, bâtiments intelligents) augmente la surface d'attaque. Le **boom des plateformes et services IA cloud** génère une demande d'infrastructure de support (data centers IA, infrastructures énergétiques) et le transfert de données supplémentaires vers le cloud. Les **organisations focalisées sur l'IA** (labs de recherche, développeurs de modèles) sont devenues des « cibles plus proéminentes pour les acteurs cyber ».

## 25.3 — Concentration des fournisseurs

La dépendance à un nombre réduit de fournisseurs de services cloud, de sécurité et d'infrastructure crée un **risque systémique**. L'incident CrowdStrike 2024 a démontré qu'une seule mise à jour défectueuse pouvait paralyser des millions de systèmes. Le CSE identifie la « concentration des fournisseurs » comme l'une des cinq tendances structurantes, augmentant la « cyber-vulnérabilité » globale.

## 25.4 — Services à double usage

Le CSE identifie les « services commerciaux à double usage dans le feu croisé numérique » — des outils et services légitimes (VPN commerciaux, solutions RMM, tunnelling tools, services d'hébergement) qui sont systématiquement détournés par les acteurs de la menace. La distinction entre utilisation légitime et malveillante de ces services est un défi croissant pour la détection.

## 25.5 — Criminalité organisée comme menace hybride post-conflit

Europol documente un scénario prospectif préoccupant : dans un scénario post-conflit en Ukraine, les cybercriminels « dirigés par des acteurs de la menace hybride pourraient rediriger leur expertise vers la cybercriminalité financière pure ». L'injection de compétences développées dans un contexte de conflit (sabotage, attaques destructives) dans l'écosystème cybercriminel pourrait intensifier la menace.

## 25.6 — Menace quantique

La cryptographie post-quantique est un enjeu à horizon 2030-2035. Les ordinateurs quantiques, lorsqu'ils atteindront une puissance suffisante, pourront casser les algorithmes cryptographiques asymétriques actuels (RSA, ECC). L'attaque « harvest now, decrypt later » — collecter aujourd'hui des données chiffrées pour les déchiffrer demain avec un ordinateur quantique — justifie une préparation dès maintenant. Le NIST a publié les premiers standards cryptographiques post-quantiques en 2024, et la transition est un chantier multi-décennal.

**Une question de durée, pas de date.** Personne ne sait quand une machine quantique cassera les clés actuelles. Posez la question autrement : combien de temps vos données doivent-elles rester secrètes ? Un code de livraison, une heure. Un dossier médical, une vie. Les plans d'un satellite, vingt ans. Si cette durée, ajoutée au temps nécessaire pour changer vos systèmes, dépasse l'horizon plausible de la menace, vous êtes déjà en retard pour ces données-là. Commencez par elles, et par l'inventaire des endroits où elles circulent.

## 25.7 — 🔴 Fil rouge : section prospective du CTL

> **📌 FIL ROUGE — Épisode 25**
>
> Sophie rédige la section prospective de son CTL. Pour EuroDefense à horizon 2030, elle identifie : (1) intensification de l'espionnage étatique sur les programmes de défense européens dans un contexte de réarmement, (2) risque croissant de sabotage OT si les tensions géopolitiques s'intensifient, (3) transformation de la supply chain attack en vecteur principal via les dépendances SaaS et les sous-traitants, (4) impact de l'IA générative sur l'ingénierie sociale ciblant les cadres dirigeants, (5) nécessité de préparer la transition cryptographique post-quantique pour les communications satellite classifiées.

[^mddr-4]: Microsoft, [Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), octobre 2026.
[^plc-2]: FBI, CISA, NSA et partenaires, [des acteurs liés à l'Iran exploitent des automates](https://www.ic3.gov/CSA/2026/260722.pdf), avis du 7 avril 2026 mis à jour le 22 juillet.
[^ncta-4]: Centre canadien pour la cybersécurité, [Évaluation des cybermenaces nationales 2027-2028](https://www.cyber.gc.ca/fr/orientation/evaluation-cybermenaces-nationales-2027-2028), 2026.

---
