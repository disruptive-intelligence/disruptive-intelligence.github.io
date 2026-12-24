---
title: E.14 — Outils à risque obsolescence Très Élevé (vigilance)
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - Annexes
  - index.md
---

Liste des outils dont l'accès / l'existence est particulièrement volatile en 2026, à surveiller au moment de l'enquête :

| Outil | Usage typique | Statut décembre 2026 | Alternative |
|---|---|---|---|
| **Nitter** | Miroir X/Twitter | Fermé, comme XCancel (mises en demeure de X, août 2026) | Compte d'investigation, API payante, yt-dlp pour les vidéos |
| **Pushshift** | Reddit archive | Restreint à modérateurs/chercheurs | Arctic Shift (à jour) ; PullPush figé vers mai 2025. Fin de l'API publique de Reddit annoncée pour mars 2027 |
| **Holehe** | Comptes liés email | Fonctionne partiellement, plateformes bloquent | Combinaisons manuelles, Epieos |
| **GHunt** | Google account info | Restreint régulièrement par Google | Pivots indirects, recherche manuelle |
| **InstaLoader** | Instagram download | Blocages fréquents | Compte invest + Hunchly |
| **Sherlock** | Username cross-plateformes | Mises à jour communauté nécessaires | Maigret |
| **Diverses instances Searx, Whoogle** | Privacy search | Instances ouvrent/ferment | Self-host, multi-instances |
| **CrowdTangle (Meta)** | Recherche réseau social | **Fermé août 2024** | Meta Content Library (chercheurs), Brandwatch |
| **Outils on-chain gratuits de 2018-2022** (OXT, par exemple) | Regroupement d'adresses | Fermés ou abandonnés | Arkham, MetaSleuth, Etherscan |
| **EO Browser** | Imagerie Sentinel | Fermé en mars 2026 | Copernicus Browser |
| **Censys Legacy Search** | Infrastructure | Fermé en septembre 2026 | Censys Platform (CenQL) |
| **BinaryEdge** | Infrastructure | Fermé en mars 2025 | Shodan, Censys |

**Discipline.** Tester tout outil sensible **avant** d'en dépendre dans une enquête critique. Documenter l'état au moment de l'usage. Identifier au moins une alternative pour chaque outil critique du parc.

**Repère utile.** Des listes d'outils disparus sont tenues à jour, comme le « cimetière » de MaxIntel.[^cimetiere-4] L'OSINT Navigator d'Indicator aide à trouver un remplaçant.[^navigator-2]

