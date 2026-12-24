---
title: Chapitre 43 — Infostealers et stealer logs
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE VI — Corporate, infrastructure et données exposées
  - index.md
---

## 43.1 Le phénomène stealer logs

Les **infostealers** (malwares voleurs d'informations : Vidar, Lumma, StealC, et hier RedLine ou Raccoon) sont devenus une économie criminelle massive depuis 2020-2021. Ils infectent des PC personnels, exfiltrent les données stockées dans les navigateurs (cookies, mots de passe), wallets crypto, fichiers récents.

Les **stealer logs** (dumps de ces exfiltrations) sont vendus ou publiés sur Telegram, marketplaces dark web, forums. Volume astronomique : des millions de logs par mois.

**Une scène qui se recompose sans cesse.**

| Famille | Ce qui s'est passé |
|---|---|
| RedLine, META | Infrastructure saisie en octobre 2024 (opération Magnus) |
| Lumma | Plus de 2 000 domaines saisis en mai 2025, retour en quelques semaines, puis déclin après l'exposition de ses opérateurs |
| Rhadamanthys | Perturbé en novembre 2025 (opération Endgame) |
| StealC | Infrastructure saisie le 24 juin 2026 |
| Vidar | Passé en tête début 2026 |

Pour le premier semestre 2026, Flashpoint compte 1,7 milliard d'identifiants volés, avec Vidar, StealC et Lumma en tête.[^infostealers] **Leçon** : la famille compte moins que la date d'infection et la liste des services exposés.

## 43.2 Anatomie d'un stealer log

Un log typique contient :

- **Credentials browser** : URL + email + password sauvegardés.
- **Cookies session** : peuvent permettre session hijacking.
- **Wallets crypto** : fichiers wallet, seeds (rare en clair).
- **Autofill data** : adresses, cartes (partielles).
- **System info** : machine name, user, IP, OS.
- **Screenshot** parfois.

## 43.3 Marché stealer logs

**Telegram** est la plateforme principale.

**Canaux observables (en consultation passive).**

- Dumps gratuits (logs « publics ») destinés à attirer.
- Channels payants (private logs).
- Marketplaces brokers.

**Tarifs.** Quelques cents par log basique, plusieurs $ pour log avec wallets crypto ou credentials premium.

## 43.4 Outils OSINT pour stealer logs

**Hudson Rock** (hudsonrock.com). Service commercial spécialisé. Un outil gratuit indique si une adresse ou un domaine apparaît dans des journaux d'infostealers, avec la date et des identifiants masqués.

**SpyCloud** (spycloud.com). Standard institutionnel CTI. Très complet.

**Have I Been Pwned** : signale l'adresse et, pour les domaines vérifiés, les sites concernés.

**Canaux Telegram.** On peut constater qu'un lot est annoncé. L'ouvrir ou le télécharger est une autre affaire (43.6).

## 43.5 Cas d'usage OSINT

**Pour investigation personne.** Tester si l'email perso de la cible apparaît dans des logs → révèle compromission, peut révéler comptes utilisés (Binance, ProtonMail, etc.).

**Pour CTI.** Identifier les machines compromises dans une organisation cible.

**Pour due diligence.** Maturité sécurité.

## 43.6 Cadre légal et déontologique

**Consultation.** Un journal d'infostealer est, sans ambiguïté, le produit d'une intrusion. Passez par un service qui répond « oui, telle date, tels services » sans livrer le contenu. Détenir le journal lui-même expose au recel et à l'article 323-3.

**Pas d'exploitation** des credentials (CFAA, art. 323-1).

**Documentation.** Capture du résultat de recherche (Hudson Rock par exemple), pas téléchargement des logs bruts.

## 43.7 Stealer logs sur Telegram : méthodologie

1. Compte d'investigation Telegram dédié.
2. Identification de canaux publics (au moins deux moteurs, puis la recherche de Telegram).
3. Observation passive (joindre, ne pas interagir).
4. Relevé des annonces : canal, identifiant du message, date, volume revendiqué.
5. Vérification de l'adresse par un service spécialisé, jamais dans le fichier ni par un robot de recherche.
6. Documentation rigoureuse.

## 43.8 Limites

- Les logs peuvent contenir des erreurs.
- Date d'infection variable.
- Email peut être valide mais compte de longue date inutilisé.
- Faux logs (fabriqués pour usage marchand).

> **MIRAGE — Épisode 10 : Breaches, leaks et stealer logs**
>
> L'analyste poursuit l'investigation de Delaunay via breaches.
>
> **HIBP sur `marc.delaunay76@gmail.com`** : 6 hits dans breaches (LinkedIn 2012, Adobe 2013, Dropbox 2012, MyFitnessPal 2018, Disqus 2017, Canva 2019). Confirmation que c'est un email actif depuis 2010+.
>
> **DeHashed et services équivalents** : non utilisés. Ils affichent des données volées, et n'apprendraient rien de plus sur l'identification du compte.
>
> **Hudson Rock** : test sur `marc.delaunay76@gmail.com`. **Hit positif** : machine infectée par StealC en septembre 2025, 47 identifiants capturés, affichés masqués. Liste des URLs : LinkedIn, ProtonMail (compte perso), Binance, Apple ID et plusieurs sites marchands.
>
> **Recoupement avec Telegram.** L'annonce relevée au MIRAGE 7 (`@cloudsec_dumps`, 15 septembre 2025) correspond à la période de l'infection. L'analyste **n'ouvre pas** le fichier : il n'apprendrait rien d'utile, et le détenir serait un risque pour le dossier du client. Il note l'existence, la date et la source.
>
> **Implications majeures.**
>
> 1. Delaunay utilise un compte Binance personnel. C'est un signal faible (C3), sans adresse exploitable, repris au MIRAGE 14 (voir [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md)).
> 2. La compromission est récente (septembre 2025) → les identifiants étaient sans doute valides quand le lot a circulé, y compris pour un tiers malveillant : toute activité ultérieure sur ces comptes peut ne pas venir de Delaunay.
> 3. Le compte ProtonMail perso révèle une infrastructure email plus complexe que l'email Gmail seul (Delaunay a un compte chiffré pour communications sensibles).
> 4. La compromission étant due à un infostealer, ce n'est pas un signe de compétence de la part des attaquants ciblant Delaunay — c'est une infection opportuniste classique. Mais le **rapport offre des sélecteurs**.
>
> **Précautions OPSEC déontologiques.**
>
> - Aucun téléchargement du log (consultation visuelle uniquement).
> - Aucune tentative d'usage des credentials.
> - Documentation : capture horodatée + cotation B2 (source secondaire de qualité moyenne).
> - Le rapport mentionnera l'existence du log pour orientation procédure (PNF peut réquisitionner le log s'il devient pertinent).

[^infostealers]: Infosecurity Magazine, [Infostealers Harvest 1.7 Billion Credentials in Six Months](https://infosecurity-magazine.com/news/infostealers-17-billion), 2026 ; SpyCloud, [StealC malware takedown](https://spycloud.com/blog/stealc-malware-takedown-spycloud-data/), 2026 ; SecurityWeek, [Infostealers Turn Millions of Devices Into Credential Theft Machines](https://www.securityweek.com/infostealers-turn-millions-of-devices-into-credential-theft-machines/), 2026.

-----
