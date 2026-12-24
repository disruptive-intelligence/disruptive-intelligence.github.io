---
title: 'Chapitre 15 — Mobile : iOS durci, Android, GrapheneOS'
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 3 — Sécurité matérielle, racine de confiance et isolation
  - index.md
---

> **Niveau de posture (cf. Ch 2.6)** : iPhone à jour + ADP + permissions auditées + reboot hebdomadaire = **Niveau 1**. iPhone + mode Isolement + reboot quotidien + vérification de clé de contact, *ou* Android avec Protection avancée, *ou* GrapheneOS sur Pixel dédié avec profils = **Niveau 2**. GrapheneOS avec profils stricts, USB coupé écran verrouillé, redémarrage automatique court et relevés réguliers pour analyse = **Niveau 3**.

## 15.1 Le constat brutal

Le smartphone est, pour la plupart des gens, le plus gros risque privacy. Il contient :

- L’historique de localisation continu.
- Les contacts et leurs métadonnées de communication.
- Les photos avec EXIF.
- Les comptes bancaires et messageries.
- La biométrie (empreinte, visage).
- Le microphone et la caméra (potentiellement actifs).

Aucun durcissement ne compense l’usage d’un smartphone non sécurisé pour des activités sensibles. Le choix de la plateforme et de sa configuration est plus important que l’ordinateur.

## 15.2 Identifiants mobiles

- **IMEI** : identifiant matériel du téléphone, transmis à chaque connexion cellulaire.
- **IMSI** : identifiant de la SIM, transmis au réseau en 2G, 3G et 4G lors de certains échanges (les IMSI-catchers le provoquent). Une vraie 5G « autonome » le chiffre ; elle reste minoritaire.
- **Numéro de téléphone** : visible à chaque appel/SMS.
- **eSIM** : équivalent fonctionnel à SIM physique, gérée logiciellement.
- **Wi-Fi MAC, BT MAC** : adresses uniques, randomisées sur les OS modernes (Ch 22).
- **Advertising ID** (IDFA iOS, AAID Android) : à couper.
    - iPhone : Réglages > Confidentialité et sécurité > Suivi > désactiver « Autoriser les demandes de suivi des apps » ; puis Publicité Apple > désactiver les annonces personnalisées.
    - Android : Paramètres > Sécurité et confidentialité > Annonces > **Supprimer l’identifiant publicitaire**.

Les identifiants publicitaires mobiles — IDFA sur iOS, AAID sur Android, plus généralement MAID — ne doivent pas être vus comme de simples paramètres marketing. Dans l’écosystème publicitaire, ils peuvent servir de pivots de corrélation entre applications, lieux, horaires et comportements. Dans une logique ADINT, un identifiant publicitaire peut devenir un quasi-identifiant de renseignement : il ne donne pas directement le nom civil de la personne, mais permet souvent de la réidentifier par ses routines, ses lieux de vie, ses lieux de travail et ses déplacements récurrents.

À côté des identifiants publicitaires fournis par l’OS, il faut également surveiller les initiatives d’identification publicitaire portées par les opérateurs télécoms. Des systèmes comme Utiq, créé par de grands opérateurs européens et activé sur certains sites après consentement, illustrent une tendance post-cookie : exploiter des signaux opérateur et des jetons pseudonymes pour permettre du ciblage publicitaire sans s’appuyer uniquement sur les cookies tiers ou les identifiants publicitaires classiques. Pour l’OPSEC, cela confirme qu’un téléphone personnel connecté à son abonnement mobile habituel reste un fort pivot de corrélation.

Pour un téléphone sensible, la règle est simple : moins il contient d’applications financées par la publicité, moins il émet de signaux exploitables. Un téléphone destiné à une manifestation, un rendez-vous source, une mission terrain ou une réunion confidentielle ne devrait pas contenir d’applications grand public à SDK publicitaires.

**Meta et Yandex, 2025 : le bac à sable contourné.** Des chercheurs ont montré que les applications Facebook, Instagram et Yandex sur Android écoutaient un port local du téléphone, et que leurs traceurs présents sur des millions de sites web leur transmettaient l’identité de la visite[^localhost]. La navigation privée, l’effacement des cookies et le VPN n’y changeaient rien. Meta a arrêté après la publication. Conclusion : **l’application installée est un risque pour tout le téléphone**. Utilise le site web depuis un navigateur, ou un profil séparé.

