---
title: Chapitre 26 — Messageries chiffrées
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

> **Niveau de posture (cf. Ch 2.6)** : Signal pour tout + WhatsApp avec sauvegarde E2EE activée pour cercle qui ne migrera pas = **Niveau 1**. Signal avec username + iMessage avec Contact Key Verification pour cercle Apple + SimpleX pour quelques contacts particulièrement sensibles = **Niveau 2**. SimpleX comme canal principal pour les sources + Signal sur GrapheneOS, appareil ou profil dédié + vérification active des numéros de sécurité en personne pour tous les contacts critiques = **Niveau 3**.

## 26.1 Anatomie d’une messagerie chiffrée

À évaluer pour chaque option :

- Protocole de chiffrement et ses propriétés (E2EE par défaut ou opt-in ? Forward secrecy ? Open source ?).
- Identifiant utilisateur requis (numéro, email, pseudonyme, rien).
- Métadonnées exposées au serveur.
- Juridiction du fournisseur.
- Audits indépendants.
- Maturité et adoption (réseau utile).

## 26.2 Signal

**Référence E2EE depuis 2014**. Signal Protocol open source, analysé par de nombreux chercheurs, des dizaines de millions d’utilisateurs. Propriétés :

- E2EE par défaut.
- Forward secrecy, PCS et protection post-quantique (*triple ratchet*, cf. 25.3).
- Sealed sender : minimise l’information dont le serveur dispose (l’expéditeur d’un message ne lui est visible que sous certaines conditions).
- Numéros de téléphone historiquement requis ; depuis 2024, les **usernames** permettent de partager un identifiant de contact sans révéler le numéro. À comprendre précisément : **l’enregistrement initial du compte requiert toujours un numéro de téléphone** (lié à une SIM/eSIM, donc à un opérateur, donc en pratique à une identité civile dans la plupart des juridictions européennes). Ce que les usernames changent, c’est le partage de l’identifiant entre utilisateurs : tu peux donner ton @username à un nouveau contact sans lui dévoiler ton numéro. **Mais** les personnes qui ont déjà ton numéro dans leur carnet d’adresses continuent de te voir associé à ce numéro selon les réglages côté serveur Signal et le contexte. Pour réduire encore cette exposition, dans Signal : Paramètres > Confidentialité > Numéro de téléphone, mettre **Personne** pour « Qui peut voir mon numéro » **et** pour « Qui peut me trouver par mon numéro ». Cela découple le numéro de la découverte sociale, mais l’enregistrement reste numérocentrique.
- **Disappearing messages** : expiration automatique, par conversation ou par défaut pour toutes les nouvelles.
- **Safety Numbers** : vérification d’identité.

**Limites** :

- Service centralisé : Signal Foundation, basée aux États-Unis. Subpoena possible mais Signal a prouvé en justice ne posséder presque aucune donnée à fournir.
- Le numéro d’inscription doit **rester à toi** : un numéro abandonné est réattribué, et son nouveau titulaire peut se réinscrire. Activer le **verrouillage d’inscription** (Paramètres > Compte), avec un vrai code alphanumérique.
- Distribution par l’App Store et Google Play ; fichier APK officiel sur le site de Signal pour Android.

**L’attaque réelle : le compte, pas le chiffrement.** Depuis 2025, des groupes liés à la Russie prennent le contrôle de comptes Signal de responsables politiques, de militaires et de journalistes européens. Trois techniques, toutes par tromperie :

- **Appareil relié en douce** : un QR code présenté comme une invitation de groupe ou un document relie en réalité ton compte à **leur** ordinateur. Ils reçoivent alors tout, en direct.
- **Faux support Signal** : un message « Signal Security » réclame le code reçu par SMS ou le code PIN. Signal ne t’écrit **jamais** dans l’application pour cela.
- **Clé de récupération des sauvegardes** : technique signalée par le FBI et la CISA en juin 2026, puis par la Finlande en décembre[^sigphish]. Avec ces 64 caractères, on télécharge ta sauvegarde et on lit l’historique.

Réflexes :

