---
title: Chapitre 25 — Cryptographie appliquée aux communications
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

## 25.1 Chiffrement de bout en bout (E2EE) : promesse et limites

L’**E2EE** signifie : seul l’émetteur et le destinataire peuvent lire le contenu. Les serveurs intermédiaires (fournisseur de messagerie, opérateur, FAI) voient du chiffré indéchiffrable. C’est la propriété fondatrice de Signal, WhatsApp (contenu), iMessage, Proton Mail (entre comptes Proton), etc.

![Bob chiffre avec la clé publique d’Alice, Alice déchiffre avec sa clé privée](../../../../assets/opsec-privacy-chiffrement-cle-publique.webp)

*Le principe : tout le monde peut chiffrer avec la clé publique d’Alice, elle seule peut déchiffrer. Le serveur au milieu ne voit que du chiffré. Image : Davidgothberg, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Public_key_encryption.svg), domaine public.*

**Ce que l’E2EE protège** : le *contenu* des messages contre les intermédiaires.

**Ce que l’E2EE ne protège pas** :

- Les **métadonnées** (qui parle à qui, quand, combien).
- Les **endpoints** : un téléphone compromis lit les messages en clair après déchiffrement local.
- Le **destinataire** : si la personne avec qui tu parles fait une capture d’écran ou transfère, l’E2EE n’y change rien.
- Les **sauvegardes non chiffrées** : WhatsApp sauvegardé sur iCloud sans chiffrement, c’est un contenu qu’Apple ou Google peut lire et remettre.
- Les **copies que le système fait à côté de l’application** : notifications, captures automatiques, clavier, presse-papiers, aperçus. C’est l’angle mort le plus fréquent, traité en 25.8.
- **L’autre bout** : la sauvegarde, l’ordinateur relié ou le téléphone mal protégé de ton **correspondant**. Une conversation vaut la sécurité du plus faible des deux.

## 25.2 Forward secrecy

La **forward secrecy** (PFS) garantit qu’une clé compromise *aujourd’hui* ne permet pas de déchiffrer les messages *du passé*. Chaque session/message utilise une clé éphémère dérivée d’un échange Diffie-Hellman, puis détruite.

Sans elle, celui qui obtient ta clé privée aujourd’hui déchiffre toutes les communications passées qu’il avait enregistrées.

**Signal Protocol** (utilisé par Signal, WhatsApp, Wire) implémente la forward secrecy par double ratchet. **PGP/GPG** ne l’implémente pas (cf. Ch 27, l’une des grandes limites de PGP).

![Double Ratchet : des échanges Diffie-Hellman successifs renouvellent la clé racine et les clés de chaîne](../../../../assets/opsec-privacy-double-ratchet.webp)

*Le double ratchet : de nouvelles clés naissent à chaque aller-retour, et les anciennes sont effacées. Image : contributeurs de Wikimedia, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Double_Ratchet_Algorithm.png), domaine public.*

**Ce que la forward secrecy ne fait pas** : elle protège les messages **en transit**. Un message encore affiché dans l’application se lit sur l’appareil, forward secrecy ou non. D’où l’intérêt de l’effacement automatique.

## 25.3 Post-compromise security

La **post-compromise security** (PCS) ou *future secrecy* : si l’attaquant a compromis ta clé à un moment T, le protocole peut « se réparer » : un nouvel échange de clés rétablit la confidentialité pour les messages futurs.

Le double ratchet de Signal combine les deux propriétés.

**La menace quantique : enregistrer maintenant, déchiffrer plus tard.** Un État peut stocker aujourd’hui du trafic chiffré et attendre un ordinateur quantique capable de casser l’échange de clés classique. Le secret d’une source doit parfois tenir vingt ans. État des messageries fin 2026 :

| Messagerie | Protection post-quantique |
|---|---|
| Signal | Établissement de session (PQXDH, 2023) **et** renouvellement continu des clés (SPQR, « triple ratchet », depuis octobre 2025) |
| iMessage | PQ3 (depuis iOS 17.4, 2024), établissement et renouvellement |
| SimpleX | Couche post-quantique dans le ratchet, pour les conversations directes |
| WhatsApp | À vérifier ; pas d’équivalent complet annoncé clairement |
| PGP classique, Telegram, Session, Threema | Non, ou pas en production |

