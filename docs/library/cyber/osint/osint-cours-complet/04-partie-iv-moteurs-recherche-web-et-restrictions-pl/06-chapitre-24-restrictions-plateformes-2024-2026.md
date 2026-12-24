---
title: Chapitre 24 — Restrictions plateformes 2024-2026
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE IV — Moteurs, recherche web et restrictions plateformes
  - index.md
---

## 24.1 La grande fermeture

Entre 2022 et 2026, les grandes plateformes ont progressivement **fermé** l'accès libre à leurs données pour les chercheurs, journalistes et investigateurs OSINT. C'est l'une des transformations les plus importantes du métier.

Causes principales : (1) modèles économiques fondés sur l'accès payant aux données, (2) protection légale (RGPD, DSA), (3) compétition avec les LLMs (les plateformes craignent l'aspiration de leurs données pour entraînement IA), (4) durcissement vis-à-vis des outils tiers perçus comme parasites.

Conséquence : l'OSINT 2026 doit s'adapter à un paysage de plateformes hostiles ou semi-hostiles.

## 24.2 X (Twitter) : la rupture la plus brutale

**X** (anciennement Twitter, racheté par Elon Musk en octobre 2022) est le cas d'école.

**Restrictions imposées 2023-2026.**

- API gratuite supprimée (mars 2023).
- Formules à prix fixe remplacées par un **paiement à la requête** depuis février 2026, avec un plafond mensuel de lecture. Le volume au-delà passe par un contrat entreprise.[^xapi]
- Limitation drastique des résultats par requête.
- Suppression de la consultation déconnectée pour de nombreux contenus.
- Nitter puis XCancel, les lecteurs sans compte, **fermés** à l'automne 2026 après les mises en demeure envoyées par X le 24 août.
- TweetDeck, devenu X Pro, réservé aux abonnés.

**Ce que X apporte de nouveau : « À propos de ce compte ».** Depuis le 21 novembre 2025, un clic sur la date d'inscription affiche le pays où le compte est basé, la date de création, le nombre de changements de pseudonyme et la boutique d'application d'origine.[^xabout]

- **Utile pour** : repérer un compte « local » administré d'un autre continent, ou un vieux compte rebaptisé.
- **Limites** : l'utilisateur peut n'afficher qu'une région ; un VPN ou l'itinérance fausse le pays ; X ne publie pas sa méthode.
- **Cotation** : un indice (C3), jamais une preuve de rattachement à un État.
- **Réflexe** : capturez ce panneau dès la première visite, il change si le compte bouge.

**Impact OSINT.**

- Twint, snscrape (anciennement utilisés) : largement inopérants.
- TweetBeaver, Tweetdeck : dégradés.
- Recherche historique très limitée sans API payante.
- Beaucoup d'investigateurs ont basculé vers une combinaison : compte d'investigation actif + archivage anticipé + outils payants ciblés.

**Stratégies 2026.**

- Compte d'investigation maturé pour consultation directe.
- Archivage anticipé systématique (Wayback et capture locale).
- API payante pour besoins ponctuels (basic à $100/mois supportable).
- Outils tiers payants : Brandwatch, Talkwalker, Meltwater pour cas pro.
- Recherche via Bing/Google avec `site:twitter.com` (couverture partielle mais utile).

## 24.3 Meta (Facebook, Instagram, Threads)

**Meta** a verrouillé son écosystème.

**Restrictions.**

- Graph API restreinte aux applications agréées.
- CrowdTangle (outil journalistique vital) fermé en août 2024 (remplacé par la Meta Content Library, réservée à la recherche et à des organismes non lucratifs).
- Recherche par mot-clé sur Facebook quasi-impossible sans compte connecté.
- Stories Instagram : disparition après 24h sans archivage.
- Threads : API ouverte depuis juin 2024, avec recherche par mot-clé sous conditions.

**Impact OSINT.**

- Meta Content Library (depuis 2024) remplace partiellement CrowdTangle mais avec accès restreint (chercheurs agréés DSA art. 40).
- Outils tiers (Sowsearch, etc.) : largement obsolètes.
- Investigation passive uniquement, via compte d'investigation.

**Stratégies 2026.**

- Comptes Facebook/Instagram d'investigation maturés.
- Demande d'accès Meta Content Library si statut chercheur DSA.
- Archivage immédiat de tout contenu d'intérêt (stories surtout).
- Bing image search sur Instagram (couverture partielle).

## 24.4 LinkedIn : forteresse

**LinkedIn** (Microsoft) est probablement la plateforme la plus restrictive.

**Restrictions.**

- Pas d'API publique pour observation tiers (uniquement applications Sales Navigator agréées).
- Sales Navigator coûteux ($79-150/mois).
- Limite stricte aux profils consultables par compte.
- Détection agressive des comptes d'investigation (suspension fréquente).
- CGU explicitement contre le scraping.

**Jurisprudence américaine.** Dans **hiQ Labs v. LinkedIn**, la cour d'appel du 9e circuit a jugé en avril 2022 que l'aspiration de données **publiques** ne viole probablement pas la loi sur le piratage (CFAA). La Cour suprême n'a pas tranché le fond, et hiQ a ensuite perdu sur le terrain **contractuel**. En Europe, la question se pose autrement : c'est le RGPD qui limite, comme l'a montré la sanction de KASPR (Ch.6).

**Stratégies 2026.**

- Comptes d'investigation matures (3-6 mois min).
- Sales Navigator pour les cabinets avec budget.
- Phantombuster (outil tiers payant) pour automatisation modérée — risque suspension.
- Combinaison consultation passive + Google `site:linkedin.com/in/` pour recherche externe.
- **Ne collectez jamais** des coordonnées visibles seulement par les relations d'une personne : c'est ce que la CNIL a sanctionné.

