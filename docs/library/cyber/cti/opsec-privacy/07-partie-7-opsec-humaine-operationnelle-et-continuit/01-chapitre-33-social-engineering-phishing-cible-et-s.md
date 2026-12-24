---
title: Chapitre 33 — Social engineering, phishing ciblé et spyware mercenaire
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 7 — OPSEC humaine, opérationnelle et continuité
  - index.md
---

> **Niveau de posture (cf. Ch 2.6)** : la vigilance phishing concerne **tous les niveaux** (le phishing est l’attaque la plus statistiquement probable, indépendamment du profil). Lockdown Mode iOS, GrapheneOS et reboot quotidien relèvent du **Niveau 2** quand un indicateur de ciblage existe (publication sensible, contexte politique, threat notification reçue). MVT et iVerify systématiques, audit forensique périodique, plan de réponse spyware = **Niveau 3** réservé aux cibles documentées (journalistes investigation actuelle, opposants politiques, défenseurs droits humains exposés).

> **Note critique** : ne pas se dimensionner au Niveau 3 par fascination ou anxiété. Recevoir une vraie notification de menace d’Apple, de Google ou de Meta est rare. Apple parle d’alertes de **haute confiance**, sans certitude absolue ; à prendre au sérieux à chaque fois. Si tu n’en as jamais reçu et que ton profil ne correspond pas aux cibles documentées par Citizen Lab et Amnesty Security Lab, ton temps est mieux investi sur N1 et N2.

## 33.1 Pourquoi l’humain reste le maillon faible

La cryptographie moderne tient. Les protocoles aussi. Ce qui se casse, c’est l’humain : il clique sur le lien, il fait confiance à la voix au téléphone, il branche la clé USB trouvée au sol, il déverrouille son téléphone parce qu’il a peur de manquer un appel important. Les attaquants sérieux investissent dans l’ingénierie sociale parce qu’elle est *plus rentable* que les exploits techniques.

## 33.2 Phishing : taxonomie

- **Phishing de masse** : email générique envoyé à des millions. Faible taux de succès individuel mais volume.
- **Spear phishing** : message ciblé, personnalisé avec OSINT préalable (nom du destinataire, contexte professionnel, vocabulaire interne). Beaucoup plus efficace.
- **Whaling** : spear phishing visant un cadre supérieur ou une personne haut placée. Effets de levier importants (autorisation de virement, ouverture d’accès).
- **Smishing** : phishing par SMS. En croissance avec faux livreurs, fausses banques, faux opérateurs.
- **Vishing** : phishing vocal. Le téléphone légitime l’autorité ressentie.
- **Quishing** : phishing par QR code. Affichage en lieu public d’un QR qui pointe vers site malveillant.
- **ClickFix** : une page affiche un faux contrôle « prouvez que vous êtes humain » et demande de coller une commande dans la fenêtre Exécuter ou le Terminal. C’est **toi** qui installes le logiciel voleur. Premier vecteur observé dans le navigateur en 2026 selon Push Security, environ la moitié des détections du deuxième trimestre[^clickfix]. Aucun site légitime ne demande cela.
- **Prise de compte de messagerie** : faux support Signal ou WhatsApp, QR code qui relie un appareil (Ch 26.2).
- **Code d’appareil et consentement d’application** : la page de connexion est la vraie, c’est l’autorisation accordée qui est piégée (Ch 29.10).
- **Faux recruteur, fausse visio** : test technique à télécharger, ou « mise à jour » du logiciel de réunion.

## 33.3 BEC : Business Email Compromise

Variante professionnelle. Un attaquant compromet (ou usurpe) le compte d’un dirigeant. Envoie au comptable une demande de virement urgent, plausible, semblant venir du DG. Le comptable exécute. Pertes annuelles mondiales : milliards.

Mitigation : procédures internes exigent confirmation par canal séparé (téléphone interne, en personne) pour tout virement au-dessus d’un seuil. Formation systématique. SPF, DKIM et DMARC bloquent l’usurpation du domaine, **pas** un vrai compte piraté : un message envoyé depuis la boîte réelle du directeur passe tous les contrôles.

## 33.4 Reconnaissance préalable et OSINT offensif

