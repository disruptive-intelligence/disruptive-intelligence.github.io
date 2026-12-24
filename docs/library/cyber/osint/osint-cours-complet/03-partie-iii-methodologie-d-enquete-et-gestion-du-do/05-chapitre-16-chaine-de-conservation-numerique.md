---
title: Chapitre 16 — Chaîne de conservation numérique
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE III — Méthodologie d'enquête et gestion du dossier
  - index.md
---

## 16.1 Du journal à la chain of custody

Le journal d'enquête trace les actions de l'analyste. La **chaîne de conservation** (chain of custody) trace les **éléments de preuve eux-mêmes** : leur origine, leur traitement, leur conservation, leur transmission. C'est un concept emprunté à la criminalistique judiciaire, adapté aux preuves numériques.

L'objectif : garantir qu'**un élément présenté en preuve est bien celui qui a été collecté à l'origine**, sans altération, sans substitution, sans contamination. Cette garantie est ce qui rend l'élément opposable.

## 16.2 Quatre piliers de la chaîne de conservation

**Intégrité.** L'élément n'a pas été modifié depuis sa collecte. Garantie par le hash cryptographique.

**Origine.** L'élément vient d'une source identifiée, traçable. Garantie par la documentation de la collecte (URL, date, méthode).

**Conservation.** L'élément est stocké de manière sécurisée, sans risque d'altération accidentelle ou malveillante. Garantie par chiffrement, sauvegarde, accès restreint.

**Transmission.** Si l'élément est transmis (à un client, un avocat, un magistrat), la transmission est tracée et l'intégrité préservée. Garantie par canal sécurisé et vérification du hash à réception.

## 16.3 Hash SHA-256 : la signature de l'intégrité

Le **hash cryptographique** est l'empreinte d'un fichier (ce n'est pas une signature : il ne dit pas qui l'a calculé). Un changement d'un seul bit produit un hash totalement différent. SHA-256 est le standard contemporain (SHA-1 et MD5 sont obsolètes pour usage forensique).

**Pratique.**

```bash
# Hash d'un fichier
sha256sum capture_delaunay_linkedin_20260520.pdf
# Sortie : a3f5b...e9c (64 caractères hex)

# Hash récursif d'un dossier (Linux)
find dossier_enquete/ -type f -exec sha256sum {} \; > hashes.txt

# Vérification ultérieure
sha256sum -c hashes.txt
```


Chaque capture importante a son hash, consigné dans le journal. Le hash est conservé séparément du fichier (idéalement signé numériquement ou conservé sur un media différent).

## 16.4 Horodatage et timestamp

L'horodatage prouve **quand** l'élément a été collecté.

**Niveaux d'horodatage.**

**Horodatage simple.** Date et heure consignées dans le journal. Suffisant pour l'enquête interne, mais auto-déclaratif (l'analyste peut, théoriquement, ré-écrire son journal).

**Horodatage électronique qualifié.** Un prestataire de confiance signe le couple hash + heure. Au sens du règlement eIDAS (art. 41 et 42), il bénéficie d'une **présomption** d'exactitude de la date et d'intégrité des données dans toute l'UE. Choisissez un prestataire inscrit sur la liste de confiance européenne (Universign, Certigna, par exemple).

**Horodatage blockchain.** Certaines solutions ancrent le hash dans une blockchain publique (OpenTimestamps via Bitcoin), créant un timestamp impossible à falsifier rétroactivement. Gratuit et vérifiable par tous, mais ce n'est **pas** un horodatage qualifié : le juge l'apprécie librement, sans présomption. À utiliser en complément.

**Pour le journalisme et l'enquête privée.** Horodatage simple en général suffit. Pour les éléments destinés au judiciaire, **horodatage qualifié** recommandé.

## 16.5 Préservation au-delà du fichier

Une capture isolée préserve la donnée. La **chaîne de conservation complète** préserve aussi le contexte.

**Éléments contextuels à préserver.**

- URL exacte (avec paramètres).
- Date/heure UTC de la consultation.
- Statut HTTP (200, 301, etc.).
- Redirections (si A redirige vers B, garder trace).
- Headers HTTP pertinents.
- IP du serveur résolu.
- Capture en plusieurs formats (PDF, HTML brut, parfois screenshots).
- Version du navigateur (Hunchly le fait automatiquement).

Pour les contenus dynamiques (vidéos, lives, contenus JavaScript-rendered), capturer le rendu **et** le source si possible.

## 16.6 Cas particulier : les vidéos et streams

Les vidéos sont des éléments fragiles (peuvent être retirées rapidement).

**Outils.**

- **yt-dlp** (successeur de youtube-dl) : capture multi-plateformes (YouTube, X, Twitch, Telegram, TikTok).
- **OBS** pour enregistrement écran live.
- **Hunchly** capture les pages contenant la vidéo, mais pas toujours la vidéo elle-même.

**Pratique.**

- Télécharger la vidéo en format original (mp4 en général).
- Hash SHA-256 du fichier.
- Capture de la page contenant la vidéo.
- Pour les lives : enregistrement OBS du flux en temps réel.

## 16.7 Conservation et stockage

Le stockage de la chaîne de conservation respecte plusieurs principes.

**Sécurité.**

