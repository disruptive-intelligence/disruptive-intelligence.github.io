---
title: Chapitre 38 — Maintenance opérationnelle, réponse à incident et architectures par profil
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 7 — OPSEC humaine, opérationnelle et continuité
  - index.md
---

#### 38.1 La sécurité est un processus, pas un état

Une posture sécurisée installée en une semaine et jamais entretenue s’érode, souvent en quelques mois. Les mises à jour ne s’appliquent pas, les comptes oubliés s’accumulent, les habitudes glissent, les outils deviennent obsolètes. La maintenance n’est pas optionnelle.

#### 38.2 Routines : hebdo, mensuelle, trimestrielle, annuelle

**Hebdomadaire (15 minutes)** :

- Vérifier que les mises à jour OS et apps sont appliquées, **routeur, montre et écouteurs compris**.
- Audit rapide des notifications de connexion suspecte.
- Vérification du fonctionnement des sauvegardes automatiques.
- Reboot des appareils sensibles (si pas quotidien).

**Mensuelle (1 heure)** :

- Audit des sessions actives sur comptes critiques (Google, Apple, Microsoft) et des **appareils reliés** (Signal, WhatsApp, Telegram).
- Vérification HaveIBeenPwned sur emails principaux.
- Audit des permissions d’apps mobiles (revue de ce qui a accès localisation, micro, photos).
- Test rapide de restauration sauvegarde (juste vérifier qu’elle se monte et que les fichiers s’ouvrent).
- Mise à jour firmware si pas auto.

**Trimestrielle (2-3 heures)** :

- Audit complet OSINT défensif (Ch 5).
- Désinscription data brokers nouvellement apparus (Ch 6).
- Audit des appareils : intégrité physique, configuration, comptes connectés.
- Revue du threat model : a-t-il évolué ? Mes adversaires ont-ils changé ?
- Test de restauration complet (sur appareil neuf ou VM).
- Renouvellement des sous-clés PGP si applicable.

**Annuelle (1 jour)** :

- Audit complet de tous les comptes (suppression des inutilisés).
- Renouvellement des clés matérielles si signe d’usure.
- Revue de la stratégie globale : architecture, outils, threat model, formation.
- Documentation à jour (procédures personnelles, contacts d’urgence, codes de récupération).
- Décisions stratégiques : migration vers nouvel OS, nouveau matériel, nouvelle compartimentation.

#### 38.3 Réponse à incident : framework PICERL

Hérité de la cybersécurité d’entreprise, applicable au particulier :

- **P**reparation : avant tout incident, avoir une procédure documentée, contacts d’urgence, backups, outils prêts.
- **I**dentification : détecter qu’un incident a lieu. Notifications plateformes, alertes, comportement anormal.
- **C**ontainment : limiter la propagation. Isoler appareil, révoquer sessions, changer credentials des comptes touchés.
- **E**radication : éliminer la cause. Reset appareil, retrait de malware, fermeture des accès illégitimes.
- **R**ecovery : restaurer le fonctionnement normal. Restauration depuis backup propre, reconfiguration.
- **L**essons learned : analyse post-incident, mise à jour des procédures.

#### 38.4 Procédures par scénario

**Téléphone perdu/volé** :

1. Localisation à distance (Find My iPhone / Android Find My Device) si possible.
1. Mode perdu tout de suite ; effacement à distance si non récupérable. Ne pas retirer l’appareil du compte.
1. Blocage de la ligne auprès de l’opérateur, et du téléphone par son **IMEI** (à noter à l’avance, `*#06#`).
1. Révocation sessions des comptes critiques.
1. Désinscription des passkeys liées à l’appareil.
1. Déclaration de vol (police, assureur).
1. Restauration sur appareil neuf depuis sauvegarde.

**Compte compromis** :

1. Prendre un appareil sain, puis changer le mot de passe **et** révoquer sessions et applications autorisées.
1. Audit : modifications récentes, règles de transfert, filtres, méthodes MFA et appareils ajoutés.
1. Activer MFA matériel si pas déjà.
1. Vérifier comptes liés (cascade depuis email principal).
1. Communiquer aux contacts si phishing envoyé depuis ton compte.
1. Déposer plainte si dommages.

