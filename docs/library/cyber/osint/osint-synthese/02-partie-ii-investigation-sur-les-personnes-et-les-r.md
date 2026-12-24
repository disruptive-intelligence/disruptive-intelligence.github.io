---
title: Partie II — Investigation sur les personnes et les réseaux sociaux
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

---


## Chapitre 5 — Moteurs de recherche et Google Dorking

**Les moteurs.**

- **Google** : le plus large. Ajoutez `&udm=14` à l'adresse pour des résultats sans réponse de l'IA.
- **Bing** : résultats différents, à tester aussi. **DuckDuckGo** s'appuie surtout sur lui.
- **Yandex** : contenus russophones, images. Vos recherches partent en Russie.
- **Brave**, **Mojeek** : index indépendants. **Baidu** : contenus chinois.

**Les opérateurs.** `site:`, `filetype:`, `intitle:`, `inurl:`, `before:` et `after:`, `"expression exacte"`, `-exclusion`, `AROUND(n)` (irrégulier).

**Par objectif.** Documents financiers, organigrammes, adresses e-mail exposées, répertoires ouverts, mentions officielles, recherche par date.

**L'archivage web.**

- **Wayback Machine** : retrouver une page supprimée, comparer des versions. Des centaines de médias bloquent désormais ses robots.[^waybackblock]
- **archive.today** : à éviter. Début 2026, le site a servi à lancer une attaque depuis le navigateur de ses visiteurs, et des captures ont été modifiées. Wikipédia l'a banni.[^archivetoday]
- L'opérateur `cache:` de Google a disparu en 2024, le paramètre `num=100` en septembre 2025.

**Limites et faux positifs :** les dorks ne renvoient que ce que Google a indexé — le contenu non indexé (deep web) est invisible. Les résultats sont influencés par la personnalisation, la localisation et le filtre SafeSearch. Un résultat Google n'est pas une preuve — c'est une piste à vérifier.

> **🎯 MIRAGE — Épisode 2 :** `"Marc Delaunay" site:linkedin.com` : profil identifié, confirmé par un communiqué de TechnoVert de juin 2019. Delaunay n'apparaît **pas** au registre de TechnoVert, et c'est normal : un DAF salarié n'est pas mandataire social.

