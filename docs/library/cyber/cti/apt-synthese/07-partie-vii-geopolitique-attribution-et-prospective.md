---
title: Partie VII — Géopolitique, attribution et prospective
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - index.md
---

---


## Chapitre 23 — Attribution : méthodes, limites et enjeux

Ce que signifie « attribuer » dans le contexte APT : relier une activité observée à un acteur (technique), un service (opérationnel), et un État (stratégique). Les 3 niveaux ont des seuils de preuve croissants. Les évidences d'attribution (TTP/tradecraft, infrastructure, malware, victimologie, timing géopolitique, renseignement humain/technique). Les pièges (false flags — Olympic Destroyer avec des fragments Lazarus plantés par le GRU ; outils partagés — Cobalt Strike utilisé par tout le monde ; infrastructure louée — VPS partagés ; biais géopolitiques — attribuer à la Russie « par défaut » parce que le contexte le rend plausible). Les niveaux de confiance (high, moderate, low — jamais « certain »). **Probabilité** (« très probable ») et **confiance** (solidité des sources) sont deux choses distinctes. L'attribution publique par les gouvernements (naming and shaming, indictments DOJ — outil diplomatique autant que sécuritaire). Le cours CTI (bibliothèque) enseigne la méthode d'attribution en profondeur ; le cours APT fournit les données sur les acteurs qui la rendent possible.

> **⚡ BLACKOUT — Épisode 6**
>
> Matrice ACH avec H1a (Sandworm/GRU), H1b (Static Tundra/FSB), H2 (cluster chinois), H3 (acteur inconnu, impossible à tester), H4 (crime), H5 (faux drapeau). Seuls comptent les indices qui **départagent** : l'absence de code propre affaiblit H1a, la balise régulière affaiblit un peu H2, l'absence de demande d'argent rend H4 très improbable. Piège évité : « LotL » et « pas de malware » décrivent le même fait, à ne compter qu'une fois. **Conclusion :** acteur étatique très probable ; origine russe plus vraisemblable, confiance faible à modérée ; unité non déterminée ; Chine non écartée. Indicateurs de révision : code propre à un groupe, infrastructure partagée, autre victime mieux documentée.

```mermaid
flowchart TB
  A["<b>Traces</b><br/>outils, serveurs, heures, cibles"] --> B["<b>Mode opératoire</b><br/>« cela ressemble à ce que nous connaissons »"]
  B --> C["<b>Organisation</b><br/>« tel service, telle entreprise »"]
  C --> D["<b>État</b><br/>« ce pays en porte la responsabilité »"]
  B -.-> E["Suffisant pour<br/>détecter et chasser"]
  D -.-> F["Nécessaire pour<br/>sanctionner et accuser"]
```


**Un faux drapeau célèbre.** Lors des Jeux olympiques d'hiver de 2018, un logiciel destructeur contenait des fragments désignant la Corée du Nord. L'analyse a montré que ces éléments avaient été copiés, puis placés là pour être trouvés.[^olympic] Le détail trop facile à découvrir mérite donc une question supplémentaire. N'en tirez pas la règle inverse : la plupart des attaquants n'ont pas le temps de monter une mise en scène, et leurs maladresses sont souvent sincères.

**De quoi avez-vous besoin, vous ?** Une entreprise attaquée veut savoir ce que l'intrus cherchait, comment il revient et s'il risque de détruire. Le mode opératoire suffit presque toujours pour répondre. Le nom du service ne changera ni les mots de passe à renouveler ni les machines à reconstruire. L'attribution à un État est une décision politique, prise par des gouvernements qui disposent d'autres moyens et d'autres raisons de parler.

[^olympic]: Kaspersky, [*OlympicDestroyer is here to trick the industry*](https://securelist.com/olympicdestroyer-is-here-to-trick-the-industry/84295/), mars 2018.

---


## Chapitre 24 — L'écosystème cyber offensif mondial

Vision d'ensemble : plusieurs centaines de groupes APT sont suivis par les vendors CTI mondiaux. La **prolifération** des capacités est la tendance la plus préoccupante : les outils et techniques autrefois réservés aux acteurs les plus sophistiqués sont maintenant accessibles (Cobalt Strike cracké, frameworks C2 open source — Sliver, Havoc, Mythic —, et depuis 2026 des agents d'IA offensifs comme ARTEX). L'économie de la surveillance privée (NSO, Intellexa) est un marché d'armement cyber qui vend des capacités étatiques à des États qui n'auraient pas pu les développer seuls.

