---
title: Chapitre 27 — Email, PGP et limites structurelles
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

## 27.1 Pourquoi l’email est intrinsèquement mauvais pour la confidentialité

L’email a 50 ans. Il a été conçu avant la confidentialité moderne. Conséquences structurelles :

- **Métadonnées en clair** : expéditeur, destinataire, objet, horodatage. Tous visibles à chaque relais.
- **Transit parfois en clair entre serveurs** : si l’expéditeur ou le destinataire utilise un service sans TLS systématique, le mail circule en clair sur certains hops. TLS opportuniste signifie « si possible » ; MTA-STS et DANE améliorent, sans garantir.
- **Pas de chiffrement par défaut** : sauf si tu utilises PGP/S-MIME (qui couvrent le contenu mais pas l’objet et pas les métadonnées).
- **Pas de forward secrecy** : la compromission de ta clé PGP permet de relire tous tes mails chiffrés passés.

L’email reste indispensable (interopérabilité universelle). Pour les communications réellement sensibles, il faut autre chose (Ch 26 ou 28).

## 27.2 SMTP, headers, métadonnées

Un email arrive avec des en-têtes :

- `From`, `To`, `Cc`, `Date`, `Subject` (objet).
- `Received` : chaîne de serveurs traversés, avec IPs et horodatages — utile en forensique mais révèle ton parcours.
- `X-Originating-IP` : chez certains fournisseurs et dans beaucoup d’entreprises, ton IP au moment de l’envoi. Gmail, Proton et Outlook.com ne la transmettent pas depuis leur interface web.
- `Message-ID`, `References` : identifiants uniques, qui relient les messages d’une conversation et peuvent révéler le nom de la machine.
- `User-Agent` : ton client mail.

Tout ceci est visible des serveurs de l’expéditeur et du destinataire, et de quiconque obtient le message. Le **transférer** à un tiers livre le contenu, pas les en-têtes ; envoyer l’original en pièce jointe (`.eml`) livre tout.

## 27.3 PGP / GPG : modèle, utilité, complexité

**PGP** (Pretty Good Privacy) ou son équivalent libre **GPG** chiffre le contenu d’un message avec la clé publique du destinataire. Modèle de confiance : *web of trust* (chaque utilisateur certifie les clés d’autres en qui il a confiance).

**Utilité** : pour communications sensibles entre parties techniques. Pour signature de logiciels, signature de mails, vérification d’identité.

**Limites majeures** :

- **Pas de forward secrecy** : la clé privée compromise expose toute la correspondance.
- **Complexité opérationnelle** : génération, gestion d’expiration, révocation, distribution. La plupart des utilisateurs s’y perdent.
- **Erreurs structurelles documentées** : EFAIL (2018) a montré qu’une mauvaise intégration côté client peut faire sortir le texte déchiffré par le chargement d’une image distante. Bloquer les contenus distants reste indispensable.
- **Métadonnées non protégées** : objet, expéditeur, destinataire, horodatage restent en clair.
- **UX hostile** : presque toutes les implémentations grand public ont des frottements importants.
- **Deux normes désormais** : RFC 9580 (2024), suivie par Sequoia, OpenPGP.js et Proton, et LibrePGP, suivie par GnuPG. Une clé moderne créée par l’un peut être illisible pour l’autre : tester avant d’en dépendre.

**Pour qui** : profils techniques qui peuvent vraiment maintenir une stack PGP. Pour les autres, Signal/SimpleX est mille fois préférable.

## 27.4 PGP en pratique

Outils :

- **Thunderbird** : intégration PGP native depuis 78+, avec gestion du trousseau, signature, chiffrement, vérification.
- **gpg en CLI** : pour profils techniques, complet.
- **Smartcards / clés matérielles** : YubiKey, Nitrokey supportent PGP. Clé privée jamais sur l’ordinateur, opérations cryptographiques sur la carte. Pour profil sensible : génération sur air gap (Ch 13), import sur Smartcard.

Cycle de vie d’une clé PGP :

1. Génération sur machine sûre (idéalement air gap), Ed25519/Cv25519 de préférence, RSA 4096 pour la compatibilité.
1. Sous-clés séparées pour signature et chiffrement, sous-clés avec expiration courte (1 an).
1. Sauvegarde de la clé maître en lieu sûr, hors ligne.
1. Diffusion de la clé publique (`keys.openpgp.org`, site web, signature de mail). Un ancien serveur de clés ne supprime jamais rien : ton adresse y reste à vie.
1. Renouvellement annuel des sous-clés.
1. Révocation prête à l’emploi en cas de compromission.

## 27.5 Proton Mail, Tuta, Mailbox.org, Fastmail

- **Proton Mail** : Suisse, E2EE entre comptes Proton (transparent pour l’utilisateur), bridging IMAP/SMTP local pour clients tiers, alias, code des applications ouvert, audits publiés. Référence pour la plupart. **Ce que Proton peut remettre** : l’objet des messages, les correspondants, les dates, l’adresse de récupération, les informations de paiement, et une adresse IP si un juge suisse ordonne de l’enregistrer.
    - Des cas réels : adresse IP d’un militant français (2021), adresse de récupération menant à un militant catalan (2024), données de paiement transmises au FBI par la voie suisse (révélé en 2026)[^proton]. Proton a reçu 9 301 ordres légaux en 2025.
    - Leçon : **ni adresse de récupération, ni carte bancaire, ni connexion sans Tor** pour un compte pseudonyme. Le contenu a tenu à chaque fois ; ce sont les à-côtés qui ont parlé.