1. Paramètres > **Appareils reliés** : vérifier chaque semaine, supprimer ce qui n’est pas reconnu.
1. Ne jamais scanner un QR code Signal reçu ; relier un appareil uniquement depuis ce menu, de ta propre initiative.
1. Ne donner ni code SMS, ni PIN, ni clé de récupération, à personne.
1. Un contact dont le numéro de sécurité change et qui demande quelque chose d’inhabituel : l’appeler par un autre moyen.

**Les sauvegardes sécurisées de Signal** : facultatives, disponibles sur tous les systèmes depuis septembre 2026[^sigbackup]. Chiffrées par une clé que Signal ne détient pas. Elles excluent les messages à vue unique et ceux dont la durée est de 24 heures ou moins. Pour un compte de contact avec des sources : **ne pas les activer**. Sinon, noter la clé sur papier, pas dans une photo.

**Bloquer les captures** : Paramètres > Confidentialité > Sécurité de l’écran. Actif par défaut sous Windows contre Recall ; étendu en 2026 contre les assistants IA d’iOS et d’Android[^sigcap]. Ne protège pas d’un second téléphone qui photographie l’écran.

**Pour qui** : tout le monde. C’est le minimum de l’hygiène 2025-2026.

## 26.3 SimpleX

**Modèle radicalement différent** : pas d’identifiant utilisateur global. Tu communiques via des liens de connexion ou QR codes que tu partages. Aucune base centrale ne sait que tu existes.

**Propriétés** :

- E2EE par défaut (double ratchet, avec couche post-quantique). Audits de Trail of Bits, le dernier publié en novembre 2026[^simplex].
- **Pas de carnet d’adresses uploadé**.
- **Pas de numéro de téléphone** requis.
- Architecture en relais : tu choisis tes serveurs (auto-hébergement possible). Le relais du destinataire ne voit pas l’adresse IP de l’expéditeur, sauf réglage contraire ; ajouter Tor cache aussi la sienne au relais.

**Contraintes** :

- UX moins fluide que Signal pour le grand public.
- Cercle social plus restreint (effet réseau plus faible).
- Découverte de nouveaux contacts par échange de lien (frottement à chaque nouvelle relation).
- **Pas de compte, donc pas de récupération** : téléphone perdu = contacts perdus, sauf export chiffré de la base. Ne jamais utiliser la même base sur deux appareils, cela casse les conversations.
- Équipe et financement petits : à surveiller avant d’en faire une infrastructure.

**Pour qui** : journalistes-sources, lanceurs d’alerte, profils où le numéro de téléphone est une corrélation à éviter absolument.

## 26.4 Briar

**Architecture P2P**, sans serveur central. Communications via Tor (par défaut) ou Bluetooth/Wi-Fi local (hors-ligne). Conçu pour environnements répressifs et coupures réseau.

**Cas d’usage** : manifestation, contexte sans internet, isolement réseau. Deux téléphones proches communiquent en Bluetooth ou en Wi-Fi sans aucun réseau. **Portée réelle : quelques dizaines de mètres**, il ne relaie pas les messages privés de proche en proche.

**Limites** : Android seulement pour l’application principale ; les deux personnes doivent être en ligne en même temps, sauf ajout d’une « Briar Mailbox » ; pas d’appels ; téléphone perdu = tout est perdu. Surtout, le projet est passé en **mode maintenance en juillet 2026** : correctifs seulement, plus de nouveautés[^briar]. À garder comme outil d’appoint, pas comme canal principal.

## 26.5 Matrix / Element

**Décentralisé fédéré**. Chaque utilisateur a un compte sur un *homeserver* (hébergeur). Les homeservers fédèrent : tu peux échanger entre serveurs comme avec email.

**Propriétés** :

- E2EE activé par défaut pour les conversations privées dans Element depuis 2020 ; facultatif dans les salons publics.
- Auto-hébergement possible (synapse, dendrite).
- Pas de numéro de téléphone requis.

**Limites** :

- Nom du salon, liste des membres, réactions et horaires ne sont pas chiffrés de bout en bout.
- Métadonnées : ton homeserver voit tout. Si tu utilises matrix.org, c’est la fondation Matrix. Chaque serveur participant garde une copie de l’historique du salon.
- Complexité opérationnelle de l’auto-hébergement.
- Historique des messages côté serveur (selon configuration).