Avant un spear phishing sérieux, l’attaquant a typiquement passé heures voire jours sur ta présence publique : LinkedIn, X, articles, slides de conférences, contributions GitHub, mentions dans la presse. Il connaît tes collègues, ton vocabulaire, tes projets en cours.

Conséquence : ta réduction d’empreinte publique (Ch 5-8) est *aussi* une mesure anti-phishing structurelle.

## 33.5 Indicateurs et détection

À l’œil :

- **Domaine légèrement modifié** : `proton-mail.com` au lieu de `proton.me`, `microsoft0nline.com` au lieu de `microsoft.com`. Survoler les liens, lire l’URL réelle. Se lit de droite à gauche à partir du premier `/` : dans `proton.me.connexion-aide.com`, le site est `connexion-aide.com`.
- **Sense d’urgence artificielle** : « action immédiate requise », « votre compte sera suspendu dans 24h ».
- **Émotion stimulée** : peur (« sécurité compromise »), curiosité (« document confidentiel pour vous »), cupidité (« vous avez gagné »), serviabilité (« j’ai besoin d’aide »).
- **Demande inhabituelle** : action que tu ne ferais normalement pas dans ce contexte.
- **Canal inhabituel** : ton patron ne t’envoie jamais des emails à 22h pour des virements urgents.

**Le meilleur détecteur n’est pas l’œil.** Les textes générés par IA n’ont plus de fautes. Trois réflexes mécaniques marchent mieux : ouvrir le site soi-même au lieu de cliquer ; écouter le gestionnaire de mots de passe quand il ne propose rien ; rappeler sur un numéro déjà connu.

Au-delà :

- **Vérification du sender** : analyser les en-têtes complets (Received, Authentication-Results).
- **Vérification du domaine** : date de création du domaine (RDAP, successeur de `whois`) (un domaine créé hier est suspect).
- **Bac à sable** pour pièces jointes (Ch 16).

## 33.6 Spyware mercenaire : Pegasus, Predator, Graphite

**Pegasus (NSO Group)** : spyware iOS/Android le plus documenté. NSO est passé sous contrôle d’investisseurs américains fin 2025 et reste sur la liste noire du département du Commerce ; la justice américaine lui interdit de viser WhatsApp, l’appel est en cours. Capacités révélées par Citizen Lab, Amnesty Security Lab : exfiltration complète (messages, photos, contacts, localisation), activation du micro et de la caméra, contournement du chiffrement E2EE (lecture après déchiffrement local).

Vecteurs documentés :

- **Zero-click iMessage** (FORCEDENTRY, 2021) : exploit envoyé en iMessage qui s’exécute sans interaction. Patch Apple ultérieur.
- **Zero-click WhatsApp** (2019) : appel WhatsApp qui infecte même sans décrocher.
- **One-click via lien** : SMS contenant un lien qui exploite WebKit.
- **Réseau** : injection via opérateur cellulaire compromis.
- **Zero-click par image** : un fichier image piégé, traité automatiquement par le téléphone (Paragon contre des journalistes européens, CVE-2025-43200, corrigée dans iOS 18.3.1).
- **Publicité piégée** : l’affichage d’une bannière choisie pour la cible suffit, sans clic. Décrit dans les documents d’Intellexa ayant fuité, et chez d’autres vendeurs en 2026.
- **Site compromis** (*watering hole*) : la cible visite un site d’actualité ou d’association qu’elle fréquente déjà.
- **Accès physique** : téléphone retenu à un contrôle, déverrouillé par un outil forensique, puis infecté. Documenté par Amnesty en **Serbie** (logiciel NoviSpy).

**Predator (Intellexa / Cytrox)** : conçu à l’origine par une société de Macédoine du Nord, vendu par un groupe d’entreprises passé par la Grèce, l’Irlande et la Hongrie. Déploiement documenté en Grèce, en Égypte, au Vietnam, à Madagascar, au Soudan. Une condamnation de première instance a été prononcée en Grèce en 2026 ; appel en cours.

**Graphite (Paragon Solutions)** : vise surtout l’accès aux messageries. WhatsApp a averti environ 90 personnes le 31 janvier 2025, dont des journalistes et militants en Italie. Première preuve technique sur iPhone publiée en juin 2025 par le Citizen Lab[^paragon-2] ; un nouveau cas, un dirigeant de l’opposition thaïlandaise, en décembre 2026.

