---
title: Chapitre 33 — Telegram
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE V — Personnes, identités et SOCMINT
  - index.md
---

## 33.1 L'écosystème Telegram

**Telegram** (créé 2013 par les frères Durov) est devenu en 2024-2026 l'une des plateformes centrales pour OSINT, criminalité organisée, désinformation, et activités politiques.

**Caractéristiques.**

- Messagerie **non chiffrée de bout en bout** par défaut : seuls les « échanges secrets », entre deux personnes, le sont. Groupes et canaux sont lisibles par Telegram.
- Channels (broadcast unidirectionnel, jusqu'à millions d'abonnés).
- Groupes (conversations multi-utilisateurs, jusqu'à 200 000 membres).
- Bots (interfaces programmables).
- Stickers, médias.
- Numéro masquable, nom d'utilisateur affiché.

**Volume.** Plus d'un milliard d'utilisateurs mensuels depuis 2025. Géographie : forte présence Russie/CEI, Iran, Inde, Indonésie, Europe de l'Est. Croissance rapide en Occident.

## 33.2 Évolution post-arrestation Durov 2024

L'arrestation de **Pavel Durov en France (août 2024)** par les autorités françaises (mise en examen, notamment pour complicité d'infractions commises par des utilisateurs et refus de communiquer des informations aux autorités) a déclenché des évolutions :

- Conditions d'utilisation modifiées en septembre 2024 : coopération étendue au-delà du terrorisme.
- Adresse IP et numéro transmis sur demande légale valide.[^tgip-2]
- Modération renforcée (CSAM, terrorisme).
- Mais cœur business (channels, bots, anonymat raisonnable) maintenu.

**Implication.** Telegram en 2026 reste accessible mais avec coopération LEA accrue. Pour OSINT privé, les méthodes restent identiques.

## 33.3 Canaux publics : exploitation

Les **canaux publics** sont consultables sans connexion sur web (`t.me/nom_du_canal`).

**Sources OSINT.**

- **Telegago** : moteur personnalisé fondé sur la recherche programmable de Google. Il dépend d'un service que Google arrête le 1er janvier 2027 : prévoyez la suite.
- **TGStat** (tgstat.com) : statistiques canaux publics.
- **Telemetr.io** : analyse de croissance.
- **Lyzem** : recherche dans messages historiques.
- **Combot** : statistiques de groupes.
- **Recherche globale intégrée à Telegram** : cherche dans les messages des canaux publics, avec un quota.

**Méthode.**

- Recherche par mot-clé sur au moins deux moteurs, puis dans Telegram même.
- Identification canaux suspects.
- Préservation : export JSON par Telegram Desktop, qui conserve l'identifiant du canal, celui du message et la date. Le nom d'un canal change ; son **identifiant numérique**, non.

## 33.4 Groupes et observation passive

Les **groupes** nécessitent invitation ou lien public.

**Méthode.**

