---
title: 'Chapitre 8 — Chine : contexte, doctrine et appareil cyber'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie III — Chine
  - index.md
---

## 8.1 Priorités géopolitiques

Le cyber est un instrument de la stratégie de puissance globale chinoise. Les priorités : rattrapage technologique (Made in China 2025 — atteindre l'autosuffisance dans les technologies clés : semi-conducteurs, IA, aérospatiale, biotechnologie), unification (Taïwan — le scénario géopolitique le plus déterminant pour les cyberopérations chinoises), contrôle interne (surveillance des dissidents, du Tibet, du Xinjiang, de Hong Kong), puissance régionale Indo-Pacifique (projection de puissance en mer de Chine, Routes de la Soie), et accumulation de données (collecte massive via le cyber-espionnage, les JV, et les programmes académiques).

## 8.2 Structure

Le **MSS** (Ministère de la Sécurité d'État) est le service de renseignement civil — espionnage économique et technologique, avec des bureaux régionaux (le MSS Hainan est derrière APT40). Le **PLA** (Armée populaire de libération) a historiquement conduit le cyber-espionnage (Unit 61398 / APT1 exposé par Mandiant en 2013) mais a été réorganisé après 2015 (PLA Strategic Support Force — SSF, dissoute en avril 2024 ; sa branche cyber est devenue la Cyberspace Force). Le **MPS** (ministère de la Sécurité publique, la police) surveille les dissidents à l'étranger. Les **contractors** et universités mandatés par le MSS ou le PLA conduisent des opérations pour le compte de l'État (le modèle chinois brouille la frontière public/privé). La fuite **i-Soon** (2024) l'a montré de l'intérieur : des prestataires piratent d'abord, puis cherchent un acheteur.

La **réorganisation post-2015** est un tournant : après l'exposition publique d'APT1 (2013) et l'accord Obama-Xi de 2015 (engagement à ne plus mener d'espionnage économique — largement violé), la Chine a transféré la majorité des opérations du PLA vers le MSS, avec une montée en sophistication significative (meilleur OPSEC, tradecraft plus furtif, exploitation d'appliances edge plutôt que phishing basique).

**Ce que montre la fuite i-Soon.** On y voit une entreprise ordinaire, avec des commerciaux, des plaintes sur les salaires et des clients difficiles.[^isoon] Elle vend des accès, des outils et des données à plusieurs administrations. En mars 2025, la justice américaine a inculpé huit de ses employés et deux policiers.[^isoon-doj] Une conséquence analytique en découle : deux intrusions menées avec les mêmes outils peuvent servir deux clients différents. Trouver l'outil ne donne pas encore le commanditaire.

[^isoon]: SentinelLabs, [la fuite i-Soon](https://www.sentinelone.com/labs/unmasking-i-soon-the-leak-that-revealed-chinas-cyber-operations/), février 2024.
[^isoon-doj]: Département de la Justice, [douze prestataires et policiers chinois inculpés](https://www.justice.gov/opa/pr/justice-department-charges-12-chinese-contract-hackers-and-law-enforcement-officers-global), 5 mars 2025.

---