**Autres vendeurs** : Candiru, toujours actif ; QuaDream, fermé en 2023.

**Ce qui a changé en 2026 : la diffusion au-delà des États.** Des chaînes d’attaque iOS complètes, attribuées à l’origine à des vendeurs ou à des services, ont circulé et ont été réutilisées en masse par des groupes criminels et étatiques (familles **Coruna** et **DarkSword**). Elles visent les iPhone **non à jour**, par simple visite d’un site. Le spyware n’est donc plus seulement l’affaire de quelques cibles : la mise à jour immédiate protège tout le monde de ces versions recyclées.

**Cibles documentées 2020-2025** : journalistes, proches de Jamal Khashoggi avant et après son assassinat, activistes (Forbidden Stories Pegasus Project), avocats, opposants politiques, proches de cibles. Cas confirmés sur 6 continents.

## 33.7 Lockdown Mode, GrapheneOS, durcissement

**Lockdown Mode iOS** (cf. Ch 15) désactive des fonctionnalités spécifiquement exploitées par les spyware mercenaires. Le Citizen Lab a documenté des tentatives bloquées par ce mode dès 2023, et Apple disait en mars 2026 n’en connaître aucun contournement réussi par un spyware mercenaire. Pour HVT : activation systématique. Équivalents : Protection avancée d’Android, paramètres stricts de WhatsApp.

**GrapheneOS** : durcissement du noyau et de la mémoire, bac à sable renforcé, attestation. N’élimine pas le risque mais relève la barre.

**Reboot quotidien** : beaucoup de ces implants ne survivent pas au redémarrage. L’attaquant doit recommencer, donc prendre un nouveau risque d’être vu.

## 33.8 Détection : MVT, iVerify, notifications plateformes