Ces protections couvrent la **confidentialité**. L’authentification reste classique : ce n’est pas un risque aujourd’hui, car une fausse signature ne sert que si elle est faite en direct.

## 25.4 Deniability

La **deniability** (déniabilité) : tu peux nier de manière crédible avoir envoyé un message, parce que le protocole ne produit pas de preuve cryptographique irréfutable d’authorship. OTR (*Off-the-Record*) en avait fait un objectif, Signal aussi.

**À ne pas surestimer** : la déniabilité est mathématique, pas judiciaire. Un tribunal juge sur un faisceau d’indices : captures d’écran, téléphone saisi, témoignages, horaires. Personne n’a encore été sauvé par l’argument « le protocole est déniable ». À l’inverse, une signature PGP **prouve** que tu as écrit : ne signe pas un message à une source sans raison.

## 25.5 Métadonnées de communication

Le vrai enjeu opérationnel. Une messagerie peut avoir une E2EE parfaite et révéler massivement :

- Numéro de téléphone (identifiant).
- Carnet d’adresses uploadé sur le serveur.
- Horodatage de chaque message, adresse IP à la connexion.
- Type (texte, image, audio, fichier) et taille.
- Statut en ligne, dernière connexion.

**Classement selon les métadonnées visibles du fournisseur**, du plus protecteur au moins protecteur :

1. **SimpleX** : aucun identifiant de compte ; les relais voient des files de messages sans lien entre elles.
1. **Briar** : de pair à pair par Tor, aucun serveur central. En maintenance minimale depuis juillet 2026.
1. **Signal** : numéro de téléphone à l’inscription, mais presque rien n’est conservé (date de création du compte et de dernière connexion).
1. **Matrix auto-hébergé** : tu contrôles ton serveur, mais les serveurs des autres participants voient aussi qui parle dans le salon, et quand.
1. **iMessage** : Apple garde des traces de recherche de contacts (« ce numéro a voulu écrire à celui-ci »). La Protection avancée des données n’y change rien.
1. **WhatsApp** : contenu chiffré ; relations, fréquence, groupes et adresses IP chez Meta.

## 25.6 Vérification d’identité des contacts

L’E2EE ne sert à rien si tu communiques avec un imposteur. Les protocoles modernes proposent une vérification :

- **Safety Numbers (Signal)** : une chaîne de 60 chiffres dérivée des clés. À comparer manuellement, en personne ou par canal hors bande (vocal, vidéo). Si elle change, tu es alerté : changement de téléphone le plus souvent, mais à revérifier. Depuis août 2026, Signal propose aussi une **vérification automatique** fondée sur un registre public des clés : elle détecte une clé substituée par le serveur, elle ne remplace pas la comparaison en personne pour un contact critique.
- **Contact Key Verification (iMessage)** : depuis iOS 17.2. En français « vérification de clé de contact ».
- **Fingerprints PGP** : à comparer hors bande.

Ces vérifications sont *à faire activement* pour les contacts critiques. **Elles prouvent qu’il n’y a pas d’intermédiaire, pas qui est la personne** : un imposteur a lui aussi un numéro de sécurité parfaitement valide. L’identité s’établit à part (rencontre, appel vidéo avec quelqu’un que tu connais déjà, question convenue).

## 25.7 Compromission des endpoints

Le chiffrement E2EE ne sauve pas un appareil compromis. Si ton téléphone est infecté par Pegasus, l’attaquant lit Signal en clair après déchiffrement local — comme toi.

C’est pourquoi la sécurité des appareils (Ch 14-15) et la détection de compromission (Ch 33) priment sur le choix de la messagerie. Une messagerie parfaitement chiffrée sur un téléphone compromis = aucune protection.

## 25.8 Ce qui reste après suppression

« Message supprimé » veut dire : effacé de l’application. Le système d’exploitation a pu en faire des copies, que l’application ne contrôle pas. C’est la source la plus courante de messages retrouvés.

