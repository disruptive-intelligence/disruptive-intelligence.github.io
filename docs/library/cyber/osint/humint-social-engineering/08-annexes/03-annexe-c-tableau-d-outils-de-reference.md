---
title: Annexe C — Tableau d'outils de référence
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Annexes
  - index.md
---

| Catégorie | Outil | Gratuit/Payant | Usage | Limites |
|---|---|---|---|---|
| **Phishing simulation** | GoPhish | Gratuit (open source) | Simulation de campagnes de phishing | Dernière version ancienne (0.12.1), faille d'accès signalée en 2026 : ne pas l'exposer sur Internet |
| **Phishing simulation** | KnowBe4 | Payant (SaaS) | Simulation + formation + métriques | Coût, dépendance SaaS |
| **Phishing simulation** | Cofense PhishMe | Payant | Simulation + signalement + analyse | Coût |
| **Phishing infrastructure** | Evilginx | Gratuit (open source) | Reverse proxy phishing (bypass MFA) | Usage offensif uniquement en cadre autorisé |
| **OSINT** | Maltego | Freemium | Cartographie de relations | Quotas version gratuite, coût version pro |
| **OSINT** | SpiderFoot | Gratuit (open source) | Reconnaissance automatisée | Nécessite configuration, quotas API |
| **OSINT** | theHarvester | Gratuit | Collecte d'emails, sous-domaines | Limité sans API keys |
| **RFID/NFC** | Proxmark3 | ~300 € | Lecture, analyse, clonage de badges | Compétence technique requise, clones de qualité variable |
| **RFID/NFC** | Flipper Zero | ~200 € | Multi-outil portable (RFID, NFC, IR) | Capacités RFID limitées vs Proxmark3 |
| **Implants USB** | Rubber Ducky | ~80 € | Injection de frappes clavier | Détectable par EDR avancés |
| **Implants USB** | Bash Bunny | ~120 € | Multi-payload, émulation périphériques | Détectable par EDR avancés |
| **Implant réseau** | LAN Turtle | ~60 € | Accès réseau distant via Ethernet | Nécessite accès physique, détectable par NAC |
| **Caller ID spoofing** | SpoofCard | Payant | Spoofing numéro appelant | Réglementé, illégal pour fraude |
| **Deepfake vocal** | ElevenLabs | Freemium | Clonage vocal | Limites éthiques, coût à l'échelle |
| **Deepfake détection** | Hive Moderation | Payant | Détection de contenu généré par IA | Erreurs fréquentes hors laboratoire, jamais une preuve seule |
| **Simulation** | SET (Social Engineering Toolkit) | Gratuit (open source) | Démonstrations de phishing et de clonage de page | Maintenance inégale, dépassé pour une campagne réelle |
| **Détection physique** | Canary Tokens | Gratuit / payant | Alerte quand un document ou un support piégé est ouvert | À placer avec le commanditaire |
| **Mesure** | NIST Phish Scale | Gratuit | Noter la difficulté d'un leurre | Demande un peu de pratique |

> **⚠️ Avertissement** : ces outils sont listés à titre de référence pour les praticiens autorisés. Leur utilisation en dehors d'un cadre légal (test autorisé, recherche en sécurité) peut constituer une infraction pénale. Les prix sont indicatifs. La faille de GoPhish est décrite dans la base OSV.[^gophish]

[^gophish]: OSV, [GO-2026-4455, contrôle d'accès dans GoPhish](https://osv.dev/vulnerability/GO-2026-4455), février 2026.

---
