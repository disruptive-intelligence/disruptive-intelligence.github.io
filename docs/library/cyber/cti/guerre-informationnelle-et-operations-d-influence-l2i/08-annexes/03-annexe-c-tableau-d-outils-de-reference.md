---
title: Annexe C — Tableau d'outils de référence
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Annexes
  - index.md
---

| Catégorie | Outil | Gratuit/Payant | Usage | Limites |
|-----------|-------|---------------|-------|---------|
| **Monitoring social** | Brandwatch | Payant | Monitoring multi-plateforme, alertes | Coût élevé, pas de couverture Telegram native |
| | Meltwater | Payant | Monitoring médias et social, analytics | Couverture variable selon les plateformes |
| | CrowdTangle | Fermé (2024) | Monitoring Facebook/Instagram | Remplacé par la Meta Content Library, réservée aux chercheurs agréés |
| **Publicité** | Bibliothèques publicitaires (Meta, Google, TikTok, X) | Gratuit | Annonces, payeur, dates, pays | Meta et Google ne diffusent plus de publicité politique dans l'UE depuis octobre 2025 |
| **Telegram** | Telethon | Gratuit (OSS) | Collecte des canaux publics par l'API officielle | Compte dédié nécessaire, limites de débit |
| **Analyse de réseau** | Gephi | Gratuit (OSS) | Visualisation et analyse de graphes | Performance limitée sur très grands graphes |
| | Gephi Lite | Gratuit (OSS) | Graphes moyens, dans le navigateur | Moins de réglages que Gephi |
| | NodeXL | Freemium | Analyse réseau dans Excel | Dépendance à l'écosystème Microsoft |
| | Graphistry | Payant | Visualisation GPU de graphes massifs | Coût, courbe d'apprentissage |
| | Maltego | Freemium | Investigation et enrichissement de données | Version gratuite limitée |
| **Détection deepfake** | Hive Moderation | Freemium | Détection images/vidéo IA | Performances variables : un signal, pas un verdict |
| | Sensity AI | Payant | Détection deepfake vidéo | Coût, pas de couverture audio |
| | Is It AI | Gratuit | Détection basique images IA | Performance limitée, faux positifs fréquents |
| **Détection texte IA** | GPTZero | Freemium | Détection texte AI-generated | Médiocre sur textes courts, faux positifs |
| | Originality.ai | Payant | Détection texte IA + plagiat | Sensible aux paraphrases |
| | Binoculars | Open source | Détection basée LLM | Technique, nécessite expertise |
| **Analyse narrative / NLP** | D3lta (VIGINUM) | Gratuit (OSS) | Détection duplications sémantiques | Spécialisé copy-pasta/reformulation/traduction |
| **Threat intelligence** | OpenCTI | Gratuit (OSS) | Plateforme CTI structurée STIX | Complexe à déployer, expertise requise |
| **OSINT infrastructure** | RDAP, historique d'enregistrement (DomainTools) | Payant | Analyse d'enregistrement de domaines | Titulaires presque toujours masqués ; dates et bureau d'enregistrement restent utiles |
| | Shodan / Censys | Freemium | Analyse d'infrastructure réseau | Données techniques, nécessite expertise |
| | crt.sh | Gratuit | Certificats émis pour un domaine et ses voisins | Rien sur les domaines sans HTTPS |
| | urlscan.io | Freemium | Capture et chaîne de redirections d'une page | Analyse **publique** par défaut |
| | VirusTotal | Freemium | Analyse de domaines et fichiers | Couverture limitée pour l'analyse influence |
| **Analyse image** | TinEye | Gratuit | Reverse image search | Couverture limitée vs Google/Yandex |
| | FotoForensics | Gratuit | Analyse ELA d'images | Peu fiable sur une image déjà partagée en ligne |
| **Vérification vidéo** | InVID-WeVerify | Gratuit | Images clés, recherche inversée, métadonnées | Extension de navigateur, à croiser |
| **Provenance** | Content Credentials Verify | Gratuit | Lecture de la signature C2PA | Rien à lire sur la plupart des fichiers |
| **Archivage** | Wayback Machine, archive.today | Gratuit | Preuve publique d'une page | Demande visible, contenu supprimable : garder une copie locale |

> **⚠️ Avertissement.** Les outils évoluent rapidement. La disponibilité, les tarifs, les performances et les conditions d'utilisation peuvent changer. Liste arrêtée en décembre 2026. La méthode prime sur l'outil.

---