**Pour qui** : communautés open source, ONG avec capacité d’auto-héberger, équipes techniques.

## 26.6 WhatsApp

**Le plus utilisé au monde (~3 milliards d’utilisateurs)**. Signal Protocol (E2EE) pour le contenu des messages. Mais :

- Métadonnées chez Meta (relations, fréquences, timings, statut en ligne).
- Carnet d’adresses uploadé sur les serveurs Meta (par défaut). Des chercheurs autrichiens ont pu, en 2025, vérifier l’existence de 3,5 milliards de comptes et aspirer photos et textes de profil publics.
- Sauvegardes iCloud/Google Drive **non E2EE par défaut**. À activer manuellement (« Sauvegarde chiffrée de bout en bout ») depuis 2021.
- Intégration profonde aux services Meta.

**Régler WhatsApp en cinq minutes** :

1. Discussions > Sauvegarde > **Sauvegarde chiffrée de bout en bout**. Depuis fin 2025, une clé d’accès (empreinte, visage) évite de retenir un mot de passe. Demander aux correspondants d’en faire autant.
1. Compte > **Vérification en deux étapes** (code PIN) et clé d’accès.
1. Confidentialité > Avancé : protéger l’adresse IP dans les appels, désactiver l’aperçu des liens, bloquer les messages de comptes inconnus.
1. **Paramètres de compte stricts** (Confidentialité > Avancé, depuis janvier 2026) : équivalent maison du mode Isolement, bloque les pièces jointes d’inconnus et verrouille les autres réglages[^wastrict]. À activer pour tout profil exposé.
1. Par conversation : « Confidentialité avancée de la discussion », qui empêche l’export et l’usage par Meta AI.
1. Appareils connectés : vérifier la liste. Même arnaque au QR code que pour Signal.

**Pour qui** : usage avec contacts qui ne migreront jamais ailleurs. Ne pas y faire transiter du sensible. Activer la sauvegarde E2EE.

## 26.7 Telegram

**Confusion fréquente**. Telegram n’est PAS E2EE par défaut. Seuls les **« Secret Chats »** le sont, et :

- Disponibles uniquement en 1-à-1, pas en groupe.
- Pas de synchronisation multi-appareil pour les Secret Chats.
- Protocole maison (MTProto) critiqué par les cryptographes.

Tous les autres chats Telegram (groupes, channels) sont chiffrés en transit *vers les serveurs Telegram*, qui peuvent les lire. Depuis septembre 2024, après l’arrestation de Pavel Durov en France, Telegram annonce remettre l’**adresse IP et le numéro de téléphone** d’utilisateurs visés par une demande légale valable, pour toute infraction[^tgram].

**Pour qui** : ne pas y faire transiter du sensible. Telegram est un outil de diffusion (canaux publics, larges groupes), pas une messagerie privée.

## 26.8 iMessage

E2EE par défaut pour les iMessage (bulles bleues, entre appareils Apple), avec protection post-quantique PQ3. SMS : non E2EE, lisibles par l’opérateur. **RCS** entre iPhone et Android : chiffré de bout en bout (norme MLS) depuis iOS 26.5, en bêta et seulement si les deux opérateurs le prennent en charge ; un cadenas l’indique[^rcs-2].

**Contact Key Verification** (iOS 17.2+) : vérifie cryptographiquement les clés de tes contacts iMessage. Réglages > ton nom > Vérification de clé de contact. Pour profils exposés.

**Limites** :

- **La sauvegarde annule le chiffrement.** « Messages dans iCloud » est chiffré de bout en bout, mais si la **sauvegarde iCloud** est active sans ADP, elle contient la clé : Apple peut alors tout lire et le remettre. Activer ADP, ou couper la sauvegarde iCloud. Et ton correspondant doit faire de même.
- **Repli en SMS** : Réglages > Messages > désactiver « Envoyer comme SMS », sinon un message part en clair quand iMessage échoue.
- Code fermé. PQ3 a fait l’objet d’analyses formelles par des chercheurs invités par Apple, pas l’application entière.

**Pour qui** : utilisateurs Apple-only, avec ADP activée et Contact Key Verification. Acceptable pour conversation modérément sensible entre Apple/Apple.

## 26.9 Session, Threema, Wire