**Lecture comparative des doctrines :** la Russie pratique la guerre hybride intégrée (espionnage + destruction + influence) ; la Chine pratique l'espionnage de masse et le pré-positionnement stratégique ; la DPRK pratique le financement du régime par le cybervol ; l'Iran pratique le ciblage régional et le destructif ponctuel ; les États-Unis pratiquent le defend forward et le law enforcement ; Israël pratique la préemption et la supériorité technologique ; le Royaume-Uni vise l'effet cognitif, en lien avec les Five Eyes. Ces doctrines reflètent les priorités stratégiques, les cultures bureaucratiques, et les cadres juridiques de chaque État.

**Prolifération : le savoir circule plus vite que les armes.** Une fois publiée, une technique ne se range plus dans un coffre. EternalBlue, conçu par la NSA, a servi la Corée du Nord et la Russie en l'espace de deux mois. Le même mouvement se produit avec les logiciels espions et avec les agents d'IA. L'écart entre un grand service et un petit groupe existe toujours, mais il se situe désormais dans la préparation, la discrétion et la connaissance de la cible, plus que dans la possession d'un outil.

---


## Chapitre 25 — Géopolitique des normes cyber, droit international et cadre français

### 25.1 Le droit international appliqué au cyberespace

Le processus de **Tallinn** (manuel rédigé par des experts, non contraignant mais référence académique) a posé les bases de l'application du droit international au cyberespace — les États sont responsables des cyberopérations qu'ils conduisent ou tolèrent, et les principes de souveraineté, de non-intervention, et de proportionnalité s'appliquent. Le **GGE** (Group of Governmental Experts) et l'**OEWG** (Open-Ended Working Group) à l'ONU ont négocié les normes de comportement responsable des États dans le cyberespace — avec des positions divergentes entre le bloc occidental (normes existantes suffisantes, à appliquer) et le bloc Russie/Chine (nouveau traité nécessaire, avec une définition de « sécurité de l'information » qui couvre aussi le contenu — contrôle de l'internet). L'OEWG s'est achevé en juillet 2025 ; un **Mécanisme mondial permanent** lui succède. La **convention de l'ONU contre la cybercriminalité** a été signée à Hanoï en octobre 2025 ; elle n'entrera en vigueur qu'après 40 ratifications ; on en comptait cinq à la fin de 2026, et les États-Unis l'ont signée le 29 décembre.[^onu-etat]

**À quoi sert une règle que l'on viole ?** Aucune police ne fera appliquer ces normes à une grande puissance. Elles permettent en revanche à des dizaines d'États de condamner un acte dans les mêmes termes, de justifier des sanctions et d'aider une victime sans devoir inventer un fondement. Le droit agit ici lentement, par le coût politique qu'il impose, et non comme une barrière technique.

### 25.2 Attributions publiques et sanctions

Les attributions publiques par les Five Eyes, l'UE, et l'OTAN sont devenues un instrument diplomatique régulier (NotPetya 2018, SolarWinds 2021, Volt Typhoon 2023). La **France** attribue elle aussi depuis 2025 : APT28 au GRU (avril 2025), le Centre 16 du FSB (juillet 2026), l'unité iranienne Shahid Kaveh (novembre 2026). Leur effet : réduction de la marge de déni plausible, signal de capacité de détection, et pression diplomatique. Les **indictments DOJ** (poursuites criminelles américaines) ont un effet de naming and shaming même si les inculpés ne seront probablement jamais jugés. L'**EU Cyber Sanctions Regime** (depuis 2019) permet des sanctions ciblées (gel des avoirs, interdiction de voyager) contre des personnes et entités impliquées dans des cyberattaques.

**Un communiqué se lit comme un document politique.** Regardez qui signe, quels mots sont choisis et ce qui manque. « Nous condamnons » n'est pas « nous attribuons ». « Des acteurs liés à » n'est pas « le service X ». Une signature commune de dix pays signifie que dix services ont accepté la conclusion, ou qu'ils soutiennent leur allié. L'absence d'un partenaire habituel peut indiquer un désaccord, une prudence ou un simple retard ; elle ne permet pas, seule, de conclure.

### 25.3 Le cadre français et européen

