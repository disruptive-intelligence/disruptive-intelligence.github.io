---
title: Chapitre 20 — Arnaques, exit scams et manipulation de la confiance
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie IV — Économie clandestine
  - index.md
---

Malgré les mécanismes de confiance, l'arnaque est structurelle dans l'écosystème. Ce chapitre cartographie les grandes catégories, leurs mécanismes, et leurs signaux.

## 20.1 Taxonomie des arnaques

**Petits scams de vendeur** :

- **Non-livraison** : acheteur paie, produit jamais envoyé. Typique pour vendeurs jetables.
- **Produit de moindre qualité** : drogues diluées, données périmées, accès non fonctionnel, malware à la place du logiciel promis.
- **Volume réduit** : vendeur promet 500 Go, livre 50 Go. Espère que l'acheteur n'audite pas.
- **Données recyclées** : vente comme « fresh breach » de données publiquement disponibles depuis des mois.

**Scams structurés** :

- **Double selling** : la même donnée vendue en exclusivité à plusieurs acheteurs. Viole les termes annoncés, destruction de la valeur.
- **Fake breach** : annonce d'un breach qui n'a pas eu lieu, avec données fabriquées pour passer quelques vérifications superficielles.
- **Impersonation** : pseudonyme qui mime un vendeur établi (slight variation orthographique). Exploite la crédibilité de la cible impersonnée.

**Exit scams** (Ch.11.4).

**Meta-scams** :

- **Fake escrow** : un « tiers de confiance » se propose pour un escrow, disparaît avec les fonds. Les forums sérieux ont leurs escrows officiels ; tout escrow tiers « découvert récemment » est suspect.
- **Fake arbitres** : usurpation d'identité d'admin. Un « admin » qui contacte en privé pour résoudre un litige est probablement faux — les vrais arbitres interviennent dans les threads officiels.

**Scams contre les analystes / forces de l'ordre** :

- **Honeypots criminels** : vendeurs qui distribuent intentionnellement des données piégées (fichiers contenant des beacons web, scripts malveillants) à des profils soupçonnés d'être des analystes. Une image distante ou un document à lien externe suffit à révéler une IP si le fichier est ouvert hors de Tor.
- **Faux dissidents** : pseudonymes qui prétendent vouloir quitter le crime, vendent des « informations » aux investigateurs, souvent fausses ou trompeuses.

## 20.2 Signaux de scam typiques

**Côté vendeur** :

- **Compte neuf** (< 3 mois) sans vouching.
- **Prix nettement inférieur** à la moyenne du marché pour le même type de produit.
- **Refus d'échantillon** systématique.
- **Pression temporelle** : « offre limitée 24h », pour empêcher la due diligence.
- **Communications incohérentes** : russe correct puis anglais bizarre puis retour russe — plusieurs opérateurs derrière un pseudo, parfois des scammers coopérant.
- **PGP non signé ou nouveau** : sérieux vendeur signe ses posts, avec clé stable.
- **Refus de multi-sig escrow** : préférence pour paiement direct ou FE. Légitime parfois, suspect souvent.

**Côté opérateur (forum/marché)** :

- **Dégradation des délais** : support qui ne répond plus, disputes qui traînent.
- **Retraits ralentis** : nouveaux délais imposés, vérifications additionnelles.
- **Buffer d'escrow visible anormalement élevé** : si le forum affiche (volontairement ou en leak) ses stocks en escrow qui grimpent alors que retraits diminuent, exit scam probable.
- **Communications des admins qui changent de ton** : plus promotionnelles, plus silencieuses, ou disparues.
- **Domaines .onion qui changent sans annonce cohérente**.
- **Partenariats communautaires qui se rompent** : anciens admins qui partent, voisins forums qui dé-vouchent publiquement.

## 20.3 Ce que font les acheteurs, ce que doit faire l'investigateur

