---
title: 'Chapitre 9 — Chine : les groupes APT en détail'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie III — Chine
  - index.md
---

**APT41 / Wicked Panda / Brass Typhoon (prestataires liés au MSS)** — le groupe à double casquette : espionnage étatique (ciblage tech, santé, télécoms) + cybercrime personnel (gaming, ransomware). Les deux activités utilisent les mêmes outils et la même infrastructure. Indictments DOJ en 2020. TTP : supply chain (ASUS ShadowHammer ; CCleaner, attribution discutée), exploitation de vulnérabilités web, rootkits, backdoors sophistiquées.

**APT40 / Gingham Typhoon (MSS Hainan)** — espionnage maritime, défense, aérospatial, Asie-Pacifique. TTP signature : exploitation systématique et rapide des vulnérabilités sur les appliances réseau (VPN, firewalls) — quelques heures ou jours après la publication d'une faille. Ciblage cohérent avec les intérêts maritimes chinois en mer de Chine.

**Volt Typhoon (PRC state-sponsored)** — le cas le plus inquiétant. Pré-positionnement dans les infrastructures critiques américaines (télécoms, énergie, eau, transport) avec un LotL dominant et très peu de code propre. Aucun sabotage connu, mais des vols ciblés : schémas, annuaires, données d'exploitation. Des accès ont tenu cinq ans ou plus. Signification stratégique : capacité de dissuasion/représailles en cas de conflit autour de Taïwan. Traité en profondeur au Ch.22 et Ch.31.

**Salt Typhoon (PRC state-sponsored)** — compromission d'opérateurs télécoms mondiaux (AT&T, Verizon, d'autres) pour accéder aux systèmes d'interception légale (wiretapping systems). Révélé fin 2024. Le FBI évoque plus de 200 organisations américaines et 80 pays. Impact : accès potentiel aux communications ciblées par les autorités américaines elles-mêmes.

**APT10 / Stone Panda (MSS)** — ciblage des MSP (Managed Service Providers) via l'opération Cloud Hopper, donnant accès aux réseaux de centaines de clients dans des dizaines de pays. Indictments DOJ en 2018.

**APT31 / Zirconium (MSS)** — ciblage gouvernemental large (parlementaires, think tanks, dissidents). Indictments DOJ en 2024 contre 7 personnes liées au MSS du Hubei. Attribution par la Tchéquie en 2025.

À connaître aussi : **Silk Typhoon / Hafnium** (fournisseurs cloud et infogérants), **UNC5221** (Ivanti, porte dérobée **BRICKSTORM** sur VMware), **UNC3886** (hyperviseurs, télécoms de Singapour), **Flax Typhoon** (entreprise Integrity Technology, sanctionnée), **Mustang Panda** (ciblage des ONG, think tanks, et gouvernements en Asie du Sud-Est), **Gallium** (télécoms), et le **Winnti umbrella** (écosystème de groupes utilisant des outils partagés, frontière floue entre espionnage étatique et cybercrime).

![Étapes typiques de Volt Typhoon : reconnaissance, accès initial, mouvement latéral, impact potentiel](../../../../assets/apt-synthese-volt-typhoon-activite.webp)

*Une intrusion typique de Volt Typhoon : une application exposée, de vrais identifiants, l’annuaire copié, puis une position gardée près des systèmes industriels. Figure : CISA, NSA, FBI et partenaires, [avis AA24-038A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a), figure 1 (recadrée).*

**Trois métiers derrière un même pays.** L'espion qui veut un brevet se dirige vers les serveurs de fichiers et de messagerie. Celui qui s'intéresse aux personnes vise l'opérateur de téléphonie, l'hôtel ou la compagnie aérienne, car il cherche qui parle à qui et qui voyage où. Celui qui prépare une crise cherche les réseaux d'eau, d'énergie et de transport. Avant de vous demander si « la Chine » s'intéresse à vous, demandez-vous lequel de ces trois métiers trouverait quelque chose chez vous. La réponse désigne directement les systèmes à surveiller.

---
