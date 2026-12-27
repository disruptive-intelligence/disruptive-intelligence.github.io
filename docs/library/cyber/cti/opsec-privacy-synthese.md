---
title: OPSEC & privacy — synthèse
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy — synthèse.md
format: synthese
resume: 'L''essentiel de l''OPSEC en une page : partir de l''observateur, casser les corrélations, choisir l''outil selon le besoin et ce qu''il ne résout pas.'
revue: '2026-12-27'
---

> Synthèse de mon cours [OPSEC & privacy](opsec-privacy/index.md), complétée par quelques références publiques (sources en fin de page). À jour en décembre 2026. Chaque partie renvoie au chapitre du cours qui la détaille.

## L'idée centrale

L'OPSEC consiste à identifier, contrôler et protéger les **indicateurs** qui, une fois recoupés, permettraient à un adversaire de déduire ce qu'on veut garder pour soi.[^1] Trois convictions traversent tout le cours :

1. **On se protège contre quelqu'un.** Pas d'anonymat absolu ni d'outil magique : la protection est probabiliste et dépend de l'adversaire.[^1]
2. **Les métadonnées comptent plus que le contenu.** Le chiffrement protège ce qui est dit, presque jamais qui parle à qui, quand et d'où.[^1]
3. **La défense coupe la corrélation, pas l'identification.** Empêcher qu'on identifie un élément est souvent impossible ; empêcher qu'on le relie aux autres, non.[^1]

## Cinq mots qu'on confond

Choisir le mauvais mot, c'est choisir le mauvais outil.[^1][^7]

| Notion | Ce que c'est | Échec typique |
|---|---|---|
| **Vie privée** | Décider qui sait quoi à mon sujet, selon le contexte | Un service garde plus de données que prévu |
| **Sécurité** | Protéger la confidentialité, l'intégrité et la disponibilité de ses actifs | Un compte bien protégé mais à mon nom : sûr, pas anonyme |
| **Pseudonymat** | Un nom de substitution **stable** | Un e-mail de récupération, un paiement, une photo ou un style d'écriture le relie à moi |
| **Anonymat** | Un observateur ne peut attribuer l'action à personne, pas même à un pseudonyme | Une connexion, une empreinte de navigateur ou un horaire réduit le groupe à une personne |
| **Secret** | Une information cachée activement, par son **contenu** | Le contenu est chiffré, mais les métadonnées révèlent la relation |

**Non-associabilité** (*unlinkability*) : deux actions ne peuvent pas être attribuées à la même personne. C'est souvent le vrai objectif, et ce que la compartimentation recherche.[^7]

## Commencer par l'observateur