## 15.3 Téléphone personnel et lieux sensibles

Pour un profil exposé, le téléphone personnel ne doit pas être considéré comme un simple outil de communication. C’est un capteur permanent : localisation, Wi-Fi, Bluetooth, identifiants publicitaires, applications installées, SDK tiers, comptes personnels, habitudes de déplacement.

Dans un lieu sensible — base militaire, site industriel critique, réunion confidentielle, rendez-vous source, manifestation à risque, cabinet d’avocat, rédaction, ambassade, centrale nucléaire, site de défense — le téléphone personnel peut créer une fuite sans aucune compromission technique. Il suffit qu’une application collecte de la localisation ou qu’un identifiant publicitaire soit réobservé à plusieurs reprises pour reconstruire une routine.

Règle pratique : plus le lieu est sensible, plus l’appareil doit être minimaliste. Pour les usages critiques, préférer un téléphone dédié, sans compte personnel, sans applications publicitaires, avec localisation strictement limitée, identifiant publicitaire désactivé ou réinitialisé, et applications installées selon une logique de liste blanche.

## 15.4 Localisation

Cinq sources, agrégées :

- **GPS** : précision 5-10 m.
- **Wi-Fi** : géolocalisation par triangulation des SSID environnants (bases Google, Apple, Skyhook).
- **Bluetooth/BLE** : beacons commerciaux dans les magasins, AirTags.
- **Cellulaire** : antennes-relais, de quelques dizaines à quelques centaines de mètres en ville, plusieurs kilomètres à la campagne. L’opérateur peut aussi demander au téléphone sa position GPS (protocoles prévus pour les secours). Depuis iOS 26.3, certains iPhone à modem Apple peuvent limiter la précision donnée au réseau, si l’opérateur le prend en charge.
- **Magnétomètre, baromètre** : utilisés pour étage dans bâtiment.

Désactiver le « Service de localisation » d’un cran n’éteint pas les couches passives. Wi-Fi et Bluetooth peuvent renseigner sur ta position même avec GPS coupé.

## 15.5 iOS comme baseline

**Code long** : 6 chiffres minimum, 8 à 10 chiffres ou alphanumérique idéalement. Attention aux codes « personnels » : dates, répétitions et motifs du clavier sont testés en premier, et des modèles d’IA savent désormais classer les codes les plus probables pour une personne donnée. Face ID/Touch ID = confort, mais peut être utilisé de force. Quand tu tapes ton code en public, on peut te filmer : la biométrie protège mieux dans le métro, le code protège mieux en garde à vue.

**Mode Isolement** (*Lockdown Mode*, iOS 16 et plus) : ferme les portes utilisées par les spyware mercenaires. Effets concrets[^lockdown] :

- Messages : la plupart des pièces jointes et les aperçus de liens sont bloqués ;
- Safari : technologies web complexes désactivées (compilation JavaScript à la volée, certaines polices et images) ;
- FaceTime : appels entrants bloqués si tu n’as jamais appelé la personne ;
- réseau : 2G et 3G coupées, pas de connexion automatique aux Wi-Fi non sécurisés ;
- accessoires et ordinateurs : connexion seulement appareil déverrouillé ;
- aucun profil de configuration ni inscription dans une gestion de flotte (MDM) ;
- photos partagées sans leur position.

Apple disait en mars 2026 ne connaître **aucune** attaque réussie de spyware mercenaire sur un appareil où ce mode était actif[^lockok]. À activer pour les HVT (journalistes, dissidents, lanceurs d’alerte, avocats sensibles), sur **chaque** appareil Apple. On peut exclure un site ou une application précise plutôt que de tout désactiver.

**Matériel** : les iPhone 17 et suivants ajoutent une protection matérielle permanente de la mémoire (*Memory Integrity Enforcement*), qui rend nettement plus chères les failles utilisées par ces outils. Sur Pixel 8 et suivants, l’équivalent (MTE) existe : GrapheneOS l’active par défaut, Android avec la Protection avancée.

**Écran verrouillé** : Réglages > Face ID et code > « Autoriser l’accès en mode verrouillé » : désactiver au minimum le centre de contrôle (qui permet de couper le réseau à un voleur), les accessoires USB, Siri, le retour d’appel et Cartes.

