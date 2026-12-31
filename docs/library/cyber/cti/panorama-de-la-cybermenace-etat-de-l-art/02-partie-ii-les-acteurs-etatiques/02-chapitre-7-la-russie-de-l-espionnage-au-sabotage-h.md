---
title: 'Chapitre 7 — La Russie : de l''espionnage au sabotage hybride'
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - ../index.md
- - PARTIE II — Les acteurs étatiques
  - index.md
---

## 7.1 — L'écosystème cyber russe

L'écosystème cyber offensif russe se distingue par sa **diversité institutionnelle et l'étendue de son réseau de proxies**. Trois services de renseignement opèrent des programmes cyber distincts, complétés par un réseau mouvant de cybercriminels patriotiques, de hacktivistes alignés et de « hackers-for-hire ».

Le **GRU** (Direction principale du renseignement militaire) opère les unités les plus offensives. L'unité 26165 (connue sous les noms APT28, Fancy Bear, Forest Blizzard) conduit des opérations d'espionnage stratégique ciblant les gouvernements, les organisations militaires et les secteurs d'intérêt pour le renseignement militaire russe. L'unité 74455 (connue comme Sandworm) est responsable des opérations les plus destructives — wipers en Ukraine, attaques contre les infrastructures énergétiques — et a été liée à l'opération de « faketivisme » Cyber Army of Russia Reborn.

Le **SVR** (Service de renseignement extérieur) opère APT29 (Nobelium, Midnight Blizzard, Cozy Bear). Le SVR se concentre sur l'espionnage stratégique de haut niveau — gouvernements, diplomatie, think tanks — avec des opérations caractérisées par leur sophistication et leur persistance. La compromission de SolarWinds (2020) et le ciblage de Microsoft en 2024 sont attribuées au SVR.

Le **FSB** (Service fédéral de sécurité) opère plusieurs groupes, dont Star Blizzard (anciennement Callisto), spécialisé dans le spearphishing ciblant les think tanks, les médias, les ONG et les personnalités impliquées dans les questions de politique étrangère. Le CERT-FR documente le ciblage par Callisto de l'ONG Reporters sans frontières. Le FSB opère également Turla, un acteur historique connu pour la sophistication de ses implants et sa capacité à compromettre d'autres acteurs pour obscurcir ses opérations.

L'écosystème russe inclut un réseau étendu de **proxies non-étatiques** — cybercriminels, hacktivistes, hackers-for-hire — motivés par un mélange de patriotisme, de profit et d'opportunisme. Le CSE canadien note que « cette stratégie hybride, qui fournit à la Russie un déni plausible, semble avoir été émulée par d'autres États, créant un environnement de cybermenace plus complexe ».

![Organigramme : FSB, SVR et GRU, avec les unités et les groupes APT associés](../../../../assets/panorama-de-la-cybermenace-etat-de-l-art-services-russes-structure.webp)

*Qui est rattaché à qui, selon le gouvernement britannique : FSB, SVR (APT29) et GRU (APT28, Sandworm). Le schéma ne montre que le Centre 16 du FSB. Image : ministère britannique des Affaires étrangères, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Russian_Intelligence_Services_Cyber_Structure.jpg), [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/).*

**Reconnaître un service à ses habitudes.** Le SVR attend, écoute et tient à ne pas être vu. Le GRU accepte le bruit lorsqu'il sert l'opération, et l'une de ses unités a pour spécialité de casser. Le FSB surveille beaucoup les opposants et les voisins. Ces portraits aident à formuler une hypothèse. Ils ne la prouvent pas, car un service change de méthode quand son objectif change.

## 7.2 — Le contexte Ukraine

cyberattaques destructives et espionnage militaire

Le conflit en Ukraine reste le driver principal de l'activité cyber russe depuis février 2022. Les opérations combinent attaques destructives, espionnage militaire, ciblage logistique et opérations d'influence.

En mai 2025, l'ASD australien s'est joint à des partenaires internationaux pour alerter sur une campagne du GRU (unité 26165/APT28) ciblant les entités logistiques occidentales et les entreprises technologiques impliquées dans la livraison d'aide à l'Ukraine. La campagne utilisait un mix de TTPs connus — password spraying, spearphishing, modification de permissions Exchange — et ciblait spécifiquement les acteurs de la chaîne de transport et de coordination de l'aide. Le groupe a également ciblé des caméras de surveillance internet aux frontières ukrainiennes pour surveiller les flux d'aide.

En décembre 2023, un acteur russe a conduit une attaque destructive (wiper) contre l'opérateur télécom ukrainien Kyivstar, laissant des millions d'Ukrainiens sans internet ni service mobile pendant plusieurs jours. L'acteur avait maintenu un accès dans les systèmes de Kyivstar depuis au moins mai 2023 et a revendiqué l'attaque dans un post Telegram adressé au président Zelenskyy — illustrant la dimension psychologique de l'opération.