**Spyware suspecté** :

1. Vérifier l’alerte sur account.apple.com (ou la page de sécurité du service), sans cliquer sur le message reçu.
1. Écrire à la Digital Security Helpline d’Access Now (`help@accessnow.org`) **depuis un autre appareil**.
1. Ne pas redémarrer, réinitialiser ni mettre à jour avant leur avis ; tenir l’appareil à l’écart.
1. Relevé guidé : sauvegarde locale chiffrée et sysdiagnose.
1. Appareil neuf sans restauration, comptes audités, contacts prévenus, modèle de menace révisé. Détail au Ch 33.9.

**Doxxing en cours** :

1. Documentation (captures, URLs, horodatages).
1. Signalement plateformes hébergeantes.
1. Évaluation menace physique, mise à l’abri si nécessaire.
1. Support psychologique et juridique (3018, France Victimes 116 006, RSF pour les journalistes).
1. Plainte (PHAROS, parquet).

#### 38.5 Architectures de référence par profil

**Profil 1 : particulier durci grand public**

- iPhone à jour avec ADP activée, ou Android à jour avec Protection avancée.
- Contenu des notifications masqué **dans** chaque messagerie.
- Mac ou PC Windows 11 Pro avec chiffrement disque (et PIN de démarrage sous Windows Pro).
- Bitwarden + clés YubiKey (principal + backup).
- Signal pour communications, WhatsApp pour social, Proton Mail principal + alias.
- Mullvad ou IVPN.
- Routines mensuelles + trimestrielles appliquées.

**Profil 2 : journaliste freelance**

- Pixel 8a + GrapheneOS + iPhone perso séparé (ADP).
- MacBook Pro pro + PC portable enquête compatible Tails et Qubes.
- Bitwarden + YubiKey 5 (principal + backup au coffre).
- Signal + SimpleX + Proton Mail pro + alias.
- Tails sur USB pour sessions ponctuelles ultra-sensibles.
- Mullvad VPN, Mullvad Browser quotidien, Tor Browser anonyme.
- Page « comment me joindre confidentiellement » publique.
- Routines complètes appliquées.

**Profil 3 : activiste, manifestation à risque**

- GrapheneOS sur Pixel encore pris en charge, dédié, biométrie coupée, 2G coupée.
- Aucune donnée personnelle, contacts limités à 3 numéros essentiels.
- Numéros de hotline juridique et avocat sur papier.
- Procédure d’arrestation préparée (qui appeler, qui prévenir).
- Téléphone personnel laissé chez soi, allumé.

**Profil 4 : dirigeant PME exposé**

- MacBook avec ADP, FileVault, mode Isolement en voyage sensible.
- iPhone idem.
- Gestionnaire de mots de passe d’entreprise, coffre familial **séparé**.
- Signal pour interne sensible, iMessage avec Contact Key Verification pour exec team.
- Compartimentation pro/perso strictes.
- Formation périodique des collaborateurs (BEC, phishing).
- Adresse personnelle retirée des registres publics, famille sensibilisée (Ch 32.7 bis si des cryptomonnaies sont en jeu).
- Politique d’entreprise : MFA obligatoire, MDM Apple Business Manager / Intune.

**Profil 5 : opposant politique en exil (modèle Anya)**

- GrapheneOS dédié, profils stricts.
- Qubes OS pour travail public.
- Tor par défaut pour publications.
- Signal/SimpleX selon contacts.
- Contact déjà établi avec Access Now ou une ONG de confiance, **avant** d’en avoir besoin.
- Préparation à un éventuel ciblage : sauvegarde de référence saine, journal d’intrusion Android ou sysdiagnose régulier.
- Documentation publique de la situation = stratégie protectrice.

**Profil 6 : RSSI ONG terrain (modèle Yann)**

- Qubes OS sur laptops équipe.
- Procédures écrites et formation continue.
- Cloud E2EE collectif (Proton Drive Business ou Tresorit).
- Stack messageries unifiée (Signal pour interne, Wire pour partenaires).
- Audit annuel par tiers de confiance.