- **MVT (Mobile Verification Toolkit)** : développé et maintenu par *Amnesty Security Lab*, open source (https://github.com/mvt-project/mvt). Analyse les sauvegardes locales et les fichiers *sysdiagnose* d’iPhone, et les relevés Android (faits avec l’outil compagnon **AndroidQF**, sans root) pour détecter des indicateurs de compromission (IOCs) Pegasus, Predator, Graphite, QuaDream et d’autres familles documentées. Plus efficace en post-mortem (sur un appareil suspecté) qu’en temps réel. Les IOCs sont publiés et mis à jour par Amnesty et Citizen Lab à mesure de leurs investigations.

    *Limites* : MVT détecte les IOCs *connus*. Une variante neuve d’un spyware mercenaire peut ne pas être détectée. L’absence de détection ne prouve pas l’absence d’infection. Les confirmations publiées reposent sur l’analyse d’un laboratoire (Amnesty, Citizen Lab), avec des indicateurs qui ne sont pas tous publics. Un résultat négatif chez soi n’est donc pas un feu vert.

    *Workflow typique* : sauvegarde locale de l’iPhone sur ordinateur, **avec** chiffrement activé (elle contient plus de données, et MVT sait la déchiffrer avec le mot de passe), analyse contre les indicateurs, rapport. À confier de préférence à une personne formée : les faux positifs sont fréquents.

    *Les traces à préserver* : sur iPhone, un **sysdiagnose** (appui bref et simultané sur les deux boutons de volume et le bouton latéral) contient `shutdown.log`, où des processus de spyware ont laissé leur nom. iOS 26.0 et 26.1 écrasaient ce journal à chaque redémarrage ; Apple l’a rétabli dans iOS 26.2[^shutdown]. Sur Android 16, le **journal d’intrusion** de la Protection avancée joue ce rôle, s’il a été activé avant.

- **iVerify** : outil commercial développé par *Trail of Bits* puis par une équipe dédiée. Application iOS / Android. Heuristiques pour détecter spywares connus, audit de la posture de sécurité de l’appareil (versions à jour, Lockdown Mode actif, services à risque), alertes en cas d’anomalie. Pratique au quotidien pour profils HVT — c’est un complément de MVT, pas un substitut. Version grand public payante à bas prix, version professionnelle, programmes pour journalistes et ONG.
- **Notifications plateformes** :
    - **Apple** : depuis 2021, dans plus de 150 pays. L’alerte arrive par e-mail et iMessage, et s’affiche **en haut de la page account.apple.com** après connexion ; depuis 2026, aussi sur l’écran verrouillé et dans Réglages[^applemenace]. Apple ne nomme pas l’attaquant.
    - **Reconnaître une fausse** : la vraie ne demande jamais de cliquer sur un lien, d’installer une application, ni de donner un mot de passe ou un code. **Vérifier en tapant soi-même account.apple.com.**
    - **Google** (équipe Threat Intelligence) envoie des notifications équivalentes sur Gmail et Workspace pour ciblage par acteurs étatiques.
    - **Meta** alerte via WhatsApp dans les cas de zero-click exploit (cas Paragon Graphite, janvier 2025 : ~90 utilisateurs notifiés dans plusieurs pays dont l’Italie).
    - **Si tu reçois une telle notification** : prends-la au sérieux. C’est rare. Application immédiate de la procédure 33.9.

## 33.9 Procédure post-compromission suspectée

1. **Prendre conseil avant de toucher à l’appareil**, depuis un **autre** téléphone : Digital Security Helpline d’Access Now (`help@accessnow.org`, gratuite, jour et nuit, pour journalistes, militants et ONG), Amnesty Security Lab, Citizen Lab. Reporters sans frontières a aussi un laboratoire d’analyse, à Berlin.
1. **Ne pas redémarrer, ne pas réinitialiser, ne pas mettre à jour** avant leur avis : ces gestes effacent des traces. L’éloigner des conversations sensibles et ne plus rien y taper.
1. **Couper le réseau** (mode avion, Wi-Fi et Bluetooth coupés) si l’analyste le conseille. Cela arrête l’exfiltration, mais prévient aussi l’opérateur du spyware.
1. **Relevé** : sauvegarde locale **chiffrée** (application Appareils Apple, Finder, ou `idevicebackup2`) et sysdiagnose. Les copier hors de l’ordinateur habituel.
1. **Si aucun spécialiste n’est joignable et que le danger est immédiat** : faire le relevé, puis éteindre l’appareil. Ta sécurité passe avant la preuve.
1. **En attendant analyse** : appareil neuf, **sans restaurer l’ancienne sauvegarde**, mode Isolement activé, comptes audités, mots de passe renouvelés depuis cet appareil. Prévenir les personnes avec qui tu échangeais : elles sont exposées elles aussi.
1. **Long terme** : changement de modèle de menace, formation, montée en posture.

## 33.10 *Fil rouge* — Anya reçoit une notification Apple

Anya V. reçoit une notification de menace d’Apple. Elle ne clique sur rien. Elle :

1. Tape elle-même account.apple.com depuis son ordinateur : la bannière y figure, l’alerte est authentique.
1. Écrit à la Digital Security Helpline depuis un autre appareil, pose l’iPhone dans une autre pièce et n’y touche plus.
1. Sur leurs instructions, fait un sysdiagnose et une sauvegarde locale chiffrée, transmis pour analyse.
1. Diagnostic au bout de dix jours : traces compatibles avec Predator, par un lien ouvert deux semaines plus tôt.
1. Entre-temps, elle a pris un téléphone neuf, sans restaurer de sauvegarde, renouvelé ses accès, et prévenu ses contacts.
1. Rend l’affaire publique, avec l’accord des analystes : la publicité protège, et aide d’autres cibles à se reconnaître.

[^clickfix]: Push Security, [Browser threat landscape, mid-year update](https://pushsecurity.com/blog/browser-threat-landscape-mid-year-update-2026), 2026.
[^paragon-2]: Citizen Lab, [First forensic confirmation of Paragon’s iOS mercenary spyware](https://citizenlab.ca/research/first-forensic-confirmation-of-paragons-ios-mercenary-spyware-finds-journalists-targeted/), juin 2025.
[^shutdown]: CyberInsider, [Apple restores spyware detection artifact in iOS 26.2](https://cyberinsider.com/apple-restores-spyware-detection-artifact-in-ios-26-2-after-backlash/), 2025.
[^applemenace]: Apple, [À propos des notifications de menace d’Apple](https://support.apple.com/en-us/102174), août 2026.

-----