- **Session** : issu de Signal, sans numéro de téléphone, messages relayés par un réseau de nœuds. Pas de forward secrecy en production : la version 2 du protocole, qui doit la rétablir, n’était toujours pas livrée en octobre 2026, et le développement a été freiné faute de fonds[^session]. **Déconseillé** pour du sensible.
- **Threema** : suisse, payant une fois, pas de numéro requis. Racheté en janvier 2026 par le fonds allemand Comitis Capital[^threema]. Bonne réputation, à suivre.
- **Wire** : société suisse et allemande, orientée entreprises et administrations, protocole MLS pour les groupes.
- **Olvid** : français, certifié par l’ANSSI, sans numéro ni annuaire central, échange de codes pour ajouter un contact. Solide pour des équipes francophones ; petit réseau.
- **Clones de Signal « avec archivage »** : à fuir. **TeleMessage**, copie modifiée utilisée par des responsables américains, a été piratée en mai 2025 : les archives n’étaient pas protégées de bout en bout[^telemsg].

## 26.10 Choix par threat model

|Profil                |Stack recommandée                                                           |
|----------------------|----------------------------------------------------------------------------|
|Grand public durci    |Signal pour tout, WhatsApp si nécessaire avec sauvegarde E2EE               |
|Journaliste-source    |SimpleX pour canal source, Signal pour le reste                             |
|Activiste avant action|Signal avec messages éphémères ; groupes petits, liste des membres vérifiée|
|Dirigeant exposé      |Signal + iMessage avec ADP, vérification active des contacts                |
|HVT                   |SimpleX + Signal sur GrapheneOS, vérification systématique, reboot quotidien|

## 26.11 OPSEC messagerie : pratiques

- **Disappearing messages** : activer par défaut sur conversations sensibles. Durée selon contexte (24 h, 7 jours, 4 semaines). Le compte à rebours part de la **lecture** chez le destinataire : un message non lu reste. **Limite juridique** : on n’efface pas ce qu’on est tenu de conserver (obligations d’archivage, enquête en cours).
- **View-once** : pour photos/vidéos. Signal et WhatsApp supportent. Défense imparfaite : on peut toujours photographier l’écran.
- **Safety Numbers** : vérifier en première rencontre avec contact sensible.
- **Audit des contacts** : périodiquement, qui a accès à quoi. Suppression des contacts non utilisés. **Vérifier les membres d’un groupe avant d’y écrire** : en mars 2025, des responsables américains ont ajouté par erreur un journaliste à un groupe Signal où ils détaillaient des frappes au Yémen. Le chiffrement était intact.
- **Notifications** : dans **l’application**, « Aucun nom ni contenu ». C’est ce réglage qui empêche la copie du texte par le système (25.8).
- **Appels** : relayer les appels Signal par ses serveurs (Paramètres > Confidentialité > Avancé > « Toujours relayer les appels »), sinon ton correspondant peut voir ton adresse IP.
- **Aperçus de liens** : les désactiver, l’aperçu contacte le site depuis ton téléphone.
- **Un seul appareil** pour les conversations avec des sources : chaque ordinateur relié est une copie de plus.

## 26.12 Chat Control / CSAR UE : état du débat 2025-2026

La proposition de règlement « Chat Control » (CSAR — Child Sexual Abuse Regulation) circule en Europe depuis 2022, avec des versions successives. L’idée d’origine : obliger les messageries à analyser les contenus *avant* chiffrement pour détecter du CSAM (contenus pédocriminels).

**Position des cryptographes** : l’analyse côté client (*client-side scanning*) laisse le chiffrement en place mais le vide de son sens. L’appareil lit le message avant l’envoi, selon une liste que quelqu’un d’autre contrôle et peut étendre. Signal a indiqué qu’il se retirerait de l’UE plutôt que d’introduire un tel scanning. ProtonMail, Threema et la plupart des fournisseurs E2EE européens ont des positions similaires.

**État fin décembre 2026.** Deux textes circulent sous le même nom, et il ne faut pas les confondre. **La dérogation temporaire** autorise les fournisseurs à détecter *volontairement* ces contenus. Elle a expiré le 3 avril 2026, après un vote négatif du Parlement le 26 mars. Le règlement (UE) 2026/1881 l’a rétablie le 31 juillet 2026, jusqu’au 3 avril 2028. Il **exclut les communications chiffrées de bout en bout**[^chatctl].

