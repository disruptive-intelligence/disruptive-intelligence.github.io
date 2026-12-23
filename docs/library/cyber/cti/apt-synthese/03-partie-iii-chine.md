---
title: Partie III — Chine
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - index.md
---

*La Chine est l'acteur étatique le plus prolifique en volume d'espionnage et le plus stratégique dans son ciblage — avec une réorganisation majeure post-2015 qui a significativement augmenté sa sophistication.*

---


## Chapitre 8 — Chine : contexte, doctrine et appareil cyber

### 8.1 Priorités géopolitiques

Le cyber est un instrument de la stratégie de puissance globale chinoise. Les priorités : rattrapage technologique (Made in China 2025 — atteindre l'autosuffisance dans les technologies clés : semi-conducteurs, IA, aérospatiale, biotechnologie), unification (Taïwan — le scénario géopolitique le plus déterminant pour les cyberopérations chinoises), contrôle interne (surveillance des dissidents, du Tibet, du Xinjiang, de Hong Kong), puissance régionale Indo-Pacifique (projection de puissance en mer de Chine, Routes de la Soie), et accumulation de données (collecte massive via le cyber-espionnage, les JV, et les programmes académiques).

### 8.2 Structure

Le **MSS** (Ministère de la Sécurité d'État) est le service de renseignement civil — espionnage économique et technologique, avec des bureaux régionaux (le MSS Hainan est derrière APT40). Le **PLA** (Armée populaire de libération) a historiquement conduit le cyber-espionnage (Unit 61398 / APT1 exposé par Mandiant en 2013) mais a été réorganisé après 2015 (PLA Strategic Support Force — SSF, dissoute en avril 2024 ; sa branche cyber est devenue la Cyberspace Force). Le **MPS** (ministère de la Sécurité publique, la police) surveille les dissidents à l'étranger. Les **contractors** et universités mandatés par le MSS ou le PLA conduisent des opérations pour le compte de l'État (le modèle chinois brouille la frontière public/privé). La fuite **i-Soon** (2024) l'a montré de l'intérieur : des prestataires piratent d'abord, puis cherchent un acheteur.

La **réorganisation post-2015** est un tournant : après l'exposition publique d'APT1 (2013) et l'accord Obama-Xi de 2015 (engagement à ne plus mener d'espionnage économique — largement violé), la Chine a transféré la majorité des opérations du PLA vers le MSS, avec une montée en sophistication significative (meilleur OPSEC, tradecraft plus furtif, exploitation d'appliances edge plutôt que phishing basique).

---


## Chapitre 9 — Chine : les groupes APT en détail

**APT41 / Wicked Panda / Brass Typhoon (prestataires liés au MSS)** — le groupe à double casquette : espionnage étatique (ciblage tech, santé, télécoms) + cybercrime personnel (gaming, ransomware). Les deux activités utilisent les mêmes outils et la même infrastructure. Indictments DOJ en 2020. TTP : supply chain (ASUS ShadowHammer ; CCleaner, attribution discutée), exploitation de vulnérabilités web, rootkits, backdoors sophistiquées.

**APT40 / Gingham Typhoon (MSS Hainan)** — espionnage maritime, défense, aérospatial, Asie-Pacifique. TTP signature : exploitation systématique et rapide des vulnérabilités sur les appliances réseau (VPN, firewalls) — quelques heures ou jours après la publication d'une faille. Ciblage cohérent avec les intérêts maritimes chinois en mer de Chine.

**Volt Typhoon (PRC state-sponsored)** — le cas le plus inquiétant. Pré-positionnement dans les infrastructures critiques américaines (télécoms, énergie, eau, transport) avec un LotL dominant et très peu de code propre. Aucun sabotage connu, mais des vols ciblés : schémas, annuaires, données d'exploitation. Des accès ont tenu cinq ans ou plus. Signification stratégique : capacité de dissuasion/représailles en cas de conflit autour de Taïwan. Traité en profondeur au Ch.22 et Ch.31.

**Salt Typhoon (PRC state-sponsored)** — compromission d'opérateurs télécoms mondiaux (AT&T, Verizon, d'autres) pour accéder aux systèmes d'interception légale (wiretapping systems). Révélé fin 2024. Le FBI évoque plus de 200 organisations américaines et 80 pays. Impact : accès potentiel aux communications ciblées par les autorités américaines elles-mêmes.

**APT10 / Stone Panda (MSS)** — ciblage des MSP (Managed Service Providers) via l'opération Cloud Hopper, donnant accès aux réseaux de centaines de clients dans des dizaines de pays. Indictments DOJ en 2018.

**APT31 / Zirconium (MSS)** — ciblage gouvernemental large (parlementaires, think tanks, dissidents). Indictments DOJ en 2024 contre 7 personnes liées au MSS du Hubei. Attribution par la Tchéquie en 2025.

À connaître aussi : **Silk Typhoon / Hafnium** (fournisseurs cloud et infogérants), **UNC5221** (Ivanti, porte dérobée **BRICKSTORM** sur VMware), **UNC3886** (hyperviseurs, télécoms de Singapour), **Flax Typhoon** (entreprise Integrity Technology, sanctionnée), **Mustang Panda** (ciblage des ONG, think tanks, et gouvernements en Asie du Sud-Est), **Gallium** (télécoms), et le **Winnti umbrella** (écosystème de groupes utilisant des outils partagés, frontière floue entre espionnage étatique et cybercrime).

---


## Chapitre 10 — Chine : campagnes de référence et tendances

**Cloud Hopper (2016-2018)** : APT10 a compromis des MSP pour accéder aux réseaux de leurs clients — des centaines d'entreprises dans des dizaines de pays. L'attribution repose sur la victimologie (les données volées correspondent aux priorités stratégiques chinoises). Leçon : la supply chain de services (MSP, infogérants) est un vecteur de compromission massive.

**Microsoft Exchange / Hafnium (2021)** : exploitation de 4 vulnérabilités zero-day dans Exchange on-premise, touchant ~250 000 serveurs mondialement. L'exploitation a commencé de manière ciblée puis s'est massifiée — transition inhabituelle vers l'exploitation opportuniste.

**Volt Typhoon (2023-présent)** et **Salt Typhoon (2024)** sont traités respectivement au Ch.22/Ch.31 et dans ce chapitre. Salt Typhoon illustre une évolution : cibler non plus les données elles-mêmes mais les systèmes qui les collectent (les systèmes d'interception légale des opérateurs télécom).

**Tendances structurelles chinoises :** exploitation massive des appliances edge (Ivanti, Fortinet, Citrix, Barracuda — souvent dans les heures suivant la publication d'une CVE), LotL systématique (sophistication croissante de l'OPSEC post-réorganisation MSS), pré-positionnement stratégique dans les infras critiques, ciblage de la supply chain logicielle, et volume d'espionnage inchangé malgré les accords diplomatiques.

**Depuis 2025 :**

- **ToolShell** (SharePoint, juillet 2025) : vol des clés machine ; corriger ne suffit pas, il faut les renouveler.
- **GTG-1002** (novembre 2025) : un agent d'IA exécute 80 à 90 % des tâches d'intrusion contre une trentaine de cibles, selon Anthropic.
- **Notepad++** (révélé en février 2026) : mises à jour détournées pour certaines victimes seulement.
- **ARTEX** (automne 2026) : VAPOR PANDA lance des agents contre environ 290 organisations, dans près de 60 pays. Peu d'intrusions confirmées, mais un seul opérateur en mène plusieurs de front.

> **⚡ BLACKOUT — Épisode 4**
>
> Cette chaîne Ivanti a d'abord été exploitée par **UNC5221**, un acteur chinois, puis par beaucoup d'autres : l'indice est réel mais peu discriminant. Le pré-positionnement sans action rappelle Volt Typhoon, mais Static Tundra a fait de même pendant dix ans. La balise régulière et la DLL piégée sont atypiques pour Volt Typhoon. L'hypothèse chinoise (H2) reste plausible, avec une confiance **faible**. Leçon : beaucoup d'indices « cohérents » le sont avec toutes les hypothèses.

---
