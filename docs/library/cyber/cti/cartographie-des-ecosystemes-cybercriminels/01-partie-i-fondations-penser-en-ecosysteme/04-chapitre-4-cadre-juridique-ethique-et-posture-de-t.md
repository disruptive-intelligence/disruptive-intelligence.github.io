---
title: Chapitre 4 — Cadre juridique, éthique et posture de travail
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - 'Partie I — Fondations : penser en écosystème'
  - index.md
---

## 4.1 Ce que l'analyste a le droit de faire — et ce qu'il n'a pas le droit de faire

Le cadre juridique de l'investigation CTI en France (et plus largement en Europe) est souvent mal compris par les praticiens, ce qui conduit soit à une paralysie excessive (« on ne peut rien faire sans mandat ») soit à des prises de risque inconsidérées (« c'est de l'OSINT, donc c'est légal »).

**Ce qui est en principe légal** pour un analyste CTI d'entreprise commence par la consultation de sources ouvertes, sans contourner de contrôle d'accès, et l'interrogation de registres publics (RDAP, WHOIS historique, registres d'entreprises, brevets). S'y ajoutent l'analyse de données techniques partagées par la communauté CTI (rapports, IoC, samples soumis à des sandboxes publiques) et la lecture d'une blockchain publique, où les transactions sont visibles de tous, sous pseudonyme.

L'analyste peut aussi vérifier l'exposition de **ses propres** domaines et adresses dans une fuite, avec un service comme Have I Been Pwned, qui répond « présent » ou « absent » sans livrer les données. Il peut enfin observer passivement un espace du dark web, sans interaction ni téléchargement de contenus illicites. « En principe », car tout dépend de la finalité, de l'accès et de ce que l'on fait des données.

**La zone à risque**, à cadrer avec le juridique et le DPO, comprend d'abord les moteurs de données volées (DeHashed, IntelX, Snusbase et équivalents), qui affichent les données elles-mêmes, mots de passe compris. Aucun texte n'en déclare la consultation légale.

Le Code pénal vise au contraire celui qui détient ou transmet une chose issue d'un délit, ou profite en connaissance de cause de son produit (recel, art. 321-1). Il vise aussi celui qui extrait, détient, reproduit ou transmet frauduleusement des données d'un système (art. 323-3). En février 2026, la Cour de cassation a jugé que le recel couvre une information immatérielle dont on tire profit.[^recel-info] Il faut donc une finalité de défense écrite, un périmètre limité à l'incident, aucune conservation de la base et aucun essai des mots de passe.

La collecte de données depuis Telegram ou Discord appartient à la même zone. La consultation est légale, mais la collecte automatisée massive peut poser des questions sous l'angle du RGPD et de la loi Informatique et Libertés.

La communication d'IoC ou de résultats aux forces de l'ordre ou à l'ANSSI, en revanche, est non seulement légale mais encouragée : l'article L.2321-1 du Code de la défense donne à l'ANSSI un rôle de coordination. Elle demande seulement de s'accorder en interne sur qui transmet, et quoi.

Les **activités illégales** incluent toute interaction active avec des acteurs criminels (même sous une fausse identité, sans cadre judiciaire, cela constitue potentiellement une provocation ou une complicité), toute intrusion dans un système informatique tiers, même celui d'un attaquant (le « hack back » est illégal en France — article 323-1 du Code pénal), l'achat de services criminels (même « pour tester » — acheter un accès sur un forum pour vérifier sa validité est une infraction), et l'utilisation de logiciels d'interception de communications (hors cadre judiciaire ou autorisation légale spécifique).

> **Alerte :** La frontière entre observation passive et interaction active est parfois floue. Créer un compte sur un forum pour lire des messages est généralement considéré comme de l'observation passive. Poster un message, même anodin, pour établir une couverture est une interaction active, sans la protection qu'offre la loi aux enquêteurs. L'enquête sous pseudonyme (art. 230-46 du Code de procédure pénale) est réservée à des officiers et agents de police judiciaire affectés à un service spécialisé et spécialement habilités :[^pseudonyme] eux sont pénalement couverts, l'analyste privé ne l'est pas.

**Une infraction faite pour les places de marché.** L'article 323-3-2 du Code pénal, créé en 2023 et durci en juin 2025, vise celui qui fournit une plateforme en ligne et y laisse sciemment s'échanger des produits ou services manifestement illicites, dans des conditions précises (accès réservé aux connexions anonymisées, ou manquement à certaines obligations légales). Peine : sept ans de prison et 500 000 euros d'amende, dix ans et un million en bande organisée.[^art-323-3-2] Il éclaire les poursuites contre les administrateurs de forums, que l'on retrouve au Ch.22.

## 4.2 Responsabilité analytique

Une cartographie d'écosystème qui nomme des personnes ou des organisations crée un risque juridique et éthique que l'analyste doit anticiper.

Nommer un acteur comme « membre d'un écosystème criminel » dans un rapport interne ou partagé avec des partenaires, sans un niveau de preuve suffisant, est potentiellement diffamatoire (article 29 de la loi du 29 juillet 1881). La diffusion restreinte ne supprime pas le risque : la diffamation non publique reste une contravention.

Même dans un contexte de réponse à incident, l'analyste doit distinguer rigoureusement entre ce qui est établi (le pseudo kr0n0s_ops est actif sur le forum X et revendique Y), ce qui est probable (les indices convergents suggèrent que kr0n0s_ops et le compte GitHub Z sont contrôlés par la même personne), et ce qui est hypothétique (il est possible que cette personne opère depuis la Russie sur la base du fuseau horaire d'activité).