**Profil 7 : particulier face à ex-conjoint abusif (cas D)**

- Changement complet de credentials après séparation.
- Nouveau téléphone, nouveau Apple ID / Google.
- Audit physique du domicile (caméras cachées, traqueurs, logiciels espions). **Ne rien retirer avant d’avoir un plan de sécurité** : la personne qui surveille le saura.
- Coalition Against Stalkerware ressources.
- Soutien : association locale, juriste, psychologue.
- Compartimentation totale avec l’ancien partenaire (canaux, comptes, lieux).

**Profil 8 : personnel institutionnel, défense ou industrie sensible**

Pour qui : militaires, policiers spécialisés, personnels de renseignement, protection rapprochée, agents pénitentiaires exposés, salariés de sites critiques, cadres de l’industrie de défense, sous-traitants sensibles.

Objectif : éviter qu’un téléphone personnel ou professionnel ne révèle des lieux sensibles, des routines, des domiciles, des proches ou des déplacements opérationnels.

- téléphone personnel interdit ou laissé hors zone sensible ;
- téléphone professionnel ou opérationnel dédié, géré par MDM/EMM ;
- liste blanche d’applications autorisées ;
- absence d’applications gratuites financées par la publicité ;
- localisation désactivée par défaut, activée seulement pour les usages strictement nécessaires ;
- identifiant publicitaire supprimé ;
- montres de sport et profils sportifs interdits sur site et en mission ;
- séparation stricte entre usages personnels, professionnels et opérationnels ;
- formation régulière sur les risques AdTech, ADINT et data brokers ;
- procédures écrites : quels appareils sont autorisés dans quels lieux ;
- contrôles réguliers et sanctions internes en cas de non-respect des consignes.

Point clé : pour ces profils, le risque n’est pas seulement la compromission du téléphone. Le simple fonctionnement normal d’applications grand public peut suffire à exposer des données exploitables par un adversaire.

**Profil 9 : profil HVT extrême (combinaison)**

- Qubes OS + GrapheneOS combinés.
- Tor + VPN obfusqué.
- Un appareil isolé du réseau pour les secrets de long terme.
- Relevés réguliers analysés par un tiers compétent.
- Réseau de soutien (avocats, ONG, contacts médias).
- Documentation publique stratégique.

#### 38.6 Quand simplifier

L’inverse de l’élévation de posture est aussi nécessaire à savoir gérer : quand l’enquête se termine, quand le threat ne s’applique plus, quand on quitte un poste à risque. Démantèlement contrôlé :

- Décommissioning des appareils dédiés.
- Fusion progressive des comptes si justifié.
- Effacement des secrets de l’enquête (en gardant ce que la loi oblige à garder, et jamais pendant une procédure).
- Retour à un standard durci mais soutenable.

Le sur-durcissement permanent sans justification est aussi une faute opérationnelle.

-----

> 🟩 **À retenir de la Partie 7**
>
> - L’humain est le principal vecteur d’attaque moderne. Le travail sur soi et son entourage compte autant que la technique.
> - L’IA générative a déplacé les seuils : phishing personnalisé indiscernable, deepfakes audio/vidéo accessibles.
> - Frontières : éteindre vraiment (BFU), et surtout ne pas transporter ce qu’on ne veut pas montrer.
> - Le droit protège, mais sa connaissance et son usage actif sont nécessaires. Pas d’OPSEC sans cadre légal éclairé.
> - La sécurité est un processus. Routines hebdo/mensuelle/trimestrielle/annuelle.
> - Architectures par profil : la posture suit le threat model, pas le mode.

-----


## Cas de synthèse finaux

> **Pourquoi ces cas** : les chapitres précédents ont introduit briques et concepts. Les cas montrent comment ces briques se combinent dans des scénarios réalistes complets. Chaque cas mobilise plusieurs parties du cours et fait l’objet de renvois croisés explicites. Le **Cas A** clôt le fil rouge de Léa. Les **Cas B, C, D** déploient les autres profils annoncés en avant-propos.

-----
