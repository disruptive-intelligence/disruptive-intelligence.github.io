---
title: Chapitre 13 — Canaux, chats et messageries clandestines
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie III — Écosystèmes du DARK WEB : espaces, acteurs et culture'
  - index.md
---

Les **messageries et canaux** sont la couche temps réel du dark web. Là où forums et marchés sont persistants, les messageries sont éphémères — ce qui leur confère à la fois un intérêt opérationnel (communication rapide, pas de traces longues) et un défi investigatif (capturer les flux avant qu'ils disparaissent).

## 13.1 Les plateformes dominantes

**Telegram**. Dominant dans la cybercriminalité 2020-2024. Facilité d'usage, canaux publics avec des milliers d'abonnés, canaux privés invitation-only, groupes de discussion, bots. **Piège courant** : les groupes, les canaux et les conversations ordinaires ne sont **pas** chiffrés de bout en bout ; Telegram peut les lire. Seuls les « échanges secrets », à deux et sur un appareil, le sont.

**Impact de l'arrestation de Pavel Durov (août 2024)**. En septembre 2024, Telegram a étendu sa politique : adresse IP et numéro de téléphone peuvent être transmis sur demande judiciaire valide pour toute infraction à ses conditions, plus seulement pour terrorisme[^telegram-regles]. Les transmissions ont fortement augmenté[^telegram-chiffres] et des canaux ont été supprimés en masse. Résultat : **migration partielle** de certains acteurs vers d'autres plateformes (Session, Matrix sur Tor, XMPP, retour aux forums .onion), mais Telegram reste dominant en volume absolu.

**XMPP (Jabber)**. Historiquement central dans la cybercriminalité russophone. Chaque utilisateur un JID (jabber ID) type `username@domain.com`. Chiffrement de bout en bout **en option**, via OMEMO (ou OTR et OpenPGP, plus anciens) : sans lui, l'administrateur du serveur lit tout. Même avec, il voit qui parle à qui, et quand. Si un serveur tombe, il faut un nouveau JID, donc prouver à ses contacts qu'on est le même. Usage encore courant chez les acteurs sérieux.

**TOX**. Protocole peer-to-peer chiffré de bout en bout. Pas de serveur central ni d'inscription, mais une connexion **directe** : sans Tor, un contact accepté peut voir votre IP. Très présent dans les notes de rançon. Moins populaire que XMPP mais utilisé pour communications très sensibles.

**Matrix (+ Element)**. Protocole fédéré, chiffrement E2E, avec des serveurs parfois accessibles en .onion. Le contenu peut être chiffré, mais les serveurs conservent l'appartenance aux salons et les horaires.

**Session**. Pas de numéro de téléphone, messages relayés par un réseau de nœuds. Trois réserves fin 2026 : le chiffrement ne renouvelle pas ses clés à chaque message (pas de confidentialité persistante, promise mais pas livrée), l'équipe a été réduite en 2026 et le développement repris par un tiers[^session-2].

**Signal**. Messagerie chiffrée grand public. **Moins utilisée** par cybercriminalité sophistiquée car l'inscription exige un numéro de téléphone (que l'on peut cacher à ses contacts depuis 2024). Aux autorités, Signal ne peut fournir que la date de création du compte et la dernière connexion[^signal-bb].

**IRC historique**. Usage résiduel pour certaines communautés de niche.

**Discord**. Usage modeste en cybercrime sérieux (modération forte, liens avec identités réelles fréquents), mais présent pour les marchés jeunes/gaming.

**SimpleX**. Pas d'identifiant d'utilisateur du tout : chaque contact passe par une file de messages distincte. Usage encore limité.

**Où les messages « chiffrés » fuient réellement.** Le chiffrement protège le trajet, pas les extrémités :

- **notifications** : l'aperçu d'un message est écrit par le système dans sa base de notifications ; il peut y rester après suppression du message, voire de l'application ;
- **sauvegardes** : une copie dans le cloud, ou celle du correspondant, échappe au chiffrement de bout en bout si elle n'est pas chiffrée elle aussi ;
- **appareils liés** : une session de bureau ajoutée par QR code reçoit tout, silencieusement ;
- **captures et reventes** : la plupart des fuites de conversations criminelles (Conti, Black Basta) viennent d'un **participant** ou d'un serveur, pas d'un chiffrement cassé.

## 13.2 Les canaux Telegram cybercriminels

Les canaux Telegram publics cybercriminels peuvent être classés :