[^cimetiere-4]: Max Intel, [OSINT Tool Graveyard 2026](https://maxintel.org/osint-tool-graveyard-2026.html), inventaire vérifié en octobre et novembre 2026.
[^navigator-2]: Indicator, [Announcing the beta of OSINT Navigator](https://indicator.media/p/announcing-the-beta-of-osint-navigator-tools-directory), mars 2026.


### E.15 — Politique de mise à jour

L'écosystème OSINT évolue **mensuellement**. L'analyste révise son catalogue d'outils **au minimum tous les trimestres** :

- Quels outils n'ont plus de support / sont obsolètes ?
- Quels nouveaux outils sont apparus ?
- Quels outils ont changé de modèle (gratuit → payant) ?
- Quelles modifications d'API ou de fonctionnalités ?

Sources de veille : Bellingcat resources, OSINT Framework, OSINT Combine, Trace Labs, communautés Discord et Reddit (/r/OSINT, /r/cybersecurity).

-----


## ANNEXE F — Checklist OPSEC

Checklist opérationnelle d'OPSEC à appliquer pour toute enquête OSINT. À adapter au niveau de menace (cible peu équipée vs cible étatique).


### F.1 — Avant l'enquête : préparation

**Matériel.**

- [ ] Machine d'investigation dédiée (physique ou VM cloisonnée).
- [ ] Disque dur chiffré (BitLocker avec code PIN, FileVault, LUKS ou VeraCrypt).
- [ ] Sauvegarde chiffrée 3-2-1.
- [ ] Câble réseau ou Wi-Fi dédié (pas Wi-Fi personnel).

**Réseau.**

- [ ] VPN de confiance, audité ; il voit votre trafic à la place de votre opérateur.
- [ ] Tor Browser installé sur VM dédiée.
- [ ] Killswitch VPN activé (déconnexion auto si VPN tombe).
- [ ] DNS du VPN (un autre résolveur verrait vos recherches).

**Navigateurs.**

- [ ] Profils navigateur séparés (Firefox profils, Brave profils).
- [ ] Extensions privacy : uBlock Origin suffit, chaque ajout rend le navigateur plus reconnaissable.
- [ ] Un profil ou une VM par enquête (la navigation privée n'isole pas et n'anonymise pas).
- [ ] Pas d'extension non vérifiée (risque exfiltration).
- [ ] User-Agent réaliste (pas custom révélateur).

**Comptes d'investigation.**

- [ ] Comptes matures (créés 6-12 mois avant usage critique).
- [ ] Email burner dédié (Proton Mail, Tuta).
- [ ] SIM dédiée pour les SMS de confirmation (numéros virtuels souvent refusés).
- [ ] Avatar neutre (paysage, objet), jamais le visage d'une vraie personne.
- [ ] Cohérence biographique entre plateformes.


### F.2 — Pendant l'enquête : pratique

**Captures.**

- [ ] Hunchly activé (toutes pages d'enquête capturées).
- [ ] Hashes calculés sur chaque pièce critique.
- [ ] Horodatage des pièces sensibles : qualifié (eIDAS) pour un juge, OpenTimestamps en complément.
- [ ] Pas d'usage d'outils en SaaS pour pièces sensibles (préférer locaux).

**Requêtes.**

- [ ] Cible sensible : Tor ou machine d'enquête, quel que soit le moteur. Yandex transmet à des serveurs russes.
- [ ] Pas de recherche d'un domaine sensible chez un vendeur de noms : utiliser RDAP.
- [ ] Pas d'usage de Shodan / Censys directement depuis IP traçable à l'analyste.
- [ ] LLM en ligne uniquement pour tâches non-sensibles ; sensibles → LLM local.

**Interactions.**

- [ ] Pas d'interaction directe avec cible (likes, comments, follows) — observation passive uniquement.
- [ ] Pas de message direct.
- [ ] Pas de demande d'amitié / connexion.

**Fichiers.**

- [ ] Métadonnées retirées des **copies** transmises ; l'original archivé reste intact, avec son hash.
- [ ] Aucun fichier non chiffré sur cloud public.
- [ ] Hashage avant transmission, vérification à réception.


### F.3 — Communications

**Avec commanditaire.**

- [ ] Email chiffré (PGP/GPG ou S/MIME).
- [ ] Signal (chiffrement bout en bout).
- [ ] Plateforme dédiée (Proton Drive, Tresorit, OnionShare).
- [ ] Pas de SMS pour information sensible.
- [ ] Confirmation à réception.

**Stockage des communications.**

- [ ] Chiffrement local.
- [ ] Durée de conservation documentée.
- [ ] Purge programmée.


### F.4 — Niveau de menace : adaptations

**Niveau 1 (cible peu équipée).** OPSEC standard suffisante.

**Niveau 2 (cible compétente).** Renforcer : LLMs locaux, Tor pour requêtes sensibles, durcissement comptes invest.

**Niveau 3 (cible étatique).** OPSEC maximale : Tails sur USB ou Whonix, jamais de cloud, communications PGP, stockage hors ligne.

**Niveau 4 (urgence vie).** Coopération avec services compétents (17, police, gendarmerie, DGSI). L'OSINT privée seule est inadéquate.


### F.5 — Après l'enquête : clôture

**Diffusion.**

- [ ] Rapport signé (PAdES) **et** chiffré (AES-256).
- [ ] Watermark destinataire si pertinent.
- [ ] TLP marqué.
- [ ] Confirmation à destinataire.

**Archivage.**

- [ ] Stockage chiffré 3-2-1.
- [ ] Durée de conservation documentée.
- [ ] Intégrité vérifiée périodiquement (re-hash).

**Purge.**

- [ ] Données personnelles purgées à fin de période (RGPD).
- [ ] Comptes d'investigation maintenus ou archivés selon usage.
- [ ] LLM locaux : historique des conversations et bases vectorielles purgés, ils contiennent des données de l'enquête.
- [ ] Logs d'enquête conservés ou purgés selon mandat.


### F.6 — Erreurs OPSEC fréquentes à éviter

- Mélanger compte personnel et compte d'investigation.
- Liker / follower par erreur depuis compte invest.
- Oublier VPN sur certaines requêtes.
- Conserver fichiers non chiffrés sur disque pour « gagner du temps ».
- Cloud sync (Dropbox, OneDrive, iCloud) sur fichiers d'enquête.
- Mention du nom du commanditaire dans recherches Google.
- Photos perso accidentellement uploadées avec EXIF.
- Captures contenant onglets, nom de compte ou favoris de l'analyste.
- Métadonnées de fichiers (auteur Word, chemin) révélant identité analyste.


### F.7 — Audit OPSEC régulier

L'analyste / cabinet audite régulièrement (semestriellement) sa propre OPSEC :

- Test d'attaque hypothétique (que verrait un adversaire ?).
- Mise à jour des bonnes pratiques.
- Renouvellement des comptes d'investigation si compromis.
- Veille sur évolutions menaces et contre-mesures.

> **Principe.** L'OPSEC est une discipline continue, pas un état. Une enquête sans OPSEC, c'est une investigation qui se retournera tôt ou tard contre l'analyste ou son commanditaire.

-----


## ANNEXE G — Modèle de journal d'investigation

Le **journal d'investigation** est la mémoire écrite et structurée de l'enquête. Tout est inscrit, daté, sourcé, coté. Modèle de référence pour usage en vault Obsidian / fichier Markdown local chiffré.


### G.1 — Structure du journal

**Niveau 1 — Index du dossier.**

- Page d'index avec liens vers tous les éléments du dossier.

**Niveau 2 — Sections principales.**

- 0-mandat.md : Mandat reçu et cadrage.
- 1-methodologie.md : Méthodologie spécifique adoptée.
- 2-fiches/ : Dossier contenant les fiches entités.
- 3-journal/ : Dossier contenant les entrées chronologiques.
- 4-pieces/ : Dossier contenant les pièces archivées avec hashes.
- 5-analyse/ : Dossier contenant ACH, matrices, hypothèses.
- 6-livrables/ : Dossier contenant les versions du rapport.


### G.2 — Entrée type de journal

Chaque entrée de journal contient :

```markdown
# Entrée [YYYY-MM-DD-HHmm] [Action]

## Contexte
[Pourquoi cette entrée, dans quel cadre]

## Action conduite
[Quoi exactement : recherche, capture, vérification]

## Sources consultées
- [URL 1] — [date d'accès] — [hash si applicable]
- [URL 2] — ...

## Résultats
[Ce qui a été trouvé]

## Cotation préliminaire
- Source : [A-F]
- Information : [1-6]

## Pivots possibles identifiés
- [Pivot 1]
- [Pivot 2]

## Limites / questions ouvertes
[Ce qui reste à investiguer]

## Liens dossier
- Fiches mises à jour : [[Fiche P-001]]
- Pièces archivées : pieces/[ref]

## Notes méthodologiques
[Bonnes pratiques, leçons, biais détectés]

---
Hash : inscrit dans `hashes.txt`, hors de cette entrée
```