- Conteneur chiffré (VeraCrypt, LUKS).
- Accès restreint (mot de passe robuste, 2FA si solution le permet).
- Pas de stockage sur cloud grand public (Dropbox, Google Drive personnel).
- Cloud spécialisé chiffré côté client (Tresorit, Proton Drive, ou self-hosted Nextcloud) acceptable.

**Redondance.**

- Sauvegarde sur media physique séparé (disque chiffré offline).
- Géographiquement séparée si enjeu fort.
- Stratégie 3-2-1 : 3 copies, 2 supports différents, 1 hors site.

**Cycle de vie.**

- Durée de conservation alignée sur la finalité (RGPD).
- Destruction sécurisée à expiration (shred, wipe).
- Documentation de la destruction.

## 16.8 Transmission sécurisée

Quand un élément est transmis (au client, à un avocat, à un magistrat) :

**Canal.**

- Email chiffré PGP, ou ProtonMail.
- Service de transfert chiffré (Tresorit Send, Proton Drive partage avec lien).
- Remise physique sur support chiffré pour très sensible.
- **Pas** de WeTransfer / Google Drive partage public.

**Vérification.**

- Le hash est communiqué séparément (autre canal, ou en main propre).
- Le destinataire vérifie le hash à réception.
- Accusé de réception tracé.

## 16.9 Limites OSINT versus forensique judiciaire

La collecte OSINT **n'équivaut pas** à une saisie judiciaire (perquisition, scellés, expertise). Entre les deux, le **constat par commissaire de justice** (nom des huissiers depuis juillet 2022) donne une force particulière à ce que vous avez vu.

**OSINT.**

- Auto-collectée par l'analyste.
- Hash auto-déclaré (sauf horodatage qualifié).
- Intégrité technique, mais pas d'autorité judiciaire de saisie.
- **Recevable mais discutable** : en matière pénale la preuve est libre (art. 427 du code de procédure pénale), et le juge apprécie. Une capture d'écran n'est pas dépourvue de valeur par nature, mais elle se conteste facilement.[^capture]

**Constat de commissaire de justice.**

- Ses constatations matérielles font foi jusqu'à preuve contraire.
- La norme **NF Z67-147** (2010) décrit le protocole attendu sur Internet : adresse IP, horloge, cache et cookies vidés, absence de proxy. Elle n'est pas obligatoire, mais s'en écarter fragilise le constat.
- À demander tôt, quand un contenu décisif risque de disparaître.

**Forensique judiciaire.**

- Saisie sous procédure (perquisition, réquisition).
- Scellés, procès-verbal, contradictoire.
- Hash certifié par expert judiciaire.
- **Forte valeur probante**, mais toujours débattue contradictoirement : le juge n'est lié par aucune expertise.

**Implication.** L'OSINT produit du renseignement orienteur, qui peut justifier une enquête judiciaire. Lors de cette enquête, les éléments seront **re-collectés** sous procédure pour acquérir valeur probante. La chaîne de conservation OSINT facilite cette re-collecte (les magistrats savent où chercher), mais ne la remplace pas.

**Et la preuve obtenue de façon déloyale ?** Au pénal, un particulier peut produire une preuve même illicite, que le juge évaluera. Au civil, l'Assemblée plénière l'admet depuis le 22 décembre 2023 si elle est **indispensable** et l'atteinte **proportionnée**. Cela rend la preuve recevable, mais n'efface pas l'infraction commise pour l'obtenir.

## 16.10 Admissibilité 2026 dans un monde post-deepfakes

L'arrivée des contenus synthétiques sophistiqués (Ch.53-59) complique l'admissibilité judiciaire des preuves numériques. Une vidéo, une photo, un audio peuvent désormais être falsifiés à un niveau qui résiste à l'œil nu.

**Tendance 2026.**

- Provenance chain (C2PA) émerge comme standard de preuve d'authenticité.
- Watermarking (SynthID) commence à se déployer.
- Les magistrats demandent de plus en plus une **expertise d'authenticité** pour les éléments numériques.

**Pour l'analyste OSINT.**

- Documenter la **provenance** de chaque élément (où, quand, comment collecté).
- Conserver les **métadonnées C2PA** si présentes.
- Capturer les éléments dès leur publication originale (pas après recopies multiples).
- Si la pièce est centrale, recommander expertise technique complémentaire.

## 16.11 Synthèse

| Élément | Action |
|---|---|
| Capture | PDF + HTML brut + screenshot, via Hunchly idéalement |
| Hash | SHA-256, consigné séparément |
| Horodatage | Journal + horodatage qualifié si judiciaire |
| Contexte | URL, statut HTTP, redirections, navigateur |
| Stockage | Conteneur chiffré, 3-2-1 backup |
| Transmission | PGP / Proton / Tresorit Send + hash sur autre canal |
| Cycle de vie | Durée alignée finalité, destruction sécurisée tracée |
| Limites | Renseignement orienteur, pas preuve pénale autonome |

La chaîne de conservation n'est pas un luxe — c'est ce qui transforme votre travail en livrable opposable. Sans elle, vous produisez du commentaire.

[^capture]: Cass. com., 7 juillet 2021, n° 20-22.048 ; exposé et règles du constat : [PV de constat de SMS, WhatsApp ou iMessage](https://www.simonnetavocat.fr/pv-de-constat-de-sms-whatsapp-ou-imessage-comment-letablir-et-comment-le-contester/).

-----