Le CERT-EU documente plusieurs campagnes d'espionnage cyber liées au conflit : APT29 imitant un ministère des affaires étrangères européen avec de fausses invitations à des dégustations de vin pour installer une backdoor modulaire furtive, et le groupe DoNot ciblant des entités diplomatiques d'Europe du Sud en se faisant passer pour des diplomates.

## 7.3 — L'évolution des TTPs : adoption d'outils commodity

Un phénomène notable documenté par l'ANSSI est l'adoption croissante d'outils cybercriminels « commodity » par les acteurs étatiques russes. Historiquement, les groupes APT russes développaient des outils propriétaires sophistiqués (Fancy Bear's X-Agent, Turla's Snake). Aujourd'hui, ils utilisent de plus en plus des outils disponibles publiquement ou dans l'écosystème cybercriminel — Cobalt Strike, Brute Ratel, outils de tunnelling légitimes — rendant l'attribution plus difficile.

Les campagnes d'APT28 « semblent répondre à des besoins de renseignement stratégique immédiat et présentent des niveaux de sophistication variables », note l'ANSSI. Certaines campagnes reposent sur des comptes légitimes compromis, des services de création d'adresses de messagerie temporaires, ou de l'usurpation d'adresses légitimes. D'autres utilisent l'exploitation de vulnérabilités, y compris zero-day. Cette variabilité suggère que les opérateurs adapte leur effort au niveau de valeur de la cible.

**Pourquoi abandonner un bel outil fait main ?** Un implant original trahit son auteur dès qu'un chercheur l'analyse. Il coûte des mois de travail et brûle en une journée. Un outil du commerce se remplace, se justifie et se confond avec les autres. L'attaquant perd un peu de discrétion technique et gagne beaucoup d'anonymat. Pour le défenseur, la conséquence est agréable : une bonne détection de Cobalt Strike ou d'un outil de tunnel arrête aussi bien le criminel que l'espion.

## 7.4 — Le ciblage de l'Europe : du diplomatique au destructif

L'année 2025 marque un escalade avec les attaques destructives contre les infrastructures électriques polonaises — première attaque de ce type contre un État membre de l'UE. Le détail en est donné au chapitre 20. L'ANSSI note que cet événement « illustre concrètement le scénario auquel la France se prépare : une augmentation massive — d'ici 2030 — des attaques dites hybrides, dont les cyberattaques constituent un pan majeur, avec des effets concrets voire destructeurs sur nos infrastructures critiques ».

Le ciblage européen s'étend aux processus électoraux. Les élections dans plusieurs pays européens fin 2024 et courant 2025 ont constitué des opportunités d'attaques cyber ou d'influence. VIGINUM a documenté des manipulations de l'information ciblant l'élection présidentielle roumaine de 2024, où des modes opératoires informationnels ont artificiellement promu des contenus sur TikTok. Des DDoS hacktivistes pro-russes ont ciblé les sites de partis politiques danois le jour des élections en novembre 2025.

## 7.5 — La convergence état-cybercrime

NailaoLocker et le brouillage des frontières

L'un des cas les plus révélateurs de la convergence étatique-criminelle est documenté par Orange CyberDefense, Fortinet et Trendmicro : la distribution du ransomware NailaoLocker en Europe via les backdoors ShadowPad et PlugX — des outils historiquement associés à l'espionnage chinois, mais dans un contexte d'opération où les éléments d'attribution sont ambigus. Orange Cyberdefense rattache la campagne à un acteur lié à la Chine, avec un niveau de confiance moyen.[^orange] Le cas est présenté ici pour le mécanisme de convergence, et non comme une opération russe.

L'ANSSI documente un phénomène similaire côté russe : des outils d'espionnage étatiques utilisés en conjonction avec du ransomware, et des acteurs de cyberespionnage qui « adoptent des pratiques qui caractérisaient jusqu'à présent davantage » les cybercriminels. Le groupe ChamelGang illustre cette convergence — documenté par SentinelOne comme un groupe d'espionnage ciblant les infrastructures critiques avec du ransomware.

Les motivations possibles de cette convergence sont multiples : utiliser le ransomware comme couverture pour des opérations d'espionnage (le bruit du ransomware masque l'exfiltration), générer des revenus complémentaires, créer de la confusion pour compliquer l'attribution, ou combiner déstabilisation et gain financier.

## 7.6 — L'instrumentalisation des hacktivistes

La Russie a développé un modèle sophistiqué d'instrumentalisation des hacktivistes. Le groupe **Cyber Army of Russia Reborn (CARR)** est le cas le plus documenté : précédemment lié à Sandworm (GRU), CARR se présente comme un groupe hacktiviste indépendant mais ses opérations semblent coordonnées avec les objectifs militaires russes. Le département du Trésor américain a sanctionné des membres de CARR en juillet 2024.