**Cas 1 : le cache des notifications.** Au procès d’un attentat jugé au Texas, au printemps 2026, le FBI a produit des messages Signal lus sur un iPhone **alors que l’application avait été désinstallée**. Ils venaient de la base des notifications d’iOS, où leur texte avait été copié à l’arrivée[^notif-2]. Seuls des messages **reçus** y figuraient : un message envoyé ne crée pas de notification chez son auteur. Apple a corrigé le 22 avril 2026 un défaut qui conservait des notifications pourtant marquées comme supprimées (CVE-2026-28950, iOS 26.4.2 et 18.7.8)[^notifapple-2].

- Le chiffrement de Signal n’a pas été cassé : le message était déjà déchiffré, puis recopié par le système.
- La mise à jour ne suffit pas. Il faut empêcher le texte d’entrer dans la notification : **Signal > Paramètres > Notifications > Contenu > « Aucun nom ni contenu »**.
- Le réglage iOS « Afficher les aperçus : jamais » cache le texte à l’écran ; ne compte pas sur lui pour l’écriture en base.
- **Ton correspondant doit le faire aussi** : ce sont tes messages qui sont dans **ses** notifications.

**Cas 2 : la notification passe par Apple ou Google.** Pour réveiller une application, le serveur envoie un signal *push* par Apple ou Google. Une messagerie sérieuse n’y met pas de texte. Mais ces entreprises savent quel appareil a reçu un signal, de quelle application et quand, et relient ce jeton à un compte. Elles ont reçu des centaines de demandes d’autorités à ce sujet[^push]. Sur GrapheneOS sans services Google, Signal garde sa propre connexion et évite ce circuit.

**Les autres copies à connaître** :

| Où | Ce qui reste | Parade |
|---|---|---|
| Sauvegarde de l’appareil | L’historique tel qu’il était à la date de la sauvegarde | Exclure la messagerie, chiffrer la sauvegarde |
| Ordinateur relié (Signal Desktop, WhatsApp Web) | Une copie complète, sur une machine souvent moins protégée | Ne pas relier d’ordinateur pour un compte sensible |
| Capture d’écran automatique (Recall) et copie d’écran | Le message affiché | Désactiver Recall ; Signal bloque les captures par défaut sous Windows |
| Montre connectée, voiture, assistant vocal | Le texte lu ou affiché | Dissocier, refuser l’accès aux messages |
| Clavier | Mots appris, presse-papiers synchronisé | Clavier incognito, pas de synchronisation |
| Pièce jointe enregistrée | La photo dans la galerie, puis dans le cloud | Couper l’enregistrement automatique |
| Message cité dans une réponse | Le texte d’origine, avec la durée de vie de la réponse | Ne pas citer un message sensible |
| Journaux du système | Quelle application, à quelle heure, avec quel contact | Appareil séparé (Ch 15.14) |

**Cas 3 : les accusés de remise.** Des chercheurs de Vienne ont montré qu’on peut envoyer à un numéro WhatsApp ou Signal des messages techniques **invisibles**, puis déduire des délais de réponse si l’écran est allumé, si la personne est chez elle, combien d’appareils elle possède[^careless]. Un outil public existe depuis décembre 2025. Le double « ✓ » de remise ne se désactive pas. Parades partielles : cacher son numéro (Signal), « Bloquer les messages de comptes inconnus » (WhatsApp > Confidentialité > Paramètres avancés).

## 25.9 Renvoi croisé

Ce chapitre s’en tient aux propriétés utiles pour choisir des outils de communication. Pour approfondir le rôle des certificats et des autorités de confiance, voir le cours [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md).

[^notif-2]: 9to5Mac, [FBI used iPhone notification data to retrieve deleted Signal messages](https://9to5mac.com/2026/04/09/fbi-used-iphone-notification-data-to-retrieve-deleted-signal-messages/), 9 avril 2026 ; EFF, [How push notifications can betray your privacy](https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it), avril 2026.
[^notifapple-2]: Apple, [bulletin de sécurité d’iOS 26.4.2](https://support.apple.com/en-us/127002), 22 avril 2026.
[^push]: EFF, [How push notifications can betray your privacy](https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it), avril 2026 ; ACS, [Apple hands Australian notification data to law enforcement](https://ia.acs.org.au/article/2026/apple-hands-australian-notification-data-to-law-enforcement.html), 2026.
[^careless]: Gegenhuber et al., [Careless Whisper](https://arxiv.org/abs/2411.11194), 2024.

-----
