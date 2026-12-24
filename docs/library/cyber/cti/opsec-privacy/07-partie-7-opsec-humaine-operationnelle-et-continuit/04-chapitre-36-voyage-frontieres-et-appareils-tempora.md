---
title: Chapitre 36 — Voyage, frontières et appareils temporaires
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 7 — OPSEC humaine, opérationnelle et continuité
  - index.md
---

## 36.1 Modèle de menace voyageur

La frontière est un lieu particulier : l’État y a des pouvoirs de contrôle plus larges qu’ailleurs, variables selon les pays.

- **États-Unis** : les douanes (CBP) peuvent examiner un appareil sans mandat et le retenir. 55 424 fouilles sur l’exercice 2025, et déjà 52 080 sur les neuf premiers mois de 2026, en hausse de 32 %[^cbp]. Cela reste une très petite part des voyageurs. Un visiteur étranger qui refuse de donner son code peut se voir refuser l’entrée. L’indication des comptes de réseaux sociaux dans l’ESTA est **facultative** fin 2026 ; un projet de la rendre obligatoire a été réduit en mai.
- **Hong Kong** : depuis le 23 mars 2026, refuser son mot de passe à la police dans une affaire de sécurité nationale est un délit (jusqu’à un an de prison), **y compris en transit**[^hk].
- **Royaume-Uni** : à la frontière, l’annexe 7 de la loi antiterroriste de 2000 permet d’interroger et d’exiger un code sans soupçon préalable ; le refus est un délit. Des journalistes y ont été soumis.
- **Chine, Russie, Émirats, Israël** et d’autres : contrôles d’appareils documentés, installation de logiciels parfois.

Pour les voyages en pays à forte censure ou à DPI agressif, le choix du VPN doit être fait **avant le départ**. Installer un outil de contournement une fois sur place peut être impossible si les sites officiels, stores ou dépôts sont bloqués.

**Procédure** : installer, tester et documenter au moins deux options avant le départ : un VPN privacy classique, un outil anti-censure obfusqué, et Tor Browser avec bridges. Ne pas dépendre d’un seul canal.

Trois questions à se poser avant tout voyage :

1. **Ai-je vraiment besoin** de mes données habituelles sur cet appareil ?
1. **Que se passe-t-il si l’appareil est saisi, cloné, ou rendu après accès** ?
1. **Quelles sont les règles douanières spécifiques** au pays d’entrée ?

## 36.2 BFU vs AFU à la frontière

**Avant de passer une frontière** : éteindre complètement les appareils. Pas de verrouillage, pas de sommeil. **Vraie extinction**.

Effet : les appareils sont en BFU (Before First Unlock). La plupart des données utilisateur sont protégées par des clés dérivées du code de déverrouillage, qui ne sont pas en mémoire. Les outils forensics professionnels (Cellebrite UFED, GrayKey) sont **significativement moins efficaces** sur un appareil en BFU que sur un appareil en AFU.

**Ce que l’extinction ne règle pas** : on peut te demander de déverrouiller. La seule donnée qu’on ne peut pas te prendre est celle que **tu ne transportes pas**. Et ne mens jamais à un agent : dans beaucoup de pays, c’est cela qui devient l’infraction.

## 36.3 Burner devices

Pour voyages sensibles (frontière hostile, pays à risque) : appareils dédiés au voyage, distincts du quotidien.

- **Téléphone de voyage** : Pixel encore pris en charge, GrapheneOS minimal, comptes de voyage (email dédié, Signal dédié), aucune photo ni contact personnel. Au retour : reset complet ou destruction.
- **Laptop de voyage** : Chromebook ou laptop minimal, comptes burner, données non sensibles uniquement, pas de cookies de session, pas de fichiers locaux. Si besoin d’accès, données récupérées via cloud E2EE après arrivée.
- **Crédible, pas vide** : un téléphone sans aucune photo ni application intrigue. Un appareil de prêt, clairement professionnel, s’explique en une phrase.

## 36.4 Procédures pre-voyage

