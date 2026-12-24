---
title: Chapitre 32 — Pièges analytiques, désinformation et faux signaux
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VI — ANALYSE, renseignement et production
  - index.md
---

L'investigation dark web opère dans un environnement **hostile** où les acteurs cherchent activement à tromper, désinformer, piéger. Ce chapitre cartographie les pièges et les contre-mesures.

## 32.1 Les biais analytiques

**Biais de confirmation**. Une fois une hypothèse formée, on cherche les preuves qui la confirment et on minimise les preuves qui la contredisent. Classique et puissant.

**Mitigation** : formuler explicitement l'hypothèse, puis lister activement ce qui l'infirmerait. ACH (Analysis of Competing Hypotheses) formalise cette discipline.

**Biais d'ancrage**. La première information reçue colore l'interprétation de toute la suite. Si le premier poster du cas a dit « c'est Lazarus », on cherche inconsciemment ce qui va dans ce sens.

**Mitigation** : réévaluer périodiquement depuis zéro. Faire re-présenter le cas par un collègue qui n'a pas été exposé à l'hypothèse initiale.

**Biais de disponibilité**. Ce qui est visible et récent semble plus important. Un groupe ransomware médiatisé la semaine dernière paraît plus menaçant qu'un groupe discret mais plus dangereux.

**Mitigation** : données quantitatives plutôt qu'impressions. Compteurs de revendications (avec leurs biais), rapports sectoriels.

**Biais d'autorité**. On fait plus confiance à ce que dit un vendor CTI réputé qu'à ce que dit un chercheur indépendant. Parfois justifié, parfois pas.

**Mitigation** : évaluer les sources sur leur mérite, pas leur réputation. Un vendor réputé peut se tromper ; un chercheur indépendant peut voir juste.

**Biais de cohérence narrative**. On préfère les histoires qui font sens (« cet acteur est un agent russe qui cible la défense européenne ») aux histoires messy (« cet acteur est un opportuniste qui a acheté un accès revendu, peut-être revendra lui-même, motivation incertaine »). La réalité est souvent messy.

**Mitigation** : accepter l'ambiguïté. Ne pas sur-narrativiser.

**Biais géopolitique**. Face à un acteur russe, on tend à sur-attribuer à un État. Face à un acteur chinois, idem. Ces biais ne sont pas infondés (beaucoup d'acteurs sont liés à des États), mais ne doivent pas devenir automatiques.

**Mitigation** : évaluer chaque cas sur ses mérites, avec multiples hypothèses explicites.

## 32.2 La désinformation active

Les acteurs malveillants produisent intentionnellement de la désinformation pour tromper analystes et autorités.

**Faux drapeaux (false flags)**. Un acteur se fait passer pour un autre — imite un TTP, utilise un pseudonyme inspiré d'un acteur connu, plante des indices pointant vers un tiers innocent.

Cas emblématique : **Olympic Destroyer (2018)**. Sandworm (GRU russe) inclut des fragments de code Lazarus + artefacts chinois dans son malware déployé pendant les JO de PyeongChang. Kaspersky a démontré que l'un des indices, l'en-tête « Rich », avait été **recopié** d'un outil de Lazarus[^olympic]. Des analyses rapides avaient d'abord désigné la Corée du Nord.

**Recyclage et fabrication**. Publication de données « fraîchement volées » qui sont en fait anciennes (recyclage) ou fabriquées (composition de différents breaches anciens + données inventées). Donne l'impression d'un breach récent sans réalité sous-jacente.

**Scam ciblé**. Un vendeur qui prétend offrir un accès à une organisation cible — en réalité, il n'a rien, mais veut vendre du vent à un acheteur crédule (qui pourrait être un investigateur lui-même).

**Amplification artificielle**. Un scam mineur présenté comme breach majeur pour attirer l'attention médiatique. Certains « leak massifs » sont en fait de petites compromissions + inflation.

**Honey traps contre analystes**. Un vendeur trop bavard, aux échantillons crédibles, tente de le conduire dans une direction qui bénéficie à l'acteur (faire porter le chapeau à un concurrent, mettre en avant une cible qui n'est pas réellement ciblée).

## 32.3 Les pièges techniques

**Fichiers piégés**. Échantillons fournis par un vendeur qui contiennent malware ciblant l'environnement d'analyse. Exploits navigateur pour identifier l'IP. Macros Office malveillantes. PDF avec JS.

**Mitigation** : ouverture uniquement en VM isolée, mode Safest, sandbox, extraction de métadonnées avant exécution.