Le rapport d'analyse doit toujours expliciter ses niveaux de confiance (voir Ch.13) et ne jamais présenter une hypothèse comme un fait. Cette discipline n'est pas seulement une précaution juridique — c'est une exigence de qualité analytique. Un rapport qui mélange faits et hypothèses sans les distinguer est un mauvais rapport, indépendamment des conséquences juridiques.

**L'analyste aussi est une cible.** Des membres présumés de ShinyHunters ont menacé de mort des chercheurs qui les suivaient, après avoir utilisé des métadonnées téléphoniques volées pour repérer lesquels parlaient au FBI. En décembre 2026, un tribunal néerlandais examinait un projet présumé d'assassinat visant l'un d'eux.[^sh-menaces] Conséquences pratiques : ne pas signer nominativement une cartographie diffusée hors de l'entreprise, ne pas enquêter depuis un compte ou un appareil personnel, et prévoir à qui signaler une menace.

## 4.3 Neutralité et rigueur

L'analyste CTI n'est pas un enquêteur judiciaire (il ne prouve pas la culpabilité), il n'est pas un journaliste (il ne publie pas), et il n'est pas un militant (il ne dénonce pas). Il produit du renseignement analytique destiné à informer une décision.

Sa valeur repose sur sa rigueur et sa prudence, pas sur le caractère spectaculaire de ses conclusions. Un rapport qui dit « nous avons identifié un écosystème de 12 acteurs avec un niveau de confiance modéré, et nous recommandons 3 investigations complémentaires pour renforcer l'attribution » est plus utile qu'un rapport qui dit « le groupe X, probablement sponsorisé par l'État Y, nous a ciblé dans le cadre de la stratégie Z » — si le second ne repose pas sur un faisceau d'indices suffisant.

La neutralité implique aussi de ne pas surinterpréter dans le sens qui plairait au commanditaire. Si la direction espère que l'attaque est « étatique » (parce que cela renforce le discours politique), l'analyste ne doit pas forcer les conclusions dans cette direction. Si les données pointent vers un affilié opportuniste, c'est cette conclusion qu'il faut présenter, avec les nuances nécessaires.

## 4.4 Conservation des sources et traçabilité du raisonnement

Chaque connexion dans la cartographie doit être traçable : quelle source, quelle date de consultation, quel outil utilisé, quel niveau de confiance attribué, et quel raisonnement a conduit à l'établissement du lien.

Un graphe non sourcé est un graphe inexploitable. Si un collègue reprend l'analyse six mois plus tard, ou si le rapport est transmis aux forces de l'ordre, ou si une décision stratégique est prise sur la base de la cartographie, il faut pouvoir remonter à l'origine de chaque assertion.

En pratique, cela signifie maintenir un journal de collecte (un document chronologique qui enregistre chaque recherche, chaque requête, chaque résultat, chaque décision analytique) et annoter chaque nœud et chaque lien du graphe avec ses métadonnées de source. Les outils comme Obsidian (notes liées) et Maltego (métadonnées sur les entités) permettent cette traçabilité. Le workflow opérationnel est détaillé au Ch.25.

## 4.5 Fil rouge — NEXUS : cadrage de l'investigation

> **🔍 NEXUS — Épisode 4**
>
> Samira cadre formellement l'investigation avant de plonger plus loin.
>
> **Cadre juridique :** L'investigation s'inscrit dans la réponse à incident de l'entreprise. Énergis est victime d'une tentative d'attaque par ransomware. L'analyste CTI est légitime à mener des recherches en source ouverte pour comprendre la menace, informer la direction, et préparer le dépôt de plainte.
>
> **Limites :** Samira peut consulter les forums (sans interagir), analyser la blockchain publique, interroger les bases de données CTI et OSINT. Elle ne peut pas créer de faux profils, interagir avec les acteurs, ni tenter d'accéder aux systèmes des attaquants. Pour les données nécessitant des réquisitions (identité derrière un compte Telegram, titulaire d'un compte crypto sur un exchange KYC, logs de connexion de l'hébergeur), il faudra articuler avec les forces de l'ordre après le dépôt de plainte.
>
> **DPO :** Samira informe le DPO d'Énergis que l'investigation CTI impliquera le traitement de données personnelles (pseudos, emails, éventuellement identités réelles si identifiées). Le traitement repose sur l'intérêt **légitime** de l'entreprise (article 6.1.f du RGPD ; l'intérêt *vital*, article 6.1.d, concerne la vie des personnes). Il suppose une mise en balance écrite avec les droits des personnes concernées, et une conservation limitée à la durée de l'investigation et de la procédure judiciaire.

[^recel-info]: Cour de cassation, chambre criminelle, 18 février 2026, n° 24-82.611, commenté par [Osten Avocats](https://www.osten-avocats.com/2026/10/22/recel-dinformation-peut-on-receler-une-information-detournee-au-prejudice-dune-entreprise/) : lecture prudente, le recel suppose un usage de l'information, pas sa seule réception.
[^pseudonyme]: Gendarmerie nationale, [l'enquête sous pseudonyme](https://www.gendarmerie.interieur.gouv.fr/gendinfo/dossiers/lutte-contre-la-criminalite-organisee/l-enquete-sous-pseudonyme-un-levier-essentiel-dans-la-traque-contre-les-criminels).
[^art-323-3-2]: International Bar Association, [l'article 323-3-2 du Code pénal et les plateformes](https://www.ibanet.org/French-criminal-code-enforceable-on-online-platforms), 26 mars 2026.
[^sh-menaces]: Krebs on Security, [inculpation de membres présumés de ShinyHunters](https://krebsonsecurity.com/2026/12/alleged-shinyhunters-members-indicted-as-murder-for-hire-details-emerge/), décembre 2026. La personne poursuivie conteste les faits.

---
