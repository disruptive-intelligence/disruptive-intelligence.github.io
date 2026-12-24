---
title: 'Annexe C — OPSEC analyste : checklists'
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Annexes
  - index.md
---

## C.1 Préparation environnement (avant première session)

- [ ] **Machine dédiée** : ordinateur séparé de l'usage personnel et professionnel courant.
- [ ] **OS dédié** : Whonix (Gateway + Workstation), Tails, ou Qubes OS. Jamais le poste personnel.
- [ ] **Réseau isolé** : connexion Internet séparée si possible (ligne ou abonnement mobile au nom de l'organisation), jamais le réseau interne. Une clé 4G ne rend pas anonyme : l'opérateur connaît l'abonné et sa position.
- [ ] **Tor Browser configuré** : mode Safest, navigateur **redémarré** après le réglage, version à jour, aucune extension ajoutée.
- [ ] **VM de manipulation** : VM jetable pour ouvrir échantillons (Linux ou Windows 11 jetable, **sans carte réseau**).
- [ ] **Outils installés** : Hunchly ou équivalent capture, exiftool, hash utilities, scripts custom.
- [ ] **Pas de comptes personnels** sur la machine (mail perso, RS, banque — interdit).
- [ ] **Fuites du système coupées** : presse-papiers partagé, dossiers partagés, synchronisation cloud, aperçu des notifications, assistants IA.
- [ ] **Heure de l'hôte juste** : une horloge décalée distingue la machine et fausse les horodatages.

## C.2 Préparation du compte d'observation

Pour un analyste privé, **compte de lecture** seulement. Les lignes marquées (E) concernent les enquêteurs habilités (Ch.22).

- [ ] **Pseudonyme unique** non lié à l'analyste ou ses identités antérieures.
- [ ] (E) **Histoire crédible** : background fictif documenté (origine, métier, intérêts).
- [ ] (E) **Style linguistique cohérent** avec l'origine prétendue.
- [ ] **Adresse dédiée**, sans numéro ni courriel de secours personnels.
- [ ] **Compte sur forum cible** : profil vide, aucun message, aucun vote.
- [ ] **Clé PGP dédiée** si elle est exigée, avec un nom et une date qui ne trahissent rien.
- [ ] (E) **Identifiant XMPP** dédié.
- [ ] (E) **Entretien** de l'identité entre deux enquêtes.

## C.3 Pendant chaque session

- [ ] **Vérification Tor Browser à jour** avant lancement.
- [ ] **Mode Safest confirmé** (icône bouclier).
- [ ] **Capture systématique**, hors extension dans Tor Browser.
- [ ] **Notes en temps réel** : URL visitées, observations, hypothèses.
- [ ] **Pas de comptes personnels** ouverts en parallèle.
- [ ] **Aucun téléchargement direct** sur OS hôte — toujours en VM isolée.
- [ ] **Vérification adresse .onion** sur 2 sources avant accès à un service inconnu.
- [ ] **Pas de JS activé sauf nécessité absolue** identifiée.
- [ ] **Aucun échange** avec les acteurs observés. En cas de message reçu : ne pas répondre, consigner, prévenir le responsable.

## C.4 Post-session

- [ ] **Capture finale** complète (Hunchly export, ou archives manuelles).
- [ ] **Hashing** des fichiers téléchargés (SHA-256 minimum).
- [ ] **Documentation chronologique** dans le journal d'investigation.
- [ ] **Pas de copie hors environnement sécurisé** des données collectées.
- [ ] **Snapshot VM** restauré si modifications.
- [ ] **Mise à jour du graphe d'investigation** (entités, relations).

## C.5 Communication équipe

- [ ] **Validation hiérarchie** et du juriste avant tout téléchargement ou partage. Contact et paiement : **exclus**.
- [ ] **Briefing pair** sur évolutions importantes.
- [ ] **Coordination autorités** maintenue selon mandat.
- [ ] **Confidentialité** stricte — pas de partage avec tiers non habilités.
- [ ] **Debriefing psychologique** disponible si exposition à contenus difficiles.

## C.6 Signaux d'alerte (identité repérée)

- [ ] **Pseudo identifié** par cibles (contre-investigation, mention « cet acteur est suspect »).
- [ ] **Comportements de contact étranges** (over-cooperation soudaine, demandes inhabituelles).
- [ ] **Tentatives techniques** (envoi de fichiers piégés évidents, liens suspects).
- [ ] **Mentions du nom réel** ou organisation dans communications.
- [ ] **Patterns de surveillance** observés.

→ En cas de signal, **cesser d'utiliser l'identité**, ne pas chercher à la « sauver », conserver les traces, prévenir hiérarchie et autorités. Ne pas supprimer le compte à chaud : cela confirme le soupçon.

---
