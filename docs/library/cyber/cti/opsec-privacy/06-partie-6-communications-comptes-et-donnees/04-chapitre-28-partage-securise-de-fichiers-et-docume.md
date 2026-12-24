---
title: Chapitre 28 — Partage sécurisé de fichiers et documents
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

## 28.1 OnionShare

**OnionShare** crée un service onion temporaire sur ton ordinateur. Tu choisis un fichier ou dossier, OnionShare génère une adresse `.onion`. Tu communiques cette adresse à ton destinataire, qui télécharge via Tor Browser. Le transfert est :

- Direct (P2P en pratique, via Tor).
- Sans adresse IP visible, ni la tienne, ni celle du destinataire.
- Temporaire (le service tombe à la fermeture).

**Cas d’usage** : envoi de documents par un journaliste à un correspondant, par un lanceur d’alerte. Très utile et sous-utilisé.

**Limites** : ton ordinateur doit rester allumé pendant le transfert ; le destinataire doit avoir Tor Browser ; vitesse limitée par Tor. L’adresse et la clé privée affichées par OnionShare se transmettent par un canal chiffré : qui les a peut télécharger. OnionShare sait aussi **recevoir** des fichiers et ouvrir un salon de discussion éphémère.

## 28.2 SecureDrop

**SecureDrop** est une plateforme open source pour rédactions, permettant aux lanceurs d’alerte de soumettre anonymement des documents. Initialement conçue par Aaron Swartz et Kevin Poulsen sous le nom DeadDrop, reprise et durcie par la *Freedom of the Press Foundation* (FPF) à partir de 2013, elle est devenue le standard de facto pour les soumissions anonymes aux médias.

**Architecture** : deux serveurs et deux postes, distincts.

- **Serveur applicatif** : héberge l’interface des sources et celle des journalistes, *uniquement* par des adresses `.onion`. Reçoit les soumissions, les chiffre par GPG vers la clé publique de la rédaction.
- **Serveur de supervision** : surveille le premier et envoie des alertes chiffrées.
- **Journalist workstation** : poste sous Tails, d’où les journalistes téléchargent les envois encore chiffrés, après authentification.
- **Secure viewing station (SVS)** : machine air-gapped où les documents sont déchiffrés et examinés. Connectée à aucun réseau, sous Tails, sans disque. Les transferts se font par une clé USB réservée à ce sens.

**SecureDrop Workstation**, fondé sur Qubes, regroupe ces deux postes en un seul ordinateur : chaque document s’ouvre dans une machine virtuelle jetable sans réseau. C’est la voie que la FPF pousse pour les rédactions équipées.

**Cas d’usage documentés** : The Guardian, The Intercept, The Washington Post, The New York Times, Süddeutsche Zeitung, ProPublica et plusieurs dizaines d’autres rédactions. En France, d’autres outils sont aussi utilisés (GlobaLeaks, formulaires dédiés) : vérifier la page « nous contacter » du média. La liste publique est maintenue sur https://securedrop.org/directory/.

**Workflow source** :

1. La source télécharge Tor Browser depuis https://torproject.org sur un appareil **personnel**, jamais celui de l’employeur, et hors de son réseau.
1. Elle se rend à l’URL `.onion` du SecureDrop de la rédaction (URL communiquée publiquement par la rédaction sur son site, vérifiable).
1. À la première visite, le système génère un nom de code unique (codename) à mémoriser ou noter de manière sécurisée. Ce codename remplace toute identité — le système ne demande aucune info personnelle.
1. La source soumet documents et message. Le serveur chiffre à l’arrivée avec la clé publique de la rédaction. Une source avertie peut chiffrer elle-même avant l’envoi.
1. La source peut revenir ultérieurement (avec son codename) pour recevoir des réponses des journalistes.

**Workflow journaliste** :

1. Connexion à la journalist workstation, authentification.
1. Téléchargement des soumissions chiffrées.
1. Passage des fichiers sur USB neuve vers la SVS air-gapped.
1. Déchiffrement et examen sur la SVS, dans Tails.
1. Réponse éventuelle à la source via le codename (sans connaître son identité).

**Limites** :

- Déploiement complexe (matériel dédié, formation, maintenance). Pas pour une rédaction isolée sans budget cyber.
- Latence d’usage (consultation des soumissions sur machine air-gap).
- Pas pour particulier — c’est une infrastructure organisationnelle.
- L’identité de la source reste vulnérable à des erreurs OPSEC côté source (utilisation depuis le bureau, métadonnées des documents non purgées, etc.). SecureDrop protège le canal, pas l’OPSEC opérationnelle de la source.

