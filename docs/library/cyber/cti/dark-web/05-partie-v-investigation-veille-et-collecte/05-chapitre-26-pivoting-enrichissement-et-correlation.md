---
title: Chapitre 26 — Pivoting, enrichissement et corrélation OSINT
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie V — Investigation, veille et collecte
  - index.md
---

Le **pivoting** est l'art de passer d'un indicateur à un autre pour enrichir l'investigation. Sur le dark web, c'est la différence entre une observation isolée et un renseignement exploitable.

## 26.1 Les types de pivots

**Pseudonyme → autres forums**. Un pseudonyme observé sur un forum peut exister sur d'autres. Recherche directe, ou dans les archives d'un fournisseur.

**Pseudonyme → Telegram / Jabber / TOX**. Les posts mentionnent souvent des handles de contact. Suivre ces handles sur les plateformes correspondantes.

**PGP key → autres utilisations**. L'empreinte d'une clé est unique, mais une clé **publique** se recopie : la voir sur deux profils ne prouve rien. Un **message signé** sur chaque profil, si. Rechercher la clé (fingerprint) sur d'autres forums, dans des archives, sur des keyservers publics — peut révéler d'autres pseudos ou usages antérieurs.

Une clé contient aussi une date de création, parfois un nom ou un courriel oublié, et un logiciel d'origine.

**Adresse crypto → transactions, clustering**. Une adresse BTC observée permet de découvrir : historique on-chain, adresses liées (cluster), exchanges interagis, autres wallets probablement contrôlés par le même acteur (via heuristiques de change, co-dépense, etc.).

**Infrastructure (domaines, IPs) → autres services**. Un domaine enregistré pour un service criminel peut partager des infos avec d'autres (registrant email, serveurs de noms, mêmes IPs d'hébergement). Outils : DomainTools, SecurityTrails, ViewDNS, passivedns commerciaux.

**Email / fingerprint → OSINT classique**. Un email leaked sur un forum, un pseudonyme utilisé ailleurs (Discord, GitHub, Reddit, StackOverflow, jabber distinct) — permettent de construire un graphe d'identité.

**Style linguistique → attribution**. Tournures, fautes, patterns — peuvent corréler plusieurs pseudos.

**Timing → fuseau horaire**. Patterns d'activité horaire révèlent fuseau. Crosscheck avec autres pseudonymes actifs aux mêmes heures.

## 26.2 Méthodologie de pivoting

**Graph d'investigation**. Maintenir un graphe (Maltego, graphes maison) où chaque nœud est une entité (pseudo, email, wallet, IP, domaine) et chaque arête est une relation (« utilise », « contrôle », « a interagi avec », « mentionne »). Chaque nouveau pivot ajoute des nœuds et arêtes.

**Hypothèses explicites**. À chaque pivot, formuler une hypothèse (« Je pense que pseudo A et pseudo B sont la même personne parce que… »). Tester l'hypothèse avec nouveaux pivots. Renforcer ou rejeter.

**Niveaux de confiance**. Comme pour l'attribution APT (voir cours APT), utiliser vocabulaire calibré : de « quasi certain » à « très improbable », avec la confiance à part.

**Limites documentées**. Certaines corrélations sont faibles (mêmes initiales pseudo, timing vague) ; d'autres fortes (même PGP key, même wallet). Le rapport final doit distinguer les deux.

## 26.3 Les ressources OSINT utiles

**Bases de données de breach**. Have I Been Pwned — vérifier si une adresse a été exposée. D'autres services (DeHashed, LeakCheck, Snusbase) revendent le **contenu** des fuites, mots de passe compris : interroger la vie d'un tiers dans des données volées demande un avis juridique préalable (Ch.48).

**Archives forums**. Certains forums disparus ont des archives partielles disponibles — Internet Archive pour le web ouvert, archives des fournisseurs spécialisés, bases de forums saisis ou piratés (publiées par des tiers : fiabilité et légalité à vérifier).

**GitHub / GitLab**. Parfois, un acteur utilise le même pseudo professionnellement (développement, open source) et dans les forums cybercriminels. Historique public GitHub peut révéler nom réel, email, localisation, compétences.

**LinkedIn / Xing**. Pour les pivots partiels vers identité civile. Consulter un profil en étant connecté peut **laisser une visite visible**. Et un homonyme n'est pas un suspect.

**Keyservers PGP**. keyserver.ubuntu.com, keys.openpgp.org (qui n'affiche une adresse que si son titulaire l'a validée). Le réseau SKS a fermé en 2021. N'importe qui peut publier une clé au nom d'un autre.

**Blockchain explorers**. Blockstream.info, Mempool.space (Bitcoin), Etherscan (Ethereum), Tronscan (TRON), BlockChair (multi-chain). Traçage des transactions à partir d'adresses observées.