[^waybackblock]: Nieman Lab, [More than 340 local news outlets are limiting the Internet Archive's access](https://www.niemanlab.org/2026/05/more-than-340-local-news-outlets-are-limiting-the-internet-archives-access-to-their-journalism/), mai 2026 ; Internet Archive, [FAQ : Publishers blocking the Wayback Machine](https://help.archive.org/help/faq-publishers-blocking-the-wayback-machine/).
[^archivetoday]: Wikimedia, [Archive.today incident](https://meta.wikimedia.org/wiki/Archive.today_incident), 2026.

---


## Chapitre 6 — Investigation sur les personnes

### 6.1 La logique du pivot

L'investigation repose sur le pivot : passer d'un sélecteur à un autre. Nom → email → comptes en ligne → username → autres plateformes → photo → reconnaissance faciale → autres identités. À chaque pivot : documenter (sélecteur, source, date, confiance), mettre à jour le graphe, et vérifier la cohérence (même personne ou homonyme ?).

### 6.2 Recherche par nom et registres publics

**Combiner** le nom avec une ville, un employeur, un âge ou un métier pour écarter les homonymes.

- **Annuaires** : Pages Blanches en France. Aux États-Unis, TruePeopleSearch ou FastPeopleSearch (souvent inaccessibles depuis l'Europe, données peu fiables).
- **Registres français** : Annuaire des entreprises, INPI (RNE), BODACC, associations au Journal officiel, Judilibre (noms masqués).
- **Immobilier** : le cadastre donne la parcelle, **pas** le propriétaire. La DGFiP publie en revanche les parcelles des **personnes morales**, SCI comprises.[^cadastre]

**Faux positifs fréquents :** les homonymes sont le piège n°1 — deux personnes portent le même nom et l'investigateur attribue à sa cible des informations d'un tiers. Parade : toujours croiser avec 2+ sélecteurs indépendants (même ville ET même âge ET même employeur). Si la confirmation est impossible, l'attribution est « incertaine » et signalée comme telle dans le rapport.

### 6.3 Recherche d'emails

**Découvrir.** Hunter.io donne le format des adresses d'un domaine. Phonebook.cz est devenu payant (Intelligence X).

**Pivoter.** **Holehe** et **Epieos** testent sur quels services une adresse est connue, en principe sans prévenir la personne.

**Lire le résultat.** « Cette adresse est connue du service » ne prouve ni qui l'a inscrite, ni que le compte est actif, ni que son identité a été vérifiée (KYC).

**Limites :** ces outils open source se font régulièrement bloquer par les plateformes (rate limiting, changements d'API). Leur maintenance dépend de contributeurs bénévoles. Un résultat négatif (« email non trouvé ») ne signifie PAS que le compte n'existe pas — cela peut signifier que la détection a échoué. Compléter par des vérifications manuelles et des solutions commerciales maintenues.

### 6.4 Recherche de numéros de téléphone

- **Truecaller**, **Sync.me** : noms donnés par d'autres utilisateurs, donc à recouper. En installant l'application, vous risquez de livrer votre propre carnet.
- **Messageries** : un numéro ajouté aux contacts du téléphone d'enquête peut montrer un nom ou une photo sur WhatsApp ou Telegram. La personne peut l'avoir masqué.
- **Fuite Facebook de 2021** (533 millions de numéros) : la détenir est un recel. HIBP indique seulement si un numéro y figure.

### 6.5 Recherche par username

- **Sherlock** (environ 400 sites) et **Maigret** (davantage, avec extraction de profil).
- **WhatsMyName** : projet archivé en novembre 2026, données figées.[^cimetiere-2]
- **Corrélation** : même avatar, même bio, même style, mêmes horaires.

**Piège.** Un pseudonyme courant ou abandonné peut appartenir à plusieurs personnes. Vérifiez la cohérence des dates et du contenu.

### 6.6 Reconnaissance faciale

PimEyes, FaceCheck.ID, Search4Faces (VK), Yandex Images. **La reconnaissance faciale suggère, elle ne prouve jamais** : angle, lunettes et sosies trompent dans les deux sens.

**Risque juridique.** Un gabarit de visage est une donnée biométrique (RGPD, art. 9). PimEyes a constitué sa base sans consentement et des autorités européennes jugent sa pratique illégale.[^pimeyes] Pour un privé en France : à écarter, sauf sur son propre visage.

> **🎯 MIRAGE — Épisode 3 :** le GitHub `mdelaunay` signe ses commits `marc.delaunay76@gmail.com`. La même adresse figure dans l'ancien WHOIS de `delaunay-patrimoine.com` (2017). Deux sources indépendantes : adresse personnelle très probable. Le pseudonyme `mdelaunay76` mène à X (verrouillé) et Instagram (privé). Pas de reconnaissance faciale : inutile et risquée.

[^cadastre]: Direction générale des finances publiques, [Comment puis-je accéder à la documentation cadastrale ?](https://www.impots.gouv.fr/particulier/questions/comment-puis-je-acceder-la-documentation-cadastrale) ; CEDEF, [Plans et parcelles du cadastre : qui peut les consulter ?](https://www.economie.gouv.fr/cedef/fiches-pratiques/plans-parcelles-du-cadastre-qui-peut-les-consulter).
[^cimetiere-2]: Max Intel, [OSINT Tool Graveyard 2026](https://maxintel.org/osint-tool-graveyard-2026.html), inventaire vérifié en octobre et novembre 2026.
[^pimeyes]: noyb, [recours contre l'autorité de Hambourg au sujet de PimEyes](https://noyb.eu/node/1627), 30 avril 2026 ; netzpolitik.org, [Gesichtersuchmaschine PimEyes](https://netzpolitik.org/2026/gesichtersuchmaschine-pimeyes-ein-verbot-das-niemand-durchsetzt/), 2026.

---


## Chapitre 7 — SOCMINT : investigation sur les réseaux sociaux

**Cinq étapes** : identifier, extraire, lire le contenu, lire le réseau, préserver. Règle n° 1 : **capturer avant disparition**.

- **Facebook** : `site:facebook.com`, pages, groupes publics, événements. Graph Search a disparu, le reste est très fermé.
- **Instagram** : très limité sans compte. Stories à capturer aussitôt, lieux, personnes identifiées.
- **LinkedIn** : les visites peuvent être notifiées. Passez par `site:linkedin.com` ou un profil en mode privé. Les recommandations montrent de vraies relations.
- **X** : `from:`, `since:`, `until:`, `filter:`, `min_faves:`. Compte obligatoire. Nitter et XCancel ont fermé, l'API se paie à l'usage.[^xapi] « À propos de ce compte » donne un pays, peu fiable derrière un VPN.[^xabout]
- **TikTok** : pseudonyme, hashtags, lieux visibles.
- **Reddit** : flux RSS coupés en novembre 2026, fin de l'API publique annoncée. Arctic Shift conserve l'historique.[^cimetiere-3]

**Faux positifs fréquents :** les comptes inactifs ou abandonnés (un profil Facebook datant de 2012 avec 0 activité récente peut être un ancien compte abandonné, pas le profil actif de la cible). Les comptes parodiques ou fan accounts (même nom, même photo, mais pas la même personne). Les informations auto-déclarées (un profil LinkedIn qui déclare un poste n'est pas une preuve que la personne occupe réellement ce poste — vérifier par d'autres sources). **Limite fondamentale :** les réseaux sociaux montrent ce que les gens veulent montrer — l'absence d'information sur un réseau social ne signifie pas l'absence de l'activité.

[^xapi]: X, [X API pricing](https://docs.x.com/x-api/getting-started/pricing) ; Open Terms Archive, [X replaces its $200 entry-level API plan](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/).
[^xabout]: NPR, [X's new location feature sparks controversy, but is the data reliable?](https://www.npr.org/2025/11/25/nx-s1-5619239/a-new-x-feature-exposed-some-influencers-as-not-being-based-where-they-claim) ; Human Rights Watch, [X's Location Disclosure Undermines User Safety](https://www.hrw.org/news/2025/12/03/xs-location-disclosure-undermines-user-safety), 2025.
[^cimetiere-3]: Max Intel, [OSINT Tool Graveyard 2026](https://maxintel.org/osint-tool-graveyard-2026.html), inventaire vérifié en octobre et novembre 2026.

---


## Chapitre 8 — Telegram : investigation en profondeur

*Telegram concentre une grande part des enquêtes : criminalité, extrémisme, fuites de données, propagande.*

- **Canaux** (un vers tous) et **groupes** (jusqu'à 200 000 membres).
- **Recherche** : recherche intégrée de messages publics, limitée sans abonnement ; `site:t.me` ; TGStat, Telemetrio, TelegramDB. TGStat est russe et voit vos recherches.
- **Identifiant numérique** : à relever en premier, il survit au changement de pseudonyme.
- **Administrateurs** : souvent masqués. Un même contact publicitaire sur plusieurs canaux est un bon indice.
- **Membres** : visibles dans certains groupes publics. Les relever en masse est un traitement de données personnelles.
- **Transferts** : un message transféré nomme son canal d'origine, ce qui dessine le réseau.
- **Bots de recherche** (SangMata et autres) : ils voient qui vous cherchez, et certains vivent de données volées. À éviter.

**Limites.** Les groupes privés demandent une invitation : ne vous y infiltrez pas sous une fausse identité. Observer un canal public est permis. Acheter, commander ou relayer ne l'est pas.

**Demandes judiciaires.** Depuis 2024, Telegram dit pouvoir transmettre adresse IP et numéro sur demande valable d'une autorité.[^tgip]

> **🎯 MIRAGE — Épisode 4 :** neuf canaux créés après octobre 2025 reprennent les accusations contre Berthier. Un canal, `@socialmedia_boost_fr`, vend des campagnes de « 8 à 20 comptes » : le format ressemble, rien ne le relie au dossier (C3). Une annonce de données volées est notée, avec sa date, et **jamais ouverte**.

[^tgip]: The Record, [Telegram will now share IP addresses, phone numbers in response to legal requests](https://therecord.media/telegram-shares-ip-addresses-enforcement), septembre 2024.

---