**Pour qui** : rédactions et ONG sérieuses ; soutien FPF disponible pour le déploiement initial. **Pour une source qui veut joindre une rédaction qui a SecureDrop** : utiliser leur lien `.onion` officiel via Tor Browser, idéalement depuis Tails, depuis un lieu sans lien avec elle, en respectant les principes OPSEC du Capstone 3.

## 28.3 GlobaLeaks

**GlobaLeaks** est l’équivalent open source pour ONG, autorités anti-corruption, structures juridiques. Modèle similaire à SecureDrop, déploiement plus accessible.

**Exemples** : WhistleblowingPA pour les administrations italiennes, plusieurs autorités anticorruption et consortiums de presse européens.

## 28.4 CryptPad

**CryptPad** est un suite collaborative chiffrée de bout en bout. Édition de documents (texte, tableur, présentations, kanban, code, formulaires) sans que le serveur ne lise le contenu. Open source, instance officielle française (CryptPad.fr) hébergée par XWiki, auto-hébergement possible.

**Pour qui** : collaboration sensible (rédaction d’une note avec une source, ONG, journalistes en équipe). Bon choix là où Google Docs n’est pas envisageable. La clé est dans le lien : qui a le lien a le document. Y ajouter un mot de passe, et ne pas envoyer le lien par un canal que le fournisseur lit.

## 28.5 Liens temporaires

Pour partage one-shot non sensible :

- **Bitwarden Send** : intégré au gestionnaire de mots de passe Bitwarden, fichier ou texte chiffré, expiration de 31 jours au maximum, nombre d’accès limité. Texte seulement dans l’offre gratuite ; fichiers avec l’offre payante.
- **Firefox Send (mort)** : Mozilla a retiré le service en 2020.
- **0bin, PrivateBin** : pour partager du texte / code, E2EE côté client, paste sites auto-hébergeables.

Tous ces outils sont **chiffrés côté client** : la clé est dans l’URL (fragment après `#`), que le navigateur n’envoie pas au serveur. Elle figure en revanche dans l’**historique** du navigateur et dans la messagerie qui a transporté le lien.

## 28.6 Chiffrement avant envoi

Quand tu utilises un canal non confiance (email, cloud, partage de fichier), chiffrer avant envoi. La hiérarchie :

- **GPG asymétrique** si destinataire l’utilise.
- **Conteneur Cryptomator** ou **VeraCrypt** pour gros volumes, mot de passe transmis hors bande.
- **7z avec mot de passe AES-256** pour cas généralistes.
- **Zed!** pour secteur public francophone.

## 28.7 Vérification d’intégrité

Quand tu reçois un fichier important d’une source, vérifier qu’il n’a pas été modifié :

- Hash SHA-256 calculé par la source et envoyé par un **autre** canal que le fichier.
- Comparaison locale : `sha256sum fichier.pdf` (Linux/macOS), `Get-FileHash` (PowerShell).
- Si les deux valeurs sont égales, le fichier n’a pas changé depuis le calcul. Cela ne dit rien de son **authenticité** : un faux a lui aussi une empreinte.

## 28.8 Menaces liées aux documents reçus

Un PDF reçu peut contenir :

- JavaScript malveillant.
- Exploits de visionneuses (Adobe Reader a un long historique).
- Ressources distantes, qui signalent l’ouverture et l’adresse IP.
- Marquage invisible propre à chaque destinataire (Ch 31) : **ne jamais publier ni renvoyer l’original**.
- Métadonnées qui révèlent l’auteur, le logiciel, l’environnement, donc parfois la source.

Procédure défensive :

1. **Jamais ouvrir dans le client mail** (preview désactivée).
1. **L’ouvrir dans un environnement isolé et sans réseau** (VM jetable, Tails, dispVM Qubes).
1. **Passer par Dangerzone** pour produire un PDF propre.
1. **Auditer les métadonnées** avec ExifTool ou MAT2 (Ch 31).

Ne pas le soumettre à VirusTotal ni à un convertisseur en ligne : le document devient accessible à d’autres. Chercher seulement son **empreinte** y est sans risque de divulgation du contenu, mais signale que quelqu’un le possède.

## 28.9 *Fil rouge* — Léa met en place un point de contact OnionShare

Léa annonce sur son site professionnel (page « Comment me joindre confidentiellement ») :

- Sa clé PGP publique.
- L’adresse `.onion` de la plateforme GlobaLeaks du consortium (un SecureDrop est une infrastructure de rédaction, pas d’une personne seule).
- Son nom d’utilisateur Signal, pas son numéro.
- Une mention claire : « Pour documents sensibles, contactez-moi d’abord, on choisit le canal ».

Et un conseil placé **avant** les coordonnées : « N’écrivez pas depuis votre lieu de travail, ni depuis un appareil fourni par votre employeur. » Signal sert au premier contact ; GlobaLeaks ou OnionShare aux transferts.

-----