## 24.5 Reddit : la fermeture API 2023

**Reddit** a rendu son API payante en 2023, ce qui a fait disparaître les applications tierces comme Apollo. **La fermeture s'achève maintenant.**

**Restrictions.**

- Flux RSS coupés le 13 novembre 2026.
- API publique : plus de nouvelle demande depuis le 31 octobre 2026, applications non enregistrées coupées le 12 janvier 2027, fermeture en mars 2027.[^cimetiere-2]
- Pages de profil de plus en plus réservées aux utilisateurs connectés, y compris sur l'ancienne interface.
- Pushshift : réservé aux modérateurs vérifiés. Camas : arrêté.

**Stratégies 2026.**

- Consultation manuelle avec un compte d'enquête, capture immédiate.
- Archives tierces : **Arctic Shift**, qui continue d'indexer ; PullPush, dont les données s'arrêtent en mai 2025.
- Recherche Google `site:reddit.com` : Reddit bloque la plupart des autres moteurs.
- Archivage manuel de threads critiques.

## 24.6 Google : dégradation progressive

**Google** lui-même a dégradé son service de recherche.

**Restrictions.**

- Opérateurs avancés (cf. Ch.20) : silencieusement ignorés ou dégradés.
- Cache : largement retiré.
- Image search Reverse : moins puissant que Yandex.
- Personnalisation forte (deux utilisateurs voient des résultats différents).
- CAPTCHA fréquent pour requêtes complexes.

**Stratégies.**

- Multi-moteurs systématique (Bing, Yandex, Brave, Mojeek).
- Tools alternatifs (SearXNG instances).
- API de recherche personnalisée de Google : fermée aux nouveaux clients, et arrêt du mode « tout le web » le **1er janvier 2027**. Prévoyez une API à index indépendant (Brave, Mojeek).

## 24.7 TikTok : opacité

**TikTok** propose peu d'accès officiel.

**Restrictions.**

- TikTok Research API (depuis 2023) : restreinte aux chercheurs académiques agréés EU/US.
- Pas de scraping autorisé.
- Détection forte des comptes anormaux.

**Stratégies 2026.**

- Comptes d'investigation.
- Outils tiers payants (Brandwatch, Talkwalker — équivalents).
- Recherche directe via tags et profils.

## 24.8 Telegram : encore relativement ouvert

**Telegram** reste relativement accessible mais la dynamique change.

**Évolution depuis 2024.** Après la mise en examen de Pavel Durov en France (août 2024), Telegram a annoncé en septembre 2024 transmettre l'**adresse IP et le numéro de téléphone** d'utilisateurs sur demande légale valide.[^tgip] La modération des canaux publics s'est durcie, et beaucoup d'acteurs ont migré : attendez-vous à des canaux qui disparaissent du jour au lendemain.

**Restrictions.**

- API utilisable mais limites rate.
- Channels privés non accessibles sans invitation.
- Bots Telegram pour interaction (avec limites).

**Stratégies 2026.**

- API Telethon / Pyrogram pour automatisation conforme.
- Compte d'investigation pour observation.
- Outils dédiés (TGStat, Telemetr.io, Lyzem).

## 24.9 GitHub, GitLab : encore ouverts

**GitHub** et **GitLab** restent globalement accessibles pour recherche publique.

**Restrictions.**

- Rate limits sur API.
- Detection scraping agressif.
- Compte requis pour la plupart des features avancées.

**Bonne pratique.** Token API personnel pour rate limits raisonnables.

## 24.10 Synthèse — niveau de difficulté par plateforme

| Plateforme | Difficulté 2026 | Solution principale |
|---|---|---|
| X (Twitter) | Très haute | API payante + archivage + compte invest |
| Facebook / Instagram | Très haute | Meta Content Library (si chercheur) + compte invest |
| LinkedIn | Très haute | Sales Navigator + compte invest |
| Reddit | Haute | API payante + Google site: |
| Google search | Moyenne | Multi-moteurs |
| TikTok | Très haute | Compte invest + outils payants |
| Telegram | Moyenne | API Telethon + compte invest |
| GitHub / GitLab | Faible | Token API |
| YouTube | Moyenne | yt-dlp + API officielle |
| Bluesky | Faible | API ouverte et flux temps réel (Jetstream) |
| Mastodon | Faible | Federated, ouvert |

## 24.11 Tendance à anticiper : l'IA accélère la fermeture

Les LLMs scrapent massivement le web pour entraînement. Les plateformes réagissent en se fermant (Reddit cite explicitement la pression IA dans sa décision API 2023). La tendance est à la **fermeture continue**.

Pour l'analyste OSINT, c'est une réalité structurante : les outils gratuits d'aujourd'hui peuvent disparaître demain. La discipline d'archivage anticipé devient vitale.

[^xapi]: X, [X API pricing](https://docs.x.com/x-api/getting-started/pricing) ; Open Terms Archive, [X replaces its $200 entry-level API plan](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/).
[^xabout]: NPR, [X's new location feature sparks controversy, but is the data reliable?](https://www.npr.org/2025/11/25/nx-s1-5619239/a-new-x-feature-exposed-some-influencers-as-not-being-based-where-they-claim) ; Human Rights Watch, [X's Location Disclosure Undermines User Safety](https://www.hrw.org/news/2025/12/03/xs-location-disclosure-undermines-user-safety), 2025.
[^cimetiere-2]: Max Intel, [OSINT Tool Graveyard 2026](https://maxintel.org/osint-tool-graveyard-2026.html), inventaire vérifié en octobre et novembre 2026.
[^tgip]: The Record, [Telegram will now share IP addresses, phone numbers in response to legal requests](https://therecord.media/telegram-shares-ip-addresses-enforcement), septembre 2024.

-----