Avant tout outil, cinq questions (cadre de l'EFF)[^2][^6] :

1. **Que veux-je protéger ?** — identité, comptes (l'e-mail principal concentre souvent les clés de tout le reste), données, appareils, relations, localisation, réputation.
2. **Contre qui ?** — sans inflation (« la NSA me vise ») ni déni (« je ne suis personne » : beaucoup d'attaques sont opportunistes ou viennent de proches).
3. **Avec quelle probabilité ?** — capacité × motivation.
4. **Quelles conséquences si j'échoue ?**
5. **Quelle difficulté suis-je prêt à accepter ?** — la plus oubliée, et la plus importante.

Puis, pour chaque **observateur** (opérateur, FAI, VPN, site, régie publicitaire, hébergeur, banque, employeur, État), noter ce qu'il voit et les **éléments qui permettent de recouper** : adresse IP, champs de récupération d'un compte, numéro de téléphone, identifiants d'appareil, cookies, empreinte du navigateur, fuseau horaire, moyen de paiement, adresse de livraison, style d'écriture, présence physique.[^7]

| | Capacité faible | Capacité moyenne | Capacité forte |
|---|---|---|---|
| **Motivation faible** | Négligeable | Faible | Modéré (opportuniste) |
| **Motivation moyenne** | Faible | Modéré | Élevé |
| **Motivation forte** | Modéré | Élevé | Critique |

On calibre les défenses sur les cases « modéré » et au-delà.[^2] Et on écrit ce que le modèle **ne couvre pas** : c'est là qu'on ne dépense pas d'effort. Voir la fiche [Threat modeling](../notions/threat-modeling.md).[^2]

**L'adversaire a changé d'échelle.** Un modèle de langage relie désormais des comptes pseudonymes à une personne à partir du seul contenu des messages.[^11] La somme des détails de vie (ville, métier, études, enfants) identifie autant qu'un nom.

## Trois surfaces, une chaîne

- **Surface d'attaque** — ce par quoi on peut m'atteindre techniquement (comptes, applications, services).
- **Surface d'exposition** — ce qu'on peut savoir de moi **sans m'attaquer** (publications, courtiers de données, fuites).
- **Surface de corrélation** — ce qui permet de **relier** deux identités ou deux activités.[^1]

L'adversaire procède en trois temps : **identification** (un pseudo, un numéro) → **corrélation** (ce pseudo utilise ce téléphone, qui se connecte depuis cette IP) → **attribution** (c'est cette personne).[^1] C'est au maillon *corrélation* qu'on coupe.

## Qui voit quoi sur le réseau

| Observateur | Voit | Ne voit pas |
|---|---|---|
| **FAI** (sans VPN) | IP, requêtes DNS (sauf DoH), nom du site via SNI (sauf ECH), volumes et horaires | Le contenu HTTPS |
| **VPN** | Mon IP réelle, les destinations, le SNI, les métadonnées | Le contenu HTTPS |
| **Site visité** | IP de sortie, navigateur, empreinte, cookies, tout ce que j'envoie | Mon identité, tant que je ne me connecte pas |
| **Wi-Fi public** | Comme le FAI, sur le trafic non chiffré | Le contenu HTTPS |

Un VPN **déplace** la confiance, il ne crée pas d'anonymat.[^3] Fuites classiques : WebRTC, IPv6 hors tunnel, portails captifs, et certains paquets d'Android et d'iOS malgré le coupe-circuit. À vérifier sur `browserleaks.com` ou `dnsleaktest.com`.[^3]

## Compartimenter

Cinq niveaux d'identité : **légale**, **professionnelle**, **pseudonyme stable**, **pseudonyme jetable**, **anonyme**. Ceux qui doivent rester séparés doivent l'être *complètement*.[^4]

| Dimension | Séparation faible | Séparation forte |
|---|---|---|
| **Appareil** | Profils distincts sur un même OS | Appareils physiquement distincts |
| **Compte** | Comptes séparés chez un même fournisseur | Fournisseurs différents selon l'usage |
| **Numéro** | Cartes SIM différentes | Pas de numéro du tout (SimpleX) ; en France, toute SIM est liée à une pièce d'identité |
| **Paiement** | Cartes virtuelles différentes | Cartes physiques, espèces, lieux distincts |
| **Lieu et horaire** | Maison et bureau séparés | Lieux et horaires totalement disjoints |

**Les corrélateurs silencieux** — même e-mail, même mot de passe, même pseudo (retrouvable sur des centaines de services), même numéro, même photo de profil, même biographie. Puis, plus fins : style d'écriture, horaires de connexion, contacts communs, empreinte du navigateur, adresse IP.[^4]

**Deux erreurs fréquentes avec un second téléphone** : l'allumer au même endroit que le premier, et éteindre le premier pendant qu'on utilise le second. Le téléphone personnel reste à la maison, **allumé**.[^4]

## Ce qui reste après suppression

Effacer un message n'efface que la copie que **l'application** contrôle. En 2026, le FBI a produit des messages Signal retrouvés dans la base des notifications d'un iPhone, alors que l'application avait été désinstallée.[^10]

| Où | Ce qui reste | Parade |
|---|---|---|
| **Notifications** | Le texte des messages **reçus** | Dans l'application : « Aucun nom ni contenu », des deux côtés |
| **Sauvegarde du téléphone** | Tout l'historique ; Apple détient la clé d'iCloud sans ADP | ADP, ou pas de sauvegarde ; sauvegarde WhatsApp chiffrée |
| **Ordinateur relié** | Une copie complète | Aucun appareil relié pour un usage sensible |
| **Journaux du système** | Quelle application, quand, avec qui | Un appareil séparé |
| **Téléphone du correspondant** | Tout ce qui précède | Lui demander les mêmes réglages |

## Allumé, éteint : BFU et AFU

- **AFU** (déverrouillé au moins une fois depuis l'allumage) : les clés sont en mémoire. C'est là que travaillent les outils d'extraction.
- **BFU** (jamais déverrouillé depuis l'allumage) : presque tout reste chiffré.
- **Verrouiller ne suffit pas, il faut éteindre** avant une frontière, une manifestation ou un risque de saisie.
- Le redémarrage automatique (72 heures sur iPhone, 3 jours sur Android, 18 heures sur GrapheneOS) est un filet, pas une garantie.
- Un téléphone sans mises à jour ou sans élément sécurisé ne protège plus, même éteint.
- **BitLocker** : le mode par défaut (TPM seul) se contourne ; ajouter un **code PIN**. La clé de récupération envoyée à Microsoft peut être remise à la justice : la renouveler et la garder sur papier.[^12]

## Quel outil pour quel besoin

L'outil répond à un besoin précis ; la dernière colonne dit ce qu'il **ne** règle pas.[^5][^7]

| Besoin | Point de départ | Ce que ça ne résout pas |
|---|---|---|
| Cacher sa navigation au FAI ou au Wi-Fi public | VPN réputé (Mullvad, IVPN) | Le VPN voit tout ; comptes, cookies et empreinte restent |
| Naviguer anonymement | Tor Browser ; Tails pour une session sans trace | Les comptes qu'on ouvre, ce qu'on écrit, la corrélation de trafic à grande échelle |
| Mener une activité pseudonyme dans la durée | Whonix, ou Qubes OS + Whonix | Une compromission de l'hôte, les liens de comportement |
| Échanger avec une source | SimpleX, ou Signal avec nom d'utilisateur | L'appareil saisi déverrouillé, les notifications, les journaux de l'employeur de la source |
| Manifester | Téléphone dédié, à jour et éteint (BFU) ; Briar en secours (projet en maintenance) | Les caméras, la présence physique |
| Protéger ses comptes critiques | Clé FIDO2 ou clé d'accès sur l'e-mail principal, SMS retiré | Une récupération faible, le vol de session par un logiciel voleur |
| Résister à un spyware mercenaire | Mode Isolement, Protection avancée d'Android ou GrapheneOS ; mises à jour immédiates | L'absence d'alerte ne prouve rien |
| Protéger ses appareils | FileVault, BitLocker + PIN, LUKS2 | Un appareil saisi allumé et déverrouillé (AFU) |
| Payer sans exposer sa carte | Carte virtuelle de sa banque | La banque sait tout ; l'adresse de livraison parle |
| Contourner la censure | Tor avec ponts WebTunnel, Snowflake ou obfs4 | Le risque légal local |

## Architectures par profil

| Profil | Socle | Ce qui fait la différence |
|---|---|---|
| **Particulier durci** | Téléphone à jour, disque chiffré, gestionnaire de mots de passe, clés d'accès | Une routine mensuelle tenue dans la durée |
| **Journaliste** | Téléphone dédié aux sources, SimpleX + Signal, VPN permanent | Tails sur un PC dédié (il ne démarre pas sur un Mac à puce Apple), deux clés FIDO2 |
| **Activiste en manifestation** | Téléphone de manifestation, Signal | Appareil éteint, pièce d'identité, contacts d'urgence sur papier |
| **Dirigeant** | Mode Isolement, appareils de voyage vides | Rappel sur un numéro connu avant tout virement ou changement d'IBAN |
| **Victime de violences conjugales** | Plan de sécurité avec une association (3919) **avant** toute mesure technique | Téléphone neuf sans restauration ; ne rien supprimer : ce sont des preuves |

**Et selon l'activité ?** Une même personne change de palier dans la journée. La question : que se passe-t-il si on relie cette activité à ton nom ?

| Palier | Pour quoi | Montage |
|---|---|---|
| **A. Ordinaire** | Vidéos, achats, banque | Navigateur avec bloqueur, DNS chiffré, appareil à jour |
| **B. Discret** | Santé, droit, politique | VPN + navigateur séparé, sans compte |
| **C. Cloisonné** | Pseudonyme durable, enquête | Identité dédiée, Whonix ou qube dédié |
| **D. Maximal** | Alerte, source en danger | Tails en mémoire vive, Tor, matériel dédié, téléphone laissé chez soi |

Le palier réel est celui de la couche la plus faible. Détail : [OPSEC & privacy](opsec-privacy/index.md), annexe 10.

[^5]

## Dix réglages qui rapportent le plus

1. Messageries : contenu des notifications masqué **dans l'application**.
2. Signal et WhatsApp : liste des **appareils reliés** vérifiée. Ne jamais scanner un QR code reçu, ne jamais donner un code ou une clé de récupération.[^13]
3. iPhone : ADP activée, ou sauvegarde iCloud coupée.
4. Android : Protection avancée, identifiant publicitaire **supprimé**, 2G coupée.
5. iPhone : suivi publicitaire refusé ; mode Isolement pour un profil exposé.
6. Localisation : « pendant l'utilisation » seulement, position précise coupée.
7. E-mail principal : clé d'accès ou clé FIDO2, SMS retiré, règles de transfert contrôlées.
8. Windows Pro : BitLocker avec code PIN.
9. Code du téléphone : 8 chiffres ou plus. Savoir éteindre l'appareil en deux secondes.
10. DNS : celui du VPN quand il est actif. Sinon, un résolveur chiffré, ou le sien à la maison (AdGuard Home + Unbound). Quad9 ne répond plus en France depuis novembre 2026, et Cloudflare réduit ses engagements au 15 janvier 2027.[^14]

## Si ça arrive

| Situation | Premiers gestes | À ne pas faire |
|---|---|---|
| **Compte piraté** | Appareil sain, mot de passe, puis sessions **et** applications révoquées, règles de transfert vérifiées | Changer le mot de passe depuis l'ordinateur infecté |
| **Alerte de spyware** | Vérifier en tapant soi-même account.apple.com ; écrire à help@accessnow.org depuis un autre appareil | Redémarrer, réinitialiser ou mettre à jour avant avis |
| **Téléphone volé** | Mode perdu, opérateur, banque | Le retirer du compte, cliquer sur « votre iPhone a été retrouvé » |
| **Adresse publiée** | Captures datées, plainte (art. 223-1-1 du Code pénal), 3018 | Répondre publiquement |
| **Appel « urgent » d'un proche ou d'un chef** | Raccrocher, rappeler sur un numéro connu | Se fier à la voix ou à l'image |

## Les règles d'or

1. **Séparer avant d'agir.** Une compartimentation ajoutée après coup n'efface pas les liens déjà créés.[^7]
2. **Ne pas se rendre unique.** Trop personnaliser son navigateur rend son empreinte remarquable ; une configuration standard se fond dans la masse.[^7][^8]
3. **Protéger l'appareil.** L'anonymat réseau ne sauve pas un appareil compromis, déverrouillé ou saisi. La meilleure donnée face à une saisie est celle qu'on ne transporte pas.[^7]
4. **Chiffrer le contenu, réduire les métadonnées.**[^1]
5. **Traiter chaque fournisseur comme un observateur** — VPN, messagerie, hébergeur, banque : chacun voit une partie.[^7]
6. **Préférer ce qui se vérifie** — documentation, audits publics, politique de conservation, plutôt que « chiffrement de niveau militaire ».[^7]
7. **La meilleure OPSEC est celle qu'on tient dans la durée.** Une mesure trop coûteuse finit abandonnée.[^2]
8. **Réévaluer régulièrement** — les services, les lois et les adversaires changent.[^7]

## Ce qui fait tomber

Dans les affaires célèbres, la technique tient presque toujours ; c'est l'humain qui cède, souvent sur un seul point.[^6]

| Affaire | L'erreur | La leçon |
|---|---|---|
| **Silk Road** (Ulbricht, 2013) | Le pseudo de la première publicité réutilisé dans une annonce donnant son Gmail réel ; un ordinateur saisi ouvert | Un pseudonyme ne croise **jamais** un identifiant civil ; pas d'appareil sensible déverrouillé en public |
| **Fausse alerte à Harvard** (Kim, 2013) | Tor utilisé depuis le Wi-Fi du campus : ils étaient très peu à s'en servir à cette heure | Tor cache le contenu et la destination, pas le fait de l'utiliser depuis un réseau surveillé |
| **LulzSec** (« Sabu », 2011) | Une seule connexion sans anonymisation | Une seule erreur suffit, et elle est définitive |
| **Fuite NSA** (Winner, 2017) | Six personnes avaient imprimé le document, une seule avait écrit au média depuis son poste | Les **journaux d'accès** désignent la source ; les points jaunes de l'imprimante s'y ajoutent |
| **McAfee** (2012) | Une photo publiée avec ses coordonnées GPS dans les métadonnées | Nettoyer les métadonnées de tout fichier publié |
| **« Signalgate »** (2025) | Un journaliste ajouté par erreur à un groupe Signal | Le chiffrement ne vérifie pas la liste des participants |
| **Porte-avions *Charles-de-Gaulle*** (2026) | Le footing d'un marin sur un profil Strava public | Une équipe a la discrétion de son membre le moins attentif |

## Repères juridiques en France

- **Chiffrer, utiliser un VPN ou Tor** : légal.
- **Refuser le code de son téléphone** peut être un délit (art. 434-15-2 du Code pénal, trois ans et 270 000 €), sous conditions que le juge doit vérifier.[^15] En garde à vue : demander un avocat, garder le silence, ne rien effacer.
- **Lanceur d'alerte** : la loi fixe des voies ; aller directement à la presse n'est protégé que dans trois cas. Prendre conseil avant.
- **Doxxing** : délit à part entière (art. 223-1-1), aggravé si la victime est journaliste, élue ou mineure.
- **« Chat Control »** : aucun texte européen n'oblige à analyser les messages chiffrés, fin décembre 2026. La détection volontaire est permise jusqu'au 3 avril 2028, hors chiffrement de bout en bout.[^16]

> ⚠️ **Cadre légal** — Comprendre une technique ne donne pas le droit de l'utiliser. La vie privée et
> l'anonymat sont légitimes ; s'en servir pour accéder sans droit à un système, contourner une sanction ou
> dissimuler un délit ne l'est pas. Le cours y consacre un chapitre entier.[^9]

## Aller plus loin dans le cours

| Pour… | Lire |
|---|---|
| Les concepts et le threat model personnel | Partie 1 — chapitres 1 à 4 |
| Auditer et réduire son exposition (OSINT défensif, courtiers de données, doxxing) | Partie 2 — chapitres 5 à 9 |
| Matériel, chiffrement de disque, durcissement des OS et du mobile | Partie 3 — chapitres 10 à 15 |
| Tails, Whonix, Qubes OS | Partie 4 — chapitres 16 à 18 |
| VPN, Tor, Wi-Fi, traçage publicitaire, empreinte de navigateur | Partie 5 — chapitres 19 à 24 |
| Messageries, e-mail, partage de fichiers, comptes, métadonnées, paiements | Partie 6 — chapitres 25 à 32 |
| Ingénierie sociale, IA, voyage, droit, maintenance | Partie 7 — chapitres 33 à 38 |
| Quatre profils déroulés de bout en bout | Cas A à D |
| Matrices de décision, modèles, cas d'échec | Annexes 4, 6 et 8 |

## Sources

[^1]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 1 — Concepts fondamentaux et notions transverses.
[^2]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 2 — Threat modeling personnel.
[^3]: [OPSEC & privacy](opsec-privacy/index.md), chapitres 19 et 20 — Pile réseau, VPN.
[^4]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 9 — Compartimentation et hygiène comportementale.
[^5]: [OPSEC & privacy](opsec-privacy/index.md), annexes 4 et 5 — Matrices de décision, architectures par profil.
[^6]: [OPSEC & privacy](opsec-privacy/index.md), annexe 8 — Cas célèbres d'échec OPSEC ; EFF, [Surveillance Self-Defense — Your Security Plan](https://ssd.eff.org/module/your-security-plan).
[^7]: HackTricks, *Offensive Privacy, Attribution Evasion and OPSEC* (rubrique Generic Methodologies & Resources) : approche par l'observateur, règles de base, tableau de décision.
[^8]: W3C — [Mitigating Browser Fingerprinting in Web Specifications](https://www.w3.org/TR/fingerprinting-guidance/).
[^9]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 37 — Cadre juridique et éthique.
[^10]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 25.8 ; 9to5Mac, [FBI used iPhone notification data to retrieve deleted Signal messages](https://9to5mac.com/2026/04/09/fbi-used-iphone-notification-data-to-retrieve-deleted-signal-messages/), avril 2026.
[^11]: Lermen et al., [Large-scale online deanonymization with LLMs](https://www.usenix.org/conference/usenixsecurity26/presentation/lermen), USENIX Security 2026.
[^12]: [OPSEC & privacy](opsec-privacy/index.md), chapitre 12 ; ElcomSoft, [A decade of BitLocker vulnerabilities](https://blog.elcomsoft.com/2026/05/a-decade-of-bitlocker-vulnerabilities-whats-patched-whats-not-and-what-still-works/), mai 2026 ; TechRepublic, [Microsoft shared BitLocker keys with FBI](https://www.techrepublic.com/article/news-microsoft-bitlocker-keys-fbi-privacy/), janvier 2026.
[^13]: BleepingComputer, [FBI: Russian hackers now target Signal backup recovery keys](https://www.bleepingcomputer.com/news/security/fbi-russian-hackers-now-target-signal-backup-recovery-keys/), juin 2026.
[^14]: TorrentFreak, [Quad9 exits France](https://torrentfreak.com/quad9-exits-france-as-expired-piracy-order-lingers-at-google-and-isps/), novembre 2026 ; Cloudflare, [politique applicable au 15 janvier 2027](https://www.cloudflare.com/privacypolicy-update/) ; détail : [OPSEC & privacy](opsec-privacy/index.md), chapitre 19.
[^15]: Cour de cassation, assemblée plénière, 7 novembre 2022, n° 21-83.146 ; chambre criminelle, 14 avril 2026, [n° 25-86.258](https://www.legifrance.gouv.fr/juri/id/JURITEXT000054026374).
[^16]: Digital Policy Alert, [Regulation (EU) 2026/1881](https://digitalpolicyalert.org/change/7820).