**La France** dispose d'un appareil cyber structuré et croissant. L'**ANSSI** (Agence Nationale de la Sécurité des Systèmes d'Information, rattachée au SGDSN) protège les OIV et les entités essentielles NIS 2, publie des avis de référence, qualifie les prestataires (PASSI, PDIS, PRIS, SecNumCloud), et conduit les investigations sur les incidents d'envergure nationale. Le **COMCYBER** (Commandement de la cyberdéfense, ministère des Armées) conduit les opérations militaires cyber — la France a officialisé sa doctrine de **lutte informatique offensive (LIO)** en janvier 2019 : la France se réserve le droit de mener des opérations offensives dans le cyberespace en réponse à une agression. La **lutte informatique défensive (LID)** et la **lutte informatique d'influence (L2I**, 2021) complètent la doctrine militaire. **VIGINUM** (2021) détecte les ingérences numériques étrangères. La **DGSE** et la **DGSI** contribuent au renseignement cyber. Le **C4** (Centre de Coordination des Crises Cyber) réunit ANSSI, COMCYBER, DGA, DGSE et DGSI ; il prépare les options de réponse et signe des notes techniques depuis 2026. Pour être indemnisée par son assurance, une victime doit porter plainte **sous 72 heures**.

Au niveau européen, l'**ENISA** coordonne la cybersécurité entre les États membres. La directive **NIS 2** (à transposer avant octobre 2024 ; la loi française Résilience la transpose depuis le 23 décembre 2026) étend les obligations de cybersécurité à un périmètre beaucoup plus large d'entités. L'**EU Cyber Solidarity Act** (règlement 2025/38) crée un réseau de SOC européens et un mécanisme de réponse d'urgence. Et l'**OTAN** a reconnu le cyberespace comme 5ème domaine d'opérations (Varsovie 2016) et intègre le cyber dans sa planification de défense collective (une cyberattaque peut déclencher l'article 5 — même si le seuil n'a jamais été formellement défini).

[^onu-etat]: Nations unies, [état des signatures et ratifications](https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XVIII-16&chapter=18&clang=_en), relevé à la fin de décembre 2026.

---


## Chapitre 26 — Tendances 2024-2026 et signaux d'anticipation

**Exploitation massive des appliances edge** : VPN, firewalls et passerelles exposés (Ivanti, Fortinet, Cisco, Citrix), attaqués quelques heures après un correctif, parfois avant. Corriger ne chasse pas un attaquant déjà présent. **Ciblage de l'identité cloud** : Azure AD/Entra ID, tokens SAML/OAuth, MFA bypass (AitM), SSO compromise — l'identité est le nouveau périmètre. **Convergence crime-État** : les frontières s'estompent (APT41, ransomware russophones tolérés, DPRK). **LotL comme standard** : Volt Typhoon a montré qu'une opération étatique peut se passer presque entièrement de malware. **IA offensive** : passée de l'aide à l'exécution. Des agents enchaînent reconnaissance, exploitation et déplacement (GTG-1002 en 2025, ARTEX en 2026) ; la CISA et le C4 ont publié leurs recommandations fin 2026. Le gain est la **vitesse** et le nombre, pas des techniques nouvelles. **Du pré-positionnement au sabotage** : Pologne, froid commercial français.

Les signaux géopolitiques à surveiller : tensions Taïwan → pré-positionnement chinois accru, escalade Ukraine → destructif russe contre les alliés, élections → influence, sanctions → espionnage/vol, crise énergétique → ciblage énergie.

**Trois vitesses à ne pas mélanger.** La politique avance par années, et ses priorités changent peu. Les méthodes avancent par mois : une nouvelle façon d'entrer se répand, puis s'use. L'exploitation d'une faille avance désormais par heures. Une veille bien conçue consulte la première une fois par trimestre, la deuxième chaque semaine, et automatise la troisième. Beaucoup d'équipes font l'inverse : elles commentent chaque jour la géopolitique et découvrent la faille le vendredi.

---


## Chapitre 27 — Construire une défense APT-ready

Ce chapitre n'est pas un cours de SOC ou d'IR (voir les cours dédiés) — c'est une synthèse des principes de défense spécifiques aux APT. Les **contrôles minimum viables** (MFA résistant au phishing — P0, PAM — P0, EDR partout y compris serveurs — P0, correctif le jour même pour une faille exploitée sur un équipement exposé, sinon coupure — P0, segmentation réseau — P1, durcissement AD — P1, monitoring cloud/identity — P1, backup hors ligne testé — P1, plan IR formalisé — P1). La **visibilité minimum viable** : Sysmon, PowerShell ScriptBlock, DNS, auth logs, Azure AD, firewall/proxy, EDR, email gateway — sans ces sources, l'APT est invisible. La **détection TTP-driven** : détecter les comportements, pas les IoC (renvoi cours SOC). Le **containment APT** : scope AVANT de contenir (identifier les systèmes compromis, sinon l'attaquant active ses accès redondants), sauf danger physique ou destruction en cours : là, on coupe tout de suite. Containment coordonné et simultané (pas séquentiel), et monitoring renforcé post-éradication (l'attaquant essaiera de revenir). **Trois heures** : décider à l'avance qui peut couper quoi, sans réunion, car des agents d'IA vont plus vite qu'une cellule de crise. Le **purple team orienté APT** : simuler les TTP des acteurs pertinents avec Atomic Red Team (renvoi cours SOC Ch.30).

![Architecture Zero Trust : un moteur de politique décide, un point de contrôle applique](../../../assets/apt-synthese-zero-trust-composants.webp)

*Zero Trust selon le NIST : chaque demande passe par un point de contrôle. La décision s’appuie sur l’identité, l’état du poste, les journaux et le renseignement sur la menace. Figure : NIST, [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), figure 2 (recadrée).*

**Par où commencer lorsque tout manque ?** Imaginons une entreprise de trois cents personnes et deux administrateurs. La première semaine, on dresse la liste de ce qui est visible depuis Internet et l'on ferme les interfaces d'administration. Le premier mois, les administrateurs reçoivent des clés d'accès physiques et un compte séparé. Le trimestre suivant, les serveurs sont équipés d'un EDR et les journaux partent vers un endroit que l'intrus ne peut pas effacer. Une restauration complète est essayée avant l'été. Rien de cela n'arrêtera à coup sûr un service étatique. Chaque étape l'oblige pourtant à faire du bruit, et une APT qui fait du bruit perd son principal avantage.

**Contre un attaquant patient, la tromperie est peu coûteuse.** Un compte d'administration fictif, un faux partage nommé « plans », un document que personne n'a de raison d'ouvrir : le moindre contact déclenche l'alarme. Le système ne produit presque aucune fausse alerte, puisque aucun usage normal n'existe. Il profite de la curiosité même de l'espion.

---


## Chapitre 28 — Exercices de simulation

Un exercice sur table ne vérifie pas les connaissances des participants. Il montre où la décision se bloque. Réunissez la direction, l'informatique, le juridique et la communication ; donnez les informations une par une ; notez l'heure à laquelle chacun aurait appelé l'autre. Interdisez la phrase « on ferait le nécessaire » : il faut dire qui, avec quel compte et en combien de temps. Une heure de discussion, puis une demi-heure pour écrire trois corrections, valent mieux qu'une journée de présentation.

**Tabletop 1 — « APT29 a compromis votre Azure AD via phishing OAuth » :** scénario de 2h avec injections progressives (J0 : alerte sign-in suspect → J+1 : règle de forwarding détectée → J+3 : exfiltration SharePoint → J+5 : découverte de tokens SAML forgés). Questions clés : quand escaladez-vous ? qui informez-vous ? contenez-vous immédiatement ou scopez-vous d'abord ?

**Tabletop 2 — « Rançongiciel Qilin avec précurseur APT » :** discrimination APT vs cybercrime — l'investigation révèle que l'accès initial a été vendu par un IAB qui l'avait acheté à un acteur étatique. Implications pour la réponse, la notification, et l'attribution.

**Tabletop 3 — « Pré-positionnement OT détecté sans action destructive » :** l'attaquant est dans le réseau SCADA mais n'a rien fait. Éradiquez-vous immédiatement (risque de perdre le renseignement) ou surveillez-vous pour comprendre ses intentions (risque de laisser une menace active) ? Le dilemme fondamental du pré-positionnement.

**Tabletop 4 — « Trois heures » :** un agent d'IA offensif va de l'accès initial au domaine en trois heures, une nuit de week-end. Qui coupe, avec quelle autorisation, et quels accès sont déjà prêts à être fermés ?

**Éléments de réponse.** Dans le premier exercice, on cherche d'abord toutes les applications auxquelles l'attaquant a obtenu l'accord d'un utilisateur ; changer un mot de passe ne retire pas ces autorisations. Dans le deuxième, l'hypothèse étatique est intéressante, mais la restauration et la notification n'attendent pas sa confirmation. Dans le troisième, l'accès à un équipement dangereux conduit à couper, sauf avis contraire de l'autorité et surveillance permanente. Le dernier révèle presque toujours le même défaut : la personne capable d'isoler le domaine n'a pas le droit de le faire seule à 3 heures du matin. Écrivez cette autorisation dès le lendemain.

---