**Le règlement permanent** est le vrai « Chat Control ». Le Conseil a arrêté sa position en novembre 2025, sans analyse obligatoire, mais avec une détection « volontaire » pérenne et des obligations de réduction des risques. Les négociations avec le Parlement ont de nouveau échoué le 8 décembre 2026. Rien n’est adopté.

**Implication pratique pour le lecteur** :

- Le risque que l’E2EE européenne soit affaiblie n’est pas conjuré.
- À la date de cette mise à jour, **aucune loi européenne n’oblige Signal, WhatsApp ou iMessage à analyser tes messages**.
- Suivi recommandé via *European Digital Rights* (EDRi, https://edri.org), *La Quadrature du Net*, *Patrick Breyer* (ancien eurodéputé, https://www.patrick-breyer.de), et *Center for Democracy & Technology*.
- Pour profils sensibles : avoir un second canal déjà installé et testé avec chaque contact critique. Le jour où une application disparaît d’un magasin, il est trop tard pour convenir d’un remplaçant.

## 26.13 *Fil rouge* — Léa et Karim choisissent SimpleX

Léa reçoit, via une rédaction tierce, un signal que Karim B. veut entrer en contact. Premier échange par une adresse Proton que Karim a créée depuis Tails. Léa propose SimpleX : ni l’un ni l’autre ne révèle de numéro.

Karim installe SimpleX sur un téléphone d’occasion payé en espèces, jamais allumé chez lui ni au travail. Léa lui envoie un lien d’invitation **à usage unique** par l’adresse Proton, et la connexion s’établit. Ils s’appellent alors pour comparer à voix haute le **code de sécurité** SimpleX, puis activent les messages éphémères de 24 heures et coupent le contenu des notifications des deux côtés.

Léa note une dernière chose dans son carnet : elle a vérifié le **canal**. Qui est vraiment Karim, elle l’établira par les documents et par recoupement.

[^sigphish]: BleepingComputer, [FBI: Russian hackers now target Signal backup recovery keys](https://www.bleepingcomputer.com/news/security/fbi-russian-hackers-now-target-signal-backup-recovery-keys/), juin 2026 ; ComplexDiscovery, [Finland’s Signal warnings](https://complexdiscovery.com/finlands-signal-warnings-put-recovery-keys-backups-and-linked-devices-in-scope/), décembre 2026.
[^sigbackup]: Signal, [Introducing secure backups](https://signal.org/blog/introducing-secure-backups/) ; [Automatic key verification](https://signal.org/blog/automatic-key-verification/), août 2026.
[^sigcap]: Signal, [Protecting your privacy](https://signal.org/blog/protecting-your-privacy/), novembre 2026.
[^simplex]: SimpleX Chat, [blog et rapports d’audit](https://simplex.chat/blog/).
[^briar]: Briar, [actualités du projet](https://briarproject.org/news/), juillet 2026.
[^wastrict]: MacRumors, [WhatsApp launches strict account settings](https://www.macrumors.com/2026/01/28/whatsapp-launches-strict-account-settings/), janvier 2026.
[^tgram]: The Record, [Telegram to share IP addresses and phone numbers](https://therecord.media/telegram-shares-ip-addresses-enforcement), septembre 2024.
[^rcs-2]: Infogreffe, [Occultation de l’adresse du dirigeant au RCS](https://www.infogreffe.fr/occultation-de-l-adresse-du-dirigeant-au-RCS).
[^session]: Session, [Session Protocol V2 update](https://getsession.org/blog/session-protocol-v2-update), 2026.
[^threema]: Threema, [Who owns Threema?](https://threema.com/en/faq/owners).
[^telemsg]: TechCrunch, [TeleMessage, a modified Signal clone used by US government officials, has been hacked](https://techcrunch.com/2025/05/05/telemessage-a-modified-signal-clone-used-by-us-govt-officials-has-been-hacked/), mai 2025.
[^chatctl]: Digital Policy Alert, [Regulation (EU) 2026/1881](https://digitalpolicyalert.org/change/7820).

-----
