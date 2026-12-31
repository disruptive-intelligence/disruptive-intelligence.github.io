---
title: 'Chapitre 31 — Volt Typhoon : le pré-positionnement stratégique'
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

Le paradigme du pré-positionnement sans action — la menace la plus difficile à détecter et la plus lourde de conséquences.

**Acteur :** PRC state-sponsored (service non nommé publiquement ; nom donné par Microsoft). **Attribution publique :** advisory conjoint NSA/CISA/FBI + Five Eyes (mai 2023, réitéré en 2024). Confiance : élevée.

**Timeline :** au moins depuis mi-2021, plus de cinq ans dans certains réseaux. Démantèlement du botnet KV en janvier 2024, cas de la régie de Littleton raconté en 2025 (plus de 300 jours de présence), réseau de relais **Silent Train** décrit en octobre 2026. Les accès ont été découverts dans des opérateurs de télécoms, des fournisseurs d'énergie, des systèmes d'eau, et des infrastructures de transport aux États-Unis et dans les territoires du Pacifique (Guam).

**TTP :** exploitation d'appliances edge (routeurs SOHO, VPN, firewalls — exploitation de vulnérabilités connues sur des équipements non patchés), LotL dominant (PowerShell, WMI, net.exe, ntdsutil — très peu de code propre), credentials légitimes (comptes admin compromis via credential dumping), et maintien d'accès long terme sans action visible. Les communications C2 transitent par des routeurs SOHO compromis (botnets de routeurs domestiques) — ce qui rend la détection réseau extrêmement difficile car le trafic semble provenir de localisations résidentielles légitimes.

**Signification stratégique :** Volt Typhoon est interprété par la communauté de renseignement américaine comme une capacité de dissuasion/représailles chinoise liée au scénario Taïwan. Le message : « si vous intervenez militairement, nous pouvons frapper vos infrastructures critiques ». Selon la presse, des responsables chinois l'auraient laissé entendre à demi-mot lors d'une réunion à Genève fin 2024.

**Leçons :** la menace la plus dangereuse est celle qui ne fait rien — comment détecter ce qui ressemble à de l'activité normale (pas d'IoC, pas de malware, des LOLBins et des credentials légitimes). La réponse : monitoring comportemental, baseline des activités admin, corrélation multi-sources, et collaboration avec les agences nationales.

![L’attaquant se connecte au pare-feu par VPN, puis aux serveurs par RDP, et ressort une archive](../../../../assets/apt-synthese-volt-typhoon-exfiltration.webp)

*Le chemin d’une exfiltration : VPN jusqu’au pare-feu, puis bureau à distance vers les serveurs. Chaque connexion, prise seule, semble légitime. Figure : CISA, NSA, FBI et partenaires, [avis AA24-038A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a), figure 3 (recadrée).*

**Littleton, une petite régie face à un grand acteur.** La ville du Massachusetts compte environ dix mille habitants. Sa régie d'électricité et d'eau n'imaginait pas intéresser un État. L'intrus y est resté plus de trois cents jours. Il n'était pas venu pour la ville elle-même : une petite régie ressemble aux autres, se défend moins bien et permet d'apprendre comment fonctionne un réseau. La phrase « nous sommes trop petits » décrit donc très bien l'attrait de la cible.

---