**Web beacons dans documents**. Documents PDF ou DOCX contenant des ressources externes (images chargées à l'ouverture, iframes). Signal l'ouverture du document à l'acteur, révèle fuseau horaire, potentiellement IP (si ressource chargée hors VPN/Tor).

**Mitigation** : ouverture dans une VM **sans carte réseau**, puis restauration de l'instantané ; inspection des liens externes du document avant de l'ouvrir. Une connexion coupée puis rétablie avec le document encore ouvert ne protège de rien.

**URLs piégées**. Liens pointant vers pages avec exploits navigateur. Toujours investiguer en mode Safest.

**Telegram / XMPP avec read receipts**. Certaines messageries confirment lecture/livraison. L'adversaire sait quand son message a été lu — informe sur fuseau horaire, disponibilité. **Mitigation** : ne pas entrer dans la conversation (Ch.22). Côté enquêteurs, désactiver ces accusés, et l'aperçu des liens.

**Watermarks individualisés**. Un échantillon fourni à un « acheteur » peut contenir un marker unique qui l'identifie. Si l'analyste le rediffuse (à la victime, à la DGSI), l'acteur peut tracer via qui a diffusé. **Mitigation** : garder l'original intact pour l'enquête, ne montrer aux autres qu'une **description** ou une transcription, et limiter les destinataires. Retirer un marqueur visible n'enlève pas forcément les autres (espacements, tournures, pixels).

## 32.4 Les patterns de désinformation

**Narratifs coordonnés**. Plusieurs comptes (sock puppets) diffusent le même narratif sur différentes plateformes pour créer une impression de consensus communautaire. Classique dans hacktivisme et influence.

**Pseudo-leaks**. Fausses fuites conçues pour influencer. Données fabriquées qui contiennent des éléments plausibles + éléments orientés (accusant un tiers, poussant un agenda).

**Attribution fausse**. Certains acteurs s'attribuent délibérément des opérations qu'ils n'ont pas conduites (pour se faire de la pub) ou attribuent à d'autres leurs propres opérations (pour se protéger).

**Timing manipulé**. Publication d'un leak juste avant un événement politique, financier, médiatique — pour maximiser l'impact et suggérer un lien narratif.

## 32.5 Contre-mesures analytiques

**Multi-source**. Ne jamais conclure sur une source unique. Crosscheck avec 2-3 sources indépendantes avant de considérer un fait établi.

**Validation indépendante**. Si un vendeur dit « j'ai X », faire vérifier par la victime. Si un éditeur attribue, chercher si un autre arrive à la même conclusion **avec ses propres données** ; dix articles qui citent le même rapport font une seule source.

**ACH systématique**. Pour chaque attribution non-triviale, poser les hypothèses alternatives et les tester.

**Vocabulaire calibré**. Une échelle de probabilité, la même dans tout le rapport (§29.5).

**Documentation du doute**. Rapport analytique inclut section « limites et incertitudes » — honnête sur ce qui n'est pas certain.

**Review par pairs**. Un collègue qui lit un rapport avec œil neuf détecte souvent biais et sauts logiques.

**Red teaming analytique**. Demander à un collègue de jouer l'avocat du diable, tester les conclusions.

**Revisite temporelle**. Relire le rapport 48h après rédaction. Beaucoup de biais apparaissent avec recul.

## 32.6 Les alertes classiques

Signaux qu'une observation est peut-être manipulée.

**« Trop beau pour être vrai »**. Un vendeur trop coopérant, un échantillon trop complet, une identification trop facile. Si l'investigation avance vite et loin, suspicion.

**Convergence trop parfaite**. Tous les indicateurs pointent dans la même direction, sans bruit. Le monde réel est messy ; une convergence parfaite est suspecte.

**Narratif qui « sert » quelqu'un**. Si l'attribution pointe commodément vers un acteur déjà stigmatisé, suspicion d'un false flag.

**Timing opportun**. Un leak qui arrive juste avant une échéance sensible, dans un contexte politiquement chargé.

**Source unique**. Un fait entier repose sur une seule source, même si réputée.

**Pression temporelle artificielle**. « Il faut conclure vite, avant la reunion board demain ». Les conclusions sous pression temporelle sont plus susceptibles à des biais — ralentir autant que possible.

## 32.7 Fil rouge — DARKSTREAM : écarter les faux drapeaux

> **🌐 DARKSTREAM — Épisode 18 : vérification de l'absence de false flag**
>
> Avant de conclure, Lucas pose les hypothèses concurrentes et cherche ce qui les **départage**, pas ce qui les confirme.
>
> **H1 — vendeur criminel agissant pour l'argent.** Annonce publique, prix fixé, plusieurs acheteurs cherchés, petites ventes passées. **Probable.**
>
> **H2 — façade ou fournisseur d'un service étatique.** L'absence de 0-day, le XMPP ordinaire et le prix modéré **ne l'écartent pas** : un service peut agir ainsi, ou laisser un criminel vendre après s'être servi. Ce qui la rendrait plus crédible : des accès ciblés sur un programme précis, une collecte antérieure à la mise en vente, un outil propre à un groupe connu. Rien de tel dans les journaux. **Improbable, confiance faible.**
>
> **H3 — les données ne viennent pas de Vectris.** Marqueur interne et originaux concordants. **Écartée** pour les 8 fichiers.
>
> **H4 — aero_source revend pour quelqu'un d'autre.** Compatible avec tout ce qui est observé. **Possibilité réaliste**, que seuls les échanges et les flux financiers pourraient trancher.
>
> **H5 — piège tendu à ceux qui enquêtent.** Aucun fichier piégé trouvé. **Très improbable**, mais les précautions restent.
>
> Lucas écrit aussi ce qui le ferait **changer d'avis**. Le rapport conclut à une motivation financière probable, confiance modérée, et signale qu'une revente à un État reste ouverte.

[^olympic]: Kaspersky, [The devil's in the Rich header](https://securelist.com/the-devils-in-the-rich-header/84348/), mars 2018.

---