**WHOIS et passive DNS**. Pour le pivoting d'infrastructure. RDAP a remplacé WHOIS pour les extensions génériques ; l'identité du titulaire est presque toujours masquée.

**Reverse image search**. Google Images, TinEye, Yandex. Envoyer une image la transmet au service : à éviter pour une pièce confidentielle.

**Services spécialisés dark web**. IntelX (archives .onion et leaks), Flare, Recorded Future, DarkOwl, Bitsight — agrègent et indexent.

## 26.4 Les erreurs courantes

**Sur-corrélation**. Conclure qu'un pattern faible (initiales communes, style superficiel) prouve que deux pseudos sont la même personne. Le dark web compte des millions d'utilisateurs, beaucoup de coïncidences.

**Biais de confirmation**. Une fois qu'on a un chouchou (« c'est forcément X »), on trouve partout des « preuves ». Discipline : chercher activement ce qui **infirmerait** l'hypothèse.

**Timing trompeur**. Les horaires se simulent, et les heures affichées dépendent du réglage du forum. Il faut plusieurs semaines de messages, et regarder aussi jours fériés et changements d'heure : la Russie n'en a plus, l'Ukraine et l'UE si.

**Pseudos communs**. « admin », « king », « boss », « ghost » sont utilisés par des milliers d'acteurs indépendants. Pas un pivot fiable seul.

**Infrastructure partagée**. Plusieurs acteurs utilisent le même hébergeur, registrar, service de certificat. Pas un pivot fiable à lui seul.

**PGP reprise**. Rare, mais une clé PGP peut être volée ou rachetée. Changement soudain du style après une longue présence d'un pseudo avec la même clé = alerte sur une possible rachat.

## 26.5 Fil rouge — DARKSTREAM : pivoting sur aero_source

> **🌐 DARKSTREAM — Épisode 15 : élargissement**
>
> Lucas pivote sur aero_source au-delà d'IndustrialLeaks.
>
> **Pivot 1 — XSS Forum** : recherche du pseudo « aero_source » sur XSS (archives du fournisseur d'Athéna). **Pas de compte direct**, mais un compte « aerosrc » créé il y a 13 mois, style similaire, utilise le même serveur XMPP. Probable sock puppet ou compte antérieur. Activité modeste (4 posts).
>
> **Pivot 2 — Exploit.in** : recherche. Pseudo « aero_src » existe, compte créé il y a 7 mois, style compatible. 3 posts, un sur une vente de specs turbines (non-Vectris, différente cible). **Cohérent avec pattern** d'un même acteur opérant sur 3 forums russophones.
>
> **Pivot 3 — PGP** : même empreinte de clé sur les trois profils. Recopier une clé publique est facile ; mais aerosrc et aero_source ont chacun publié un **message signé** valide. Les deux comptes disposent donc de la même clé privée : même acteur, ou même équipe, **quasi certain**. Pour aero_src, sans message signé, le lien reste **probable**.
>
> **Pivot 4 — adresse TRON** : l'adresse de réception en USDT relie, selon l'outil, un groupe d'environ 40 adresses. Total : environ 180 000 USDT sur 14 mois. Des sorties vont vers **Grinex**, plateforme qui a pris la suite de Garantex, et des échanges touchent des adresses étiquetées « BlackSprut ». Deux lectures : client de ce marché, ou intermédiaire commun de blanchiment. L'étiquette vient du fournisseur et se vérifie.
>
> **Pivot 5 — Analyse linguistique** : les posts des 3 comptes (aero_source, aerosrc, aero_src) présentent les mêmes tics — « dear colleagues » comme ouverture, « best regards » comme signature, fautes consistantes (confusion article « the », prépositions). Russophone, niveau anglais intermédiaire. **Cohérent avec PGP**, sans le renforcer beaucoup : ces tournures sont très répandues.
>
> **Pivot 6 — Telegram** : le handle mentionné par aero_source (non utilisé ici pour OPSEC) pointe vers un compte Telegram. Observation light, pas de contact. Ancienneté compte : 2 ans. Membre de plusieurs canaux cybercriminels russophones.
>
> **Synthèse** : aero_source est probablement un russophone, seul ou en petite équipe, actif depuis deux ans environ, au profil de courtier intermédiaire. Motivation financière probable, confiance modérée.
>
> Ce profiling oriente l'attribution et le conseil : rien n'indique une opération étatique, mais rien ne l'exclut. Conséquence pour Vectris : un lot en vente au plus offrant **peut** finir chez un concurrent ou un service étranger. Le conseil est donc de traiter ces plans comme **déjà perdus** et d'adapter la protection des programmes concernés.

---