**NoName057(16)** est le groupe hacktiviste pro-russe le plus actif contre l'UE, représentant 66,7% des attaques hacktivistes ciblant les administrations publiques européennes selon l'ENISA. Le groupe opère la plateforme DDoSia, qui permet à des volontaires de contribuer leur bande passante aux attaques DDoS. Le lien avec l'État russe, longtemps supposé, est désormais affirmé par la justice américaine. Selon l'acte de décembre 2025, le groupe a été créé par un centre informatique mis en place sur ordre présidentiel, le CISM. Une opération policière européenne avait saisi une partie de son infrastructure en juillet 2025, sans l'arrêter durablement.[^noname]

![Bilan chiffré de l’opération Eastwood contre NoName057(16)](../../../../assets/panorama-de-la-cybermenace-etat-de-l-art-operation-eastwood.webp)

*Bilan de l’opération Eastwood : plus de 100 serveurs perturbés, 9 mandats d’arrêt dont 2 exécutés, plus de 1 000 participants avertis de leur responsabilité pénale. Infographie : Europol, [IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf), page 29 (recadrée).*

**Vérifier avant de relayer.** L'ENISA a contrôlé une partie des revendications de NoName057(16) à l'aide de mesures indépendantes. Seules 23,8 % des indisponibilités annoncées ont été confirmées.[^etl26-5] Le communiqué fait donc partie de l'attaque. Un média, ou un analyste pressé, qui reprend la liste des « victimes » sans tester un seul site offre au groupe l'effet que son trafic n'a pas produit. La formule correcte est : « Le groupe affirme avoir rendu le site indisponible ; nous n'avons pas constaté de perturbation. »

## 7.7 — Les opérations d'influence

La Russie « voit presque certainement son programme cyber comme partie d'une stratégie multi-couches pour influencer et façonner l'environnement informationnel », évalue le CSE canadien. Les opérations combinent espionnage cyber (vol de documents), manipulation de l'information (diffusion de documents volés, création de faux récits) et amplification (bots, trolls, faux sites d'information).

Microsoft documente l'émergence d'acteurs « AI-first » russes qui privilégient les contenus générés par IA sur les méthodes traditionnelles, « inondant l'espace informationnel de médias synthétiques pour désensibiliser les audiences et épuiser les systèmes de détection ». L'utilisation de l'IA pour créer des répliques numériques de présentateurs de journaux télévisés (AI twinning) qui diffusent des narratifs pro-russes avec un vernis de crédibilité est documentée comme une technique émergente.

**Mesurer l'effet, pas seulement l'effort.** Une campagne peut produire trois cents faux articles que personne ne lit. Avant de parler d'influence, cherchez qui a relayé le contenu, dans quelle langue, et s'il est sorti du cercle des comptes qui l'ont lancé. Un faux article ignoré ne mérite pas un démenti ; le démenti serait sa première véritable audience. Le cours sur la lutte informationnelle développe cette méthode.

## 7.8 — 🔴 Fil rouge : campagne de phishing ciblant les contrats OTAN

> **📌 FIL ROUGE — Épisode 7**
>
> En avril 2025, le département « contrats OTAN » d'EuroDefense reçoit une série d'emails contenant des fichiers .rdp (Remote Desktop Protocol) malveillants. Les emails se présentent comme des documents de travail d'un fabricant de défense européen partenaire. Le CERT-EU a publié une alerte quelques semaines plus tôt sur exactement ce type de campagne, attribuée à un acteur Russia-nexus : des fichiers RDP malveillants usurpant l'identité d'un fabricant de défense d'un État membre.
>
> Sophie corrèle immédiatement : le vecteur (fichiers RDP), le lure (secteur défense), le timing (période de renouvellement de contrats OTAN) et l'alerte CERT-EU pointent vers un acteur Russia-nexus, probablement APT28 ou un groupe affilié. Elle attribue avec une confiance modérée (B2) à un intrusion set Russia-nexus et recommande : blocage immédiat des fichiers .rdp en pièce jointe, analyse des connexions RDP sortantes des dernières 48 heures, sensibilisation ciblée du département contrats OTAN, et notification au CERT-EU.

[^orange]: Orange Cyberdefense, [la campagne Green Nailao](https://www.orangecyberdefense.com/global/blog/cert-news/meet-nailaolocker-a-ransomware-distributed-in-europe-by-shadowpad-and-plugx-backdoors), février 2025.
[^noname]: Eurojust, [opération contre NoName057(16)](https://www.eurojust.europa.eu/news/hacktivist-group-responsible-cyberattacks-critical-infrastructure-europe-taken-down), juillet 2025 ; Département de la Justice, [actions contre CARR et NoName057(16)](https://www.justice.gov/opa/pr/justice-department-announces-actions-combat-two-russian-state-sponsored-cyber-criminal), 9 décembre 2025.
[^etl26-5]: ENISA, [Threat Landscape 2026](https://www.enisa.europa.eu/sites/default/files/2026-09/ENISA%20Threat%20Landscape%202026_Final.pdf), septembre 2026, 8 257 incidents de l'année 2025 ; [synthèse](https://www.helpnetsecurity.com/2026/09/24/enisa-eu-cyber-threats-report/) de Help Net Security.

---
