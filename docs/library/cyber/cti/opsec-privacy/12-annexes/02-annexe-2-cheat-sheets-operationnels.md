---
title: Annexe 2 — Cheat sheets opérationnels
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Annexes
  - index.md
---

## 2.1 Audit initial en 90 minutes

1. HaveIBeenPwned : emails principaux + numéros de téléphone.
1. Google / Bing / DuckDuckGo : recherche nom complet, email, pseudos.
1. Sherlock ou WhatsMyName : recherche pseudonymes.
1. Reverse image (Yandex, Google Lens) sur photos publiques.
1. Audit Google Account → Sécurité (sessions, MFA, récupération).
1. Audit compte Apple → Appareils. Messageries → **appareils reliés**.
1. Notifications des messageries : contenu masqué dans chaque application.
1. Audit iCloud → ADP activée ? Android → Protection avancée, identifiant publicitaire supprimé ?
1. Audit permissions mobiles (Localisation, Micro, Caméra, Photos, Contacts).
1. Audit gestionnaire de mots de passe : doublons, faibles, sans MFA.
1. Liste des comptes critiques sans MFA matériel.

## 2.2 Préparation manifestation

- Téléphone dédié **encore mis à jour**, éteint au départ, 2G coupée.
- Code de déverrouillage 8 chiffres, biométrie désactivée.
- Numéros importants sur papier et au feutre sur le bras.
- Téléphone personnel laissé chez soi, allumé.
- Pièce d’identité et un peu d’espèces. Visage découvert (délit de dissimulation, Cas B).

## 2.3 Préparation voyage frontalier sensible

- Appareil de prêt, vide (à défaut : appareil durci, ADP, mode Isolement).
- Données sensibles laissées à la maison. Cloud E2EE seulement s’il est accessible sur place.
- Sessions critiques révoquées.
- Appareils **éteints** avant le contrôle ; numéro d’un avocat noté sur papier.
- Photos macro des composants internes pour comparaison retour.
- Vis vernies pour détection d’intrusion physique.

## 2.4 Réception document sensible

1. Vérifier la provenance (canal déjà authentifié, recoupement).
1. Hash SHA-256 confirmé hors bande.
1. Environnement isolé (Tails ou dispVM).
1. Dangerzone pour PDF.
1. ExifTool / MAT2 pour métadonnées.
1. Archivage chiffré.
1. Ne jamais publier l’original : retaper ou citer.

## 2.5 Compte compromis suspecté

1. Prendre un appareil sain.
1. Mot de passe changé, sessions **et** applications autorisées révoquées.
1. Audit modifications récentes (adresse de récupération, MFA, filtres, transferts, appareils reliés).
1. MFA matériel activé.
1. Comptes liés vérifiés.
1. Communication aux contacts si phishing envoyé.
1. Plainte si dommages.

## 2.6 Spyware mercenaire suspecté

1. Vérifier l’alerte soi-même sur account.apple.com, sans cliquer sur le message.
1. Contacter Access Now (`help@accessnow.org`) depuis un **autre** appareil.
1. Ne pas redémarrer, réinitialiser ni mettre à jour avant leur avis.
1. Sysdiagnose et sauvegarde locale chiffrée, selon leurs instructions.
1. Appareil neuf sans restauration, comptes audités, contacts prévenus.

## 2.7 Sauvegarde 3-2-1 minimale

- Disque local (chiffré).
- Cloud E2EE (Proton Drive, Tresorit, ou chiffré côté client).
- Externe en lieu sûr (chez avocat, parent, coffre).
- Test de restauration trimestriel.

## 2.8 Réglages qui rapportent le plus, en trente minutes

1. Signal et WhatsApp : contenu des notifications masqué, appareils reliés vérifiés, messages éphémères par défaut.
1. WhatsApp : sauvegarde chiffrée de bout en bout.
1. iPhone : ADP ; sinon couper la sauvegarde iCloud. Android : Protection avancée.
1. Identifiant publicitaire supprimé, suivi refusé, localisation « pendant l’utilisation » seulement.
1. E-mail principal : clé d’accès ou clé de sécurité, SMS retiré.
1. Windows Pro : BitLocker avec code PIN, clé de récupération sur papier.
1. Code du téléphone : 8 chiffres ou plus. Savoir éteindre l’appareil en deux secondes.

-----