1. **Audit** : qu’est-ce qui ne doit absolument pas franchir la frontière ?
1. **Cloud E2EE** des données nécessaires (Proton Drive, etc.), accessibles depuis l’arrivée.
1. **Backup** complet avant départ.
1. **Retrait** des comptes sociaux non essentiels de l’appareil de voyage, et relecture de ce qui y est public.
1. **Déconnexion** de tous les comptes critiques sur l’appareil de voyage (sessions révoquées, à reconnecter à l’arrivée si besoin).
1. **Compte burner** prêt pour communications de voyage.
1. **Autre personne prévenue** : itinéraire, heure d’arrivée, numéro d’un avocat sur place, consigne si tu ne donnes pas de nouvelles.

## 36.5 À l’arrivée

- Vérifier l’intégrité physique (vis, scellés, comparaison photos).
- Si soupçon de manipulation : ne pas reconnecter aux comptes principaux, considérer l’appareil comme suspect.
- Reset à neuf si possible.
- Reconnexion progressive aux comptes nécessaires, en surveillant les notifications de connexion suspecte.

**Appareil emporté hors de ta vue par un agent** : noter l’heure, la durée, le nom du service. Le considérer comme compromis : ne plus l’utiliser pour du sensible, changer les accès depuis un autre appareil, et le faire analyser si tu es journaliste, avocat ou militant.

## 36.6 Au retour

- Reset complet de l’appareil de voyage, ou destruction physique si haut risque.
- Audit des appareils restés au domicile (intrusion physique pendant absence ?).
- Audit des comptes : sessions de l’étranger ? Connexions inhabituelles ?
- Changement préventif des credentials critiques si profil HVT.

## 36.7 Cas particuliers

- **Activistes vers Iran, Russie, Chine, certains pays Moyen-Orient** : VPN nécessaires mais souvent bloqués (utiliser Tor avec bridges, ou VPN avec protocoles obfusqués). Risques pénaux selon pays. Consulter ONG spécialisées (Access Now, EFF, RSF, Front Line Defenders) avant départ.
- **Journalistes en zones de conflit** : kit de sécurité numérique du CPJ, guides de RSF, formation en environnement hostile (*HEFAT*).
- **Dirigeants en mission commerciale Asie** : l’ANSSI publie un « Passeport de conseils aux voyageurs » ; la DGSI et le SISSE conseillent les entreprises.

## 36.8 *Fil rouge* — Léa voyage à Kyiv pour enquête terrain

Préparation :

- iPhone perso laissé à Bruxelles.
- Pixel 8a sous GrapheneOS, préparé pour ce voyage, contenant : Signal, OnionShare, Vanadium, rien d’autre. **Le SimpleX de Karim reste à Bruxelles** : un contact qui n’est pas dans l’appareil ne peut pas y être trouvé.
- PC portable dédié (Linux, disque chiffré par phrase de passe), Mullvad VPN, clé Tails de secours déjà testée sur cette machine.
- Sauvegarde chiffrée de l’enquête sur Proton Drive avant départ.
- SimpleX n’a pas de compte en ligne : la base vit dans le téléphone. Léa a donc prévenu Karim de son absence et convenu d’une date de reprise.
- Numéro Signal communiqué à 3 contacts d’urgence : avocate, rédaction, ami de confiance.
- Géolocalisation coupée, aucune publication pendant le séjour : dans une zone de guerre, une position ou une photo datée met en danger ceux qui l’accompagnent.

À l’arrivée :

- Vérification matérielle : pas de manipulation visible.
- Premier contact local par Signal, lieu choisi par sa source locale, téléphones laissés hors de la pièce.

Au retour :

- Documents copiés, puis réinitialisation complète du téléphone et du PC.
- Audit des comptes : aucune connexion suspecte.
- Documents rapatriés via Proton Drive en mode E2EE.

[^cbp]: Freedom of the Press Foundation, [US border device searches near record high](https://freedom.press/digisec/blog/us-border-device-searches-near-record-high/), 2026.
[^hk]: Al Jazeera, [Hong Kong grants police power to demand phone and computer passwords](https://www.aljazeera.com/news/2026/3/24/hong-kong-grants-police-power-to-demand-phone-and-computer-passwords), mars 2026.

-----