**Les acheteurs expérimentés** ont des habitudes utiles à connaître pour lire un forum. Ils ne traitent qu'avec des vendeurs anciens et bien notés, vérifient les clés PGP, passent par l'escrow de la plateforme et refusent le paiement anticipé (FE). Ils laissent aussi peu de fonds sur le marché, et retirent tout aux premiers signes de fuite, ce qui peut **précipiter** cette fuite.

**Lecture** : une annonce qui impose l'inverse (paiement direct, hâte, clé absente) vise des débutants.

**L'investigateur**, lui, ne présume rien : une annonce est une affirmation à vérifier, ni vraie ni fausse par défaut. Il fait vérifier les échantillons publics par l'organisation concernée avant d'allouer des ressources à une piste, et compare les pseudonymes d'un forum à l'autre pour détecter les usurpations.

Il **ne paie jamais pour « débloquer » une information** : c'est souvent une arnaque, et toujours un risque pénal (Ch.22). Quand c'est possible, il valide auprès des autorités ou de la victime. Une compromission revendiquée mais non confirmée par la victime reste une revendication. L'inverse existe aussi : une victime peut nier à tort, ou ne pas savoir encore.

## 20.4 Les grands exit scams

Historique sélectif.

**Evolution Market (mars 2015)**. Ex-second plus grand marché de l'époque. Admins « Verto » et « Kimble » disparaissent avec environ 12 M USD de BTC en escrow. Communauté anéantie, migration massive vers Agora, Abraxas et surtout AlphaBay.

**Nucleus (avril 2016)**. Exit scam plus modeste, ~5 M USD.

**Empire Market (août 2020)**. ~30 M USD, un des plus gros de l'histoire. Admins s'évaporent sans annonce. Les spéculations ont évoqué soit exit volontaire, soit compromission par un tiers, soit panic mid-course face à une menace judiciaire.

**Monopoly Market (fin 2021)**. Présenté d'abord comme un exit scam, il avait en fait été **saisi discrètement par la police allemande** en décembre 2021. Ses données ont nourri l'opération SpecTor (mai 2023, 288 arrestations). **Leçon** : « site fermé sans un mot » n'est pas synonyme de fuite avec la caisse.

**Incognito Market (mars 2024)**. Exit scam doublé d'un chantage : payer, ou voir ses achats publiés. Son propriétaire a pris trente ans de prison en février 2026[^incognito-3].

**Abacus (juillet 2025)**. Disparition très probablement volontaire, quelques semaines après la saisie d'Archetyp et l'afflux de ses clients.

## 20.5 La gestion d'un exit scam côté analyste

Quand un exit scam se produit sur un forum suivi, l'analyste peut :

**Capturer immédiatement** les dernières observations avant que le forum disparaisse (posts actifs, pseudonymes actifs, annonces récentes). Une capture automatique régulière vaut mieux : le jour dit, il est souvent trop tard.

**Monitorer la migration**. Les membres scammed se regrouperont sur d'autres forums, souvent avec posts « je viens de perdre 20k sur Empire, quelqu'un a des nouvelles ». Ces posts sont **riches en renseignement** — ils exposent des pseudonymes, des patterns de transaction, des sommes.

**Suivre les wallets**. Si l'admin exit scam, les fonds transitent. Les adresses reçoivent de gros montants en peu de temps, puis se dispersent. Tracking on-chain (Chainalysis, TRM) peut révéler des patterns (où vont les fonds, quelle méthode de blanchiment) et potentiellement identifier l'opérateur.

**Documenter**. Même si l'investigation ne peut pas pénaliser l'exit scammer, la documentation nourrit la connaissance de l'écosystème — profils d'admins, patterns d'opération, durées de vie typiques.

[^incognito-3]: Département de la Justice, [trente ans de prison pour le propriétaire d'Incognito Market](https://www.justice.gov/usao-sdny/pr/incognito-market-owner-sentenced-30-years-operating-one-worlds-largest-online), février 2026.

---