- **Tuta (anciennement Tutanota)** : Allemagne, E2EE entre comptes Tuta, **objet compris**, avec chiffrement post-quantique depuis 2024. Recherche dans mails chiffrés côté client. Pas de support IMAP (limite).
- **Mailbox.org** : Allemagne, focalisé service mail propre et stable, bon support PGP.
- **Fastmail** : Australie, juridiction moins idéale (Five Eyes), mais excellent service et propre. Pas d’E2EE par défaut.

**Pour qui** : Proton ou Tuta pour profil privacy. Mailbox.org si tu veux du PGP propre dans un service européen sérieux.

## 27.6 Alias email

Un **alias** est une adresse email qui forwarde vers ta vraie adresse, sans révéler celle-ci.

- **SimpleLogin** (acquis par Proton) : adresses aléatoires ou personnalisées, gestion par projet. Intégré dans Proton si tu y es. À noter : le service d’alias voit passer les messages en clair, sauf si tu lui donnes ta clé PGP.
- **Addy.io** (anciennement Anonaddy) : open source, similaire.
- **Hide My Email** (Apple) : intégré à iCloud+, alias par site. Apple connaît le lien entre l’alias et toi.
- **DuckDuckGo Email Protection** : gratuit, transformation des trackers en plus du forward.

**Usage** : un alias par service. Quand le service fuite (et il fuitera), tu sais lequel a fuité, tu peux le retirer, et ton email principal reste intact.

**Le détail qui trahit** : répondre depuis la vraie boîte au lieu de passer par l’alias. Vérifier l’adresse d’expédition avant chaque réponse, et retirer la signature automatique.

## 27.7 Architecture multi-emails

Une bonne architecture email :

- **Email principal nominatif** : seulement pour services administratifs et professionnels critiques. Jamais utilisé ailleurs.
- **Email admin secondaire** : pour comptes utilitaires (services publics, opérateurs).
- **Email pro public** : pour ta présence professionnelle visible.
- **Email pseudonyme** : pour ton compartiment pseudonyme stable, si applicable.
- **Aliases par service** : pour tout le reste (commerce, newsletters, inscriptions).

Le centre de gravité (Ch 4 et Ch 29) est l’email principal. Sa protection prime.

## 27.8 Chiffrement de pièces jointes quand PGP exclu

Si ton destinataire ne sait pas utiliser PGP : chiffrer la pièce jointe avant envoi.

- **Cryptomator** : un coffre entier (Ch 30), à partager compressé. Lourd pour un seul fichier.
- **7z avec mot de passe** : AES-256, lisible partout avec un logiciel adapté. Cocher **« Chiffrer les noms de fichiers »** : sinon la liste des documents reste lisible sans mot de passe.
- **Zed!** : conteneur chiffré, courant dans le secteur public et la justice en France. Le destinataire l’ouvre avec un lecteur gratuit et le mot de passe. Se méfier des versions **exécutables** (`.exe`) : beaucoup de messageries les bloquent, et apprendre à quelqu’un à lancer un `.exe` reçu par mail est une mauvaise habitude.

Le mot de passe **ne doit pas circuler par email**. Ni dans un second mail, ni par SMS si le sujet est vraiment sensible : Signal ou de vive voix.

## 27.9 OPSEC email

- **Never reply** : ne pas répondre directement à un mail sensible (la réponse cite l’original et double les copies). Reprendre sur un autre canal (Signal, appel).
- **Objets neutres** : pas « Documents confidentiels Acme Corp » mais « Suite à notre conversation ».
- **Signatures professionnelles** : standard, sans révéler l’organigramme interne.
- **Pas de footer corporatif systématique** sur les comptes pseudonymes.
- **Images distantes bloquées** : un pixel invisible signale l’ouverture, l’heure et l’adresse IP.
- **Copie cachée (Cci)** pour tout envoi à plusieurs personnes qui ne se connaissent pas.

## 27.10 *Fil rouge* — Léa configure son écosystème email

Léa migre :

- **Email principal Gmail** → Proton Mail, avec migration progressive (notification de nouvel email aux contacts important sur 3 mois). Gmail reste actif comme « catch-all » pour les services anciens, et retiré des méthodes de récupération des autres services.
- **Aliases SimpleLogin** : un par service nouveau.
- **Email pro public** : `lea.martens@[domaine du consortium]`, hébergé par eux, PGP activé.
- **Email pseudonyme** : nouveau compte Proton, jamais croisé avec l’identité civile (créé par Tor, depuis Tails, offre gratuite, sans adresse de récupération). Proton n’accepte pas Monero ; s’il faut payer un jour, ce sera en espèces par courrier[^protonpay].

Une semaine de configuration. Un mois pour stabiliser les habitudes.

[^proton]: Android Police, [Proton Mail handed over protester data](https://www.androidpolice.com/privacy-focused-proton-mail-handed-over-protester-data-to-police/), 2026.
[^protonpay]: Proton, [Moyens de paiement acceptés](https://proton.me/support/payment-options).

-----