- **Canaux de leak** : publient des leaks gratuits (combo lists, databases publiées), souvent comme teasers pour des services payants. Des centaines de canaux, cumul de millions d'abonnés.
- **Canaux de CaaS** : phishing kits, DDoS, logs access. Interface commerciale, avec prix et méthodes de paiement.
- **Canaux de coordination** : groupes privés pour coordination opérationnelle entre membres d'une campagne. Typiquement invite-only.
- **Canaux d'hacktivisme** : revendiquent des attaques, publient des données volées dans un contexte idéologique (pro-russe, anti-israélien, etc.).
- **Canaux d'influence** : désinformation, amplification de narratifs, coordination d'opérations informationnelles.

## 13.3 L'investigation des messageries

**Capture de canaux publics**. Telegram notamment permet d'archiver les messages de canaux publics avec des outils comme Telethon (bibliothèque Python). Un outil d'archivage utilise un **vrai compte** : son numéro, ses horaires et sa liste d'abonnements sont connus de Telegram. Les canaux privés demandent une invitation ; l'obtenir en se faisant passer pour un criminel n'est plus de l'observation (Ch.22).

**Métadonnées**. Même les messageries chiffrées laissent des métadonnées (qui a parlé à qui, quand, volume). Sur Telegram, l'identifiant numérique d'un compte ne change pas quand le pseudonyme change : c'est **lui** qu'il faut noter.

**Corrélation avec pseudonymes**. Un pseudonyme sur un forum .onion peut avoir un handle Telegram affiché dans les posts. Suivre ce handle sur Telegram permet d'élargir la collecte.

**Identification par patterns**. Analyse stylométrique (Ch.29), timing d'activité, patterns de langue — permettent parfois de corréler des comptes supposés distincts.

**Actions légales**. Les autorités peuvent, dans certaines juridictions, exiger la coopération des plateformes. Telegram post-Durov coopère plus activement avec les requêtes légales.

## 13.4 Les limites investigatives

Les messageries sont plus difficiles à investiguer que les forums pour plusieurs raisons.

**Éphémérité**. Messages supprimés, canaux fermés, comptes bannis — la trace est vite perdue. Un analyste qui ne capture pas en temps réel perd l'information.

**Chiffrement**. Les messages chiffrés de bout en bout ne sont accessibles qu'aux participants — il faut un terminal, une sauvegarde ou un participant. Les réseaux de téléphones « sécurisés » vendus aux criminels (EncroChat, Sky ECC, Ghost) sont tombés parce que les enquêteurs ont visé les appareils et l'infrastructure.

**Volatilité des plateformes**. Un canal peut déménager ou disparaître du jour au lendemain. Maintenir le tracking nécessite de l'automatisation et de la réactivité.

**Faux comptes et sybil**. Les plateformes ouvertes permettent la création massive de faux comptes pour simuler l'activité, booster des narratifs, ou confondre les investigations.

## 13.5 L'usage des messageries dans DARKSTREAM

> **🌐 DARKSTREAM — Épisode 7 : qui parle au vendeur ?**
>
> Pour en savoir plus, il faudrait parler à aero_source (`aero_source@xmpp.jp`). Lucas ne le fait pas. Demander des fichiers volés, même gratuitement, peut pousser le vendeur à en extraire d'autres, alerter la cible et exposer Athéna.
>
> **Ce qui se passe à la place** : le parquet autorise une **enquête sous pseudonyme** (article 230-46 du code de procédure pénale). Des enquêteurs habilités engagent la conversation, sans inciter à commettre l'infraction. Lucas leur fournit ce qu'il sait : vocabulaire du forum, points à vérifier, détails que seul le détenteur du lot connaîtrait.
>
> **Ce qu'ils transmettent à Vectris** : réponse en 6 heures, 3 fichiers de plus (une spécification de propulsion, une liste de fournisseurs, un extrait de notes de conception), volume annoncé de 420 Go, paiement en Monero ou en USDT.
>
> Lucas note : un anglais aux tournures russes (« I have all the data, you see ? »), des réponses entre 08:00 et 22:00, heure de Moscou. **Deux indices compatibles** avec un russophone, faciles à imiter, insuffisants seuls.
>
> Les horodatages, la clé de chiffrement de la session et le serveur restent dans la procédure. Athéna n'en reçoit que ce que le magistrat autorise.

[^telegram-regles]: Telegram, [politique de confidentialité](https://telegram.org/privacy/en), § 8.3.
[^telegram-chiffres]: TechCrunch, [forte hausse des données transmises par Telegram](https://techcrunch.com/2025/01/07/telegram-reports-spike-in-sharing-user-data-with-law-enforcement/), 7 janvier 2025.
[^session-2]: It's FOSS, [Session change d'équipe et de modèle](https://itsfoss.com/news/session-fold-token-swap/), 2026.
[^signal-bb]: Signal, [réponses aux demandes des autorités](https://signal.org/bigbrother/).

---