- Compte d'investigation Telegram (numéro dédié).
- Joindre les groupes via lien public.
- Observation passive (pas d'interaction).
- Export régulier des messages (Telegram Desktop → Export chat history → JSON).

**OPSEC.**

- Numéro d'investigation séparé physiquement.
- Numéro visible par « personne », et recherche par numéro limitée aux contacts. Désactiver la synchronisation des contacts.
- Pas de photo profil identifiable.

## 33.5 Bots Telegram

Les **bots** sont des comptes programmables. Pour OSINT :

**Bots utiles.**

- **À ne pas utiliser comme preuve** : les robots qui mettent en page une citation (@quotly_bot). L'image produite se fabrique en quelques secondes. Seuls l'export et la capture du message en place, avec son lien `t.me`, ont une valeur.
- **@combot** : stats de groupe.
- Bots d'archive : différents selon usage.
- **OPSEC** : un robot reçoit votre identifiant et votre requête, et son exploitant est inconnu. Les robots de « recherche de personnes » vendent souvent des données volées : les interroger expose au recel.

**Précaution.** Bots tiers voient ce que vous voyez. OPSEC : compte invest pour interactions bots.

## 33.6 Pivots Telegram → autres plateformes

**Username Telegram** est souvent unique → pivot Sherlock vers autres plateformes.

**Numéro** : si visible (souvent caché), pivot Truecaller, WhatsApp.

**Photo profil** : recherche inversée.

**Liens partagés** : révèlent infrastructure (domaines, autres canaux, sites externes).

**Cross-promotions** : un canal mentionne un autre = lien d'écosystème.

## 33.7 Cas d'usage criminels (compréhension, pas exploitation)

Telegram est utilisé pour :

- Marketplaces criminelles (vente fraudes, drogues, données).
- Recrutement (mules, hackers, terroristes).
- Diffusion de leaks et stealer logs.
- Coordination d'opérations cyber.
- Désinformation et trolling.

**Approche OSINT.**

- **Consultation** des canaux ouverts = légale.
- **Joindre** un groupe = à évaluer selon contenu (CSAM, terrorisme = refus immédiat).
- **Interaction / achat** = sortie du périmètre OSINT pur, réservé LEA.
- **Signalement** à Pharos / autorités si contenu illégal.

## 33.8 Stealer logs sur Telegram

Une part majeure du marché stealer logs (Ch.43) se déploie sur Telegram (canaux de vente, dropbox de logs).

**Approche.**

- Observation possible (cadre légal documenté).
- Pas d'achat (zone pénale).
- Documentation pour orientation enquête.

## 33.9 Méthodologie d'enquête Telegram

1. **Cartographie** : identifier les canaux/groupes pertinents (Telegago, recherche directe).
2. **Joindre** (compte invest) les groupes publics légaux.
3. **Préservation** : exports JSON réguliers.
4. **Analyse** : extraction d'entités, sélecteurs.
5. **Pivots** : usernames, numéros, liens externes.
6. **Documentation** : journal d'enquête détaillé.

## 33.10 Limites

- Channels privés / payants inaccessibles.
- Chiffrement E2EE des secrets chats.
- Bots avec accès limité.
- Évolution rapide post-Durov.

> **MIRAGE — Épisode 7 : Telegram, forums et communautés**
>
> L'analyste explore Telegram pour identifier la coordination du cluster de désinformation.
>
> **Recherche Telegago** sur termes liés à TechnoVert, Berthier, Delaunay : 9 canaux reprennent les accusations contre Berthier, tous créés après octobre 2025.
>
> **Hypothèse étendue** : ces canaux ne disent pas qui les coordonne. La campagne a pu être achetée à un prestataire de désinformation à louer.
>
> **Recherche par sujets connexes** : canaux d'achat-vente de comptes X / bot networks. Identification de 12 canaux/groupes Telegram proposant ce type de service en français. Observation passive via compte d'investigation Telegram (numéro dédié, numéro masqué).
>
> **Découverte significative** : un canal `@socialmedia_boost_fr` (15 000 abonnés) propose explicitement « campagnes coordonnées 8-20 comptes, narratif fourni, plateforme X et Telegram, livré sous 72h ». Tarif affiché : 1500-3500 € par campagne selon volume.
>
> **Vérification** : ce canal est-il actif sur la période suspecte (octobre 2025 à mai 2026) ? Examen des messages publics : oui, plusieurs « livraisons » mentionnées sur la période, avec captures de comptes X qui ont depuis été suspendus. Aucune mention explicite de TechnoVert ou Berthier (les clients sont anonymisés dans les communications publiques).
>
> **Note** : ce canal est une piste, pas une attribution : le format proposé ressemble à la campagne observée, mais rien ne les relie encore. Cotation C3. Approfondissement à venir (cross-référencement avec les comptes coordonnés effectifs, pivot infrastructure).
>
> **Sur le volet stealer logs** : le canal `@cloudsec_dumps` annonce, le 15 septembre 2025, un lot de données volées. L'analyste relève le lien et la date du message, **sans ouvrir ni télécharger** le fichier : en prendre une copie l'exposerait au recel. La vérification passera par un service spécialisé (MIRAGE 10).

[^tgip-2]: The Record, [Telegram will now share IP addresses, phone numbers in response to legal requests](https://therecord.media/telegram-shares-ip-addresses-enforcement), septembre 2024.

-----