**Notifications, le réglage le plus rentable.** Réglages > Notifications > Afficher les aperçus > **Jamais** (ou « Si déverrouillé »). Puis, **dans chaque messagerie**, choisir de n’afficher ni le nom ni le contenu : c’est ce second réglage qui empêche le texte d’entrer dans la base des notifications du système (Ch 25).

**Protection en cas de vol** : Réglages > Face ID et code. Elle impose Face ID, sans repli par le code, pour voir les mots de passe, et un délai d’une heure pour changer le mot de passe du compte Apple hors des lieux familiers. Choisir « Toujours » plutôt que « En dehors des lieux connus ».

**Rapport de confidentialité des apps** : Réglages > Confidentialité et sécurité. Il montre quelles applications ont lu la position, le micro ou les contacts, et quels domaines elles contactent.

**iCloud** : ADP activée (cf. 15.6).

**Permissions** : audit Réglages → Confidentialité → revue par catégorie (Localisation, Contacts, Photos, Micro, Caméra, Suivi). Le « Tracking » d’apps (ATT) est désactivable globalement.

## 15.6 Advanced Data Protection iCloud

ADP, depuis fin 2022 (US) et étendu mondialement en 2023, bascule en chiffrement de bout en bout les catégories suivantes :

- iCloud Drive
- Photos
- Sauvegardes iCloud de l’appareil, donc aussi la copie de Messages qu’elles contiennent. Sans ADP, Apple détient la clé de ces sauvegardes : c’est la voie classique pour lire des iMessage sans toucher au téléphone. La sauvegarde WhatsApp, elle, se chiffre par le réglage propre à WhatsApp
- Notes, Rappels
- Signets et historique Safari
- Mémos vocaux
- et plusieurs autres catégories (Apple liste précisément sur https://support.apple.com)

**Important — ce qui reste NON chiffré de bout en bout, même avec ADP activé** : iCloud Mail, Contacts iCloud, et Calendrier iCloud restent accessibles à Apple. Apple le documente explicitement : ces trois services utilisent des standards d’interopérabilité (SMTP/IMAP pour Mail, CalDAV/CardDAV pour Calendrier et Contacts) qui imposent que les serveurs Apple traitent les contenus en clair pour pouvoir communiquer avec les autres fournisseurs et appareils tiers. Si la confidentialité de Mail, Contacts ou Calendrier est critique, il faut soit utiliser un autre fournisseur (Proton Mail, Proton Contacts, Proton Calendar), soit accepter que ces données restent visibles à Apple et exposées en cas de réquisition judiciaire.

**Conditions d’activation** : tous tes appareils Apple doivent être sur une version récente (iOS 16.2+, macOS 13.1+). Une clé de récupération doit être conservée (sinon perte totale des données ADP en cas d’oubli du code d’appareil et impossibilité d’utiliser un appareil de confiance). Apple ne peut plus aider à la récupération une fois ADP activé — c’est l’objet même du dispositif.

**Ce qu’ADP ne chiffre pas non plus** : des métadonnées (dates, tailles, sommes de contrôle de fichiers), et les documents partagés avec quelqu’un qui n’a pas ADP ou en collaboration iWork.

**Le cas britannique.** ADP a été retirée au Royaume-Uni en février 2025, après un ordre secret du gouvernement réclamant un accès. Le 19 novembre 2026, le tribunal compétent a obligé le gouvernement à reconnaître l’existence de cet ordre, sans se prononcer encore sur sa légalité[^ukadp]. Un compte créé ailleurs n’est pas touché, mais l’exemple montre qu’une protection peut disparaître **par décision politique** : garde une copie locale chiffrée de l’essentiel.

## 15.7 Android stock vs OEM

Android **AOSP** (Android Open Source Project) : propre, mais aucun OEM ne livre AOSP pur.

**Google Pixel + Android stock** : meilleure version d’Android pour mises à jour rapides, sécurité, mais entièrement intégré aux services Google.

**Samsung, Xiaomi, Oppo, Vivo, Huawei…** : surcouches OEM avec collecte propre, télémétrie additionnelle, apps préinstallées. Mises à jour de sécurité variables. Pour les Chinois (Xiaomi, Oppo, Vivo, Honor, Huawei) : préoccupations spécifiques liées à la juridiction d’origine et à des cas documentés de collecte excessive.

**Protection avancée d’Android** (Android 16 et plus) : l’équivalent du mode Isolement, en un seul interrupteur[^aapm]. Paramètres > Sécurité et confidentialité > Protection avancée > **Protection de l’appareil**. Elle regroupe notamment :

- le blocage des applications installées hors magasin ;
- le blocage des nouvelles connexions USB quand l’écran est verrouillé ;
- le redémarrage après inactivité, le refus de la 2G, le Wi-Fi non sécurisé évité ;
- la protection matérielle de la mémoire sur les modèles compatibles ;
- en option (« fonctions expert »), le **journal d’intrusion** : une trace chiffrée des événements de sécurité, gardée dans ton compte Google et inaccessible à un spyware qui effacerait le téléphone. À activer **avant** un incident ; c’est lui qui permettra l’analyse.

**Espace privé** (Android 15 et plus) : une zone à code séparé pour des applications cachées. Utile contre un proche curieux, pas contre une extraction forensique.

## 15.8 GrapheneOS

**Philosophie** : OS Android dégooglisé, durci, focalisé privacy et sécurité. Développement actif, mise à jour rapide des patches Android upstream.

**Caractéristiques** :

- Hardening kernel et userspace.
- Sandboxed Google Play : les services Google Play installés dans une sandbox utilisateur normale, pas en privilégié système. Tu peux utiliser des apps qui en dépendent sans donner à Google les privilèges habituels.
- **Profils utilisateurs** : isolation forte entre profils. Idéal pour séparer pro/perso/sensible.
- **Storage Scopes** : permission granulaire « cette app peut accéder à *ce dossier* seulement », alternative à « toutes les photos ».
- **Contact Scopes** : équivalent pour les contacts.
- **Network permission** : un toggle pour empêcher une app d’accéder au réseau, indépendamment du fait qu’elle le demande.
- **Port USB-C** : par défaut, charge seule dès que l’écran est verrouillé. Le port peut être coupé entièrement.
- **Redémarrage automatique** après 18 heures sans déverrouillage, réglable à partir de 10 minutes.
- **Code de contrainte** (*duress*) : un second code qui efface définitivement l’appareil et ses eSIM dès qu’il est tapé. Connais ses conséquences : l’utiliser devant un enquêteur peut constituer une destruction de preuve.
- **Empreinte + code** : l’empreinte seule ne suffit plus, il faut un petit code en plus. On garde ainsi une vraie phrase de passe au démarrage.
- **Mode 4G seulement** : supprime la 2G, la 3G et la 5G, donc une grande partie de la surface radio.
- Protection matérielle de la mémoire (MTE) sur Pixel 8 et suivants.

Résultat mesurable : les documents commerciaux de Cellebrite qui ont fuité décrivent les Pixel sous GrapheneOS à jour comme inaccessibles en AFU, là où le même Pixel sous Android standard ne l’est pas[^nessuno-2].

- Verified Boot avec clés signées par GrapheneOS, attestable.

**Limites** :

- Matériel limité aux Pixel, avec prise en charge complète du **Pixel 6a au Pixel 10a** fin 2026 ; les Pixel 6 et 6 Pro sont en support prolongé, le Pixel 11 est encore expérimental. Un modèle Motorola compatible est annoncé pour 2027[^gos].
- Certaines applications (banque, administration) refusent de fonctionner, faute de certification Google.
- Pas de paiement sans contact par Google Wallet ; quelques banques proposent le leur.
- Android Auto fonctionne, avec une permission dédiée à accorder.

**Pour qui** : tous ceux qui veulent un mobile sérieusement durci et peuvent vivre avec les contraintes. Recommandé pour journalistes, activistes, dirigeants exposés, professionnels cyber.

## 15.9 CalyxOS, LineageOS (et le cas DivestOS)

- **CalyxOS** : alternative à GrapheneOS, philosophie similaire mais MicroG préinstallé (réimplémentation libre des Google Play Services). Moins de durcissement que GrapheneOS. Projet **interrompu** d’août 2025 à juillet 2026, sans mise à jour de sécurité pendant presque un an ; il a repris avec de nouvelles clés de signature, ce qui impose une réinstallation complète. Une ancienne installation n’est plus sûre. À ne pas choisir pour un profil exposé.
- **LineageOS** : Android communautaire générique. Pas focalisé sécurité, mais utile pour prolonger la vie d’appareils non supportés par OEM. Important : LineageOS sans signatures Verified Boot du constructeur réduit la sécurité matérielle. À utiliser pour des appareils secondaires non sensibles.
- **DivestOS** : fork LineageOS focalisé sécurité, supportait plus de modèles que GrapheneOS. **Le projet a annoncé son arrêt fin 2024**, le développeur principal ayant cessé la maintenance active. À ne plus utiliser comme recommandation pour un déploiement nouveau ; les utilisateurs existants doivent planifier une migration vers une plateforme maintenue (GrapheneOS si un Pixel est disponible, sinon un appareil récent sous le système du constructeur, à jour).

## 15.10 Choix matériel et support

Pour GrapheneOS, viser un **Pixel 8 ou plus récent** : protection matérielle de la mémoire et sept ans de mises à jour. Le Pixel 8a, le 9a et le 10a sont les meilleurs rapports prix/durée.

**Durée des mises à jour de sécurité** :

| Appareil | Support annoncé |
|---|---|
| Pixel 8 et suivants | 7 ans (Pixel 8 : octobre 2030 ; Pixel 8a : mai 2031) |
| Samsung Galaxy S24 et suivants | 7 ans |
| Samsung Galaxy S22 et S23 | 5 ans |
| iPhone | 5 ans garantis au minimum, 6 à 8 ans en pratique |
| Reste du marché | Dans l’Union européenne, 5 ans minimum pour les modèles mis en vente depuis juin 2025 |

Un téléphone sorti du support n’a pas « un peu moins » de sécurité : ses failles sont publiques et ne seront jamais corrigées.

## 15.11 Permissions et hygiène applicative

- **Claviers tiers** : SwiftKey, Gboard avec sync cloud → mauvaise idée pour usage sensible. Pour GrapheneOS : utiliser le clavier intégré, et retirer la permission réseau à tout autre clavier. Le **dictionnaire personnel** d’un clavier garde des mots tapés dans une messagerie chiffrée : couper l’apprentissage, ou activer le « clavier incognito » proposé par Signal sur Android.
- **Presse-papiers** : surveillance possible par apps en arrière-plan. iOS 14+ alerte. Android 12+ aussi. Vigilance.
- **Trackers dans applis** : la plupart des applis grand public en intègrent. Outil utile : **Exodus Privacy** (analyse des trackers d’une app).
- **Permissions à scopes** : sur GrapheneOS, Storage Scopes et Contact Scopes ; sur iOS, sélection de photos précises plutôt que photo library complète.

## 15.12 Séparation pro/perso/sensible

Sur GrapheneOS : profils utilisateurs distincts. Chaque profil a son propre espace, ses apps, ses comptes. Bascule par swipe down.

Sur iOS : pas de profils utilisateurs (limitation iOS persistante). Solution : appareils distincts pour usages sensibles, ou, pour un simple curieux, applications verrouillées par Face ID et dossier Masqué (iOS 18 et plus). Ni l’un ni l’autre ne résiste à qui a ton code.

## 15.13 Reboot quotidien

Beaucoup d’infections mobiles **ne survivent pas au redémarrage** : l’implant vit en mémoire et doit être réinstallé. L’attaquant doit alors réinfecter la cible, ce qui multiplie ses traces et son coût. Ce n’est pas une garantie : certains outils savent persister ou simuler un redémarrage, et une attaque sans clic peut être relancée aussitôt.

Le **redémarrage quotidien** (hebdomadaire pour les moins exposés) coûte une minute et apporte deux gains : effacer un implant non persistant, et repasser l’appareil en BFU. Le faire **le soir**, sans déverrouiller ensuite, laisse le téléphone dans son meilleur état toute la nuit.

> 🟥 **Exception.** Si tu soupçonnes une infection ou si tu viens de recevoir une notification de menace, ne redémarre pas et ne réinitialise pas tout de suite : fais d’abord un relevé (Ch 33).

## 15.14 Ce que le téléphone garde sur toi, et combien de temps

Supprimer un message ne supprime pas la trace de son existence. Un téléphone tient des journaux d’usage que seul un accès complet au système permet de lire, donc typiquement après une saisie. Des mesures faites en 2026 sur 39 appareils donnent des ordres de grandeur[^retention] :

| Trace | Ce qu’elle dit | Recul observé |
|---|---|---|
| iOS, base des interactions (`interactionC`) | Avec quels contacts tu as échangé, quand, par quelle application | Environ 24 semaines |
| iOS, applications au premier plan (Biome) | Quelle application était ouverte, à quelle heure | 4 semaines ou plus |
| iOS, journal d’usage (`knowledgeC`) | Écran, verrouillage, applications | Environ 4 semaines |
| iOS, journal système | Événements techniques détaillés | Quelques jours |
| Android, usage quotidien des applications | Application et durée | 10 jours |
| Android, historique des notifications | **Texte** des notifications, si la fonction est activée | 1 jour |
| Android, volumes réseau par application | Quelle application a transféré combien | 2 à 3 mois |

Ce qu’il faut en tirer :

- Une messagerie éphémère efface les **messages**, pas le fait que tu l’ouvrais tous les soirs à 22 h.
- Sur Android, laisser l’**historique des notifications** désactivé (Paramètres > Notifications > Historique).
- Un compartiment sensible mérite un **appareil** séparé, pas seulement une application : c’est le seul moyen de ne pas mélanger les journaux.
- Réinitialiser un appareil détruit les clés, donc ces journaux. À faire en fin de mission, jamais pour échapper à une procédure en cours.

## 15.15 *Fil rouge* — Léa migre vers Pixel 8a + GrapheneOS

Léa, après son audit, achète un Pixel 8a en magasin (en espèces, sans créer de compte client), flashe GrapheneOS le soir même, et configure :

- **Profil principal** : usage quotidien sans Google, Signal, Proton Mail, navigateur Vanadium.
- **Profil pro** : son compte journalistique, Slack rédaction, outils pros.
- **Profil enquête** : compartiment dédié, SimpleX, Tor Browser sur mobile, aucun compte personnel.

Elle conserve son iPhone perso pour la vie civile (banque, photos famille), avec ADP activée. Reboot quotidien le matin. Six semaines de transition pour s’habituer.

> 🟩 **À retenir de la Partie 3**
>
> - Hardware = racine de confiance. Tout ce qui suit en dépend.
> - Secure Boot + TPM = colonne vertébrale de la sécurité moderne. À activer, à comprendre, à mettre à jour.
> - FDE est indispensable, mais ne protège pas si l’appareil est saisi AFU.
> - Air gap : pour des secrets rares, pas pour le quotidien.
> - Mobile = plus gros risque privacy. iPhone durci ou GrapheneOS sont aujourd’hui les meilleurs choix.
> - Redémarrage quotidien : une minute, gain réel. Extinction complète avant une situation à risque.

[^localhost]: The Register, [Meta pauses mobile port tracking tech on Android](https://www.theregister.com/2025/06/03/meta_pauses_android_tracking_tech), juin 2025.
[^lockdown]: Apple, [À propos du mode Isolement](https://support.apple.com/en-us/105120).
[^lockok]: TechCrunch, [Apple made strides with iOS 26 security](https://techcrunch.com/2026/03/26/apple-made-strides-with-ios-26-security-but-leaked-hacking-tools-still-leave-millions-exposed-to-spyware-attacks/), mars 2026.
[^ukadp]: gHacks, [UK court forces government to confirm it ordered Apple to open iCloud encryption](https://www.ghacks.net/2026/11/20/uk-court-forces-government-to-confirm-it-ordered-apple-to-open-icloud-encryption/), 20 novembre 2026.
[^aapm]: Google, [Protection avancée sur Android](https://support.google.com/android/answer/16339980).
[^nessuno-2]: Osservatorio Nessuno, [Demystifying phone unlocking tools: a technical overview](https://osservatorionessuno.org/blog/2026/05/demystifying-phone-unlocking-tools-a-technical-overview/), mai 2026.
[^gos]: GrapheneOS, [FAQ, appareils pris en charge](https://grapheneos.org/faq#supported-devices) ; Android Authority, [Motorola Signature 27](https://www.androidauthority.com/grapheneos-motorola-signature-27-support-update-3741090/).
[^retention]: Addai et al., [Retention horizons of volatile stores in iOS and Android extractions](https://arxiv.org/abs/2611.10309), novembre 2026, prépublication non relue par les pairs ; 26 appareils Apple et 13 téléphones Android.

-----
